"""Independent return reconstruction and survey sensitivity checks.

Use only local closing histories already obtained with permission. The main
analysis uses the source-verified poll sample. The frozen poll sample
reproduces the original specification for comparison.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from matplotlib import pyplot as plt
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SEED = 20261207
WINDOWS = {"pre1": (-2, -1), "day0": (-1, 0), "day1": (0, 1),
           "day0_day1": (-1, 1), "day0_day5": (-1, 5), "day1_day5": (0, 5)}


def read_histories() -> tuple[dict[str, pd.DataFrame], pd.DataFrame]:
    manifest = pd.read_csv(DATA / "index_manifest.csv")
    files = {}
    checks = []
    for row in manifest.itertuples():
        path = ROOT / row.local_rel_path
        if not path.is_file():
            checks.append((row.slug, row.series_type, "UNVERIFIED", "", 0))
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        frame = pd.read_csv(path, index_col="date", parse_dates=True)
        column = "close" if row.series_type == "PRI" else "tri_close"
        if (digest != row.sha256 or len(frame) != row.row_count
                or frame.index.has_duplicates or not frame.index.is_monotonic_increasing
                or not np.all(np.isfinite(frame[column]) & (frame[column] > 0))
                or str(frame.index[0].date()) != row.start_date or str(frame.index[-1].date()) != row.end_date
                or not frame["index_name"].str.casefold().eq(row.index_name.casefold()).all()):
            raise ValueError(f"Local series fails integrity checks: {row.local_rel_path}")
        files[(row.series_type, row.slug)] = frame[column]
        checks.append((row.slug, row.series_type, "PASS", digest, len(frame)))
    panels = {}
    for key in ("PRI", "TRI"):
        columns = {slug: closes for (kind, slug), closes in files.items() if kind == key}
        if columns:
            market = columns["nifty_50"]
            if any(not market.index.equals(series.index) for series in columns.values()):
                raise ValueError(f"{key} trading-date mismatch")
            panels[key] = pd.DataFrame(columns)
    return panels, pd.DataFrame(checks, columns=["slug", "series_type", "status", "sha256", "rows"])


def reconstruct(closes: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    dates = closes.index
    market = closes["nifty_50"]
    daily = closes.pct_change(fill_method=None) * 100
    rows = []
    for event in events.itertuples(index=False):
        date = pd.Timestamp(event.announcement_date)
        side = "right" if event.announcement_time_ist >= "15:30" else "left"
        i = dates.searchsorted(date, side=side)
        if i == len(dates):
            continue
        vol = daily["nifty_50"].iloc[max(0, i - 20):i].std() if i >= 20 else np.nan
        for slug, series in closes.items():
            record = {"announcement_date": event.announcement_date, "day0_date": dates[i], "slug": slug,
                      "prior_vol": vol}
            for window, (start, stop) in WINDOWS.items():
                if i + start < 0 or i + stop >= len(dates):
                    raw = relative = np.nan
                else:
                    raw = (series.iloc[i + stop] / series.iloc[i + start] - 1) * 100
                    benchmark = (market.iloc[i + stop] / market.iloc[i + start] - 1) * 100
                    relative = raw - benchmark
                record[window] = raw
                record[f"{window}_relative"] = relative
            training = daily[[slug, "nifty_50"]].iloc[max(0, i - 120):i - 20].dropna() if i >= 120 else []
            residual = np.nan
            if slug == "nifty_50":
                residual = 0.0 if np.isfinite(record["day0"]) else np.nan
            elif len(training) >= 60:
                beta, alpha = np.polyfit(training.iloc[:, 1], training.iloc[:, 0], 1)
                residual = daily[slug].iloc[i] - (alpha + beta * daily["nifty_50"].iloc[i])
            record["day0_market_model"] = residual
            rows.append(record)
    return pd.DataFrame(rows).merge(events, on="announcement_date", validate="many_to_one")


def non_event_summary(closes: pd.DataFrame, panel: pd.DataFrame) -> pd.DataFrame:
    # Follow the original benchmark, which includes special trading sessions
    # on weekends. Also calculate a literal weekday-only comparison.
    days = closes.index
    event_days = days.get_indexer(panel["day0_date"].drop_duplicates())
    distances = np.abs(np.arange(len(days))[:, None] - event_days[None, :])
    years = pd.to_datetime(panel.loc[panel["regime"].eq("MPC"), "announcement_date"]).dt.year
    usable = (distances.min(axis=1) > 5) & days.year.isin(years)
    daily = closes.pct_change(fill_method=None).mul(100)
    rows = []
    for label, mask in (("original_session_rule", usable), ("weekdays_only", usable & (days.day_of_week < 5))):
        for slug, series in daily.loc[mask].items():
            rows.append({"slug": slug, "specification": label, "n": series.count(),
                         "mean_abs": series.abs().mean()})
    return pd.DataFrame(rows)


def hc3(data: pd.DataFrame, outcome: str, control: bool = False) -> dict:
    covariates = ["surprise"] + (["prior_vol"] if control else [])
    clean = data.dropna(subset=[outcome, *covariates])
    design = np.column_stack([np.ones(len(clean)), clean[covariates].to_numpy(float)])
    n, k = design.shape
    if n <= k or np.linalg.matrix_rank(design) < k or clean["surprise"].ne(0).sum() < 2:
        return {}
    y = clean[outcome].to_numpy()
    bread = np.linalg.inv(design.T @ design)
    mapping = bread @ design.T
    coef = mapping @ y
    leverage = np.einsum("ij,ji->i", design, mapping)
    if np.isclose(leverage, 1).any():
        return {}
    adjusted = (y - design @ coef) / (1 - leverage)
    se = np.linalg.norm(mapping[1] * adjusted)
    if se <= 1e-12:
        return {}
    statistic = coef[1] / se
    width = stats.t.ppf(.975, n - k) * se
    # Consecutive meetings are unevenly spaced. This is an event-order
    # sensitivity to lag-one dependence, not a calendar-time HAC estimate.
    hac = sm.OLS(y, design).fit(cov_type="HAC", cov_kwds={"maxlags": 1, "use_correction": True}, use_t=True)
    return {"regression_n": n, "beta_per_25bps": coef[1], "hc3_se": se, "df": n - k,
            "p_normal_hc3": 2 * stats.norm.sf(abs(statistic)),
            "p_t_hc3": 2 * stats.t.sf(abs(statistic), n - k),
            "t_ci_low": coef[1] - width, "t_ci_high": coef[1] + width,
            "lag1_residual_correlation": pd.Series(y - design @ coef).autocorr(),
            "p_t_hac_lag1": hac.pvalues[1]}


def randomization(a: np.ndarray, b: np.ndarray) -> float:
    # The repository uses absolute differences. SciPy's ordinary two-sided
    # option instead doubles the smaller tail, which can differ with unequal n.
    def absolute_gap(x, y, axis):
        return np.abs(np.mean(x, axis=axis) - np.mean(y, axis=axis))

    return stats.permutation_test((a, b), absolute_gap, alternative="greater",
                                  n_resamples=10_000, batch=500, rng=SEED).pvalue


def estimate(group: pd.DataFrame, outcome: str, full: bool = True) -> dict:
    data = group.dropna(subset=[outcome, "surprise"])
    a = data.loc[data["surprise"].ne(0), outcome].abs().to_numpy()
    b = data.loc[data["surprise"].eq(0), outcome].abs().to_numpy()
    values = {"n_expected": len(b), "n_unexpected": len(a), **hc3(data, outcome)}
    if len(a) and len(b):
        values.update(mean_abs_unexpected=a.mean(), mean_abs_expected=b.mean(), gap_pp=a.mean() - b.mean())
    if min(len(a), len(b)) < 2 or np.ptp(np.r_[a, b]) < 1e-12:
        return values
    welch = stats.ttest_ind(a, b, equal_var=False)
    values.update(welch_p=welch.pvalue, welch_df=welch.df)
    if full:
        def gap(x, y, axis):
            return np.mean(x, axis=axis) - np.mean(y, axis=axis)

        ci = stats.bootstrap((a, b), gap, n_resamples=10_000, batch=500, rng=SEED).confidence_interval
        values.update(bca_low=ci.low, bca_high=ci.high, permutation_p=randomization(a, b))
    return values


def verified_poll_dates(events: pd.DataFrame, sources: pd.DataFrame, poll_audit: pd.DataFrame) -> set[str]:
    """Select the main poll sample using source checks and publication timing."""
    passed = sources[sources["status"].eq("PASS")]
    polls = set(passed.loc[passed["category"].eq("poll"), "item"])
    decisions = set(passed.loc[passed["category"].eq("decision"), "item"])
    clock_verified = set(passed.loc[passed["category"].eq("announcement_time"), "item"])
    original = set(events.loc[events["strict_pre_median_mpc"], "announcement_date"])
    published_days = poll_audit["poll_publication_datetime_ist"].str[:10].dropna()
    # For a poll published on the decision date, require an independently
    # verified release time. The poll's PASS entry establishes its ordering.
    return {date for date in original & polls & decisions & set(published_days.index)
            if published_days.loc[date] < date
            or (published_days.loc[date] == date and date in clock_verified)}


def audit(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    panels, checks = read_histories()
    checks.to_csv(output / "index_integrity.csv", index=False)
    events = pd.read_csv(DATA / "audited_events.csv")
    sources = pd.read_csv(ROOT / "SOURCE_VERIFICATION.csv")
    poll_audit = pd.read_csv(DATA / "event_source_audit.csv").set_index("announcement_date")
    verified = verified_poll_dates(events, sources, poll_audit)
    named = poll_audit["expectation_source_original"]
    results, influences, compare, selection = [], [], [], []
    for series_type, closes in panels.items():
        panel = reconstruct(closes, events).sort_values("announcement_date")
        panel["surprise"] = (panel["actual_repo_pct"] - panel["expected_repo_pct"]).round(4) * 4
        original = pd.read_csv(ROOT / "results" / "tables" / f"event_returns_{series_type.lower()}.csv")
        if series_type == "PRI":
            non_event_summary(closes, panel).to_csv(output / "non_event_benchmark.csv", index=False)
        for slug, rows in panel[panel["regime"].eq("MPC")].groupby("slug"):
            for label, keep in (("original_poll", rows["strict_pre_median_mpc"]),
                                ("independently_verified", rows["announcement_date"].isin(verified))):
                a = rows.loc[keep, "day0"].dropna().abs()
                b = rows.loc[~keep, "day0"].dropna().abs()
                selection.append({"series_type": series_type, "slug": slug, "specification": label,
                                  "n_included": len(a), "n_excluded": len(b), "included_mean_abs": a.mean(),
                                  "excluded_mean_abs": b.mean(), "welch_p": stats.ttest_ind(a, b, equal_var=False).pvalue})
        matched = panel.merge(original, on=["announcement_date", "slug"], suffixes=("", "_original"), validate="one_to_one")
        if not pd.to_datetime(matched["day0_date_original"]).equals(matched["day0_date"]):
            raise ValueError("Independent event session mapping differs from the frozen panel")
        fields = {"day0": "ret_0", "pre1": "ret_m1", "day1": "ret_p1", "day0_day1": "ret_0_1",
                  "day0_day5": "ret_0_5", "day1_day5": "ret_p1_5", "day0_relative": "mrel_0",
                  "day0_day1_relative": "mrel_0_1", "day0_day5_relative": "mrel_0_5",
                  "day1_day5_relative": "mrel_p1_5", "day0_market_model": "mm_ar_0",
                  "prior_vol": "mkt_vol_20d"}
        for independent, old in fields.items():
            agree = np.isclose(matched[independent], matched[old], atol=1e-10, rtol=0, equal_nan=True)
            compare.append({"series_type": series_type, "field": independent, "n": len(matched),
                            "mismatches": int((~agree).sum())})
        for slug, rows in panel.groupby("slug"):
            frozen = rows[rows["strict_pre_median_mpc"]].copy()
            date = frozen["announcement_date"]
            strict = frozen[date.isin(verified)]
            alternatives = frozen.assign(surprise=frozen["alt_surprise_bps"].div(25).fillna(frozen["surprise"]))
            settings = {"original_poll": frozen, "independently_verified": strict,
                        "exclude_2026_04_08": frozen[date.ne("2026-04-08")],
                        "verified_exclude_2026_04_08": strict[strict["announcement_date"].ne("2026-04-08")],
                        "early_through_2021": frozen[date.lt("2022")], "recent_from_2022": frozen[date.ge("2022")],
                        "exclude_2020": frozen[~date.str.startswith("2020")],
                        "exclude_2020_2021": frozen[~date.str[:4].isin(["2020", "2021"])],
                        "alternative_forecasts": alternatives}
            for provider in ("Reuters", "Bloomberg", "Moneycontrol"):
                flags = date.map(named).str.contains(provider, case=False, na=False)
                settings[f"exclude_source_label_{provider.lower()}"] = frozen[~flags]
            for specification, sample in settings.items():
                outcomes = [*WINDOWS, "day0_relative", "day0_market_model"] if specification in ("original_poll", "independently_verified") else ["day0"]
                for outcome in outcomes:
                    values = estimate(sample, outcome)
                    results.append(dict(series_type=series_type, slug=slug, specification=specification,
                                        outcome=outcome, **values))
            for label, sample in (("original_poll", frozen), ("independently_verified", strict)):
                control = hc3(sample, "day0", control=True)
                results.append(dict(series_type=series_type, slug=slug,
                                    specification=f"{label}_prior_vol_control", outcome="day0", **control))
            strict_date = strict["announcement_date"]
            strict_checks = {
                "verified_early": strict[strict_date.lt("2022")],
                "verified_recent": strict[strict_date.ge("2022")],
                "verified_exclude_2020_2021": strict[~strict_date.str[:4].isin(["2020", "2021"])],
                "verified_alternative_forecasts": alternatives[date.isin(verified)],
            }
            for provider in ("Reuters", "Bloomberg", "Moneycontrol"):
                flags = strict_date.map(named).str.contains(provider, case=False, na=False)
                strict_checks[f"verified_exclude_source_label_{provider.lower()}"] = strict[~flags]
            for name, sample in strict_checks.items():
                results.append(dict(series_type=series_type, slug=slug, specification=name,
                                    outcome="day0", **estimate(sample, "day0")))
            for label, sample in (("original_poll", frozen), ("independently_verified", strict)):
                all_events = estimate(sample, "day0", full=False)
                resample_omissions = series_type == "PRI" and slug == "nifty_50" and label == "independently_verified"
                for event in sample.itertuples():
                    subset = sample[sample["announcement_date"].ne(event.announcement_date)]
                    values = estimate(subset, "day0", full=resample_omissions)
                    influences.append(dict(series_type=series_type, slug=slug, specification=label,
                                           omitted_date=event.announcement_date, omitted_group="unexpected" if event.surprise else "expected",
                                           delta_gap_pp=values.get("gap_pp", np.nan) - all_events.get("gap_pp", np.nan),
                                           delta_beta_per_25bps=values.get("beta_per_25bps", np.nan) - all_events.get("beta_per_25bps", np.nan),
                                           **values))
                    before = hc3(subset, "pre1")
                    if label == "independently_verified":
                        influences.append(dict(series_type=series_type, slug=slug, specification="verified_pre1",
                                               omitted_date=event.announcement_date, **before))
            for label, col in (("ois_box", "rbi_ois_implied_surprise_bps"),
                               ("ois_bulletin", "rbi_bulletin_ois_implied_surprise_bps")):
                ois = rows[rows[col].notna() & rows["regime"].eq("MPC")].assign(surprise=lambda x: x[col] / 25)
                for suffix, sub in (("all", ois), ("scheduled", ois[ois["is_scheduled"]]),
                                    ("exclude_may_4", ois[ois["announcement_date"].ne("2022-05-04")])):
                    results.append(dict(series_type=series_type, slug=slug, specification=f"{label}_{suffix}",
                                        outcome="day0", **hc3(sub, "day0")))
                for event in ois.itertuples():
                    values = hc3(ois[ois["announcement_date"].ne(event.announcement_date)], "day0")
                    influences.append(dict(series_type=series_type, slug=slug, specification=label,
                                           omitted_date=event.announcement_date, **values))
    frame = pd.DataFrame(results)
    if frame.empty:
        raise FileNotFoundError("No hash-verified Nifty 50 history and comparison data are available")
    frame["p_t_holm_sectors"] = np.nan
    sector = frame["slug"].ne("nifty_50") & frame["p_t_hc3"].notna()
    for _, group in frame[sector].groupby(["series_type", "specification", "outcome"]):
        frame.loc[group.index, "p_t_holm_sectors"] = multipletests(group["p_t_hc3"], method="holm")[1]
    frame.to_csv(output / "sensitivity.csv", index=False)
    market_day0 = frame.query("series_type == 'PRI' and slug == 'nifty_50' and outcome == 'day0'")
    comparison = market_day0.set_index("specification").loc[
        ["independently_verified", "verified_exclude_2026_04_08"],
        ["n_expected", "n_unexpected", "mean_abs_expected", "mean_abs_unexpected",
         "gap_pp", "bca_low", "bca_high", "welch_p", "permutation_p"],
    ].copy()
    comparison[["n_expected", "n_unexpected"]] = comparison[["n_expected", "n_unexpected"]].astype(int)
    comparison.insert(0, "n_total", comparison["n_expected"] + comparison["n_unexpected"])
    comparison.to_csv(output / "nifty50_baseline_and_april8.csv")
    influence_frame = pd.DataFrame(influences)
    influence_frame.to_csv(output / "leave_one_event_out.csv", index=False)
    market_omissions = influence_frame.query(
        "series_type == 'PRI' and slug == 'nifty_50' and specification == 'independently_verified'"
    )
    market_omissions.assign(
        bca_excludes_zero=market_omissions["bca_high"].lt(0) | market_omissions["bca_low"].gt(0),
        welch_below_05=market_omissions["welch_p"].lt(0.05),
        permutation_below_05=market_omissions["permutation_p"].lt(0.05),
    ).groupby("omitted_group").agg(
        omissions=("gap_pp", "size"),
        min_gap_pp=("gap_pp", "min"),
        max_gap_pp=("gap_pp", "max"),
        bca_excludes_zero=("bca_excludes_zero", "sum"),
        welch_below_05=("welch_below_05", "sum"),
        permutation_below_05=("permutation_below_05", "sum"),
    ).to_csv(output / "nifty50_leave_one_out_summary.csv")
    pd.DataFrame(selection).to_csv(output / "selection.csv", index=False)
    pd.DataFrame(compare).to_csv(output / "return_reconciliation.csv", index=False)
    plot_sensitivity(frame, output / "nifty50_day0_sensitivity.png")


def plot_sensitivity(frame: pd.DataFrame, output: Path) -> None:
    labels = {"independently_verified": "Main analysis (all verified meetings)",
              "verified_exclude_2026_04_08": "Sensitivity: omit April 8, 2026",
              "verified_early": "Verified meetings through 2021",
              "verified_recent": "Verified meetings from 2022",
              "verified_exclude_2020_2021": "Verified meetings outside 2020–2021",
              "verified_alternative_forecasts": "Verified sample with alternative forecasts",
              "original_poll": "Original poll sample"}
    market = frame.query("series_type == 'PRI' and slug == 'nifty_50' and outcome == 'day0'")
    data = market.set_index("specification").loc[list(labels)].iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    y = range(len(data))
    ax.axvline(0, color="#8b939f", linewidth=1, linestyle="--")
    focus = data.index.isin(["independently_verified", "verified_exclude_2026_04_08"])
    colors = np.where(focus, "#086078", "#697989")
    ax.hlines(y, data["bca_low"], data["bca_high"], color=colors, linewidth=1.7)
    ax.scatter(data["gap_pp"], y, color=colors, s=30, zorder=3)
    counts = data["n_expected"] + data["n_unexpected"]
    ax.set_yticks(list(y), [f"{labels[key]} (n={int(counts.loc[key])})" for key in data.index])
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Mean absolute return gap (percentage points)")
    ax.set_title("Nifty 50 announcement-day moves", loc="left", fontweight="bold")
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.savefig(output, dpi=250)
    plt.close(fig)



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    audit(parser.parse_args().output)
