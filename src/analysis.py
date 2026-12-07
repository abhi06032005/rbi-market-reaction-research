"""Statistical inference, bootstrap/permutation tests, HC3 OLS, and robustness checks."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from src.audit_integrity import verify_audit_and_manifests
from src.event_study import (
    ALL_SLUGS,
    CORE_SECTOR_SLUGS,
    INDEX_LABELS,
    MARKET_SLUG,
    build_event_returns,
    compute_non_event_benchmarks,
    load_index_prices,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"

SEED = 20261207
N_DRAWS = 10_000


def holm_bonferroni(p_values: list[float]) -> list[float]:
    """Apply Holm-Bonferroni step-down multiplicity adjustment, ignoring NaNs."""
    p_arr = np.asarray(p_values, dtype=float)
    out = np.full_like(p_arr, np.nan)
    valid_idx = np.where(np.isfinite(p_arr))[0]
    if len(valid_idx) == 0:
        return out.tolist()

    order = valid_idx[np.argsort(p_arr[valid_idx])]
    m = len(order)
    running_max = 0.0
    for k, idx in enumerate(order):
        adj = (m - k) * float(p_arr[idx])
        running_max = max(running_max, min(1.0, adj))
        out[idx] = running_max
    return out.tolist()


def bootstrap_diff_means(
    x_surp: np.ndarray,
    x_hold: np.ndarray,
    seed: int = SEED,
    n_draws: int = N_DRAWS,
) -> dict[str, float]:
    """Event-level two-sample bootstrap (percentile & BCa 95% CIs) for mean(x_surp) - mean(x_hold)."""
    x1 = np.asarray(x_surp, dtype=float)
    x0 = np.asarray(x_hold, dtype=float)
    x1 = x1[np.isfinite(x1)]
    x0 = x0[np.isfinite(x0)]
    n1, n0 = len(x1), len(x0)
    if n1 < 2 or n0 < 2:
        return {
            "diff_mean": float("nan"),
            "pct_ci_low": float("nan"),
            "pct_ci_high": float("nan"),
            "bca_ci_low": float("nan"),
            "bca_ci_high": float("nan"),
        }

    obs = float(np.mean(x1) - np.mean(x0))
    rng = np.random.default_rng(seed)
    idx1 = rng.integers(0, n1, size=(n_draws, n1))
    idx0 = rng.integers(0, n0, size=(n_draws, n0))
    boot = x1[idx1].mean(axis=1) - x0[idx0].mean(axis=1)

    pct_lo, pct_hi = np.percentile(boot, [2.5, 97.5])

    # Two-sample BCa bias-correction z0 and jackknife acceleration a
    prop_lt = float(np.mean(boot < obs))
    prop_lt = min(max(prop_lt, 1.0 / (n_draws + 1.0)), 1.0 - 1.0 / (n_draws + 1.0))
    z0 = float(stats.norm.ppf(prop_lt))

    jack_vals = []
    mean1 = float(np.mean(x1))
    mean0 = float(np.mean(x0))
    for i in range(n1):
        jack_vals.append(float(np.delete(x1, i).mean() - mean0))
    for j in range(n0):
        jack_vals.append(float(mean1 - np.delete(x0, j).mean()))
    jv = np.asarray(jack_vals, dtype=float)
    u = jv.mean() - jv
    denom = 6.0 * (np.sum(u**2) ** 1.5)
    accel = float(np.sum(u**3) / denom) if denom > 1e-12 else 0.0

    def _bca_q(z_alpha: float) -> float:
        denom_z = 1.0 - accel * (z0 + z_alpha)
        if abs(denom_z) < 1e-8:
            return float(np.percentile(boot, 100.0 * stats.norm.cdf(z_alpha)))
        q = float(stats.norm.cdf(z0 + (z0 + z_alpha) / denom_z))
        q = min(max(q, 1e-6), 1.0 - 1e-6)
        return float(np.quantile(boot, q))

    bca_lo = _bca_q(stats.norm.ppf(0.025))
    bca_hi = _bca_q(stats.norm.ppf(0.975))
    return {
        "diff_mean": obs,
        "pct_ci_low": float(pct_lo),
        "pct_ci_high": float(pct_hi),
        "bca_ci_low": bca_lo,
        "bca_ci_high": bca_hi,
    }


def bootstrap_single_mean(
    values: np.ndarray, seed: int = SEED, n_draws: int = N_DRAWS
) -> tuple[float, float]:
    """Event-level percentile 95% bootstrap CI for a single-group mean."""
    arr = np.asarray(values, dtype=float)
    arr = arr[np.isfinite(arr)]
    if len(arr) < 2:
        return float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(arr), size=(n_draws, len(arr)))
    means = arr[idx].mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return float(lo), float(hi)


def two_sided_permutation_diff_means(
    x_surp: np.ndarray,
    x_hold: np.ndarray,
    seed: int = SEED,
    n_draws: int = N_DRAWS,
) -> float:
    """Two-sided Monte Carlo permutation p-value for difference in means."""
    x1 = np.asarray(x_surp, dtype=float)
    x0 = np.asarray(x_hold, dtype=float)
    x1 = x1[np.isfinite(x1)]
    x0 = x0[np.isfinite(x0)]
    n1, n0 = len(x1), len(x0)
    if n1 < 2 or n0 < 2:
        return float("nan")

    obs_abs = abs(float(np.mean(x1) - np.mean(x0)))
    pooled = np.concatenate([x1, x0])
    total_sum = float(pooled.sum())
    n_tot = len(pooled)
    rng = np.random.default_rng(seed)

    # Efficient sampling via random argsort rows across n_draws permutations
    extreme = 0
    batch = 2000
    for start in range(0, n_draws, batch):
        cur = min(batch, n_draws - start)
        perms = np.empty((cur, n1), dtype=float)
        for r in range(cur):
            perms[r] = pooled[rng.choice(n_tot, size=n1, replace=False)]
        sum1 = perms.sum(axis=1)
        mean1 = sum1 / n1
        mean0 = (total_sum - sum1) / n0
        extreme += int(np.sum(np.abs(mean1 - mean0) >= obs_abs - 1e-12))
    return float((extreme + 1.0) / (n_draws + 1.0))


def summarize_abs_surprise_vs_hold(
    df_ret: pd.DataFrame,
    sample_mask_col: str | None,
    ret_col: str,
    sample_label: str,
    extra_filter: pd.Series | None = None,
) -> pd.DataFrame:
    """RQ1/RQ3: Compare |return| for nonzero-surprise vs zero-surprise meetings across all indices."""
    sub = df_ret.copy()
    if sample_mask_col:
        sub = sub[sub[sample_mask_col].astype(bool)]
    if extra_filter is not None:
        sub = sub[extra_filter.loc[sub.index]]

    rows: list[dict[str, Any]] = []
    for i, slug in enumerate(ALL_SLUGS):
        sdf = sub[(sub["slug"] == slug) & sub[ret_col].notna() & sub["surprise_bps"].notna()]
        abs_col = f"_abs_{ret_col}"
        sdf = sdf.assign(**{abs_col: sdf[ret_col].abs()})
        s_vals = sdf.loc[sdf["is_surprise_nonzero"], abs_col].to_numpy(dtype=float)
        h_vals = sdf.loc[~sdf["is_surprise_nonzero"], abs_col].to_numpy(dtype=float)

        boot = bootstrap_diff_means(s_vals, h_vals, seed=SEED + i, n_draws=N_DRAWS)
        perm_p = two_sided_permutation_diff_means(s_vals, h_vals, seed=SEED + 100 + i, n_draws=N_DRAWS)
        mw_p = (
            float(stats.mannwhitneyu(s_vals, h_vals, alternative="two-sided").pvalue)
            if len(s_vals) >= 2 and len(h_vals) >= 2
            else float("nan")
        )
        rows.append(
            {
                "sample": sample_label,
                "outcome": ret_col,
                "slug": slug,
                "index_name": INDEX_LABELS[slug],
                "is_primary_market": slug == MARKET_SLUG,
                "is_core_sector": slug in CORE_SECTOR_SLUGS,
                "n_total": int(len(s_vals) + len(h_vals)),
                "n_surprise": int(len(s_vals)),
                "n_hold": int(len(h_vals)),
                "mean_abs_surprise": float(np.mean(s_vals)) if len(s_vals) else float("nan"),
                "median_abs_surprise": float(np.median(s_vals)) if len(s_vals) else float("nan"),
                "sd_abs_surprise": float(np.std(s_vals, ddof=1)) if len(s_vals) > 1 else float("nan"),
                "iqr_abs_surprise": (
                    float(np.percentile(s_vals, 75) - np.percentile(s_vals, 25))
                    if len(s_vals)
                    else float("nan")
                ),
                "mean_abs_hold": float(np.mean(h_vals)) if len(h_vals) else float("nan"),
                "median_abs_hold": float(np.median(h_vals)) if len(h_vals) else float("nan"),
                "sd_abs_hold": float(np.std(h_vals, ddof=1)) if len(h_vals) > 1 else float("nan"),
                "iqr_abs_hold": (
                    float(np.percentile(h_vals, 75) - np.percentile(h_vals, 25))
                    if len(h_vals)
                    else float("nan")
                ),
                "diff_mean": boot["diff_mean"],
                "pct_ci_low": boot["pct_ci_low"],
                "pct_ci_high": boot["pct_ci_high"],
                "bca_ci_low": boot["bca_ci_low"],
                "bca_ci_high": boot["bca_ci_high"],
                "perm_p": perm_p,
                "mannwhitney_p": mw_p,
            }
        )

    out_df = pd.DataFrame(rows)
    # Apply Holm-Bonferroni across the 7 core sectors and also across all 8 non-market sectors
    core_mask = out_df["is_core_sector"]
    all_sec_mask = out_df["slug"] != MARKET_SLUG
    out_df["perm_p_holm_core7"] = float("nan")
    out_df.loc[core_mask, "perm_p_holm_core7"] = holm_bonferroni(
        out_df.loc[core_mask, "perm_p"].tolist()
    )
    out_df["perm_p_holm_sec8"] = float("nan")
    out_df.loc[all_sec_mask, "perm_p_holm_sec8"] = holm_bonferroni(
        out_df.loc[all_sec_mask, "perm_p"].tolist()
    )
    return out_df


def regress_signed_surprise(
    df_ret: pd.DataFrame,
    sample_mask_col: str | None,
    ret_col: str,
    surprise_col: str,
    sample_label: str,
    extra_filter: pd.Series | None = None,
) -> pd.DataFrame:
    """RQ2/RQ3: OLS regression of signed returns on surprise_bps with HC3 robust SEs."""
    sub = df_ret.copy()
    if sample_mask_col:
        sub = sub[sub[sample_mask_col].astype(bool)]
    if extra_filter is not None:
        sub = sub[extra_filter.loc[sub.index]]

    rows: list[dict[str, Any]] = []
    for i, slug in enumerate(ALL_SLUGS):
        sdf = sub[(sub["slug"] == slug) & sub[ret_col].notna() & sub[surprise_col].notna()]
        y = sdf[ret_col].to_numpy(dtype=float)
        x = sdf[surprise_col].to_numpy(dtype=float)
        if len(y) < 5 or np.std(x) == 0.0 or np.std(y) == 0.0:
            rows.append(
                {
                    "sample": sample_label,
                    "outcome": ret_col,
                    "surprise_col": surprise_col,
                    "slug": slug,
                    "index_name": INDEX_LABELS[slug],
                    "n_total": int(len(y)),
                    "n_nonzero_surprise": int(np.sum(x != 0)),
                    "n_tight": int(np.sum(x > 0)),
                    "n_ease": int(np.sum(x < 0)),
                    "n_hold": int(np.sum(x == 0)),
                    "intercept": float("nan"),
                    "beta_per_25bps": 0.0 if np.std(y) == 0.0 else float("nan"),
                    "hc3_se_per_25bps": 0.0 if np.std(y) == 0.0 else float("nan"),
                    "hc3_ci_low": float("nan"),
                    "hc3_ci_high": float("nan"),
                    "t_stat_hc3": float("nan"),
                    "p_value_hc3": float("nan"),
                    "r_squared": float("nan"),
                    "spearman_rho": float("nan"),
                    "spearman_p": float("nan"),
                    "tight_mean": float("nan"),
                    "tight_ci_low": float("nan"),
                    "tight_ci_high": float("nan"),
                    "ease_mean": float("nan"),
                    "ease_ci_low": float("nan"),
                    "ease_ci_high": float("nan"),
                    "hold_mean": float("nan"),
                }
            )
            continue

        # Fit OLS using surprise scaled by 25 bps so slope/CI directly equal effect per 25 bps
        x_25 = x / 25.0
        X = sm.add_constant(x_25)
        fit = sm.OLS(y, X).fit(cov_type="HC3")
        beta_25 = float(fit.params[1])
        se_25 = float(fit.bse[1])
        t_val = float(fit.tvalues[1])
        p_val = float(fit.pvalues[1])
        ci = fit.conf_int(alpha=0.05)
        ci_lo, ci_hi = float(ci[1, 0]), float(ci[1, 1])

        sp_res = stats.spearmanr(x, y)

        tight = y[x > 0]
        ease = y[x < 0]
        hold = y[x == 0]
        t_lo, t_hi = bootstrap_single_mean(tight, seed=SEED + 200 + i)
        e_lo, e_hi = bootstrap_single_mean(ease, seed=SEED + 300 + i)

        rows.append(
            {
                "sample": sample_label,
                "outcome": ret_col,
                "surprise_col": surprise_col,
                "slug": slug,
                "index_name": INDEX_LABELS[slug],
                "n_total": int(len(y)),
                "n_nonzero_surprise": int(np.sum(x != 0)),
                "n_tight": int(len(tight)),
                "n_ease": int(len(ease)),
                "n_hold": int(len(hold)),
                "intercept": float(fit.params[0]),
                "beta_per_25bps": beta_25,
                "hc3_se_per_25bps": se_25,
                "hc3_ci_low": ci_lo,
                "hc3_ci_high": ci_hi,
                "t_stat_hc3": t_val,
                "p_value_hc3": p_val,
                "r_squared": float(fit.rsquared),
                "spearman_rho": float(sp_res.statistic),
                "spearman_p": float(sp_res.pvalue),
                "tight_mean": float(np.mean(tight)) if len(tight) else float("nan"),
                "tight_ci_low": t_lo,
                "tight_ci_high": t_hi,
                "ease_mean": float(np.mean(ease)) if len(ease) else float("nan"),
                "ease_ci_low": e_lo,
                "ease_ci_high": e_hi,
                "hold_mean": float(np.mean(hold)) if len(hold) else float("nan"),
            }
        )

    out_df = pd.DataFrame(rows)
    core_mask = out_df["slug"].isin(CORE_SECTOR_SLUGS)
    all_sec_mask = out_df["slug"] != MARKET_SLUG
    out_df["p_holm_core7"] = float("nan")
    out_df.loc[core_mask, "p_holm_core7"] = holm_bonferroni(
        out_df.loc[core_mask, "p_value_hc3"].tolist()
    )
    out_df["p_holm_sec8"] = float("nan")
    out_df.loc[all_sec_mask, "p_holm_sec8"] = holm_bonferroni(
        out_df.loc[all_sec_mask, "p_value_hc3"].tolist()
    )
    return out_df


def leave_one_surprise_out(
    df_ret: pd.DataFrame, slugs: list[str] | None = None
) -> pd.DataFrame:
    """Compute leave-one-surprise-out sensitivity on strict_pre_median_mpc Day 0 outcomes."""
    target_slugs = slugs or [MARKET_SLUG, "nifty_bank", "nifty_realty", "nifty_psu_bank"]
    sub = df_ret[df_ret["strict_pre_median_mpc"] & df_ret["surprise_bps"].notna()].copy()
    surprise_dates = sorted(sub.loc[sub["is_surprise_nonzero"], "announcement_date"].unique().tolist())

    rows: list[dict[str, Any]] = []
    for omit_d in surprise_dates:
        cur = sub[sub["announcement_date"] != omit_d]
        for slug in target_slugs:
            sdf = cur[(cur["slug"] == slug) & cur["ret_0"].notna()]
            y = sdf["ret_0"].to_numpy(dtype=float)
            x25 = sdf["surprise_bps"].to_numpy(dtype=float) / 25.0
            fit = sm.OLS(y, sm.add_constant(x25)).fit(cov_type="HC3")
            s_abs = sdf.loc[sdf["is_surprise_nonzero"], "abs_ret_0"].to_numpy(dtype=float)
            h_abs = sdf.loc[~sdf["is_surprise_nonzero"], "abs_ret_0"].to_numpy(dtype=float)
            rows.append(
                {
                    "omitted_surprise_date": omit_d,
                    "omitted_surprise_bps": float(
                        sub.loc[sub["announcement_date"] == omit_d, "surprise_bps"].iloc[0]
                    ),
                    "slug": slug,
                    "index_name": INDEX_LABELS[slug],
                    "n_total": int(len(y)),
                    "diff_mean_abs_ret_0": float(np.mean(s_abs) - np.mean(h_abs)),
                    "beta_per_25bps": float(fit.params[1]),
                    "p_value_hc3": float(fit.pvalues[1]),
                    "r_squared": float(fit.rsquared),
                }
            )
    return pd.DataFrame(rows)


def run_all_analyses() -> dict[str, Any]:
    """Execute full freeze-verified event study, hypothesis tests, and robustness suite."""
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    audit_summary = verify_audit_and_manifests(verify_raw_hashes=True)

    events_df = pd.read_csv(DATA_DIR / "audited_events.csv", dtype=str).fillna("")
    prices_pri = load_index_prices("PRI")
    prices_tri = load_index_prices("TRI")

    ret_pri = build_event_returns(events_df, prices_pri, series_type="PRI")
    ret_tri = build_event_returns(events_df, prices_tri, series_type="TRI")

    # Export full event-by-index panel (no raw index prices redistributed, only computed event returns)
    ret_pri.to_csv(TABLES_DIR / "event_returns_pri.csv", index=False)
    ret_tri.to_csv(TABLES_DIR / "event_returns_tri.csv", index=False)

    # Non-event weekday benchmark matched to MPC calendar years
    non_event_bench = compute_non_event_benchmarks(events_df, prices_pri)
    non_event_bench.to_csv(TABLES_DIR / "non_event_weekday_benchmark.csv", index=False)

    # RQ1 & RQ3: Absolute returns (Surprise vs Zero-Surprise) across horizons and tiers
    abs_frames = [
        summarize_abs_surprise_vs_hold(ret_pri, "strict_pre_median_mpc", "ret_0", "strict_mpc"),
        summarize_abs_surprise_vs_hold(ret_pri, "strict_pre_median_mpc", "ret_0_1", "strict_mpc"),
        summarize_abs_surprise_vs_hold(ret_pri, "strict_pre_median_mpc", "ret_0_5", "strict_mpc"),
        summarize_abs_surprise_vs_hold(ret_pri, "strict_pre_median_mpc", "ret_m1", "strict_mpc"),
        summarize_abs_surprise_vs_hold(ret_pri, "all_verified_pre_mpc", "ret_0", "all_verified_pre_mpc"),
        summarize_abs_surprise_vs_hold(ret_pri, "broad_documented_mpc", "ret_0", "broad_mpc"),
        summarize_abs_surprise_vs_hold(
            ret_pri,
            "broad_documented_mpc",
            "ret_0",
            "broad_mpc_scheduled_only",
            extra_filter=ret_pri["is_scheduled"],
        ),
        summarize_abs_surprise_vs_hold(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "strict_mpc_no_2020",
            extra_filter=~ret_pri["announcement_date"].str.startswith("2020"),
        ),
        summarize_abs_surprise_vs_hold(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "strict_mpc_early_2016_2021",
            extra_filter=ret_pri["announcement_date"] <= "2021-12-31",
        ),
        summarize_abs_surprise_vs_hold(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "strict_mpc_recent_2022_2026",
            extra_filter=ret_pri["announcement_date"] >= "2022-01-01",
        ),
        summarize_abs_surprise_vs_hold(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "strict_mpc_no_overlap_0_5",
            extra_filter=~ret_pri["overlap_any_0_5"],
        ),
        summarize_abs_surprise_vs_hold(ret_tri, "strict_pre_median_mpc", "ret_0", "strict_mpc_tri"),
        summarize_abs_surprise_vs_hold(ret_pri, "strict_pre_median_mpc", "mrel_0", "strict_mpc_mrel"),
        summarize_abs_surprise_vs_hold(ret_pri, "strict_pre_median_mpc", "mm_ar_0", "strict_mpc_mm"),
    ]
    abs_all = pd.concat(abs_frames, ignore_index=True)
    abs_all.to_csv(TABLES_DIR / "rq1_rq3_abs_returns_summary.csv", index=False)

    # RQ2 & RQ3: Signed OLS HC3 + direction summaries
    ret_pri["eff_alt_surprise_bps"] = ret_pri["alt_surprise_bps"].where(
        ret_pri["alt_surprise_bps"].notna(), ret_pri["surprise_bps"]
    )
    signed_frames = [
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "ret_0", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "ret_0_1", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "ret_0_5", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "ret_m1", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "mrel_0", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "mrel_0_1", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "mrel_0_5", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "strict_pre_median_mpc", "mm_ar_0", "surprise_bps", "strict_mpc"),
        regress_signed_surprise(ret_pri, "all_verified_pre_mpc", "ret_0", "surprise_bps", "all_verified_pre_mpc"),
        regress_signed_surprise(ret_pri, "broad_documented_mpc", "ret_0", "surprise_bps", "broad_mpc"),
        regress_signed_surprise(
            ret_pri,
            "broad_documented_mpc",
            "ret_0",
            "surprise_bps",
            "broad_mpc_scheduled_only",
            extra_filter=ret_pri["is_scheduled"],
        ),
        regress_signed_surprise(
            ret_pri, "strict_pre_median_mpc", "ret_0", "eff_alt_surprise_bps", "strict_mpc_alt_expectations"
        ),
        regress_signed_surprise(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "surprise_bps",
            "strict_mpc_no_2020",
            extra_filter=~ret_pri["announcement_date"].str.startswith("2020"),
        ),
        regress_signed_surprise(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "surprise_bps",
            "strict_mpc_early_2016_2021",
            extra_filter=ret_pri["announcement_date"] <= "2021-12-31",
        ),
        regress_signed_surprise(
            ret_pri,
            "strict_pre_median_mpc",
            "ret_0",
            "surprise_bps",
            "strict_mpc_recent_2022_2026",
            extra_filter=ret_pri["announcement_date"] >= "2022-01-01",
        ),
        regress_signed_surprise(ret_tri, "strict_pre_median_mpc", "ret_0", "surprise_bps", "strict_mpc_tri"),
        # Separate RBI Box III.2 OIS implied surprise series (never pooled with surveys)
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0",
            "rbi_ois_implied_surprise_bps",
            "rbi_ois_box_iii2_all",
            extra_filter=ret_pri["rbi_ois_implied_surprise_bps"].notna(),
        ),
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0_5",
            "rbi_ois_implied_surprise_bps",
            "rbi_ois_box_iii2_all",
            extra_filter=ret_pri["rbi_ois_implied_surprise_bps"].notna(),
        ),
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0",
            "rbi_ois_implied_surprise_bps",
            "rbi_ois_box_iii2_scheduled_only",
            extra_filter=ret_pri["rbi_ois_implied_surprise_bps"].notna() & ret_pri["is_scheduled"],
        ),
        # Extended RBI Bulletin Nov 2023 (Id=22190) 2-month OIS sensitivity (Aug 2016 - Feb 2023)
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0",
            "rbi_bulletin_ois_implied_surprise_bps",
            "rbi_ois_bulletin_2023_mpc_all",
            extra_filter=ret_pri["rbi_bulletin_ois_implied_surprise_bps"].notna() & (ret_pri["regime"] == "MPC"),
        ),
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0_5",
            "rbi_bulletin_ois_implied_surprise_bps",
            "rbi_ois_bulletin_2023_mpc_all",
            extra_filter=ret_pri["rbi_bulletin_ois_implied_surprise_bps"].notna() & (ret_pri["regime"] == "MPC"),
        ),
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0",
            "rbi_bulletin_ois_implied_surprise_bps",
            "rbi_ois_bulletin_2023_mpc_scheduled_only",
            extra_filter=ret_pri["rbi_bulletin_ois_implied_surprise_bps"].notna()
            & (ret_pri["regime"] == "MPC")
            & ret_pri["is_scheduled"],
        ),
        regress_signed_surprise(
            ret_pri,
            None,
            "ret_0",
            "rbi_bulletin_ois_implied_surprise_bps",
            "rbi_ois_bulletin_2023_all_incl_premcp",
            extra_filter=ret_pri["rbi_bulletin_ois_implied_surprise_bps"].notna(),
        ),
    ]
    signed_all = pd.concat(signed_frames, ignore_index=True)
    signed_all.to_csv(TABLES_DIR / "rq2_rq3_signed_regression_summary.csv", index=False)

    # Individual surprise event breakdown for strict MPC + OIS-only unscheduled
    indiv = ret_pri[
        (ret_pri["is_surprise_nonzero"] | (ret_pri["audit_status"] == "missing"))
        & (ret_pri["regime"] == "MPC")
    ][
        [
            "announcement_date",
            "day0_date",
            "meeting_type",
            "audit_status",
            "strict_pre_median_mpc",
            "surprise_bps",
            "alt_surprise_bps",
            "rbi_ois_implied_surprise_bps",
            "slug",
            "index_name",
            "ret_m1",
            "ret_0",
            "ret_0_1",
            "ret_0_5",
            "mrel_0",
            "overlap_any_0_5",
        ]
    ]
    indiv.to_csv(TABLES_DIR / "individual_surprise_events.csv", index=False)

    # Pre-MPC descriptive table (supplementary)
    pre_mpc_df = ret_pri[ret_pri["regime"] == "pre_MPC"][
        [
            "announcement_date",
            "day0_date",
            "audit_status",
            "surprise_bps",
            "slug",
            "index_name",
            "ret_m1",
            "ret_0",
            "ret_0_1",
            "ret_0_5",
            "mrel_0",
        ]
    ]
    pre_mpc_df.to_csv(TABLES_DIR / "pre_mpc_supplementary_events.csv", index=False)

    # Leave-one-surprise-out sensitivity
    loso = leave_one_surprise_out(ret_pri)
    loso.to_csv(TABLES_DIR / "leave_one_surprise_out.csv", index=False)

    # Ambiguous timestamp sensitivity check: shift 2022-05-04 after 15:30 IST close
    ret_shift = build_event_returns(
        events_df, prices_pri, series_type="PRI", override_times={"2022-05-04": "15:33"}
    )
    ois_shift_cmp = pd.concat(
        [
            regress_signed_surprise(
                ret_shift,
                None,
                "ret_0",
                "rbi_ois_implied_surprise_bps",
                "rbi_ois_20220504_shifted_to_may05",
                extra_filter=ret_shift["rbi_ois_implied_surprise_bps"].notna(),
            ),
            regress_signed_surprise(
                ret_shift,
                None,
                "ret_0",
                "rbi_bulletin_ois_implied_surprise_bps",
                "rbi_ois_bulletin_2023_20220504_shifted_to_may05",
                extra_filter=ret_shift["rbi_bulletin_ois_implied_surprise_bps"].notna()
                & (ret_shift["regime"] == "MPC"),
            ),
        ],
        ignore_index=True,
    )
    ois_shift_cmp.to_csv(TABLES_DIR / "timestamp_sensitivity_2022_05_04.csv", index=False)

    # Check overlapping pairs in trading days
    mpc_events = ret_pri[ret_pri["slug"] == MARKET_SLUG].copy()
    overlaps = mpc_events[mpc_events["overlap_any_0_5"]][
        ["announcement_date", "day0_date", "meeting_type", "surprise_bps", "overlap_prev_0_5", "overlap_next_0_5"]
    ]
    overlaps.to_csv(TABLES_DIR / "overlapping_windows.csv", index=False)

    summary = {
        "audit": audit_summary,
        "seed": SEED,
        "n_draws": N_DRAWS,
        "n_shifted_day0_events": int(mpc_events["shifted_to_next_session"].sum()),
        "overlapping_window_events": overlaps["announcement_date"].tolist(),
        "right_censored_0_1_events": mpc_events.loc[mpc_events["ret_0_1"].isna(), "announcement_date"].tolist(),
        "right_censored_0_5_events": mpc_events.loc[mpc_events["ret_0_5"].isna(), "announcement_date"].tolist(),
        "est_window_short_events": ret_pri.loc[
            (ret_pri["regime"] == "MPC") & (ret_pri["slug"] != MARKET_SLUG) & (ret_pri["mm_est_n"] < 60),
            ["announcement_date", "slug", "mm_est_n"],
        ].to_dict(orient="records"),
    }
    (RESULTS_DIR / "summary_metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main() -> None:
    summary = run_all_analyses()
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
