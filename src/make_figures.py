"""Generate publication-quality figures for the RBI monetary surprise event study."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

from src.event_study import ALL_SLUGS, INDEX_LABELS

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"
FIGURES_DIR = RESULTS_DIR / "figures"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    }
)


def make_fig1_event_timeline(events: pd.DataFrame) -> None:
    """Figure 1: Official RBI repo rate path, MPC regime, and audited policy surprises."""
    df = events.copy()
    df["dt"] = pd.to_datetime(df["announcement_date"])
    df["actual_repo"] = pd.to_numeric(df["actual_repo_pct"])
    df["surp"] = pd.to_numeric(df["surprise_bps"], errors="coerce")

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(10.5, 6.2), sharex=True, gridspec_kw={"height_ratios": [1.3, 1.0]}
    )

    ax1.step(df["dt"], df["actual_repo"], where="post", color="#1f4e78", lw=2.0, label="Policy Repo Rate (%)")
    ax1.axvline(pd.Timestamp("2016-10-04"), color="#555555", ls="--", lw=1.0)
    ax1.text(pd.Timestamp("2016-10-18"), 6.62, "MPC Era Starts\n(Oct 2016)", fontsize=8.2, color="#333333")

    unsched = df[df["is_emergency_or_offcycle"] == "true"]
    for _, r in unsched.iterrows():
        ax1.axvline(r["dt"], color="#b03a2e", ls=":", lw=1.0, alpha=0.75)
        ax1.scatter(r["dt"], r["actual_repo"], marker="D", s=42, color="#b03a2e", zorder=5)
        if r["announcement_date"] == "2020-03-27":
            xytext = (pd.Timestamp("2019-11-15"), 3.72)
        elif r["announcement_date"] == "2020-05-22":
            xytext = (pd.Timestamp("2020-12-01"), 3.65)
        else:
            xytext = (pd.Timestamp("2022-01-15"), 4.95)
        ax1.annotate(
            f"Unsched {r['announcement_date'][:7]}",
            xy=(r["dt"], r["actual_repo"]),
            xytext=xytext,
            ha="center",
            fontsize=7.3,
            color="#922b21",
            arrowprops={"arrowstyle": "-", "color": "#b03a2e", "lw": 0.7, "alpha": 0.7},
        )

    strict_pos = df[(df["strict_pre_median_mpc"] == "true") & (df["surp"] > 0)]
    strict_neg = df[(df["strict_pre_median_mpc"] == "true") & (df["surp"] < 0)]
    ax1.scatter(strict_pos["dt"], strict_pos["actual_repo"], marker="^", s=55, color="#c0392b", zorder=6, label="Tightening Surprise (+)")
    ax1.scatter(strict_neg["dt"], strict_neg["actual_repo"], marker="v", s=55, color="#1e8449", zorder=6, label="Easing Surprise (-)")
    ax1.set_ylabel("Policy Repo Rate (%)")
    ax1.set_ylim(3.4, 7.25)
    ax1.grid(axis="y", alpha=0.25)
    ax1.legend(loc="upper right", frameon=True, fontsize=8, ncol=3)
    ax1.set_title("A. Official RBI Repo Rate Path and Audited MPC Surprises (2016-2026)", loc="left")

    # Bottom panel: signed surprise magnitude with non-overlapping label offsets
    ax2.axhline(0, color="#666666", lw=0.8)
    hold_mpc = df[(df["regime"] == "MPC") & (df["surp"] == 0)]
    ax2.scatter(hold_mpc["dt"], np.zeros(len(hold_mpc)), color="#999999", s=22, alpha=0.65, label="Zero Surprise (MPC)")
    label_pos_map = {
        "2016-10-04": (-45, -30.0),
        "2016-12-07": (-145, 29.8),
        "2017-02-08": (150, 29.8),
        "2018-06-06": (0, 30.0),
        "2018-10-05": (-140, -30.0),
        "2019-02-07": (95, -30.0),
        "2019-08-07": (45, -14.5),
        "2019-12-05": (-95, 30.0),
        "2020-03-27": (210, -30.0),
        "2020-08-06": (115, 30.0),
        "2022-06-08": (-185, 11.2),
        "2022-08-05": (115, 20.5),
        "2023-04-06": (0, -30.0),
        "2025-06-06": (0, -30.0),
        "2026-12-04": (-55, 30.0),
    }
    for _, r in df[df["surp"].notna() & (df["surp"] != 0)].iterrows():
        d_str = str(r["announcement_date"])
        s = float(r["surp"])
        is_strict = r["strict_pre_median_mpc"] == "true"
        col = "#c0392b" if s > 0 else "#1e8449"
        alpha = 0.95 if is_strict else 0.45
        ax2.vlines(r["dt"], 0, s, color=col, lw=2.0 if is_strict else 1.4, alpha=alpha)
        ax2.scatter(r["dt"], s, color=col, marker="o" if is_strict else "x", s=45, alpha=alpha, zorder=5)
        dx_days, y_txt = label_pos_map.get(d_str, (0, s + (4.5 if s > 0 else -5.5)))
        lbl = f"{d_str[:7]} ({int(s):+d})" + ("" if is_strict else "*")
        ax2.annotate(
            lbl,
            xy=(r["dt"], s),
            xytext=(r["dt"] + pd.Timedelta(days=dx_days), y_txt),
            ha="center",
            va="center",
            fontsize=7.0,
            color=col,
            arrowprops={"arrowstyle": "-", "color": col, "lw": 0.6, "alpha": 0.5} if abs(dx_days) > 10 else None,
        )

    ax2.set_ylabel("Surprise (bps)")
    ax2.set_ylim(-36, 36)
    ax2.set_yticks([-25, -10, 0, 10, 15, 25])
    ax2.grid(axis="y", alpha=0.25)
    ax2.xaxis.set_major_locator(mdates.YearLocator())
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax2.set_title("B. Survey-Measured Policy Surprises (* = unverified emergency 2020-03-27)", loc="left")

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "fig1_event_timeline.png")
    plt.close(fig)


def make_fig2_audit_and_surprises(events: pd.DataFrame) -> None:
    """Figure 2: Audit verification coverage across 67 meetings and discrete surprise distribution."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), gridspec_kw={"width_ratios": [1.25, 1.0]})

    # Panel A: Audit breakdown of all 67 announcements
    cats = [
        ("Baseline Pre-Poll Sample (MPC)", int(((events["regime"] == "MPC") & (events["audit_status"] == "verified_pre_median")).sum()), "#1f618d"),
        ("Verified Pre-Preview/Other (MPC)", int(((events["regime"] == "MPC") & (events["audit_status"] == "verified_pre_other")).sum()), "#5499c7"),
        ("Retrospective Recap Only (MPC)", int(((events["regime"] == "MPC") & (events["audit_status"] == "retrospective_only")).sum()), "#d4ac0d"),
        ("Source 403 / Unverified (MPC)", int(((events["regime"] == "MPC") & (events["audit_status"] == "unverified")).sum()), "#ca6f1e"),
        ("Missing Pre-Survey (Unscheduled MPC)", int(((events["regime"] == "MPC") & (events["audit_status"] == "missing")).sum()), "#922b21"),
        ("Pre-MPC Regime (Feb-Aug 2016, Suppl.)", int((events["regime"] == "pre_MPC").sum()), "#7f8c8d"),
    ]
    labels = [c[0] for c in cats][::-1]
    counts = [c[1] for c in cats][::-1]
    colors = [c[2] for c in cats][::-1]

    bars = ax1.barh(labels, counts, color=colors, height=0.62, edgecolor="#333333", linewidth=0.5)
    for bar, cnt in zip(bars, counts):
        ax1.text(cnt + 0.6, bar.get_y() + bar.get_height() / 2, str(cnt), va="center", fontsize=8.5, fontweight="bold")
    total_ev = len(events)
    ax1.set_xlim(0, max(counts) + 7)
    ax1.set_xlabel(f"Number of RBI Policy Announcements (Total n = {total_ev})")
    ax1.set_title(f"A. Audit Classification Across All {total_ev} Events", loc="left")
    ax1.grid(axis="x", alpha=0.25)

    # Panel B: Distribution of discrete surprise magnitudes inside strict_pre_median_mpc
    strict = events[events["strict_pre_median_mpc"] == "true"].copy()
    strict["surp"] = pd.to_numeric(strict["surprise_bps"]).astype(int)
    vals_order = [-25, -10, 0, 10, 15, 25]
    vc = strict["surp"].value_counts().to_dict()
    y_cnt = [vc.get(v, 0) for v in vals_order]
    x_pos = np.arange(len(vals_order))
    bar_cols = ["#1e8449" if v < 0 else ("#c0392b" if v > 0 else "#7f8c8d") for v in vals_order]

    bars2 = ax2.bar(x_pos, y_cnt, color=bar_cols, width=0.58, edgecolor="#333333", linewidth=0.5)
    for b, cnt in zip(bars2, y_cnt):
        ax2.text(b.get_x() + b.get_width() / 2, cnt + 0.5, str(cnt), ha="center", fontsize=8.5, fontweight="bold")
    n_strict_ev = len(strict)
    n_nonzero_ev = int((strict["surp"] != 0).sum())
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([f"{v:+d}" if v != 0 else "0" for v in vals_order])
    ax2.set_xlabel("Economist Poll Surprise (bps)")
    ax2.set_ylabel(f"Event Count (Main Poll Sample n = {n_strict_ev})")
    ax2.set_ylim(0, max(y_cnt) + 4)
    ax2.grid(axis="y", alpha=0.25)
    ax2.set_title(f"B. Surprise Distribution in Main Poll Sample ({n_nonzero_ev} Nonzero)", loc="left")

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "fig2_surprise_and_audit_coverage.png")
    plt.close(fig)


def make_fig3_abs_returns(ret_pri: pd.DataFrame, abs_sum: pd.DataFrame, non_event: pd.DataFrame) -> None:
    """Figure 3: Day 0 |return| across sectors for Surprises, Zero-Surprise Holds, and Non-Event Days."""
    fig, ax = plt.subplots(figsize=(10.5, 5.2))

    strict = ret_pri[(ret_pri["strict_pre_median_mpc"]) & (ret_pri["ret_0"].notna())].copy()
    d0 = abs_sum[(abs_sum["sample"] == "strict_mpc") & (abs_sum["outcome"] == "ret_0")].set_index("slug").loc[ALL_SLUGS]
    ne = non_event.set_index("slug").loc[ALL_SLUGS]

    x = np.arange(len(ALL_SLUGS))
    w = 0.25

    # Plot individual strip points behind bars for full event transparency
    rng = np.random.default_rng(20261207)
    for i, slug in enumerate(ALL_SLUGS):
        s_pts = strict[(strict["slug"] == slug) & strict["is_surprise_nonzero"]]["abs_ret_0"].to_numpy()
        h_pts = strict[(strict["slug"] == slug) & (~strict["is_surprise_nonzero"])]["abs_ret_0"].to_numpy()
        ax.scatter(
            np.full(len(s_pts), i - w) + rng.uniform(-0.05, 0.05, len(s_pts)),
            s_pts,
            s=14,
            color="#922b21",
            alpha=0.38,
            zorder=4,
        )
        ax.scatter(
            np.full(len(h_pts), i) + rng.uniform(-0.05, 0.05, len(h_pts)),
            h_pts,
            s=14,
            color="#1f618d",
            alpha=0.30,
            zorder=4,
        )

    n_u = int(d0["n_surprise"].iloc[0])
    n_e = int(d0["n_hold"].iloc[0])
    ax.bar(x - w, d0["mean_abs_surprise"], width=w, color="#c0392b", alpha=0.72, edgecolor="#333333", lw=0.6, label=f"Unexpected Decision (n={n_u}, Mean)")
    ax.bar(x, d0["mean_abs_hold"], width=w, color="#2980b9", alpha=0.72, edgecolor="#333333", lw=0.6, label=f"Expected Decision (n={n_e}, Mean)")
    ax.bar(x + w, ne["mean_abs_ret"], width=w, color="#95a5a6", alpha=0.80, edgecolor="#333333", lw=0.6, label=f"Non-Event Weekdays (n={int(ne['n_non_event_days'].iloc[0])}, Mean)")

    ax.set_xticks(x)
    ax.set_xticklabels([INDEX_LABELS[s].replace("Nifty ", "") for s in ALL_SLUGS], rotation=20, ha="right")
    ax.set_ylabel("Day 0 Absolute Return |ret_0| (%)")
    ax.set_ylim(0, 5.1)
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper left", frameon=True, fontsize=8.5, ncol=3)
    ax.set_title("Day 0 Absolute Returns: Unexpected vs. Expected Decisions and Non-Event Days", loc="left")

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "fig3_abs_returns_vs_hold_and_nonevent.png")
    plt.close(fig)


def make_fig4_sector_heatmap(ret_pri: pd.DataFrame) -> None:
    """Figure 4: Heatmap of individual Day 0 sector returns across all surprise & missing-poll events."""
    sub = ret_pri[
        ((ret_pri["strict_pre_median_mpc"]) & (ret_pri["is_surprise_nonzero"]))
        | ((ret_pri["regime"] == "MPC") & (ret_pri["audit_status"] == "missing"))
    ].copy()

    # Order: strict surprises sorted by signed surprise_bps ascending, then date; missing unscheduled at bottom
    meta = sub[sub["slug"] == "nifty_50"][["announcement_date", "surprise_bps", "audit_status", "rbi_ois_implied_surprise_bps"]].copy()
    meta["is_missing"] = meta["audit_status"] == "missing"
    meta = meta.sort_values(["is_missing", "surprise_bps", "announcement_date"])

    piv = sub.pivot(index="announcement_date", columns="slug", values="ret_0").loc[meta["announcement_date"], ALL_SLUGS]
    row_labels = []
    for _, r in meta.iterrows():
        if r["is_missing"]:
            ois_val = int(r["rbi_ois_implied_surprise_bps"])
            ois_str = f"{ois_val:+d}" if ois_val != 0 else "0"
            row_labels.append(f"{r['announcement_date']} [Unsched, OIS={ois_str}]")
        else:
            row_labels.append(f"{r['announcement_date']} ({int(r['surprise_bps']):+d} bps)")

    mat = piv.to_numpy(dtype=float)
    fig, ax = plt.subplots(figsize=(10.5, 6.4))
    im = ax.imshow(mat, cmap="RdYlGn", vmin=-3.5, vmax=3.5, aspect="auto")

    ax.set_xticks(np.arange(len(ALL_SLUGS)))
    ax.set_xticklabels([INDEX_LABELS[s].replace("Nifty ", "") for s in ALL_SLUGS], rotation=25, ha="right")
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels, fontsize=8.3)

    # Draw horizontal separator above the 2 missing-poll unscheduled rows
    n_strict = int((~meta["is_missing"]).sum())
    ax.axhline(n_strict - 0.5, color="#111111", lw=1.8)

    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            val = mat[i, j]
            txt_col = "#111111" if abs(val) < 2.2 else "#ffffff"
            ax.text(j, i, f"{val:+.2f}", ha="center", va="center", fontsize=7.6, color=txt_col, fontweight="normal")

    cbar = fig.colorbar(im, ax=ax, shrink=0.82, pad=0.02)
    cbar.set_label("Day 0 Return (%)")
    n_miss = int(meta["is_missing"].sum())
    ax.set_title(
        f"Day 0 Sector Returns (%) Across {n_strict} Poll Surprises and {n_miss} Unscheduled Missing-Poll Decisions",
        loc="left",
    )

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "fig4_sector_return_heatmap.png")
    plt.close(fig)


def _plot_hc3_scatter_panel(
    ax: plt.Axes,
    x: np.ndarray,
    y: np.ndarray,
    dates: list[str],
    title: str,
    xlabel: str,
    ylabel: str,
    rng_seed: int,
) -> None:
    rng = np.random.default_rng(rng_seed)
    zero_mask = x == 0
    jitter = np.where(zero_mask, rng.uniform(-1.1, 1.1, size=len(x)), 0.0)

    ax.axhline(0, color="#888888", lw=0.7)
    ax.axvline(0, color="#888888", lw=0.7)
    ax.scatter(x[zero_mask] + jitter[zero_mask], y[zero_mask], color="#7f8c8d", alpha=0.55, s=26, label="Zero Surprise")

    pos = x > 0
    neg = x < 0
    ax.scatter(x[pos], y[pos], color="#c0392b", s=42, zorder=5, label="Tightening (+)")
    ax.scatter(x[neg], y[neg], color="#1e8449", s=42, zorder=5, label="Easing (-)")

    # Label notable extreme/corner points cleanly without collision
    labeled_pts: list[tuple[float, float, str]] = []
    for xi, yi, d in sorted(zip(x, y, dates), key=lambda t: (t[0], t[1])):
        if (xi == 0 and abs(yi) > 2.2) or (xi != 0 and (abs(yi) > 0.95 or abs(xi) in (10, 15))):
            labeled_pts.append((xi, yi, d[:7]))
    last_xy: list[tuple[float, float]] = []
    for xi, yi, lbl in labeled_pts:
        dx, dy = 4, 3
        for px, py in last_xy:
            if abs(xi - px) < 6 and abs(yi - py) < 0.55:
                dy = -10
        last_xy.append((xi, yi))
        ha = "right" if xi > 18 else "left"
        dx_use = -5 if xi > 18 else dx
        ax.annotate(lbl, (xi, yi), xytext=(dx_use, dy), textcoords="offset points", ha=ha, fontsize=6.8, color="#222222")

    X = sm.add_constant(x / 25.0)
    fit = sm.OLS(y, X).fit(cov_type="HC3")
    x_grid = np.linspace(float(x.min()) - 2.0, float(x.max()) + 2.0, 100)
    Xg = sm.add_constant(x_grid / 25.0)
    yhat = fit.predict(Xg)
    cov = fit.cov_params()
    se_fit = np.sqrt(np.diag(Xg @ cov @ Xg.T))
    ax.plot(x_grid, yhat, color="#1f4e78", lw=1.8)
    ax.fill_between(x_grid, yhat - 1.96 * se_fit, yhat + 1.96 * se_fit, color="#1f4e78", alpha=0.14)

    beta25 = float(fit.params[1])
    p_val = float(fit.pvalues[1])
    ax.text(
        0.04,
        0.05,
        f"Slope/25bps: {beta25:+.2f} pp\nHC3 p = {p_val:.3f}, R² = {fit.rsquared:.3f}",
        transform=ax.transAxes,
        fontsize=8.0,
        bbox={"boxstyle": "round,pad=0.3", "facecolor": "#ffffff", "edgecolor": "#cccccc", "alpha": 0.9},
    )
    ax.set_title(title, loc="left", fontsize=9.8)
    ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    ax.grid(alpha=0.22)


def make_fig5_surprise_scatter(ret_pri: pd.DataFrame) -> None:
    """Figure 5: Signed surprise vs Day 0 return scatter with HC3 regression bands."""
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 4.3), sharey=True)

    strict = ret_pri[ret_pri["strict_pre_median_mpc"]].copy()
    n50 = strict[strict["slug"] == "nifty_50"]
    bnk = strict[strict["slug"] == "nifty_bank"]
    ois = ret_pri[ret_pri["rbi_ois_implied_surprise_bps"].notna() & (ret_pri["slug"] == "nifty_bank")].copy()

    _plot_hc3_scatter_panel(
        axes[0],
        n50["surprise_bps"].to_numpy(dtype=float),
        n50["ret_0"].to_numpy(dtype=float),
        n50["announcement_date"].tolist(),
        f"A. Nifty 50 (Economist Poll, n={len(n50)})",
        "Economist Poll Surprise (bps)",
        "Day 0 Return (%)",
        rng_seed=11,
    )
    _plot_hc3_scatter_panel(
        axes[1],
        bnk["surprise_bps"].to_numpy(dtype=float),
        bnk["ret_0"].to_numpy(dtype=float),
        bnk["announcement_date"].tolist(),
        f"B. Nifty Bank (Economist Poll, n={len(bnk)})",
        "Economist Poll Surprise (bps)",
        "",
        rng_seed=22,
    )
    _plot_hc3_scatter_panel(
        axes[2],
        ois["rbi_ois_implied_surprise_bps"].to_numpy(dtype=float),
        ois["ret_0"].to_numpy(dtype=float),
        ois["announcement_date"].tolist(),
        f"C. Nifty Bank (Market OIS Box III.2, n={len(ois)})",
        "Market-Implied OIS Surprise (bps)",
        "",
        rng_seed=33,
    )
    axes[0].legend(loc="upper left", fontsize=7.5, frameon=True)

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "fig5_surprise_scatter_hc3.png")
    plt.close(fig)


def make_fig6_persistence_and_robustness(ret_pri: pd.DataFrame, signed_sum: pd.DataFrame) -> None:
    """Figure 6: Event-time cumulative return paths and specification robustness forest plot."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.6), gridspec_kw={"width_ratios": [1.05, 1.15]})

    # Panel A: Nifty Bank cumulative profile Day -1 .. Day +5
    strict_bnk = ret_pri[(ret_pri["strict_pre_median_mpc"]) & (ret_pri["slug"] == "nifty_bank")].copy()
    horizons = [-1, 0, 1, 2, 3, 4, 5]
    # Note: compounded vs pre-announcement Day -1 close: Day -1 is ret_m1 (close[-1]/close[-2]-1),
    # Day 0..5 are ret_cum_0..5 relative to close[-1]
    cols_map = {-1: "ret_m1", 0: "ret_cum_0", 1: "ret_cum_1", 2: "ret_cum_2", 3: "ret_cum_3", 4: "ret_cum_4", 5: "ret_cum_5"}

    tight_df = strict_bnk[strict_bnk["surprise_bps"] > 0]
    ease_df = strict_bnk[strict_bnk["surprise_bps"] < 0]
    exp_df = strict_bnk[strict_bnk["surprise_bps"] == 0]
    n_t0, n_t5 = int(tight_df["ret_cum_0"].notna().sum()), int(tight_df["ret_cum_5"].notna().sum())
    n_e0, n_e5 = int(ease_df["ret_cum_0"].notna().sum()), int(ease_df["ret_cum_5"].notna().sum())
    n_x0 = int(exp_df["ret_cum_0"].notna().sum())
    tight_lbl = f"Tightening Surprises (n={n_t0}/{n_t5})" if n_t0 != n_t5 else f"Tightening Surprises (n={n_t0})"
    ease_lbl = f"Easing Surprises (n={n_e0}/{n_e5})" if n_e0 != n_e5 else f"Easing Surprises (n={n_e0})"

    groups = [
        (tight_lbl, tight_df, "#c0392b", "-o"),
        (ease_lbl, ease_df, "#1e8449", "-s"),
        (f"Expected Decisions (n={n_x0})", exp_df, "#2980b9", "--^"),
    ]
    for label, gdf, col, fmt in groups:
        means, ses = [], []
        for h in horizons:
            vals = gdf[cols_map[h]].dropna().to_numpy(dtype=float)
            means.append(float(np.mean(vals)))
            ses.append(float(np.std(vals, ddof=1) / np.sqrt(len(vals))))
        ax1.errorbar(horizons, means, yerr=ses, fmt=fmt, color=col, capsize=3, lw=1.6, ms=4.5, label=label)

    ax1.axhline(0, color="#666666", lw=0.7)
    ax1.axvline(0, color="#666666", ls=":", lw=0.9)
    ax1.set_xticks(horizons)
    ax1.set_xticklabels(["-1\n(1d)", "0\n(Ann)", "+1", "+2", "+3", "+4", "+5"])
    ax1.set_xlabel("Trading Sessions Relative to RBI Announcement")
    ax1.set_ylabel("Nifty Bank Mean Compounded Return ± 1 SE (%)")
    ax1.grid(alpha=0.25)
    ax1.legend(loc="upper left", fontsize=7.6, frameon=True)
    ax1.set_title("A. Nifty Bank Event-Time Return Profile (Main Poll Sample)", loc="left")

    # Panel B: Sensitivity forest plot (beta per 25 bps with HC3 95% CI) for Nifty 50 & Nifty Bank
    specs = [
        ("strict_mpc", "ret_0", "Baseline Pre-Poll Sample"),
        ("strict_mpc_verified_median_majority", "ret_0", "Verified Median/Maj. Only"),
        ("all_verified_pre_mpc", "ret_0", "All Verified Pre-Ann. Poll"),
        ("broad_mpc", "ret_0", "Broad Documented Poll"),
        ("broad_mpc_scheduled_only", "ret_0", "Broad Scheduled Poll Only"),
        ("strict_mpc_alt_expectations", "ret_0", "Alt. Expectation Poll"),
        ("strict_mpc_no_2020", "ret_0", "Excl. 2020 COVID Year"),
        ("strict_mpc_early_2016_2021", "ret_0", "Early Subperiod 2016-21"),
        ("strict_mpc_recent_2022_2026", "ret_0", "Recent Subperiod 2022-26"),
        ("strict_mpc_tri", "ret_0", "Total Return Index TRI"),
        ("rbi_ois_box_iii2_scheduled_only", "ret_0", "Market OIS Box III.2 Sched."),
        ("rbi_ois_box_iii2_all", "ret_0", "Market OIS Box III.2 All"),
        ("rbi_ois_bulletin_2023_mpc_scheduled_only", "ret_0", "Market OIS Bulletin Sched."),
        ("rbi_ois_bulletin_2023_mpc_all", "ret_0", "Market OIS Bulletin MPC All"),
    ]
    n50_rows, bnk_rows, lbls = [], [], []
    for sp, outc, base_lbl in specs[::-1]:
        r50 = signed_sum[(signed_sum["sample"] == sp) & (signed_sum["outcome"] == outc) & (signed_sum["slug"] == "nifty_50")].iloc[0]
        rb = signed_sum[(signed_sum["sample"] == sp) & (signed_sum["outcome"] == outc) & (signed_sum["slug"] == "nifty_bank")].iloc[0]
        n50_rows.append(r50)
        bnk_rows.append(rb)
        lbls.append(f"{base_lbl} (n={int(r50['n_total'])})")

    y_pos = np.arange(len(lbls))
    ax2.axvline(0, color="#666666", ls="--", lw=0.9)
    for idx, (r50, rb) in enumerate(zip(n50_rows, bnk_rows)):
        ax2.errorbar(
            r50["beta_per_25bps"],
            idx + 0.14,
            xerr=[[r50["beta_per_25bps"] - r50["hc3_ci_low"]], [r50["hc3_ci_high"] - r50["beta_per_25bps"]]],
            fmt="o",
            color="#1f618d",
            ms=4.5,
            capsize=2.5,
            lw=1.3,
            label="Nifty 50" if idx == 0 else "",
        )
        ax2.errorbar(
            rb["beta_per_25bps"],
            idx - 0.14,
            xerr=[[rb["beta_per_25bps"] - rb["hc3_ci_low"]], [rb["hc3_ci_high"] - rb["beta_per_25bps"]]],
            fmt="s",
            color="#c0392b",
            ms=4.5,
            capsize=2.5,
            lw=1.3,
            label="Nifty Bank" if idx == 0 else "",
        )
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(lbls, fontsize=7.8)
    ax2.set_xlabel("OLS Slope per +25 bps Surprise (pp, with 95% HC3 CI)")
    ax2.set_xlim(-3.9, 3.9)
    ax2.grid(axis="x", alpha=0.25)
    ax2.legend(loc="lower right", fontsize=8.0, frameon=True)
    ax2.set_title("B. Day 0 Return Slopes Across Sensitivity Checks", loc="left")

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "fig6_cumulative_persistence_and_robustness.png")
    plt.close(fig)


def generate_all_figures() -> list[Path]:
    """Build all six publication figures from verified datasets and tables."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    events = pd.read_csv(DATA_DIR / "audited_events.csv", dtype=str).fillna("")
    ret_pri = pd.read_csv(TABLES_DIR / "event_returns_pri.csv")
    abs_sum = pd.read_csv(TABLES_DIR / "rq1_rq3_abs_returns_summary.csv")
    signed_sum = pd.read_csv(TABLES_DIR / "rq2_rq3_signed_regression_summary.csv")
    non_event = pd.read_csv(TABLES_DIR / "non_event_weekday_benchmark.csv")

    make_fig1_event_timeline(events)
    make_fig2_audit_and_surprises(events)
    make_fig3_abs_returns(ret_pri, abs_sum, non_event)
    make_fig4_sector_heatmap(ret_pri)
    make_fig5_surprise_scatter(ret_pri)
    make_fig6_persistence_and_robustness(ret_pri, signed_sum)
    return sorted(FIGURES_DIR.glob("fig*.png"))


def main() -> None:
    paths = generate_all_figures()
    for p in paths:
        print(f"Generated: {p.relative_to(REPO_ROOT)} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
