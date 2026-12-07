"""Unit tests for surprise arithmetic, Day 0 alignment, window math, missing data, and overlaps."""

from __future__ import annotations

import math
import numpy as np
import pandas as pd

from src.analysis import holm_bonferroni
from src.event_study import (
    align_announcement_to_day0,
    build_event_returns,
    compute_surprise_bps,
    detect_window_overlaps,
    estimate_market_model_residual,
    simple_compounded_return_pct,
)


def test_bps_sign_and_decimal_precision() -> None:
    # Float 5.40 - 5.25 has classic binary representation drift; Decimal avoids it
    assert compute_surprise_bps("5.40", "5.25") == 15
    assert compute_surprise_bps("6.25", "6.50") == -25
    assert compute_surprise_bps("4.90", "4.80") == 10
    assert compute_surprise_bps("6.50", "6.50") == 0


def test_day0_mapping_intraday_afterclose_and_nontrading() -> None:
    dates = ["2024-04-04", "2024-04-05", "2024-04-08", "2024-04-09"]

    same = align_announcement_to_day0("2024-04-05", "10:00", dates)
    assert same.day0_date == "2024-04-05"
    assert same.day0_idx == 1
    assert not same.shifted_to_next_session

    at_close = align_announcement_to_day0("2024-04-05", "15:30", dates)
    assert at_close.day0_date == "2024-04-08"
    assert at_close.day0_idx == 2
    assert at_close.shifted_to_next_session
    assert at_close.shift_reason == "announced_at_or_after_close"

    weekend = align_announcement_to_day0("2024-04-06", "10:00", dates)
    assert weekend.day0_date == "2024-04-08"
    assert weekend.day0_idx == 2
    assert weekend.shifted_to_next_session
    assert weekend.shift_reason == "nontrading_day_next_session"

    censored = align_announcement_to_day0("2024-04-09", "16:00", dates)
    assert censored.day0_date is None
    assert censored.day0_idx is None


def test_compounded_window_boundaries_and_missing_no_ffill() -> None:
    # Day indices: 0 (d-2)=100, 1 (d-1)=100, 2 (d0)=110 (+10%), 3 (d+1)=99 (-10%)
    prices = np.array([100.0, 100.0, 110.0, 99.0, 105.0, 110.0, 115.0, 121.0])
    idx0 = 2

    ret_m1 = simple_compounded_return_pct(prices, idx0 - 2, idx0 - 1)
    ret_0 = simple_compounded_return_pct(prices, idx0 - 1, idx0)
    ret_0_1 = simple_compounded_return_pct(prices, idx0 - 1, idx0 + 1)
    ret_0_5 = simple_compounded_return_pct(prices, idx0 - 1, idx0 + 5)

    assert math.isclose(ret_m1, 0.0, abs_tol=1e-12)
    assert math.isclose(ret_0, 10.0, abs_tol=1e-12)
    # Compounded [0,+1] is 99/100 - 1 = -1.0%, NOT +10% + (-10%) = 0%
    assert math.isclose(ret_0_1, -1.0, abs_tol=1e-12)
    assert math.isclose(ret_0_5, 21.0, abs_tol=1e-12)

    # Out-of-bounds right censoring yields NaN
    assert math.isnan(simple_compounded_return_pct(prices, idx0 - 1, idx0 + 6))

    # Missing price returns NaN without forward-fill
    bad_prices = prices.copy()
    bad_prices[3] = np.nan
    assert math.isnan(simple_compounded_return_pct(bad_prices, idx0 - 1, idx0 + 1))


def test_market_model_estimation_window_and_min_obs() -> None:
    rng = np.random.default_rng(123)
    n = 150
    idx0 = 130
    mkt = rng.normal(0.0, 1.0, size=n)
    sec = 0.05 + 1.25 * mkt
    sec[idx0] += 2.0  # pure +2.0% Day 0 residual; must not leak into [-120, -21]

    ar, alpha, beta, n_obs = estimate_market_model_residual(sec, mkt, idx0)
    assert n_obs == 100
    assert math.isclose(alpha, 0.05, abs_tol=1e-9)
    assert math.isclose(beta, 1.25, abs_tol=1e-9)
    assert math.isclose(ar, 2.0, abs_tol=1e-9)

    # Fewer than 60 valid observations in [-120, -21] -> NaN residual
    sparse_sec = sec.copy()
    sparse_sec[idx0 - 120 : idx0 - 70] = np.nan  # leaves 50 obs in [-120, -21]
    ar_sparse, _, _, n_sparse = estimate_market_model_residual(sparse_sec, mkt, idx0)
    assert n_sparse == 50
    assert math.isnan(ar_sparse)


def test_overlapping_window_detection() -> None:
    # Gap of 4 sessions overlaps [0,+5]; gap of 6 sessions does not overlap [0,+5]
    flags = detect_window_overlaps([10, 14, 20, None], pre_pad=0, post_pad=5)
    assert flags[0]["overlap_next_0_5"] is True
    assert flags[1]["overlap_prev_0_5"] is True
    assert flags[1]["overlap_next_0_5"] is False  # 14 + 5 = 19 < 20
    assert flags[2]["overlap_prev_0_5"] is False
    assert flags[3]["overlap_any_0_5"] is False


def test_build_event_returns_right_censoring() -> None:
    dates = pd.date_range("2024-01-01", periods=10, freq="B").strftime("%Y-%m-%d").tolist()
    prices = pd.DataFrame(
        {
            "nifty_50": np.linspace(100.0, 109.0, 10),
            "nifty_bank": np.linspace(200.0, 218.0, 10),
        },
        index=dates,
    )
    events = pd.DataFrame(
        [
            {
                "announcement_date": dates[-1],
                "announcement_time_ist": "10:00",
                "regime": "MPC",
                "meeting_type": "scheduled",
                "is_scheduled": "true",
                "is_emergency_or_offcycle": "false",
                "surprise_bps": "25",
                "is_surprise_nonzero": "true",
                "surprise_direction": "tightening",
                "audit_status": "verified_pre_median",
                "strict_pre_median_mpc": "true",
                "all_verified_pre_mpc": "true",
                "broad_documented_mpc": "true",
                "pre_mpc_supplementary": "false",
                "alt_surprise_bps": "",
                "rbi_ois_implied_surprise_bps": "",
            }
        ]
    )
    out = build_event_returns(events, prices, series_type="PRI")
    assert out["ret_0"].notna().all()
    assert out["ret_m1"].notna().all()
    assert out["ret_0_1"].isna().all()
    assert out["ret_0_5"].isna().all()


def test_holm_bonferroni() -> None:
    adj = holm_bonferroni([0.01, 0.04, 0.03, 0.50])
    # Ordered indices: 0 (0.01*4=0.04), 2 (0.03*3=0.09), 1 (0.04*2=0.08 -> monotonic max 0.09), 3 (0.50)
    assert math.isclose(adj[0], 0.04, abs_tol=1e-12)
    assert math.isclose(adj[2], 0.09, abs_tol=1e-12)
    assert math.isclose(adj[1], 0.09, abs_tol=1e-12)
    assert math.isclose(adj[3], 0.50, abs_tol=1e-12)


def test_bootstrap_diff_means_matches_scipy_bca() -> None:
    from scipy import stats
    from src.analysis import bootstrap_diff_means

    rng = np.random.default_rng(999)
    for k, (x1, x0) in enumerate(
        [
            (rng.exponential(1.1, size=14), rng.exponential(0.7, size=26)),
            (rng.lognormal(0.0, 0.6, size=12), rng.normal(0.5, 0.4, size=22)),
            (np.array([0.1, 0.2, 0.4, 0.9, 1.5, 2.8, 0.3, 0.7]), np.array([0.3, 0.5, 0.6, 0.8, 1.0, 0.2, 0.4, 0.9, 1.1, 1.2])),
        ]
    ):
        seed = 20261207 + k
        ours = bootstrap_diff_means(x1, x0, seed=seed, n_draws=10000)
        sp = stats.bootstrap(
            (x1, x0),
            lambda a, b, axis=-1: np.mean(a, axis=axis) - np.mean(b, axis=axis),
            n_resamples=10000,
            method="BCa",
            random_state=np.random.default_rng(seed),
        )
        assert math.isclose(ours["diff_mean"], float(np.mean(x1) - np.mean(x0)), abs_tol=1e-12)
        assert math.isclose(ours["bca_ci_low"], float(sp.confidence_interval.low), abs_tol=0.015)
        assert math.isclose(ours["bca_ci_high"], float(sp.confidence_interval.high), abs_tol=0.015)


def test_post_day0_and_vol20_exclude_announcement_day() -> None:
    dates = pd.date_range("2024-01-01", periods=35, freq="B").strftime("%Y-%m-%d").tolist()
    rng = np.random.default_rng(101)
    n50 = 100.0 * np.cumprod(1.0 + rng.normal(0.0, 0.01, size=35))
    bnk = 200.0 * np.cumprod(1.0 + rng.normal(0.0, 0.012, size=35))

    def _run(n50_arr: np.ndarray, bnk_arr: np.ndarray) -> pd.DataFrame:
        prices = pd.DataFrame({"nifty_50": n50_arr, "nifty_bank": bnk_arr}, index=dates)
        events = pd.DataFrame(
            [
                {
                    "announcement_date": dates[25],
                    "announcement_time_ist": "10:00",
                    "regime": "MPC",
                    "meeting_type": "scheduled",
                    "is_scheduled": "true",
                    "is_emergency_or_offcycle": "false",
                    "surprise_bps": "25",
                    "is_surprise_nonzero": "true",
                    "surprise_direction": "tightening",
                    "audit_status": "verified_pre_median",
                    "strict_pre_median_mpc": "true",
                    "all_verified_pre_mpc": "true",
                    "broad_documented_mpc": "true",
                    "pre_mpc_supplementary": "false",
                    "alt_surprise_bps": "",
                    "rbi_ois_implied_surprise_bps": "",
                }
            ]
        )
        return build_event_returns(events, prices, series_type="PRI")

    base = _run(n50, bnk)
    # Perturb prices on Day 0..+5 by +20% on Nifty 50; prior 20-day volatility (idx 5..24) must stay identical
    n50_jump = n50.copy()
    n50_jump[25:] *= 1.20
    shifted = _run(n50_jump, bnk)
    v_base = float(base.loc[base["slug"] == "nifty_50", "mkt_vol_20d"].iloc[0])
    v_shift = float(shifted.loc[shifted["slug"] == "nifty_50", "mkt_vol_20d"].iloc[0])
    assert math.isfinite(v_base) and math.isclose(v_base, v_shift, abs_tol=1e-12)

    # Post-Day-0 [+1,+5] return is unchanged if Day 0..+5 are scaled uniformly from Day 0 close
    rp1_5_base = float(base.loc[base["slug"] == "nifty_50", "ret_p1_5"].iloc[0])
    rp1_5_shift = float(shifted.loc[shifted["slug"] == "nifty_50", "ret_p1_5"].iloc[0])
    assert math.isclose(rp1_5_base, rp1_5_shift, abs_tol=1e-12)
