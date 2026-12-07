"""Event-date alignment, return calculations, market-model benchmark, and overlap detection."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
RAW_DIR = DATA_DIR / "raw_indices"

MARKET_SLUG = "nifty_50"
CORE_SECTOR_SLUGS = [
    "nifty_bank",
    "nifty_it",
    "nifty_auto",
    "nifty_pharma",
    "nifty_realty",
    "nifty_fmcg",
    "nifty_metal",
]
OPTIONAL_SECTOR_SLUGS = ["nifty_psu_bank"]
ALL_SLUGS = [MARKET_SLUG, *CORE_SECTOR_SLUGS, *OPTIONAL_SECTOR_SLUGS]

INDEX_LABELS = {
    "nifty_50": "Nifty 50",
    "nifty_bank": "Nifty Bank",
    "nifty_it": "Nifty IT",
    "nifty_auto": "Nifty Auto",
    "nifty_pharma": "Nifty Pharma",
    "nifty_realty": "Nifty Realty",
    "nifty_fmcg": "Nifty FMCG",
    "nifty_metal": "Nifty Metal",
    "nifty_psu_bank": "Nifty PSU Bank",
}


@dataclass(frozen=True)
class AlignedEvent:
    """Mapped event trading-calendar metadata."""

    announcement_date: str
    announcement_time_ist: str
    day0_date: str | None
    day0_idx: int | None
    shifted_to_next_session: bool
    shift_reason: str


def compute_surprise_bps(actual_pct: str | float, expected_pct: str | float) -> int:
    """Compute signed monetary policy surprise in basis points using Decimal arithmetic.

    Positive values indicate tighter-than-expected policy; negative values indicate
    easier-than-expected policy.
    """
    diff = (Decimal(str(actual_pct)) - Decimal(str(expected_pct))) * Decimal("100")
    if diff != diff.to_integral_value():
        raise ValueError(f"Non-integer surprise bps encountered: {diff}")
    return int(diff)


def load_index_prices(series_type: str = "PRI", slugs: list[str] | None = None) -> pd.DataFrame:
    """Load daily closing prices indexed by sorted YYYY-MM-DD trading dates without forward-fill."""
    if series_type not in {"PRI", "TRI"}:
        raise ValueError(f"series_type must be 'PRI' or 'TRI', got {series_type}")

    target_slugs = slugs or ALL_SLUGS
    suffix = "pri" if series_type == "PRI" else "tri"
    val_col = "close" if series_type == "PRI" else "tri_close"

    series_map: dict[str, pd.Series] = {}
    for slug in target_slugs:
        path = RAW_DIR / f"{slug}_{suffix}.csv"
        df = pd.read_csv(path, dtype={"date": str})
        if df["date"].duplicated().any():
            raise ValueError(f"Duplicate dates detected in {path}")
        vals = pd.to_numeric(df[val_col], errors="coerce")
        vals = vals.where(vals > 0)
        s = pd.Series(vals.to_numpy(dtype=float), index=df["date"].tolist(), name=slug)
        series_map[slug] = s

    prices = pd.DataFrame(series_map).sort_index()
    return prices


def align_announcement_to_day0(
    announcement_date: str,
    announcement_time_ist: str,
    trading_dates: list[str],
    market_close_hhmm: str = "15:30",
) -> AlignedEvent:
    """Map an RBI announcement date/time (IST) onto the first trading session affected (Day 0)."""
    date_to_idx = {d: i for i, d in enumerate(trading_dates)}

    if announcement_date in date_to_idx:
        if announcement_time_ist < market_close_hhmm:
            idx0 = date_to_idx[announcement_date]
            return AlignedEvent(
                announcement_date=announcement_date,
                announcement_time_ist=announcement_time_ist,
                day0_date=announcement_date,
                day0_idx=idx0,
                shifted_to_next_session=False,
                shift_reason="",
            )
        next_candidates = [i for i, d in enumerate(trading_dates) if d > announcement_date]
        if not next_candidates:
            return AlignedEvent(
                announcement_date=announcement_date,
                announcement_time_ist=announcement_time_ist,
                day0_date=None,
                day0_idx=None,
                shifted_to_next_session=True,
                shift_reason="after_close_right_censored",
            )
        idx0 = next_candidates[0]
        return AlignedEvent(
            announcement_date=announcement_date,
            announcement_time_ist=announcement_time_ist,
            day0_date=trading_dates[idx0],
            day0_idx=idx0,
            shifted_to_next_session=True,
            shift_reason="announced_at_or_after_close",
        )

    # Non-trading day (weekend or exchange holiday) -> next available trading session
    next_candidates = [i for i, d in enumerate(trading_dates) if d > announcement_date]
    if not next_candidates:
        return AlignedEvent(
            announcement_date=announcement_date,
            announcement_time_ist=announcement_time_ist,
            day0_date=None,
            day0_idx=None,
            shifted_to_next_session=True,
            shift_reason="nontrading_right_censored",
        )
    idx0 = next_candidates[0]
    return AlignedEvent(
        announcement_date=announcement_date,
        announcement_time_ist=announcement_time_ist,
        day0_date=trading_dates[idx0],
        day0_idx=idx0,
        shifted_to_next_session=True,
        shift_reason="nontrading_day_next_session",
    )


def simple_compounded_return_pct(
    prices: np.ndarray, start_base_idx: int, end_idx: int
) -> float:
    """Compute exact compounded simple return (%) between prices[start_base_idx] and prices[end_idx].

    Returns NaN if any index is out of bounds or either endpoint price is missing/non-positive.
    Does not forward-fill missing observations.
    """
    if start_base_idx < 0 or end_idx < 0 or end_idx >= len(prices) or start_base_idx >= len(prices):
        return float("nan")
    p0 = float(prices[start_base_idx])
    p1 = float(prices[end_idx])
    if not (np.isfinite(p0) and np.isfinite(p1)) or p0 <= 0.0 or p1 <= 0.0:
        return float("nan")
    return 100.0 * (p1 / p0 - 1.0)


def estimate_market_model_residual(
    sector_daily_rets: np.ndarray,
    market_daily_rets: np.ndarray,
    idx0: int,
    est_start_offset: int = -120,
    est_end_offset: int = -21,
    min_obs: int = 60,
) -> tuple[float, float, float, int]:
    """Estimate pre-event OLS market model on [idx0+est_start, idx0+est_end] and Day-0 residual."""
    lo = idx0 + est_start_offset
    hi = idx0 + est_end_offset
    if lo < 0 or hi >= len(sector_daily_rets) or idx0 < 0 or idx0 >= len(sector_daily_rets):
        return float("nan"), float("nan"), float("nan"), 0

    y_win = sector_daily_rets[lo : hi + 1]
    x_win = market_daily_rets[lo : hi + 1]
    valid = np.isfinite(y_win) & np.isfinite(x_win)
    n_obs = int(valid.sum())
    if n_obs < min_obs:
        return float("nan"), float("nan"), float("nan"), n_obs

    yv = y_win[valid]
    xv = x_win[valid]
    var_x = float(np.var(xv, ddof=1))
    if var_x <= 0.0:
        return float("nan"), float("nan"), float("nan"), n_obs

    beta = float(np.cov(xv, yv, ddof=1)[0, 1] / var_x)
    alpha = float(np.mean(yv) - beta * np.mean(xv))

    y0 = float(sector_daily_rets[idx0])
    x0 = float(market_daily_rets[idx0])
    if not (np.isfinite(y0) and np.isfinite(x0)):
        return float("nan"), alpha, beta, n_obs
    return y0 - (alpha + beta * x0), alpha, beta, n_obs


def detect_window_overlaps(
    day0_indices: list[int | None],
    pre_pad: int = 0,
    post_pad: int = 5,
    est_start_offset: int = -120,
    est_end_offset: int = -21,
) -> list[dict[str, bool]]:
    """Flag events whose [day0-pre_pad, day0+post_pad] or estimation windows overlap prior/next events."""
    n = len(day0_indices)
    flags: list[dict[str, bool]] = []
    for i in range(n):
        idx = day0_indices[i]
        ov_prev = False
        ov_next = False
        est_hits_prior = False
        if idx is not None:
            for j in range(n):
                if i == j or day0_indices[j] is None:
                    continue
                jdx = day0_indices[j]
                if j < i and (idx - pre_pad) <= (jdx + post_pad):
                    ov_prev = True
                if j > i and (jdx - pre_pad) <= (idx + post_pad):
                    ov_next = True
                if j < i and (idx + est_start_offset) <= (jdx + post_pad) and (jdx - pre_pad) <= (idx + est_end_offset):
                    est_hits_prior = True
        flags.append(
            {
                "overlap_prev_0_5": ov_prev,
                "overlap_next_0_5": ov_next,
                "overlap_any_0_5": ov_prev or ov_next,
                "est_window_contains_prior_event": est_hits_prior,
            }
        )
    return flags


def build_event_returns(
    events_df: pd.DataFrame,
    prices_df: pd.DataFrame,
    series_type: str = "PRI",
    market_close_hhmm: str = "15:30",
    override_times: dict[str, str] | None = None,
) -> pd.DataFrame:
    """Compute aligned event returns (wide per event-index row) with overlap and censoring flags."""
    trading_dates = prices_df.index.tolist()
    daily_rets_df = 100.0 * (prices_df / prices_df.shift(1) - 1.0)
    mkt_prices = prices_df[MARKET_SLUG].to_numpy(dtype=float)
    mkt_daily = daily_rets_df[MARKET_SLUG].to_numpy(dtype=float)

    aligned_list: list[AlignedEvent] = []
    for _, row in events_df.iterrows():
        d = str(row["announcement_date"])
        hhmm = (override_times or {}).get(d, str(row["announcement_time_ist"]))
        aligned_list.append(
            align_announcement_to_day0(
                d, hhmm, trading_dates, market_close_hhmm=market_close_hhmm
            )
        )

    overlap_flags = detect_window_overlaps([a.day0_idx for a in aligned_list])

    records: list[dict[str, Any]] = []
    for row_idx, (_, erow) in enumerate(events_df.iterrows()):
        al = aligned_list[row_idx]
        ov = overlap_flags[row_idx]
        idx0 = al.day0_idx

        # Prior 20-session market volatility strictly excluding announcement Day 0
        if idx0 is not None and idx0 >= 20:
            vol_win = mkt_daily[idx0 - 20 : idx0]
            vol_valid = vol_win[np.isfinite(vol_win)]
            mkt_vol_20d = float(np.std(vol_valid, ddof=1)) if len(vol_valid) >= 15 else float("nan")
        else:
            mkt_vol_20d = float("nan")

        for slug in prices_df.columns:
            p_arr = prices_df[slug].to_numpy(dtype=float)
            r_arr = daily_rets_df[slug].to_numpy(dtype=float)

            if idx0 is None:
                ret_m1 = ret_0 = ret_p1 = ret_0_1 = ret_0_5 = ret_p1_5 = float("nan")
                ret_curves = {k: float("nan") for k in range(6)}
                mrel_0 = mrel_0_1 = mrel_0_5 = mrel_p1_5 = mm_0 = mm_alpha = mm_beta = float("nan")
                mm_n = 0
            else:
                ret_m1 = simple_compounded_return_pct(p_arr, idx0 - 2, idx0 - 1)
                ret_0 = simple_compounded_return_pct(p_arr, idx0 - 1, idx0)
                ret_p1 = simple_compounded_return_pct(p_arr, idx0, idx0 + 1)
                ret_p1_5 = simple_compounded_return_pct(p_arr, idx0, idx0 + 5)
                ret_curves = {k: simple_compounded_return_pct(p_arr, idx0 - 1, idx0 + k) for k in range(6)}
                ret_0_1 = ret_curves[1]
                ret_0_5 = ret_curves[5]

                mkt_0 = simple_compounded_return_pct(mkt_prices, idx0 - 1, idx0)
                mkt_0_1 = simple_compounded_return_pct(mkt_prices, idx0 - 1, idx0 + 1)
                mkt_0_5 = simple_compounded_return_pct(mkt_prices, idx0 - 1, idx0 + 5)
                mkt_p1_5 = simple_compounded_return_pct(mkt_prices, idx0, idx0 + 5)

                if slug == MARKET_SLUG:
                    mrel_0 = 0.0 if np.isfinite(ret_0) else float("nan")
                    mrel_0_1 = 0.0 if np.isfinite(ret_0_1) else float("nan")
                    mrel_0_5 = 0.0 if np.isfinite(ret_0_5) else float("nan")
                    mrel_p1_5 = 0.0 if np.isfinite(ret_p1_5) else float("nan")
                    mm_0, mm_alpha, mm_beta, mm_n = (0.0 if np.isfinite(ret_0) else float("nan")), 0.0, 1.0, 100
                else:
                    mrel_0 = ret_0 - mkt_0
                    mrel_0_1 = ret_0_1 - mkt_0_1
                    mrel_0_5 = ret_0_5 - mkt_0_5
                    mrel_p1_5 = ret_p1_5 - mkt_p1_5
                    mm_0, mm_alpha, mm_beta, mm_n = estimate_market_model_residual(
                        r_arr, mkt_daily, idx0
                    )

            rec: dict[str, Any] = {
                "announcement_date": erow["announcement_date"],
                "announcement_time_ist": al.announcement_time_ist,
                "day0_date": al.day0_date or "",
                "day0_idx": idx0 if idx0 is not None else -1,
                "shifted_to_next_session": al.shifted_to_next_session,
                "shift_reason": al.shift_reason,
                "regime": erow["regime"],
                "meeting_type": erow["meeting_type"],
                "is_scheduled": erow["is_scheduled"] == "true",
                "is_emergency_or_offcycle": erow["is_emergency_or_offcycle"] == "true",
                "surprise_bps": pd.to_numeric(erow["surprise_bps"], errors="coerce"),
                "is_surprise_nonzero": erow["is_surprise_nonzero"] == "true",
                "surprise_direction": erow["surprise_direction"],
                "audit_status": erow["audit_status"],
                "strict_pre_median_mpc": erow["strict_pre_median_mpc"] == "true",
                "all_verified_pre_mpc": erow["all_verified_pre_mpc"] == "true",
                "broad_documented_mpc": erow["broad_documented_mpc"] == "true",
                "pre_mpc_supplementary": erow["pre_mpc_supplementary"] == "true",
                "alt_surprise_bps": pd.to_numeric(erow["alt_surprise_bps"], errors="coerce"),
                "rbi_ois_implied_surprise_bps": pd.to_numeric(
                    erow.get("rbi_ois_implied_surprise_bps"), errors="coerce"
                ),
                "rbi_bulletin_ois_implied_surprise_bps": pd.to_numeric(
                    erow.get("rbi_bulletin_ois_implied_surprise_bps"), errors="coerce"
                ),
                "series_type": series_type,
                "slug": slug,
                "index_name": INDEX_LABELS[slug],
                "ret_m1": ret_m1,
                "ret_0": ret_0,
                "abs_ret_0": abs(ret_0) if np.isfinite(ret_0) else float("nan"),
                "ret_p1": ret_p1,
                "ret_0_1": ret_0_1,
                "abs_ret_0_1": abs(ret_0_1) if np.isfinite(ret_0_1) else float("nan"),
                "ret_0_5": ret_0_5,
                "abs_ret_0_5": abs(ret_0_5) if np.isfinite(ret_0_5) else float("nan"),
                "ret_p1_5": ret_p1_5,
                "abs_ret_p1_5": abs(ret_p1_5) if np.isfinite(ret_p1_5) else float("nan"),
                "mkt_vol_20d": mkt_vol_20d,
                "ret_cum_0": ret_curves[0],
                "ret_cum_1": ret_curves[1],
                "ret_cum_2": ret_curves[2],
                "ret_cum_3": ret_curves[3],
                "ret_cum_4": ret_curves[4],
                "ret_cum_5": ret_curves[5],
                "mrel_0": mrel_0,
                "mrel_0_1": mrel_0_1,
                "mrel_0_5": mrel_0_5,
                "mrel_p1_5": mrel_p1_5,
                "mm_ar_0": mm_0,
                "mm_alpha": mm_alpha,
                "mm_beta": mm_beta,
                "mm_est_n": mm_n,
                "overlap_prev_0_5": ov["overlap_prev_0_5"],
                "overlap_next_0_5": ov["overlap_next_0_5"],
                "overlap_any_0_5": ov["overlap_any_0_5"],
                "est_window_contains_prior_event": ov["est_window_contains_prior_event"],
            }
            records.append(rec)

    return pd.DataFrame.from_records(records)


def compute_non_event_benchmarks(
    events_df: pd.DataFrame,
    prices_df: pd.DataFrame,
    exclude_half_width: int = 5,
    start_year: int = 2016,
    market_close_hhmm: str = "15:30",
) -> pd.DataFrame:
    """Compute descriptive stats of non-event weekday returns matched by calendar year outside [-5,+5]."""
    trading_dates = prices_df.index.tolist()
    daily_rets_df = 100.0 * (prices_df / prices_df.shift(1) - 1.0)
    daily_rets_df["year"] = [int(d[:4]) for d in trading_dates]

    # Mark all trading days within +/- exclude_half_width sessions of any RBI announcement
    excluded_idx: set[int] = set()
    event_years: set[int] = set()
    for _, row in events_df.iterrows():
        al = align_announcement_to_day0(
            str(row["announcement_date"]),
            str(row["announcement_time_ist"]),
            trading_dates,
            market_close_hhmm=market_close_hhmm,
        )
        if al.day0_idx is not None:
            for k in range(al.day0_idx - exclude_half_width, al.day0_idx + exclude_half_width + 1):
                if 0 <= k < len(trading_dates):
                    excluded_idx.add(k)
            if row["regime"] == "MPC":
                event_years.add(int(str(row["announcement_date"])[:4]))

    mask = [
        (i not in excluded_idx) and (int(d[:4]) in event_years) and (int(d[:4]) >= start_year)
        for i, d in enumerate(trading_dates)
    ]
    non_ev = daily_rets_df.loc[mask]

    rows: list[dict[str, Any]] = []
    for slug in prices_df.columns:
        vals = non_ev[slug].dropna().to_numpy(dtype=float)
        abs_vals = np.abs(vals)
        rows.append(
            {
                "slug": slug,
                "index_name": INDEX_LABELS[slug],
                "n_non_event_days": int(len(vals)),
                "mean_ret": float(np.mean(vals)),
                "median_ret": float(np.median(vals)),
                "sd_ret": float(np.std(vals, ddof=1)),
                "mean_abs_ret": float(np.mean(abs_vals)),
                "median_abs_ret": float(np.median(abs_vals)),
                "iqr_abs_ret": float(np.percentile(abs_vals, 75) - np.percentile(abs_vals, 25)),
                "sd_abs_ret": float(np.std(abs_vals, ddof=1)),
            }
        )
    return pd.DataFrame(rows)
