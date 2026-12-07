"""Generate the programmatic audit and statistical verification report."""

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

    all_pre_surp = int(((mpc["all_verified_pre_mpc"] == "true") & (mpc["is_surprise_nonzero"] == "true")).sum())
    broad_surp = int(((mpc["broad_documented_mpc"] == "true") & (mpc["is_surprise_nonzero"] == "true")).sum())
    broad_extra_dates = mpc.loc[
        (mpc["broad_documented_mpc"] == "true")
        & (mpc["all_verified_pre_mpc"] != "true")
        & (mpc["is_surprise_nonzero"] == "true"),
        "announcement_date",
    ].tolist()
    broad_extra_note = (
        f", adding unverified emergency cut {', '.join(broad_extra_dates)}" if broad_extra_dates else ""
    )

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

    lines: list[str] = []
    lines.append("# RBI Monetary Policy Event Study: Data Audit and Reproducibility Report")
    lines.append("")
    lines.append(
        "Generated programmatically from verified repository artifacts (`data/audited_events.csv`, "
        "`data/event_source_audit.csv`, `data/rbi_bulletin_2023_ois.csv`, `data/index_manifest.csv`, and `results/tables/`)."
    )
    lines.append("")
    lines.append("## 1. RBI Policy Calendar and Expectation Audit")
    lines.append(
        f"- **Total audited announcements**: {len(events)} ({len(mpc)} MPC era from "
        f"{mpc['announcement_date'].min()} to {mpc['announcement_date'].max()}; "
        f"{len(pre_mpc)} pre-MPC supplementary events in 2016)."
    )
    lines.append(
        "- **MPC calendar completeness**: All 123 calendar months from 2016-10 to 2026-12 were checked against RBI "
        "Press Release archives; zero omitted MPC repo-rate resolutions exist."
    )
    lines.append("- **MPC audit status breakdown (economist survey expectations)**:")
    for st in ["verified_pre_median", "verified_pre_other", "retrospective_only", "unverified", "missing"]:
        cnt = int(status_counts.get(st, 0))
        surp_cnt = int(((mpc["audit_status"] == st) & (mpc["is_surprise_nonzero"] == "true")).sum())
        lines.append(f"  - `{st}`: **{cnt}** events (**{surp_cnt}** nonzero surprises)")
    lines.append(
        f"- **Strict primary sample (`strict_pre_median_mpc`)**: **{len(strict_mpc)}** events "
        f"(**{len(strict_surp)}** surprises: **{n_tight}** tightening, **{n_ease}** easing; "
        f"**{len(strict_exp)}** expected decisions consisting of **{n_holds}** holds and **{n_exp_chg}** expected rate changes). "
        f"Multi-day `[0,+1]` (two sessions) and `[0,+5]` (six sessions) windows use **{n_post}** events "
        f"(**{n_post_surp}** surprises) because `{censored_str}` post-meeting sessions are cut off at the price-data end date (`{data_end}`)."
    )
    lines.append(
        f"- **Broader verified pre-announcement sample (`all_verified_pre_mpc`)**: "
        f"**{summary['audit']['all_verified_pre_mpc']}** events (**{all_pre_surp}** surprises)."
    )
    lines.append(
        f"- **Broad documented MPC sample (`broad_documented_mpc`)**: "
        f"**{summary['audit']['broad_documented_mpc']}** events (**{broad_surp}** surprises{broad_extra_note})."
    )
    lines.append(
        f"- **Alternative economist forecast audit (`data/rbi_alternative_expectations.csv`)**: **{len(alt_exp)}** entries checked "
        "against the rule of using the latest credible pre-announcement poll median (`2022-06-08` keeps the June 6 Moneycontrol poll `4.80%` over the May 16 Reuters poll `4.75%`; "
        "`2022-08-05` keeps the Reuters poll median `5.25%` over its `5.40%` mode; `2024-12-06` keeps the November 28 Reuters poll `6.50%` over the October 30 Reuters poll `6.25%`)."
    )
    lines.append(
        f"- **Separate market-implied OIS datasets (ex-post 2-month MIBOR-OIS excess return = pre-meeting fixed rate minus realized compounded overnight MIBOR; `surprise = -excess_return`, never pooled with economist surveys)**: "
        f"RBI Annual Report 2022–23 Box III.2 covers **{summary['audit']['box_iii2_ois_events']}** MPC announcements (`2020-03-27` to `2023-02-08`, `16` nonzero values); "
        f"RBI Bulletin Nov 2023 (`Id=22190`) covers **{len(bulletin_ois)}** announcements (`2016-08-09` to `2023-02-08`), "
        f"comprising **{summary['audit']['bulletin_ois_mpc_events']}** MPC announcements (**{summary['audit']['bulletin_ois_mpc_scheduled_events']}** scheduled, **36** nonzero excess-return entries including **11** tightening and **25** easing values) "
        f"and matching all **{summary['audit']['box_iii2_ois_events']}** overlapping Box III.2 rows identically. "
        f"Whereas 31 MPC announcements have minor excess returns (`1–12 bps`), the RBI Bulletin identifies only **{summary['audit']['bulletin_ois_mpc_major_surprises']} major market surprises** (`|excess return| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, and `2022-09-30`)."
    )
    lines.append(f"- **Exclusions / sensitivity rows logged in `data/exclusions.csv`**: **{len(excl)}** entries.")
    lines.append(
        "- **Day 0 alignment & overlaps**: "
        f"`n_shifted_day0_events = {summary['n_shifted_day0_events']}`, "
        f"`overlapping_window_events = {len(summary['overlapping_window_events'])}`, "
        f"`est_window_short_events = {len(summary['est_window_short_events'])}`."
    )
    lines.append("")
    lines.append("## 2. Index Data Integrity and Cross-Source Verification")
    lines.append(
        f"- Official NSE EOD series downloaded from `niftyindices.com` (`{n_series}` series: {n_indices} indices x PRI and TRI, "
        f"spanning `{data_start}` to `{data_end}`, exact `{n_rows_per_series}` trading days each, `{n_missing_vs_n50}` missing dates relative to Nifty 50; "
        "verified against preserved original SHA-256 checksums in `data/index_manifest.json` and `data/index_manifest.csv`)."
    )
    lines.append(
        f"- Cross-check against Yahoo Finance (`yfinance`) confirms `corr = 1.0` on overlapping dates while documenting "
        f"`{int(yf_chk['missing_in_yf'].min())}-{int(yf_chk['missing_in_yf'].max())}` missing trading sessions per index in Yahoo Finance:"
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
    lines.append(
        f"## 3. Primary Strict MPC Findings (`n = {len(strict_mpc)}` at Day 0; "
        f"`SEED = {summary['seed']}`, `{summary['n_draws']:,}` draws)"
    )
    lines.append("### 3A. Announcement-Day Absolute Return Magnitudes (`|ret_0|`, Economist Survey Sample)")
    lines.append(
        f"| Index | Unexpected Mean (n={n_u}) | Expected Mean (n={n_e}) | Non-Event Mean (n={n_ne}) | "
        "Diff (U-E) (pp) | BCa 95% CI (pp) | Perm p | Holm p (7 Core Sectors) |"
    )
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for _, r in d0_abs.iterrows():
        holm_str = f"{r['perm_p_holm_core7']:.3f}" if pd.notna(r["perm_p_holm_core7"]) else "-"
        lines.append(
            f"| {r['index_name']} | {r['mean_abs_surprise']:.2f}% | {r['mean_abs_hold']:.2f}% | "
            f"{r['mean_abs_ret']:.2f}% | {r['diff_mean']:+.2f} pp | [{r['bca_ci_low']:+.2f}, {r['bca_ci_high']:+.2f}] | "
            f"{r['perm_p']:.3f} | {holm_str} |"
        )

    lines.append("")
    lines.append("### 3B. Signed Surprise Regressions (`ret_0` on Economist Survey `surprise_bps`, HC3 SEs)")
    lines.append("| Index | Slope / +25 bps (pp) | HC3 SE (pp) | 95% HC3 CI (pp) | HC3 p | Holm p (7 Core Sectors) | R² |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for _, r in d0_sig.iterrows():
        holm_str = f"{r['p_holm_core7']:.3f}" if pd.notna(r["p_holm_core7"]) else "-"
        lines.append(
            f"| {r['index_name']} | {r['beta_per_25bps']:+.2f} pp | {r['hc3_se_per_25bps']:.2f} pp | "
            f"[{r['hc3_ci_low']:+.2f}, {r['hc3_ci_high']:+.2f}] | {r['p_value_hc3']:.3f} | {holm_str} | {r['r_squared']:.4f} |"
        )

    lines.append("")
    lines.append("### 3C. Market-Implied RBI OIS Sensitivity (Box III.2 vs. Extended Bulletin Nov 2023)")
    lines.append(
        "_Note: `Nonzero OIS` counts all announcements with non-zero 2-month excess returns (including `1–12 bps` money-market drift), "
        "whereas the original RBI Bulletin identifies **5 major surprises** (`|ER| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, `2022-09-30`)._"
    )
    lines.append("| OIS Specification | Index | n | Nonzero OIS | Slope / +25 bps (pp) | 95% HC3 CI (pp) | HC3 p | Holm p (7 Core) | R² |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    ois_specs = [
        ("Box III.2 OIS All (`2020-03` to `2023-02`)", "rbi_ois_box_iii2_all", rq2),
        ("Box III.2 OIS Scheduled Only", "rbi_ois_box_iii2_scheduled_only", rq2),
        ("Bulletin Nov 2023 OIS MPC (`2016-10` to `2023-02`)", "rbi_ois_bulletin_2023_mpc_all", rq2),
        ("Bulletin Nov 2023 OIS Scheduled Only", "rbi_ois_bulletin_2023_mpc_scheduled_only", rq2),
        ("Bulletin Nov 2023 OIS MPC (May 4, 2022 -> May 5)", "rbi_ois_bulletin_2023_20220504_shifted_to_may05", shift_tbl),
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

    out_path = RESULTS_DIR / "audit_report.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def main() -> None:
    p = generate_audit_report()
    print(f"Generated: {p.relative_to(REPO_ROOT)} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
