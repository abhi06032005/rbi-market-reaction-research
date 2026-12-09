"""Generate the programmatic publication-readiness audit and replication report."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"


def generate_audit_report() -> Path:
    """Create results/audit_report.md directly from audited CSVs and summary tables."""
    events = pd.read_csv(DATA_DIR / "audited_events.csv", dtype=str).fillna("")
    excl = pd.read_csv(DATA_DIR / "exclusions.csv", dtype=str).fillna("")
    alt_exp = pd.read_csv(DATA_DIR / "rbi_alternative_expectations.csv", dtype=str).fillna("")
    bulletin_ois = pd.read_csv(DATA_DIR / "rbi_bulletin_2023_ois.csv", dtype=str).fillna("")
    manifest = pd.read_csv(DATA_DIR / "index_manifest.csv")
    yf_chk = pd.read_csv(DATA_DIR / "yfinance_crosscheck.csv")
    summary = json.loads((RESULTS_DIR / "summary_metrics.json").read_text(encoding="utf-8"))

    ann_cov = pd.read_csv(TABLES_DIR / "annual_mpc_coverage.csv")
    sel_cmp = pd.read_csv(TABLES_DIR / "selection_bias_comparison.csv")
    vol_ctrl = pd.read_csv(TABLES_DIR / "vol20_controlled_sensitivity.csv")
    rq1 = pd.read_csv(TABLES_DIR / "rq1_rq3_abs_returns_summary.csv")
    rq2 = pd.read_csv(TABLES_DIR / "rq2_rq3_signed_regression_summary.csv")
    non_ev = pd.read_csv(TABLES_DIR / "non_event_weekday_benchmark.csv")
    shift_tbl = pd.read_csv(TABLES_DIR / "timestamp_sensitivity_2022_05_04.csv")

    mpc = events[events["regime"] == "MPC"].copy()
    pre_mpc = events[events["regime"] == "pre_MPC"].copy()
    status_counts = mpc["audit_status"].value_counts().to_dict()

    strict_mpc = mpc[mpc["strict_pre_median_mpc"] == "true"].copy()
    strict_surp = strict_mpc[strict_mpc["is_surprise_nonzero"] == "true"].copy()
    strict_surp_num = pd.to_numeric(strict_surp["surprise_bps"])
    n_tight = int((strict_surp_num > 0).sum())
    n_ease = int((strict_surp_num < 0).sum())
    strict_exp = strict_mpc[strict_mpc["is_surprise_nonzero"] != "true"].copy()
    n_holds = int((pd.to_numeric(strict_exp["actual_change_bps"]) == 0).sum())
    n_exp_chg = int((pd.to_numeric(strict_exp["actual_change_bps"]) != 0).sum())

    post_n50 = rq1[
        (rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0_5") & (rq1["slug"] == "nifty_50")
    ].iloc[0]
    n_post = int(post_n50["n_total"])
    n_post_surp = int(post_n50["n_surprise"])
    censored_str = ", ".join(summary["right_censored_0_5_events"]) or "none"

    data_end = str(manifest["end_date"].max())
    data_start = str(manifest["start_date"].min())
    n_indices = int(manifest["slug"].nunique())
    n_series = len(manifest)
    n_rows_per_series = int(manifest["row_count"].iloc[0])
    n_missing_vs_n50 = int(manifest["missing_vs_nifty50_count"].sum())

    d0_abs = rq1[(rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0")].merge(
        non_ev[["slug", "mean_abs_ret", "n_non_event_days"]], on="slug"
    )
    n_u = int(d0_abs["n_surprise"].iloc[0])
    n_e = int(d0_abs["n_hold"].iloc[0])
    n_ne = int(d0_abs["n_non_event_days"].iloc[0])

    d0_sig = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0")]

    inc_row = sel_cmp[sel_cmp["group"] == "included_40"].iloc[0]
    exc_row = sel_cmp[sel_cmp["group"] == "excluded_23_all"].iloc[0]
    exc_s_row = sel_cmp[sel_cmp["group"] == "excluded_20_scheduled"].iloc[0]
    exc_u_row = sel_cmp[sel_cmp["group"] == "excluded_3_unscheduled"].iloc[0]

    lines: list[str] = []
    lines.append("# Publication-Readiness Audit Report: Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026")
    lines.append("\nThis report documents the original analysis. See the independent publication audit in the repository root for the source-qualified sample and publication decision.\n")
    lines.append("")
    lines.append(
        "Programmatically generated from verified repository data (`data/audited_events.csv`, "
        "`data/event_source_audit.csv`, `data/rbi_bulletin_2023_ois.csv`, `data/index_manifest.csv`, and `results/tables/`)."
    )
    lines.append("")
    lines.append("## 1. Verified Facts and Quantitative Results")
    lines.append(
        f"- **Calendar Completeness**: All 123 calendar months from October 2016 to December 2026 were checked against RBI "
        f"Press Release archives (`{len(events)}` total rows: `{len(mpc)}` MPC announcements from `{mpc['announcement_date'].min()}` "
        f"to `{mpc['announcement_date'].max()}`, plus `{len(pre_mpc)}` pre-MPC supplementary events in 2016)."
    )
    lines.append("- **MPC Poll Classification Breakdown**:")
    for st in ["verified_pre_median", "verified_pre_other", "retrospective_only", "unverified", "missing"]:
        cnt = int(status_counts.get(st, 0))
        surp_cnt = int(((mpc["audit_status"] == st) & (mpc["is_surprise_nonzero"] == "true")).sum())
        lines.append(f"  - `{st}`: **{cnt}** events (**{surp_cnt}** nonzero surprises)")
    lines.append(
        f"- **Complete Baseline Median/Majority Verification (`{summary['audit']['strict_verified_median_or_majority_mpc']}` of `{len(strict_mpc)}`)**: Within the **{len(strict_mpc)}** `verified_pre_median` baseline meetings "
        f"(**{len(strict_surp)}** surprises: **{n_tight}** tightening, **{n_ease}** easing; **{len(strict_exp)}** expected: **{n_holds}** holds, **{n_exp_chg}** expected changes), "
        f"**{summary['audit']['strict_explicit_medians']}** establish explicit or distribution-derived medians and **{summary['audit']['strict_majority_or_unanimous']}** establish strict `>50%` majority or unanimous counts "
        f"(`{summary['audit']['strict_mc_unquantified_consensus']}` remaining unquantified consensus rows). The final source-verification pass confirmed: "
        "`2022-06-08` via Bloomberg median of `37` economists at `4.80%` (`2022-06-07T07:59:48+05:30` ET BFSI mirror of Moneycontrol Decision Guide `8649931`), "
        "`2023-10-06` via Reuters `70 of 71` economists at `6.50%` (`2023-10-04T13:04:53+05:30` Financial Express mirror of Investing.com AU `2991313`), and "
        "`2024-10-09` via Reuters `>80%` of `76` economists (`63` hold vs. `13` cut) at `6.50%` (`2024-10-07T15:43:00+05:30` Times of India mirror of `reuters.com` `2024-10-07`)."
    )
    lines.append(
        f"- **Multi-Day Windows & Cutoff**: `{censored_str}` post-meeting sessions are cut off at `{data_end}`, giving **{n_post}** events (**{n_post_surp}** surprises) for `[0,+1]`, `[0,+5]`, `Day +1`, and `[+1,+5]`."
    )
    lines.append(
        f"- **Alternative Economist Forecasts (`data/rbi_alternative_expectations.csv`)**: **{len(alt_exp)}** competing entries checked under the latest pre-announcement poll rule (`2022-06-08` June 7 Bloomberg `4.80%` over May 16 Reuters `4.75%`; `2022-08-05` median `5.25%` over mode `5.40%`; `2024-12-06` Nov 28 `6.50%` over Oct 30 `6.25%`)."
    )
    lines.append(
        f"- **Retrospective 2-Month Market OIS Proxies (Never Pooled with Surveys)**: In a 2-month MIBOR-OIS contract, excess return equals the pre-meeting fixed rate minus realized compounded overnight MIBOR (`surprise = -excess_return`), which reflects two post-meeting months of overnight rates. "
        f"Box III.2 covers **{summary['audit']['box_iii2_ois_events']}** MPC announcements (`16` nonzero), and RBI Bulletin Nov 2023 (`Id=22190`) covers **{len(bulletin_ois)}** announcements (**{summary['audit']['bulletin_ois_mpc_events']}** MPC, **{summary['audit']['bulletin_ois_mpc_scheduled_events']}** scheduled, **36** nonzero entries: **11** tightening, **25** easing), matching all 19 Box III.2 rows identically. "
        f"Thirty-one ordinary MPC entries show `1–12 bps` drift, whereas the Bulletin identifies **{summary['audit']['bulletin_ois_mpc_major_surprises']} major market surprises** (`|ER| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, `2022-09-30`)."
    )
    lines.append(
        f"- **Exclusions Logged**: **{len(excl)}** entries; `n_shifted_day0_events = {summary['n_shifted_day0_events']}`, "
        f"`overlapping_window_events = {len(summary['overlapping_window_events'])}`, `est_window_short_events = {len(summary['est_window_short_events'])}`."
    )
    lines.append(
        f"- **NSE Data Integrity**: Direct `niftyindices.com` EOD closes (`{n_series}` series across `{n_indices}` indices, `{data_start}` to `{data_end}`, `{n_rows_per_series}` rows each, `{n_missing_vs_n50}` date gaps vs. Nifty 50) verified against preserved original SHA-256 checksums without overwriting manifests. Yahoo Finance omits `{int(yf_chk['missing_in_yf'].min())}–{int(yf_chk['missing_in_yf'].max())}` trading days per index:"
    )
    lines.append("")
    lines.append("| Index Slug | YF Ticker | NI Rows | YF Rows | Missing in YF | Max % Close Diff | Corr |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for _, r in yf_chk.iterrows():
        lines.append(
            f"| `{r['slug']}` | `{r['yf_ticker']}` | {int(r['ni_rows'])} | {int(r['yf_rows'])} | "
            f"{int(r['missing_in_yf'])} | {r['max_pct_diff']:.6f}% | {r['corr']:.4f} |"
        )

    lines.append("")
    lines.append("### 1A. Annual Coverage and Selection-Bias Check (`63` MPC vs. `40` Included vs. `23` Excluded)")
    lines.append(
        f"- **Verified Nifty 50 Day 0 Comparison**: Average `|R_0|` is **{inc_row['n50_abs_r0_mean']:.3f}%** for the `40` included meetings "
        f"(median `{inc_row['n50_abs_r0_median']:.3f}%`, SD `{inc_row['n50_abs_r0_sd']:.3f}%`) versus **{exc_row['n50_abs_r0_mean']:.3f}%** for the `23` excluded meetings "
        f"(median `{exc_row['n50_abs_r0_median']:.3f}%`, SD `{exc_row['n50_abs_r0_sd']:.3f}%`; Welch `p = {exc_row['welch_p_vs_included_n50_r0']:.3f}`). "
        f"This refutes any blanket claim that exclusions create a calmer Day 0 Nifty 50 sample: `20` scheduled exclusions averaged `{exc_s_row['n50_abs_r0_mean']:.3f}%`, "
        f"offsetting `3` unscheduled exclusions (`{exc_u_row['n50_abs_r0_mean']:.3f}%` Day 0, `{exc_u_row['n50_abs_r0_5_mean']:.3f}%` `[0,+5]`). "
        f"Prior 20-day volatility (`{exc_row['prior_vol_20d_mean']:.3f}%` vs. `{inc_row['prior_vol_20d_mean']:.3f}%`, `p = {exc_row['welch_p_vs_included_vol20']:.3f}`), "
        f"Bank Day 0 `|R_0|` (`{exc_row['bank_abs_r0_mean']:.3f}%` vs. `{inc_row['bank_abs_r0_mean']:.3f}%`, `p = {exc_row['welch_p_vs_included_bank_r0']:.3f}`), and "
        f"Nifty 50 `[0,+5]` `|R|` (`{exc_row['n50_abs_r0_5_mean']:.3f}%` vs. `{inc_row['n50_abs_r0_5_mean']:.3f}%`) were higher among excluded events."
    )
    lines.append("")
    lines.append("| Year | Total MPC | Included (`n=40`) | Excluded (`n=23`) | Coverage | Incl. Surprises | Incl. Rate Chg | Excl. Rate Chg | Excl. Unsched. |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for _, r in ann_cov.iterrows():
        lines.append(
            f"| {int(r['year'])} | {int(r['total_mpc'])} | {int(r['included_40'])} | {int(r['excluded_23'])} | "
            f"{r['coverage_pct']:.1f}% | {int(r['included_surprises'])} | {int(r['included_rate_changes'])} | "
            f"{int(r['excluded_rate_changes'])} | {int(r['excluded_unscheduled'])} |"
        )

    lines.append("")
    lines.append(f"### 1B. Day 0 Absolute Return Magnitudes (`n = {len(strict_mpc)}`, Efron Eq. 15.36 BCa CI, Welch *t*-Test)")
    lines.append(
        f"| Index | Unexpected Mean (n={n_u}) | Expected Mean (n={n_e}) | Non-Event Mean (n={n_ne}) | "
        "Diff (U-E) (pp) | BCa 95% CI (pp) | Perm p | Welch p | Holm p |"
    )
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for _, r in d0_abs.iterrows():
        holm_str = f"{r['perm_p_holm_core7']:.3f}" if pd.notna(r["perm_p_holm_core7"]) else "-"
        lines.append(
            f"| {r['index_name']} | {r['mean_abs_surprise']:.2f}% | {r['mean_abs_hold']:.2f}% | "
            f"{r['mean_abs_ret']:.2f}% | {r['diff_mean']:+.2f} pp | [{r['bca_ci_low']:+.2f}, {r['bca_ci_high']:+.2f}] | "
            f"{r['perm_p']:.3f} | {r['welch_p']:.3f} | {holm_str} |"
        )

    lines.append("")
    lines.append("### 1C. Signed Surprise Regressions (`ret_0`, HC3 SEs) and Prior 20-Day Volatility Control")
    merged_sig = d0_sig.merge(vol_ctrl[["slug", "abs_diff_vol_ctrl", "abs_p_hc3", "signed_beta_vol_ctrl", "signed_p_hc3"]], on="slug")
    lines.append("| Index | Slope / +25 bps (pp) | HC3 SE (pp) | 95% HC3 CI (pp) | HC3 p | Holm p | Vol-Ctrl Slope (p) | R² |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for _, r in merged_sig.iterrows():
        holm_str = f"{r['p_holm_core7']:.3f}" if pd.notna(r["p_holm_core7"]) else "-"
        lines.append(
            f"| {r['index_name']} | {r['beta_per_25bps']:+.2f} pp | {r['hc3_se_per_25bps']:.2f} pp | "
            f"[{r['hc3_ci_low']:+.2f}, {r['hc3_ci_high']:+.2f}] | {r['p_value_hc3']:.3f} | {holm_str} | "
            f"{r['signed_beta_vol_ctrl']:+.2f} pp ({r['signed_p_hc3']:.3f}) | {r['r_squared']:.4f} |"
        )

    lines.append("")
    lines.append("### 1D. Retrospective 2-Month Market OIS Proxy Sensitivity (Box III.2 vs. Bulletin Nov 2023)")
    lines.append("| OIS Proxy Specification | Index | n | Nonzero OIS | Slope / +25 bps (pp) | 95% HC3 CI (pp) | HC3 p | Holm p | R² |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    ois_specs = [
        ("Box III.2 OIS All (`2020-03` to `2023-02`)", "rbi_ois_box_iii2_all", rq2),
        ("Box III.2 OIS Scheduled Only", "rbi_ois_box_iii2_scheduled_only", rq2),
        ("Bulletin Nov 2023 OIS MPC (`2016-10` to `2023-02`)", "rbi_ois_bulletin_2023_mpc_all", rq2),
        ("Bulletin Nov 2023 OIS Scheduled Only", "rbi_ois_bulletin_2023_mpc_scheduled_only", rq2),
        ("Bulletin Nov 2023 OIS MPC (May 4 -> May 5)", "rbi_ois_bulletin_2023_20220504_shifted_to_may05", shift_tbl),
    ]
    for lbl, sp_name, src_df in ois_specs:
        for slug in ("nifty_50", "nifty_bank"):
            r = src_df[
                (src_df["sample"] == sp_name) & (src_df["outcome"] == "ret_0") & (src_df["slug"] == slug)
            ].iloc[0]
            holm_str = f"{r['p_holm_core7']:.3f}" if pd.notna(r["p_holm_core7"]) else "-"
            lines.append(
                f"| {lbl} | {r['index_name']} | {int(r['n_total'])} | {int(r['n_nonzero_surprise'])} | "
                f"{r['beta_per_25bps']:+.2f} pp | [{r['hc3_ci_low']:+.2f}, {r['hc3_ci_high']:+.2f}] | "
                f"{r['p_value_hc3']:.3f} | {holm_str} | {r['r_squared']:.4f} |"
            )

    lines.append("")
    lines.append("## 2. Deviations from Initial Methodology (`METHODOLOGY.md`)")
    lines.append(
        f"1. **Poll majority equivalence**: While `METHODOLOGY.md` emphasized explicit medians over modes, "
        f"`{summary['audit']['strict_explicit_medians']}` baseline polls report explicit or distribution-derived medians and "
        f"`{summary['audit']['strict_majority_or_unanimous']}` report strict `>50%` majority or unanimous counts pointing to one exact repo rate (pinning down the sample median without printing the word `median`)."
    )
    lines.append("2. **Extended OIS proxy sample**: Added RBI Bulletin Nov 2023 (`n = 40` MPC / `41` total) alongside Box III.2 (`n = 19`), labeled explicitly as retrospective 2-month proxies.")
    lines.append("3. **Post-review econometric additions**: Fixed two-sample BCa jackknife weighting (Efron Eq. 15.36) to align with `scipy.stats.bootstrap`, and added Welch's *t*-test, prior 20-day volatility control, and strictly post-Day-0 `[+1,+5]` decomposition.")
    lines.append("4. **PDF/Cutoff adaptations**: Verified the final `7` post-Dec-2025 RBI announcements via HTML press release pages due to `rbidocs` anti-bot challenges; excluded `2026-12-04` from multi-day post-event windows (`n = 39`).")

    lines.append("")
    lines.append("## 3. Remaining Limitations")
    lines.append("- **Low power**: Only `14` scheduled baseline surprises within `±25 bps`, yielding `±0.4` to `±1.4 pp` confidence intervals; null findings do not prove zero true effects.")
    lines.append("- **Uneven temporal coverage & omitted unscheduled shocks**: Coverage is `1/6` in `2020` and omits all `3` unscheduled meetings (`2020-03-27` unverified behind `403`; `2020-05-22` and `2022-05-04` missing surveys) from survey analyses.")
    lines.append("- **Daily closes & omitted path/communication shocks**: Daily close-to-close returns bundle non-policy intraday news and do not separate target-rate surprises from forward-guidance/path cues emphasized by Lakdawala & Sengupta (2025) and Gupta et al. (2024).")
    lines.append("- **Retrospective OIS contamination**: Two-month MIBOR-OIS excess returns incorporate two months of realized post-announcement overnight rates and macro news.")

    lines.append("")
    lines.append("## 4. Unresolved Issues & Required Author Checks Before External Submission")
    lines.append("- **Blocked URLs returning `HTTP 401/403` to automated `urllib` fetches**: `2` excluded MPC rows (`2020-03-27`, `2020-12-04`) and `1` pre-MPC row (`2016-04-05`) remain `unverified` (`HTTP 403` without an accessible pre-meeting mirror). Within the `40` `verified_pre_median` baseline, `4` Moneycontrol/NDTV `verified_source_url` links (`2016-10-04`, `2022-09-30`, `2024-02-08`, `2026-12-04`) return `HTTP 403` (their quoted counts were verified earlier); `2022-06-08` Moneycontrol `8649931` (`403`), `2023-10-06` Investing.com AU `2991313` (`403`), and `2024-10-09` Reuters `2024-10-07` (`401`) are verified via `HTTP 200` syndicated mirrors on ET BFSI, Financial Express, and Times of India.")
    lines.append("- **SSL chain errors on `indiatoday.in`**: Three accessible articles (`2019-06-06`, `2019-08-07`, `2024-06-07`) threw local CA certificate verification errors in plain Python `urllib`.")
    lines.append("- **Anti-bot challenge on 7 `rbidocs` PDFs**: Automated downloads of the December 2025–December 2026 policy PDFs were blocked by an anti-bot challenge; HTML press release pages confirmed the decisions.")
    lines.append("- **Independent human verification required**: Automated tests confirm internal numerical parity, but a line-by-line human review by the author of raw sources, code, and claims remains required before formal submission.")

    out_path = RESULTS_DIR / "audit_report.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def main() -> None:
    p = generate_audit_report()
    print(f"Generated: {p.relative_to(REPO_ROOT)} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
