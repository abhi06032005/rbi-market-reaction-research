"""Verify deliverable artifacts and exact numeric consistency between manuscript and tables."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPER_DIR = REPO_ROOT / "paper"
RESULTS_DIR = REPO_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"
FIGURES_DIR = RESULTS_DIR / "figures"


def test_required_deliverables_exist() -> None:
    assert (PAPER_DIR / "manuscript.md").is_file()
    assert (PAPER_DIR / "references.bib").is_file()
    assert (PAPER_DIR / "manuscript.pdf").is_file()
    assert (PAPER_DIR / "manuscript.pdf").stat().st_size > 100_000
    assert (RESULTS_DIR / "audit_report.md").is_file()

    expected_figs = [
        "fig1_event_timeline.png",
        "fig2_surprise_and_audit_coverage.png",
        "fig3_abs_returns_vs_hold_and_nonevent.png",
        "fig4_sector_return_heatmap.png",
        "fig5_surprise_scatter_hc3.png",
        "fig6_cumulative_persistence_and_robustness.png",
    ]
    for name in expected_figs:
        p = FIGURES_DIR / name
        assert p.is_file() and p.stat().st_size > 50_000


def test_manuscript_matches_table_headline_metrics() -> None:
    ms = (PAPER_DIR / "manuscript.md").read_text(encoding="utf-8").replace(r"\%", "%")
    ar = (RESULTS_DIR / "audit_report.md").read_text(encoding="utf-8")
    rq1 = pd.read_csv(TABLES_DIR / "rq1_rq3_abs_returns_summary.csv")
    rq2 = pd.read_csv(TABLES_DIR / "rq2_rq3_signed_regression_summary.csv")

    n50_abs = rq1[(rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0") & (rq1["slug"] == "nifty_50")].iloc[0]
    bnk_abs = rq1[(rq1["sample"] == "strict_mpc") & (rq1["outcome"] == "ret_0") & (rq1["slug"] == "nifty_bank")].iloc[0]
    n50_sig = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0") & (rq2["slug"] == "nifty_50")].iloc[0]
    bnk_sig = rq2[(rq2["sample"] == "strict_mpc") & (rq2["outcome"] == "ret_0") & (rq2["slug"] == "nifty_bank")].iloc[0]
    ois_bnk = rq2[(rq2["sample"] == "rbi_ois_box_iii2_all") & (rq2["outcome"] == "ret_0") & (rq2["slug"] == "nifty_bank")].iloc[0]

    for doc in (ms, ar):
        assert f"{n50_abs['mean_abs_surprise']:.2f}%" in doc
        assert f"{n50_abs['mean_abs_hold']:.2f}%" in doc
        assert f"{n50_abs['perm_p']:.3f}" in doc
        assert f"{bnk_abs['mean_abs_surprise']:.2f}%" in doc
        assert f"{bnk_abs['perm_p']:.3f}" in doc
        assert f"{n50_sig['beta_per_25bps']:+.2f}%" in doc
        assert f"{n50_sig['p_value_hc3']:.3f}" in doc
        assert f"{bnk_sig['p_value_hc3']:.3f}" in doc

    assert f"{ois_bnk['beta_per_25bps']:+.2f}%" in ms
    assert f"{ois_bnk['p_value_hc3']:.3f}" in ms
    assert "expected holds" not in ms.lower()
    assert "19 holds and 7 expected rate changes" in ms or "19 rate holds** and **7 expected rate cuts or hikes" in ms
