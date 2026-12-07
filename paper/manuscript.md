# Repo-Rate Surprises and Indian Sectoral Equity Returns: A Verified Event Study Across the First Monetary Policy Committee Decade (2016–2026)

**Date:** December 7, 2026  
**Repository & Replication Package:** Complete source code, source-audit tables, test suite, and manifest checksums included in this repository (`src/`, `data/`, `tests/`, `results/`, `paper/`).

---

## Abstract

We examine whether unexpected policy repo-rate decisions by the Reserve Bank of India (RBI) move Indian broad-market and sectoral equity indices on announcement days and over the subsequent one to five trading sessions. Using an independently audited dataset of all 63 Monetary Policy Committee (MPC) announcements from October 2016 through December 2026 (plus four pre-MPC announcements in 2016 as supplementary context), we separate strictly verified pre-announcement economist poll medians ($n = 40$, including 14 nonzero surprises and 26 expected decisions) from qualitative previews, post-decision recaps, unverified sources, and unscheduled decisions without surveys, while analyzing Reserve Bank of India 2-month Overnight Indexed Swap (OIS) surprises ($n = 19$) strictly separately. Across official Nifty 50 and eight NSE sector price-return and total-return series, we find **no reliable evidence** that scheduled repo-rate surprises trigger larger absolute announcement-day equity moves or follow a systematic linear directional relationship. On Day 0 in our strict primary sample ($n = 40$), mean $|R_0|$ for Nifty 50 is 0.59% on surprise decisions versus 0.78% on expected decisions (difference $-0.19$ percentage points, 95% BCa bootstrap CI $[-0.61, +0.33]$, permutation $p = 0.494$), comparable to same-year non-event weekdays (0.66%, $n = 1,975$). OLS slopes per +25 bps tightening surprise using HC3 standard errors are near zero across all nine indices (Nifty 50: $+0.19\%$, 95% CI $[-0.44, +0.82]$, $p = 0.555$; Nifty Bank: $-0.00\%$, $[-0.59, +0.59]$, $p = 0.999$), with every Holm-Bonferroni adjusted sector $p$-value equal to $1.000$ across Day 0, $[0,+1]$, and $[0,+5]$ windows. An exploratory negative slope appears in the separate RBI OIS sample for Nifty Bank ($-1.26\%$ per +25 bps, $p = 0.170$) only when including the unscheduled May 2022 off-cycle hike ($-2.49\%$) and March 2020 emergency cut ($+1.81\%$). Overall, our verified evidence indicates that daily Indian equity moves around scheduled RBI announcements are dominated by non-rate policy communication, liquidity and regulatory announcements, and concurrent macro shocks rather than headline repo-rate forecast errors alone.

**Keywords:** Reserve Bank of India; Monetary Policy Committee; monetary policy surprises; Indian equities; NSE sector indices; event study; expectation audit; null result.

---

## 1. Introduction

How financial markets respond to unanticipated central bank interest rate decisions is a foundational question in monetary economics. In the United States, Bernanke and Kuttner (2005) famously documented using Federal funds futures (Kuttner, 2001) that an unanticipated 25-basis-point cut in the policy target raises broad equity indices by roughly 1%. In emerging markets with bank-dominated financial transmission and frequent accompanying liquidity and regulatory tools, however, equity responses to scheduled policy-rate surprises are often weaker, less uniform across sectors, or overshadowed by central bank guidance about the future policy path (Gürkaynak et al., 2005; Prabu et al., 2016, 2020; Gupta et al., 2024).

India offers a particularly informative decade-long natural laboratory. In October 2016, the Reserve Bank of India (RBI) transitioned from Governor-led policy statements to a six-member Monetary Policy Committee (MPC) operating under an explicit flexible inflation-targeting framework. Between October 4, 2016, and December 4, 2026, the MPC held 63 policy-rate announcements spanning an easing cycle, demonetisation, an oil-and-currency stress episode in 2018, the COVID-19 emergency cuts of 2020, the sharp 2022–2023 tightening cycle including an unscheduled off-cycle hike, the 2025 easing cycle, and renewed tightening in late 2026.

Yet empirical work in this setting faces two recurring methodological pitfalls:

1. **Expectation vintage and survivorship bias.** Financial calendars and post-decision news articles frequently revise consensus estimates, replace formal pre-announcement economist poll medians with modal expectations, or describe decisions as "widely expected" retrospectively. Mixing unverified or post-announcement summaries with genuine pre-decision forecasts contaminates surprise measurement.
2. **Incomplete free equity feeds.** Third-party retail aggregators such as Yahoo Finance omit multiple official NSE sector index trading sessions and exhibit closing-value rounding differences relative to exchange records.

We address both gaps directly and evaluate three pre-specified research questions across India's full MPC decade:

- **RQ1 (Return Magnitude):** Do unexpected RBI repo-rate decisions coincide with larger absolute announcement-day equity returns than expected ("zero-surprise") decisions?
- **RQ2 (Directional Relationship):** How do signed repo-rate surprises (in basis points) relate to announcement-day returns across Nifty 50 and eight NSE sector indices?
- **RQ3 (Persistence & Drift):** Do any observed reactions persist, amplify, or mean-revert over the following one-day ($[0, +1]$) and five-day ($[0, +5]$) trading windows?

Rather than claiming novel econometric theory, the contribution of this paper is a **fully audited, timestamp-verified, 100%-reproducible benchmark dataset and transparent sector-level replication** covering the entire first MPC decade (2016–2026). To guard against post-hoc specification search, we pre-specified the methodology (`METHODOLOGY.md`) and completed the expectation-source audit (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/exclusions.csv`) **before** computing or inspecting equity returns.

The empirical findings are cleanly null on all headline tests and highly consistent across sensitivity checks. In our strict pre-poll median MPC sample ($n = 40$, containing 14 scheduled surprises), surprise decisions do not exhibit larger Day 0 absolute returns than expected holds, linear signed regression slopes per +25 bps are statistically indistinguishable from zero across every index, and all multiplicity-adjusted sector $p$-values equal $1.000$ (or $\ge 0.504$ in market-relative specifications). Consistent with RBI staff research using intraday OIS decomposition (Gupta et al., 2024), daily equity returns on Indian announcement days appear shaped more by forward-looking policy guidance, liquidity measures, and macro news than by discrete headline repo-rate forecast errors.

---

## 2. Related Literature

Event studies of monetary policy surprises typically separate anticipated policy changes—already embedded in asset prices prior to the announcement—from unanticipated policy innovations. Kuttner (2001) pioneered market-based surprise extraction using Federal funds futures, and Bernanke and Kuttner (2005) showed that US equity indices drop sharply in response to surprise Federal funds tightenings, primarily through changes in expected excess returns (risk premia) and future cash-flow expectations rather than real risk-free rates alone. Extending this framework, Gürkaynak, Sack, and Swanson (2005) demonstrated that a single current-rate surprise factor ("target factor") cannot adequately summarize Federal Open Market Committee announcements; instead, a second factor reflecting central bank statements about future policy trajectory ("path factor") accounts for most of the variation in longer-term interest rates and asset prices.

In the Indian context, early pre-MPC evidence yielded nuanced or weak headline equity responses. Studying 2004–2014 via event studies and identification through heteroscedasticity, Prabu, Bhattacharyya, and Ray (2016) found that Indian stock indices decline slightly on tightening shocks, but point estimates are statistically insignificant overall and only weakly visible in banking stocks—a result the authors attributed to dominance of the bank lending channel and a relatively muted asset-price channel. Extending their heteroscedasticity-based identification to disaggregated sectors and US spillovers, Prabu, Bhattacharyya, and Ray (2020) documented sectoral heterogeneity—showing stronger sensitivity in banking/financial services and realty than in IT, pharmaceuticals, FMCG, or metals—while noting that the overall aggregate link in India remains "nebulous."

Measuring policy expectations in India requires care because the country lacks an exchange-traded repo futures curve analogous to US Federal funds futures. Lloyd (2018) evaluated Overnight Indexed Swap (OIS) contracts across advanced economies and established conditions under which OIS excess returns capture short-horizon policy expectations cleanly. Building on Lloyd (2018), Reserve Bank of India (2023) (*Annual Report 2022–23*, Box III.2) derived realized excess returns from 2-month OIS contracts around 19 Indian policy announcements between March 2020 and February 2023, highlighting unexpected shocks during the COVID-19 emergency cut of March 27, 2020 ($-75\text{ bps}$ cut vs. $-50\text{ bps}$ market expectation) and the off-cycle hike of May 4, 2022 ($+40\text{ bps}$). Most recently, Gupta, Pawar, Kumar, Borad, and Seet (2024) (RBI Working Paper No. 03/2024) decomposed OIS changes on RBI announcement days into target and path factors and concluded that daily and intraday BSE Sensex returns respond primarily to the **path factor** (expectations of future policy), whereas target rate surprises mainly affect equity volatility rather than return direction, alongside confounding regulatory and developmental announcements on policy days.

Our work complements Prabu et al. (2016, 2020) and Gupta et al. (2024) by: (i) covering the complete post-2016 MPC era through December 2026 (`63` MPC decisions); (ii) assembling and auditing a transparent, strictly pre-announcement economist survey expectation dataset alongside official RBI Box III.2 OIS figures without pooling the two measures; and (iii) testing broad-market and eight official NSE sector indices under uniform bootstrap, permutation, HC3, and Holm-Bonferroni controls.

---

## 3. Data and Expectation Audit

### 3.1 Official RBI Policy Calendar and Release Timestamps

We began from the preliminary event logs supplied in the repository (`data/rbi_rate_expectations_2016_2026.csv`, 67 announcements; `data/rbi_alternative_expectations.csv`, 3 alternative forecasts) and audited every policy decision directly against official RBI Press Releases (`BS_PressReleaseDisplay.aspx`) and uploaded RBI PDF documents (`rbidocs.rbi.org.in`). To verify calendar completeness, we scraped RBI press release monthly archives across all 123 calendar months from October 2016 through December 2026. Zero omitted MPC repo-rate resolutions were found.

Every single announcement date, previous repo rate, post-decision repo rate, and change in basis points across all 67 rows matched the official RBI Monetary Policy Resolution (and pre-MPC policy statements) with zero discrepancies. Because Day 0 trading-session alignment depends on whether announcements occur before the National Stock Exchange (NSE) equity close at `15:30 IST`, we verified announcement timestamps across four institutional regimes:
- **Pre-MPC era (`2016-02-02` to `2016-08-09`, $n = 4$):** Morning statements at ~`10:30–11:28 IST` (verified via RBI statement PDF creation timestamps; `2016-06-07` Statement released morning `11:00 IST`, with PDF re-uploaded the next day).
- **Early MPC era (`2016-10-04` to `2018-12-05`, $n = 14$):** Explicitly announced at `14:30 IST` in pre-meeting RBI notices (`1` hour prior to NSE close).
- **Mid MPC era (`2019-02-07` to `2020-02-06`, $n = 7$):** Explicitly announced at `11:45 IST` in RBI notices.
- **Pandemic & Recent MPC era (`2020-03-27` to `2026-12-04`, $n = 42$):** Governor's MPC statement delivered at `10:00 IST` (`5.5` hours before close), except the off-cycle May 4, 2022 announcement, which was delivered at `14:00 IST` (with the official PDF uploaded at `15:33 IST`; we test an explicit `15:33 IST` after-close sensitivity shift).

All 67 announcements occurred on active NSE trading days before `15:30 IST`, yielding zero calendar-shifted Day 0 dates under baseline rules (`n_shifted_day0_events = 0`).

### 3.2 Pre-Announcement Economist Survey Verification

Following `SOURCES.md`, each expectation entry underwent independent verification (access date December 7, 2026) and was assigned strictly to one of five pre-specified audit statuses:

1. **`verified_pre_median` (Primary Strict Sample):** Accessible HTTP `200` pre-announcement Reuters or Moneycontrol economist poll published strictly prior to the announcement timestamp (`poll_publication_datetime_ist < announcement_datetime_ist`), written in pre-decision tense, reporting an explicit median or an exact numerical majority/distribution permitting exact median derivation (without assuming a minority mode equals the median).
2. **`verified_pre_other`:** Accessible HTTP `200` pre-announcement article published prior to the announcement lacking an explicit numeric median/majority count (e.g., qualitative economist previews, single-bank research notes such as the January 14, 2020 SBI *Ecowrap* note, or earlier out-of-cycle polls).
3. **`retrospective_only`:** Articles published at or after the RBI announcement, or liveblogs rewritten post-announcement (identified cleanly during timestamp/text inspection on nine MPC hold announcements).
4. **`unverified`:** Original URL blocked/inaccessible (HTTP `403`) with no accessible open pre-announcement mirror recovered ($2$ MPC events: `2020-03-27` emergency cut and `2020-12-04` hold; plus `2016-04-05` pre-MPC).
5. **`missing`:** Unscheduled or off-cycle meetings for which no pre-meeting economist survey exists ($2$ MPC events: `2020-05-22` advance cut and `2022-05-04` off-cycle hike).

Notice an important methodological refinement uncovered by our audit on `2022-08-05`: the retrieved August 2, 2022 *Economic Times* Reuters poll of $63$ economists reports the complete histogram—$14$ forecasting $+25\text{ bps}$ ($5.15\%$), $20$ forecasting $+35\text{ bps}$ ($5.25\%$), $3$ forecasting $+40\text{ bps}$ ($5.30\%$), and $26$ forecasting $+50\text{ bps}$ ($5.40\%$). While the modal group ($26/63$) expected $5.40\%$, the 32nd sorted observation falls squarely at **$5.25\%$**, confirming the exact derived survey median of $+35\text{ bps}$ ($5.25\%$) and yielding a primary surprise of $+15\text{ bps}$ against the actual $5.40\%$ decision (while `data/rbi_alternative_expectations.csv` preserves the $5.40\%$ modal forecast for sensitivity testing).

Table 1 summarizes the full audit breakdown across all 67 announcements, and Figure 1 displays the policy rate path and surprise timeline alongside audit coverage in Figure 2.

| Sample / Category | Announcements | Nonzero Surprises | Zero Surprises | Missing / N/A |
|---|---:|---:|---:|---:|
| **All Audited Events (`2016-02` to `2026-12`)** | **67** | **15** | **50** | **2** |
| Pre-MPC Supplementary Regime (`2016-02` to `2016-08`) | 4 | 0 | 4 | 0 |
| **MPC Era (`2016-10` to `2026-12`) Total** | **63** | **15** | **46** | **2** |
| — `verified_pre_median` (**Strict Primary MPC**) | **40** | **14** | **26** | **0** |
| — `verified_pre_other` (Pre-announcement previews / non-median) | 10 | 0 | 10 | 0 |
| — `all_verified_pre_mpc` (Combined verified pre-decision) | 50 | 14 | 36 | 0 |
| — `retrospective_only` (Post-announcement recap / live rewrite) | 9 | 0 | 9 | 0 |
| — `unverified` (`403` blocked; incl. emergency `2020-03-27`) | 2 | 1 | 1 | 0 |
| — `broad_documented_mpc` (All non-missing MPC rows) | 61 | 15 | 46 | 0 |
| — `missing` (Unscheduled `2020-05-22`, `2022-05-04`) | 2 | — | — | 2 |
| **Separate OIS Series (`RBI Box III.2`, `2020-03` to `2023-02`)** | **19** | **16** | **3** | **0** |

*Table 1. Classification of all 67 audited RBI policy announcements (`data/audited_events.csv` and `data/exclusions.csv`).*

![Official RBI Repo Rate Path and Audited Surprises](../results/figures/fig1_event_timeline.png)  
*Figure 1. Official RBI Policy Repo Rate trajectory (Panel A) and survey-measured monetary policy surprises in basis points (Panel B) from February 2016 through December 2026. All 14 strict scheduled surprises are marked.*

![Audit Classification and Surprise Distribution](../results/figures/fig2_surprise_and_audit_coverage.png)  
*Figure 2. Audit status distribution across all 67 RBI announcements (Panel A) and discrete surprise distribution within the strict pre-poll median MPC sample ($n = 40$, Panel B).*

### 3.3 Official NSE Index Data vs. Yahoo Finance Cross-Check

Rather than relying on incomplete third-party scrapes, we retrieved daily closing levels directly from NSE Indices Limited (`niftyindices.com`) for **Nifty 50** (broad market benchmark), **seven core sector indices** (Nifty Bank, Nifty IT, Nifty Auto, Nifty Pharma, Nifty Realty, Nifty FMCG, Nifty Metal), and **Nifty PSU Bank** (included as a supplementary public-sector banking sensitivity index because state-owned banks hold distinct sovereign bond portfolios), covering both **Price Return (PRI)** and **Total Return (TRI)** variants from July 1, 2015 through December 4, 2026 (`2,832` trading sessions each). Every one of the 18 series contains exact date parity with zero missing trading days relative to Nifty 50.

Because `niftyindices.com` Terms of Use prohibit unauthorized redistribution of raw index histories, raw CSVs (`data/raw_indices/`) are excluded from Git tracking via `.gitignore`, while the deterministic retrieval script (`src/download_indices.py`) and complete SHA-256 manifests (`data/index_manifest.csv`, `data/index_manifest.json`) are committed for full verification. Cross-validation against Yahoo Finance (`data/yfinance_crosscheck.csv`) confirms `corr = 1.0000` on overlapping dates while documenting why official exchange data were required: Yahoo Finance omits `14` to `30` valid NSE trading sessions per index (e.g., `17` days for `^NSEI`, `29` days for Auto/Realty/Metal/PSU Bank, `30` days for `^CNXFMCG`) and diverges by up to `0.203%` on individual sector closes.

Note one exact sample boundary: official NSE index data currently end on Friday, **December 4, 2026**. Consequently, the December 4, 2026 tightening surprise ($+25\text{ bps}$) contributes valid Day $-1$ (`2026-12-03`) and Day $0$ (`2026-12-04`) observations ($n = 40$), while its post-event cumulative windows ($[0,+1]$ and $[0,+5]$) are right-censored ($n = 39$).

---

## 4. Methodology

Our statistical design was frozen in `METHODOLOGY.md` before any equity returns were calculated.

### 4.1 Surprise Definition and Event Windows

Using `Decimal` arithmetic to avoid floating-point rounding drift, we define the signed policy rate surprise for meeting $t$ in basis points as:

$$\text{Surprise}_t = 100 \times \left(r_t^{\text{actual}} - r_t^{\text{expected}}\right)$$

where positive values indicate tighter-than-expected policy (unexpected hikes or smaller-than-expected cuts) and negative values indicate easier-than-expected policy. Expected decisions satisfy $\text{Surprise}_t = 0$.

For each index $i$, let $t_0$ denote Day 0—the first NSE trading session on or after the RBI announcement in which trading could reflect the news (same session if released before `15:30 IST`, otherwise the next session). Simple daily and multi-day compounded returns (expressed in percent, without forward-filling any missing observations) are:

$$R_{i, -1} = 100 \times \left(\frac{P_{i, t_0-1}}{P_{i, t_0-2}} - 1\right), \qquad R_{i, [0, +k]} = 100 \times \left(\frac{P_{i, t_0+k}}{P_{i, t_0-1}} - 1\right) \quad \text{for } k \in \{0, 1, 5\}$$

In addition to raw sector returns $R_{i, [0, +k]}$, we construct two benchmark-adjusted measures for each sector $i$:
1. **Market-relative returns:** $R_{i, [0, +k]}^{\text{rel}} = R_{i, [0, +k]} - R_{\text{Nifty50}, [0, +k]}$, which net out contemporaneous broad-market movements. We intentionally term these *market-relative* rather than causal abnormal returns.
2. **Pre-event market-model residuals (Day 0 sensitivity):** For each announcement, we estimate OLS $\hat{\alpha}_{i,t}, \hat{\beta}_{i,t}$ using daily returns strictly over pre-event trading sessions $[t_0 - 120, t_0 - 21]$ (requiring $\ge 60$ valid observations; all 63 MPC events had the full 100 estimation sessions) and compute $\text{AR}_{i, 0} = R_{i, 0} - (\hat{\alpha}_{i,t} + \hat{\beta}_{i,t} R_{\text{Nifty50}, 0})$.

We also checked for overlapping $[0, +5]$ event windows across all announcements; zero consecutive MPC announcements occurred within five trading sessions of each other (`overlapping_window_events = 0`). As an unconditional benchmark, we extract returns across all $1,975$ non-event weekdays in MPC calendar years (`2016–2026`) excluding $[-5, +5]$ trading sessions around every RBI announcement.

### 4.2 Statistical Inference

- **Absolute Return Comparison (RQ1 & RQ3):** Comparing $|R_{i, [0,+k]}|$ on nonzero surprises versus zero-surprise holds, we report group means, medians, standard deviations, interquartile ranges (IQR), mean differences, **10,000-draw event-level percentile and bias-corrected accelerated (BCa) 95% bootstrap confidence intervals** (Efron and Tibshirani, 1993), **two-sided Monte Carlo permutation $p$-values** (10,000 permutations), and two-sided Mann-Whitney $U$ $p$-values. All stochastic procedures use fixed seed `20261207`.
- **Signed Linear Sensitivity (RQ2 & RQ3):** We estimate ordinary least squares regressions:
  $$R_{i, [0, +k]} = \gamma_0 + \gamma_1 \left(\frac{\text{Surprise}_t}{25}\right) + \varepsilon_{i,t}$$
  reporting $\hat{\gamma}_1$ as the **estimated return change (percentage points) per $+25\text{ bps}$ tightening surprise**, using MacKinnon and White (1985) **HC3 heteroskedasticity-robust standard errors** and 95% confidence intervals (essential when only 14 nonzero surprises sit against 26 zero points). We also compute Spearman rank correlations and single-group bootstrap CIs separately for tightening ($n = 7$) and easing ($n = 7$) surprises.
- **Multiplicity Control:** Because Nifty 50 is the single primary broad-market index and the seven core sector indices (`Bank`, `IT`, `Auto`, `Pharma`, `Realty`, `FMCG`, `Metal`) form a parallel sectoral family, we apply the **Holm-Bonferroni step-down procedure** (Holm, 1979) across the seven core sectors within each outcome family (`p_holm_core7`), and also verify adjustment across all eight sector indices including PSU Bank (`p_holm_sec8`). Multi-day $[0,+1]$ and $[0,+5]$ horizons are explicitly treated as exploratory.

---

## 5. Results

### 5.1 Do Policy Rate Surprises Trigger Larger Announcement-Day Moves? (RQ1)

Table 2 and Figure 3 present Day 0 absolute return magnitudes ($|R_0|$) in our strict pre-poll median MPC sample ($n = 40$: $14$ surprises vs. $26$ zero-surprise decisions), alongside the same-year non-event weekday benchmark ($n = 1,975$).

| Index | Surprise Mean (Med.) [$n=14$] | Hold Mean (Med.) [$n=26$] | Non-Event Mean (Med.) [$n=1975$] | Diff ($S - H$) | BCa 95% CI | Perm $p$ | Holm $p$ (7 Sectors) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Nifty 50** (Market) | 0.59% (0.36%) | 0.78% (0.60%) | 0.66% (0.50%) | $-0.19\%$ | $[-0.61, +0.33]$ | 0.494 | — |
| **Nifty Bank** | 0.71% (0.53%) | 0.95% (0.54%) | 0.87% (0.61%) | $-0.24\%$ | $[-0.92, +0.18]$ | 0.518 | 1.000 |
| **Nifty IT** | 0.81% (0.69%) | 1.05% (0.82%) | 0.93% (0.67%) | $-0.24\%$ | $[-0.65, +0.16]$ | 0.327 | 1.000 |
| **Nifty Auto** | 1.08% (0.79%) | 1.07% (0.76%) | 0.94% (0.68%) | $+0.02\%$ | $[-0.76, +0.61]$ | 0.971 | 1.000 |
| **Nifty Pharma** | 0.81% (0.77%) | 0.83% (0.70%) | 0.85% (0.63%) | $-0.02\%$ | $[-0.38, +0.40]$ | 0.935 | 1.000 |
| **Nifty Realty** | 1.37% (1.15%) | 1.40% (1.15%) | 1.33% (1.02%) | $-0.03\%$ | $[-0.85, +0.83]$ | 0.951 | 1.000 |
| **Nifty FMCG** | 0.74% (0.66%) | 0.79% (0.60%) | 0.70% (0.54%) | $-0.04\%$ | $[-0.39, +0.45]$ | 0.845 | 1.000 |
| **Nifty Metal** | 1.22% (0.99%) | 1.32% (1.18%) | 1.25% (0.92%) | $-0.10\%$ | $[-0.71, +0.58]$ | 0.763 | 1.000 |
| *Nifty PSU Bank (Suppl.)* | 1.46% (1.16%) | 1.51% (1.15%) | 1.42% (1.03%) | $-0.04\%$ | $[-0.85, +0.78]$ | 0.923 | — |

*Table 2. Day 0 absolute return magnitudes ($|R_0|$) across strict MPC surprises ($n=14$), zero-surprise holds ($n=26$), and matched non-event weekdays ($n=1,975$). Two-sided permutation $p$-values and BCa bootstrap confidence intervals use 10,000 draws (`seed = 20261207`).*

Across every index, repo-rate surprises do **not** generate larger absolute daily equity moves than expected policy decisions. On Nifty 50, mean $|R_0|$ is 0.59% on surprise days compared with 0.78% on expected days (BCa 95% CI $[-0.61, +0.33]$, permutation $p = 0.494$, Mann-Whitney $p = 0.523$). The pattern is virtually identical in Nifty Bank ($0.71\%$ vs. $0.95\%$, $p = 0.518$, Holm $p = 1.000$) and across all seven core sectors plus PSU Bank, where every unadjusted permutation $p$-value lies between $0.327$ and $0.971$ and every Holm-Bonferroni adjusted $p$-value equals $1.000$. Even compared against ordinary non-event trading days (`Nifty 50` mean $|R| = 0.66\%$, `Nifty Bank` $= 0.87\%$), surprise announcement days exhibit completely typical daily return magnitudes.

Inspection of individual events explains why expected-rate announcements frequently move markets as much as or more than repo-rate surprises. Several large Day 0 moves occurred on zero-surprise repo holds that coincided with major macro news, policy stance shifts, or liquidity updates—for example, `2026-04-08` (Nifty 50 $+3.78\%$, Nifty Bank $+5.67\%$ on an expected hold), `2024-06-07` ($+2.05\%$, during immediate post-election week), `2021-12-08` ($+1.71\%$), `2022-09-30` ($+1.64\%$, $+50\text{ bps}$ as expected), and `2019-06-06` ($-1.48\%$, $-25\text{ bps}$ cut accompanied by stance shift to accommodative).

![Absolute Return Magnitudes Across Indices](../results/figures/fig3_abs_returns_vs_hold_and_nonevent.png)  
*Figure 3. Announcement-day absolute returns ($|R_0|$) across Nifty 50 and eight sector indices comparing strict surprises ($n=14$), zero-surprise holds ($n=26$), and matched non-event weekdays ($n=1,975$), with individual event points overlaid.*

### 5.2 Individual Surprises and Directional Sensitivity (RQ2)

To avoid averaging away genuine economic behavior inside summary statistics, Table 3 and Figure 4 report all 14 strictly audited scheduled surprises individually, alongside the two missing-survey unscheduled announcements (`2020-05-22` and `2022-05-04`) labeled with their separate RBI Box III.2 OIS shocks.

| Date | Prev $\rightarrow$ Act (%) | Exp (%) | Surp (bps) | Poll Sample ($N$) | Nifty 50 $R_0$ | Bank $R_0$ | Realty $R_0$ | Nifty 50 $R_{[0,+5]}$ | Bank $R_{[0,+5]}$ | OIS Surp |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| `2016-10-04` | 6.50 $\rightarrow$ 6.25 | 6.50 | $-25$ | 44 analysts | $+0.36\%$ | $+0.43\%$ | $+0.38\%$ | $-1.89\%$ | $-3.24\%$ | — |
| `2018-10-05` | 6.50 $\rightarrow$ 6.50 | 6.75 | $-25$ | 64 economists | $-2.67\%$ | $-1.51\%$ | $-2.73\%$ | $-1.20\%$ | $+2.32\%$ | — |
| `2019-02-07` | 6.50 $\rightarrow$ 6.25 | 6.50 | $-25$ | 65 economists | $+0.06\%$ | $-0.06\%$ | $-0.07\%$ | $-2.86\%$ | $-1.58\%$ | — |
| `2023-04-06` | 6.50 $\rightarrow$ 6.50 | 6.75 | $-25$ | 62 economists | $+0.24\%$ | $+0.10\%$ | $+2.84\%$ | $+0.85\%$ | $+3.08\%$ | — |
| `2025-06-06` | 6.00 $\rightarrow$ 5.50 | 5.75 | $-25$ | 61 economists | $+1.02\%$ | $+1.47\%$ | $+4.68\%$ | $-0.13\%$ | $-0.42\%$ | — |
| `2019-08-07` | 5.75 $\rightarrow$ 5.40 | 5.50 | $-10$ | 66 economists | $-0.85\%$ | $-1.14\%$ | $-1.43\%$ | $+0.91\%$ | $+0.70\%$ | — |
| `2022-06-08` | 4.40 $\rightarrow$ 4.90 | 4.80 | $+10$ | 15 (MC poll) | $-0.37\%$ | $-0.14\%$ | $+1.89\%$ | $-4.41\%$ | $-4.73\%$ | $-2$ bps |
| `2022-08-05` | 4.90 $\rightarrow$ 5.40 | 5.25 | $+15$ | 63 economists | $+0.09\%$ | $+0.44\%$ | $+0.31\%$ | $+2.55\%$ | $+3.93\%$ | $+1$ bps |
| `2016-12-07` | 6.25 $\rightarrow$ 6.25 | 6.00 | $+25$ | ~60 economists | $-0.50\%$ | $-1.01\%$ | $-1.20\%$ | $+0.48\%$ | $-0.43\%$ | — |
| `2017-02-08` | 6.25 $\rightarrow$ 6.25 | 6.00 | $+25$ | 46 participants | $+0.01\%$ | $-0.40\%$ | $+0.75\%$ | $-0.50\%$ | $-0.80\%$ | — |
| `2018-06-06` | 6.00 $\rightarrow$ 6.25 | 6.00 | $+25$ | 56 economists | $+0.86\%$ | $+0.44\%$ | $+1.51\%$ | $+2.49\%$ | $+1.49\%$ | — |
| `2019-12-05` | 5.15 $\rightarrow$ 5.15 | 4.90 | $+25$ | >70 economists | $-0.21\%$ | $-0.83\%$ | $+0.18\%$ | $-0.59\%$ | $-0.98\%$ | — |
| `2020-08-06` | 4.00 $\rightarrow$ 4.00 | 3.75 | $+25$ | Reuters (~2/3 cut) | $+0.89\%$ | $+0.62\%$ | $+1.09\%$ | $+1.79\%$ | $+3.19\%$ | $+7$ bps |
| `2026-12-04` | 5.50 $\rightarrow$ 6.00 | 5.75 | $+25$ | 61 economists | $+0.20\%$ | $+1.33\%$ | $+0.10\%$ | *censored* | *censored* | — |
| *Unscheduled Missing-Poll Reference:* | | | | | | | | | | |
| `2020-05-22` | 4.40 $\rightarrow$ 4.00 | — | *missing* | — | $-0.74\%$ | $-2.57\%$ | $-1.18\%$ | $+7.91\%$ | $+12.54\%$ | $0$ bps |
| `2022-05-04` | 4.00 $\rightarrow$ 4.40 | — | *missing* | — | $-2.29\%$ | $-2.49\%$ | $-3.27\%$ | $-5.28\%$ | $-4.07\%$ | $+40$ bps |

*Table 3. Event-by-event outcomes across all 14 strict scheduled surprises and the 2 unscheduled announcements lacking pre-meeting surveys (`results/tables/individual_surprise_events.csv`). `2026-12-04` post-event cumulative windows are right-censored at dataset end (`2026-12-04`).*

![Heatmap of Day 0 Sector Returns](../results/figures/fig4_sector_return_heatmap.png)  
*Figure 4. Day 0 returns (%) across Nifty 50 and eight sector indices for all 14 strict scheduled surprises sorted by signed surprise (top) and the two unscheduled missing-poll events with RBI OIS surprises noted (bottom).*

Table 3 and Figure 4 reveal striking heterogeneity across individual surprises. For instance, `2025-06-06` ($-25\text{ bps}$ unexpected jumbo 50-bp cut alongside CRR easing) saw textbook positive responses (Nifty 50 $+1.02\%$, Bank $+1.47\%$, Realty $+4.68\%$). Yet `2018-10-05` (an equally large $-25\text{ bps}$ easing surprise when the MPC unexpectedly held amid rupee and crude-oil turmoil) coincided with a broad equity selloff (Nifty 50 $-2.67\%$, Bank $-1.51\%$, Auto $-3.17\%$, PSU Bank $-4.38\%$, following a $-2.39\%$ Day $-1$ drop in Nifty 50). Similarly, several $+25\text{ bps}$ tightening surprises (`2016-12-07`, `2019-12-05`) saw modest negative Bank moves ($-1.01\%$, $-0.83\%$), whereas `2018-06-06` ($+0.86\%$ Nifty 50, $+0.44\%$ Bank), `2020-08-06` ($+0.89\%$ Nifty 50, $+0.62\%$ Bank), and `2026-12-04` ($+1.33\%$ Bank) posted gains.

Formal regression tests reflect this dispersion directly (Table 4 and Figure 5). Neither raw Day 0 returns, market-relative sector returns, nor pre-event market-model abnormal returns show any statistically significant slope across the strict MPC sample.

| Index | Raw $\hat{\gamma}_1$ / +25 bps | HC3 95% CI | HC3 $p$ | Holm $p$ | $R^2$ | Market-Rel. $\hat{\gamma}_1^{\text{rel}}$ | Mkt-Model $\hat{\gamma}_1^{\text{mm}}$ | Mkt-Model $p$ (Holm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Nifty 50** | $+0.19\%$ | $[-0.44, +0.82]$ | 0.555 | — | 0.010 | — | — | — |
| **Nifty Bank** | $-0.00\%$ | $[-0.59, +0.59]$ | 0.999 | 1.000 | 0.000 | $-0.19\%$ | $-0.19\%$ | 0.325 (1.000) |
| **Nifty IT** | $+0.31\%$ | $[-0.23, +0.84]$ | 0.259 | 1.000 | 0.020 | $+0.12\%$ | $+0.27\%$ | 0.384 (1.000) |
| **Nifty Auto** | $-0.03\%$ | $[-0.95, +0.89]$ | 0.950 | 1.000 | 0.000 | $-0.22\%$ | $-0.20\%$ | 0.470 (1.000) |
| **Nifty Pharma** | $-0.30\%$ | $[-0.96, +0.35]$ | 0.363 | 1.000 | 0.027 | $-0.49\%$ | $-0.51\%$ | 0.072 (0.504) |
| **Nifty Realty** | $-0.19\%$ | $[-1.40, +1.03]$ | 0.763 | 1.000 | 0.003 | $-0.38\%$ | $-0.40\%$ | 0.288 (1.000) |
| **Nifty FMCG** | $+0.35\%$ | $[-0.29, +0.98]$ | 0.286 | 1.000 | 0.035 | $+0.16\%$ | $+0.16\%$ | 0.316 (1.000) |
| **Nifty Metal** | $+0.17\%$ | $[-0.89, +1.23]$ | 0.754 | 1.000 | 0.003 | $-0.02\%$ | $-0.14\%$ | 0.565 (1.000) |
| *Nifty PSU Bank* | $+0.31\%$ | $[-0.93, +1.55]$ | 0.628 | — | 0.007 | $+0.12\%$ | $+0.07\%$ | 0.828 (—) |

*Table 4. Signed Day 0 OLS regressions of returns on `surprise_bps` (scaled per $+25\text{ bps}$) with HC3 robust standard errors in the strict primary sample (`strict_mpc`, $n = 40$). Market-model regressions use pre-event $[-120, -21]$ estimation windows (`results/tables/rq2_rq3_signed_regression_summary.csv`).*

![Signed Surprise Scatter and HC3 Regression Fits](../results/figures/fig5_surprise_scatter_hc3.png)  
*Figure 5. Day 0 returns (%) vs. policy rate surprise (bps) for Nifty 50 (Panel A) and Nifty Bank (Panel B) under strict survey expectations ($n=40$, zero-surprise points lightly jittered horizontally for visibility), contrasted with Nifty Bank against separate RBI Box III.2 2-month OIS surprises ($n=19$, Panel C).*

### 5.3 Multi-Day Persistence and Pre-Event Drift (RQ3)

Exploratory tests over cumulative $[0, +1]$ and $[0, +5]$ sessions ($n = 39$: 13 surprises and 26 expected decisions, excluding right-censored `2026-12-04`) likewise yield null differences between surprise and expected announcements. For Nifty 50, mean $|R_{[0,+1]}|$ is $0.95\%$ on surprises vs. $0.93\%$ on holds ($p = 0.923$), and mean $|R_{[0,+5]}|$ is $1.59\%$ vs. $1.49\%$ ($p = 0.858$). For Nifty Bank, $[0,+5]$ $|R|$ is $2.07\%$ vs. $1.84\%$ ($p = 0.749$, Holm $p = 1.000$). Signed HC3 slopes over $[0,+1]$ and $[0,+5]$ remain noisy and statistically insignificant across every index (`Nifty 50` $[0,+5]$: $+0.75\%$ per $+25\text{ bps}$, 95% CI $[-0.27, +1.78]$, $p = 0.150$; `Nifty Bank` $[0,+5]$: $+0.18\%$, CI $[-1.32, +1.69]$, $p = 0.810$; `Nifty IT` $[0,+1]$ and $[0,+5]$ reach unadjusted $p = 0.102$ and $p = 0.066$ with Holm $p = 0.614$ and $p = 0.459$).

Pre-announcement Day $-1$ placebo tests ($n = 40$) also show no systematic drift for Nifty 50 ($\hat{\gamma}_1 = -0.25\%$, $p = 0.448$) or Bank ($\hat{\gamma}_1 = -0.26\%$, $p = 0.276$). Only Nifty Realty exhibits a marginal unadjusted Day $-1$ negative slope ($\hat{\gamma}_1 = -0.73\%$, $p = 0.045$, $R^2 = 0.050$) that vanishes immediately under Holm adjustment across sectors ($p_{\text{Holm}} = 0.318$). Figure 6A displays the event-time trajectory of Nifty Bank across tightening, easing, and expected holds from Day $-1$ through Day $+5$.

### 5.4 Sensitivity Analyses, OIS Comparison, and Pre-MPC Context

To assess whether sample restrictions, forecast definitions, index construction, or outliers drive our null findings, Table 5 and Figure 6B report all pre-specified sensitivity runs on Nifty 50 and Nifty Bank Day 0 regressions.

| Specification / Sample | $n$ | Nonzero Surprises | Nifty 50 $\hat{\gamma}_1$ [95% HC3 CI] | N50 $p$ | Nifty Bank $\hat{\gamma}_1$ [95% HC3 CI] | Bank $p$ |
|---|---:|---:|---:|---:|---:|---:|
| **Strict Pre-Poll Median MPC** (Baseline) | 40 | 14 | $+0.19\%$ $[-0.44, +0.82]$ | 0.555 | $-0.00\%$ $[-0.59, +0.59]$ | 0.999 |
| All Verified Pre-Announcement MPC | 50 | 14 | $+0.19\%$ $[-0.42, +0.81]$ | 0.535 | $+0.00\%$ $[-0.58, +0.59]$ | 0.987 |
| Broad Documented MPC | 61 | 15 | $+0.17\%$ $[-0.38, +0.72]$ | 0.541 | $-0.13\%$ $[-0.71, +0.46]$ | 0.676 |
| Broad MPC Scheduled-Only | 60 | 14 | $+0.19\%$ $[-0.42, +0.80]$ | 0.535 | $-0.00\%$ $[-0.58, +0.58]$ | 0.999 |
| Alternative Expectations (`alt` CSV) | 40 | 14 | $+0.15\%$ $[-0.45, +0.75]$ | 0.627 | $-0.05\%$ $[-0.61, +0.51]$ | 0.862 |
| Excluding 2020 COVID Year | 39 | 13 | $+0.14\%$ $[-0.52, +0.80]$ | 0.678 | $-0.04\%$ $[-0.67, +0.60]$ | 0.914 |
| Early Subperiod (`2016–2021`) | 17 | 9 | $+0.47\%$ $[-0.42, +1.35]$ | 0.300 | $+0.09\%$ $[-0.55, +0.74]$ | 0.777 |
| Recent Subperiod (`2022–2026`) | 23 | 5 | $-0.33\%$ $[-0.83, +0.18]$ | 0.201 | $-0.01\%$ $[-1.07, +1.06]$ | 0.987 |
| Total Return Index (`TRI`, Strict MPC) | 40 | 14 | $+0.19\%$ $[-0.44, +0.82]$ | 0.552 | $-0.00\%$ $[-0.59, +0.59]$ | 0.999 |
| **Separate OIS Series (`RBI Box III.2`):** | | | | | | |
| — OIS Scheduled Decisions Only | 16 | 14 | $+0.69\%$ $[-0.74, +2.12]$ | 0.347 | $+0.25\%$ $[-3.17, +3.67]$ | 0.885 |
| — OIS All Events (incl. Unscheduled) | 19 | 16 | $-0.72\%$ $[-3.19, +1.74]$ | 0.564 | $-1.26\%$ $[-3.07, +0.54]$ | 0.170 |

*Table 5. Sensitivity of Day 0 HC3 OLS slope estimates per $+25\text{ bps}$ across alternative samples, expectations, return definitions, subperiods, and separate RBI Box III.2 OIS data.*

Four findings emerge from our robustness battery:
1. **Strict, broad, TRI, and alternative-poll invariance:** Moving from $n = 40$ to $n = 50$ or $n = 61$, substituting Total Return Indices (`TRI`), omitting 2020, or substituting alternative expectations (`2022-06-08` $+15\text{ bps}$, `2022-08-05` modal $0\text{ bps}$, `2024-12-06` October poll $+25\text{ bps}$) leaves both Nifty 50 and Nifty Bank estimates tightly anchored near zero (`p >= 0.535`).
2. **Leave-one-surprise-out stability:** Across all 14 single-event omissions from `strict_mpc`, Day 0 $|R_0|$ differences stay strictly negative for Nifty 50 (`[-0.35%, -0.14%]`) and Nifty Bank (`[-0.31%, -0.19%]`), and HC3 $p$-values never fall below $0.385$ (Nifty 50) or $0.498$ (Nifty Bank).
3. **Subperiod caveats:** While the recent period (`2022–2026`, $n = 23$) contains only five strict surprises, Nifty Auto ($\hat{\gamma}_1 = -1.03\%$, unadjusted $p = 0.009$, Holm $p = 0.064$) and Nifty Realty ($\hat{\gamma}_1 = -1.84\%$, unadjusted $p = 0.029$, Holm $p = 0.177$) show negative point slopes driven largely by the `2025-06-06` $-25\text{ bps}$ cut rally (`+4.68%` in Realty) and small surprise count ($n = 5$); given the post-hoc subperiod split, this pattern does not survive multiplicity control and is exploratory rather than confirmatory.
4. **Market-based OIS vs. Survey surprises and unscheduled shocks:** As shown in Figure 5C and Table 5, the RBI Box III.2 OIS series ($n = 19$) gives a $-1.26\%$ Nifty Bank slope ($R^2 = 0.206$, $p = 0.170$) solely because it includes two extreme unscheduled moves missing from strict surveys: the `2020-03-27` emergency $-75\text{ bps}$ cut (`OIS = -24 bps`, Bank $+1.81\%$, *unverified* survey $-25\text{ bps}$) and the `2022-05-04` off-cycle $+40\text{ bps}$ hike (`OIS = +40 bps`, Nifty 50 $-2.29\%$, Bank $-2.49\%$, Realty $-3.27\%$, $[0,+5]$ Nifty 50 $-5.28\%$). Notice also that shifting the `2022-05-04` Day 0 assignment from May 4 (`14:00 IST` Governor briefing) to May 5 (`15:33 IST` PDF upload sensitivity) completely eliminates the negative OIS slope in Nifty Bank (`-0.46%`, $p = 0.308$, $R^2 = 0.036$), confirming that equity markets digested the May 4 off-cycle tightening immediately during the `14:00 IST` announcement window rather than after the close. Once unscheduled announcements are removed ($n = 16$), even OIS surprises produce near-zero or positive slopes ($+0.69\%$ Nifty 50, $+0.25\%$ Bank).

Finally, our supplementary pre-MPC 2016 sample (`2016-02-02` to `2016-08-09`, $n = 4$) contains zero rate surprises by Reuters poll consensus (`2016-02-02` $-1.33\%$ Nifty 50, `2016-04-05` $-2.01\%$, `2016-06-07` $+0.08\%$, `2016-08-09` $-0.38\%$), underscoring again that zero-surprise RBI policy days frequently display large equity moves driven by macro context and forward guidance.

![Event-Time Return Profile and Specification Sensitivity](../results/figures/fig6_cumulative_persistence_and_robustness.png)  
*Figure 6. Mean compounded Nifty Bank return trajectory ($\pm 1\text{ SE}$) from Day $-1$ through Day $+5$ (Panel A) and specification sensitivity forest plot across all robustness and OIS checks for Day 0 HC3 slopes (Panel B).*

---

## 6. Discussion and Limitations

Why do unexpected scheduled repo-rate moves explain under $4\%$ of announcement-day NSE equity return variance—in marked contrast to Bernanke and Kuttner's (2005) $1\%$ per 25-bp finding in the United States? Combining our audited event data with institutional facts highlights four concrete explanations and explicit limitations:

1. **Multi-dimensional announcements (Target vs. Path & Liquidity):** Scheduled RBI policy releases rarely alter just the overnight repo rate. Even when the repo rate hits the exact poll median, accompanying changes in policy stance (e.g., shifting between *accommodative*, *neutral*, *calibrated tightening*, and *withdrawal of accommodation*), Cash Reserve Ratio (CRR) requirements, standing deposit facility corridors, GDP/inflation forecasts, and regulatory circulars regularly surprise investors (Gupta et al., 2024). Moreover, as `2018-10-05` ($-25\text{ bps}$ unexpected hold during INR depreciation and rising crude prices, coinciding with a $-2.67\%$ equity decline) illustrates, an unexpected rate hold can convey macroeconomic concern or policy hesitation rather than simple discount-rate relief.
2. **Intraday confounding in daily close windows:** All headline outcomes rely on daily close-to-close NSE index returns (`15:30 IST` to `15:30 IST`). Even though official RBI announcements occurred cleanly between `10:00` and `14:30 IST`, daily windows still absorb overnight US Federal Reserve news, global commodity moves, domestic fiscal/election developments (`2024-06-07`), and opening-session positioning. Daily close returns cannot establish causal identification or isolate pure intraday statement effects.
3. **Statistical power under discrete, sparse surprises:** Across ten years of MPC meetings, the committee surprised strictly verified poll medians only $14$ times, and every scheduled surprise was bounded between $-25\text{ bps}$ and $+25\text{ bps}$ (unlike the $-75\text{ bps}$ emergency cut or $+40\text{ bps}$ off-cycle hike). With HC3 standard errors ranging from $0.27\%$ to $0.63\%$ per 25 bps across sectors, our sample is well powered to rule out huge first-order effects (e.g., $\ge 1.5\%$–$2.0\%$ per 25 bps on broad indices) but cannot rule out modest effects on the order of $0.2\%$–$0.5\%$ per 25 bps.
4. **Right-censoring and poll-archive gaps:** Because official NSE data terminate on December 4, 2026, $[0,+1]$ and $[0,+5]$ results for the `2026-12-04` hike are right-censored (`n = 39`). Meanwhile, 11 zero-surprise MPC announcements (plus emergency `2020-03-27`) lacked recoverable pre-announcement HTTP `200` poll counts and were excluded from the primary sample rather than imputed. Importantly, these findings document empirical announcement-day associations rather than exploitable trading rules, particularly given non-trivial execution costs, regulatory policy risk, and zero average predictability.

---

## 7. Conclusion

Using an independently source-audited event log of all 63 RBI MPC decisions from October 2016 through December 2026 paired with official NSE Price Return and Total Return histories across Nifty 50 and eight sector indices, we find no reliable evidence that scheduled repo-rate surprises trigger larger absolute daily equity moves or produce a systematic linear directional impact on announcement days or over one- to five-session horizons. Only an extreme unscheduled off-cycle shock (`2022-05-04`, captured via RBI OIS returns rather than pre-meeting surveys) aligns with sharp broad-market and banking selloffs, and removing unscheduled decisions eliminates even the OIS directional relationship. These null results closely echo Gupta et al. (2024) and Prabu et al. (2016, 2020), pointing to forward-guidance path expectations, liquidity and regulatory policy announcements, and concurrent macro shocks—not surprise deviations in the headline repo rate alone—as the dominant forces shaping Indian equity returns on RBI policy days.

---

## 8. Reproducibility & AI-Assisted Workflow Disclosure

All audited event metadata (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/exclusions.csv`), official NSE retrieval scripts and SHA-256 manifests (`src/download_indices.py`, `data/index_manifest.csv`, `data/index_manifest.json`), cross-validation records (`data/yfinance_crosscheck.csv`), unit/integrity tests (`tests/`), analysis tables (`results/tables/`), and figures (`results/figures/`) are preserved with a pinned environment (`requirements.txt`) and deterministic seed (`20261207`, `10,000` draws). All statistical results and tables match programmatic CSV outputs generated after the expectation audit was frozen (`python -m src.audit_integrity`). Portions of data collection, audit automation, statistical scripting, and manuscript formatting were assisted by an AI research assistant under explicit methodological pre-registration and deterministic code verification rules; no data, sources, citations, or empirical results were fabricated or selectively filtered.

---

## References

- **Bernanke, B. S., & Kuttner, K. N. (2005).** What Explains the Stock Market's Reaction to Federal Reserve Policy? *The Journal of Finance*, 60(3), 1221–1257. DOI: `10.1111/j.1540-6261.2005.00760.x`
- **Efron, B., & Tibshirani, R. J. (1993).** *An Introduction to the Bootstrap*. Chapman & Hall / CRC.
- **Gupta, M., Pawar, A., Kumar, S., Borad, A., & Seet, S. K. (2024).** Equity Markets and Monetary Policy Surprises. *Reserve Bank of India Working Paper Series* No. 03/2024. Official URL: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=22443
- **Gürkaynak, R. S., Sack, B., & Swanson, E. T. (2005).** Do Actions Speak Louder Than Words? The Response of Asset Prices to Monetary Policy Actions and Statements. *International Journal of Central Banking*, 1(1), 55–93.
- **Holm, S. (1979).** A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
- **Kuttner, K. N. (2001).** Monetary Policy Surprises and Interest Rates: Evidence from the Fed Funds Futures Market. *Journal of Monetary Economics*, 47(3), 523–544. DOI: `10.1016/S0304-3932(01)00055-1`
- **Lloyd, S. P. (2018).** Overnight Index Swap Market-Based Measures of Monetary Policy Expectations. *Bank of England Staff Working Paper* No. 709.
- **MacKinnon, J. G., & White, H. (1985).** Some Heteroskedasticity-Consistent Covariance Matrix Estimators with Improved Finite Sample Properties. *Journal of Econometrics*, 29(3), 305–325. DOI: `10.1016/0304-4076(85)90158-7`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2016).** Is the Stock Market Impervious to Monetary Policy Announcements: Evidence from Emerging India. *International Review of Economics & Finance*, 46, 166–179. DOI: `10.1016/j.iref.2016.08.004`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2020).** Impact of Monetary Policy on the Indian Stock Market: Does the Devil Lie in the Detail? *Indian Economic Review*, 55(1), 27–50. DOI: `10.1007/s41775-020-00078-2`
- **Reserve Bank of India (2023).** Box III.2: Decoding Policy Expectations of Market Participants. *Annual Report 2022–23*, Chapter III. Official URL: https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1374
