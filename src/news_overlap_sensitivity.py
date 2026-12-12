"""Exploratory concurrent-news sensitivity on the frozen Nifty 50 panel."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from src.independent_audit import verified_poll_dates

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261207

def calculate(panel, ledger):
    assert panel.announcement_date.is_unique and len(panel) == 38
    assert panel.surprise_bps.notna().all() and panel.surprise_bps.ne(0).sum() == 12
    initial = set(ledger.loc[ledger.screen_status.eq("initial"), "announcement_date"])
    expanded = initial | set(ledger.loc[ledger.screen_status.eq("expanded"), "announcement_date"])
    assert len(initial) == 7 and len(expanded) == 9 and expanded <= set(panel.announcement_date)
    settings = {"baseline": set(), "ceasefire_only": {"2026-04-08"},
                "seven_preliminary_flags": initial, "expanded_flags": expanded}
    def gap(x, y, axis):
        return np.mean(x, axis=axis) - np.mean(y, axis=axis)
    rows = []
    for name, excluded in settings.items():
        sample = panel.loc[~panel.announcement_date.isin(excluded)]
        a = sample.loc[sample.surprise_bps.ne(0), "ret_0"].abs().to_numpy()
        b = sample.loc[sample.surprise_bps.eq(0), "ret_0"].abs().to_numpy()
        assert np.isfinite(a).all() and np.isfinite(b).all()
        ci = stats.bootstrap((a, b), gap, n_resamples=10_000, batch=500, rng=SEED, method="BCa").confidence_interval
        p = stats.permutation_test((a, b), lambda x, y, axis: np.abs(gap(x, y, axis)),
                                   alternative="greater", n_resamples=10_000, batch=500, rng=SEED).pvalue
        rows.append(dict(specification=name, n_total=len(sample), n_unexpected=len(a), n_expected=len(b),
                         mean_abs_unexpected=a.mean(), mean_abs_expected=b.mean(), gap_pp=gap(a, b, 0),
                         bca_low=ci.low, bca_high=ci.high, welch_p=stats.ttest_ind(a, b, equal_var=False).pvalue,
                         permutation_p=p))
    return pd.DataFrame(rows)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    events = pd.read_csv(ROOT / "data/audited_events.csv")
    sources = pd.read_csv(ROOT / "SOURCE_VERIFICATION.csv")
    polls = pd.read_csv(ROOT / "data/event_source_audit.csv").set_index("announcement_date")
    eligible = verified_poll_dates(events, sources, polls)
    ledger = pd.read_csv(ROOT / "data/news_overlap_audit.csv")
    assert len(ledger) == 63 and ledger.announcement_date.is_unique
    assert set(ledger.announcement_date) == set(events.loc[events.regime.eq("MPC"), "announcement_date"])
    panel = pd.read_csv(ROOT / "results/tables/event_returns_pri.csv")
    panel = panel.loc[panel.slug.eq("nifty_50") & panel.announcement_date.isin(eligible)].sort_values("announcement_date")
    result = calculate(panel, ledger)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False, float_format="%.6f")
    print(result.to_string(index=False))

if __name__ == "__main__":
    main()
