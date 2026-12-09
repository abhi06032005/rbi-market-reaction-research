"""Tests for independent audit calculations and report outputs."""

from pathlib import Path

import pandas as pd
import pytest
import statsmodels.api as sm

from src.independent_audit import hc3, verified_poll_dates


ROOT = Path(__file__).resolve().parents[1]


def test_student_t_hc3_agrees_with_statsmodels() -> None:
    data = pd.DataFrame({
        "surprise": [-1.4, -1, 0, 0, 0.4, 1, 2],
        "day0": [0.8, -0.4, -1.3, 0.7, 0.2, 0.9, -1.6],
        "prior_vol": [0.7, 1.3, 0.4, 0.8, 1.1, 1.7, 1.2],
    })
    fit = sm.OLS(data["day0"], sm.add_constant(data[["surprise", "prior_vol"]])).fit(
        cov_type="HC3", use_t=True
    )
    result = hc3(data, "day0", control=True)
    assert result["df"] == 4
    assert result["beta_per_25bps"] == pytest.approx(fit.params["surprise"])
    assert result["hc3_se"] == pytest.approx(fit.bse["surprise"])
    assert result["p_t_hc3"] == pytest.approx(fit.pvalues["surprise"])
    assert result["t_ci_low"] == pytest.approx(fit.conf_int().loc["surprise", 0])


def test_primary_poll_sample_keeps_april_8() -> None:
    events = pd.read_csv(ROOT / "data" / "audited_events.csv")
    sources = pd.read_csv(ROOT / "SOURCE_VERIFICATION.csv")
    poll_audit = pd.read_csv(ROOT / "data" / "event_source_audit.csv").set_index("announcement_date")
    dates = verified_poll_dates(events, sources, poll_audit)
    assert len(dates) == 38
    assert "2026-04-08" in dates
    assert events.set_index("announcement_date").loc["2026-04-08", "surprise_bps"] == 0
    assert {"2018-10-05", "2020-08-06"}.isdisjoint(dates)


def test_source_qualified_results_match_manuscript() -> None:
    table = pd.read_csv(ROOT / "results" / "tables" / "independent_sensitivity.csv")
    nifty = table.query("series_type == 'PRI' and slug == 'nifty_50' and outcome == 'day0'")
    samples = nifty.set_index("specification")
    baseline = samples.loc["independently_verified"]
    exclusion = samples.loc["verified_exclude_2026_04_08"]
    assert (baseline["n_unexpected"], baseline["n_expected"]) == (12, 26)
    assert (exclusion["n_unexpected"], exclusion["n_expected"]) == (12, 25)
    assert baseline["bca_high"] < 0 < exclusion["bca_high"]
    for estimate in (baseline, exclusion):
        assert estimate["welch_p"] > 0.05 and estimate["permutation_p"] > 0.05
    manuscript = (ROOT / "paper" / "manuscript.md").read_text(encoding="utf-8")
    comparison = pd.read_csv(
        ROOT / "results" / "tables" / "nifty50_baseline_and_april8.csv", index_col="specification"
    )
    assert list(comparison.index) == [baseline.name, exclusion.name]
    assert comparison["n_total"].tolist() == [38, 37]
    assert comparison["mean_abs_unexpected"].nunique() == 1
    for result in (baseline, exclusion):
        dedicated = comparison.loc[result.name].drop("n_total")
        pd.testing.assert_series_equal(dedicated, result[dedicated.index], check_dtype=False)

    def fmt(value: float) -> str:
        return f"{value:.3f}".replace("-", "−")

    for name, result in (
        ("Mean absolute return, unexpected", lambda r: f"{fmt(r['mean_abs_unexpected'])}%"),
        ("Mean absolute return, expected", lambda r: f"{fmt(r['mean_abs_expected'])}%"),
        ("Difference, unexpected minus expected", lambda r: f"{fmt(r['gap_pp'])} pp"),
        ("95% BCa bootstrap interval", lambda r: f"[{fmt(r['bca_low'])}, {r['bca_high']:+.3f}] pp".replace("-", "−")),
        ("Welch p-value, two-sided", lambda r: fmt(r["welch_p"])),
        ("Permutation p-value, two-sided", lambda r: fmt(r["permutation_p"])),
    ):
        assert f"| {name} | {result(baseline)} | {result(exclusion)} |" in manuscript


def test_nifty50_omission_summary_covers_both_groups() -> None:
    summary = pd.read_csv(ROOT / "results" / "tables" / "nifty50_leave_one_out_summary.csv",
                          index_col="omitted_group")
    assert summary["omissions"].to_dict() == {"expected": 26, "unexpected": 12}
    assert summary["bca_excludes_zero"].to_dict() == {"expected": 25, "unexpected": 12}
    assert summary["welch_below_05"].sum() == 13
    assert summary["permutation_below_05"].sum() == 0
    comparison = pd.read_csv(ROOT / "results" / "tables" / "nifty50_baseline_and_april8.csv")
    assert summary.loc["expected", "max_gap_pp"] == pytest.approx(comparison.loc[1, "gap_pp"])
