"""Tests for independent audit calculations and report outputs."""

from pathlib import Path

import pandas as pd
import pytest
import statsmodels.api as sm

from src.independent_audit import hc3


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


def test_source_qualified_results_match_manuscript() -> None:
    table = pd.read_csv(ROOT / "results" / "tables" / "independent_sensitivity.csv")
    nifty = table.query("series_type == 'PRI' and slug == 'nifty_50' and outcome == 'day0'")
    samples = nifty.set_index("specification")
    baseline = samples.loc["independently_verified"]
    exclusion = samples.loc["verified_exclude_2026_04_08"]
    assert (baseline["n_unexpected"], baseline["n_expected"]) == (12, 26)
    assert (exclusion["n_unexpected"], exclusion["n_expected"]) == (12, 25)
    assert baseline["bca_high"] < 0 < exclusion["bca_high"]
    assert baseline["welch_p"] > 0.05 and baseline["permutation_p"] > 0.05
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
