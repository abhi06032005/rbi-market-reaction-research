# How Do Unexpected RBI Interest Rate Decisions Affect Indian Sector Stocks? (2016–2026)

**Date:** December 7, 2026  
**Code & Data:** Scripts, source records, tests, figures, and result tables are included in this repository (`src/`, `data/`, `tests/`, `results/`, `paper/`).

---

## Abstract

This study examines how the Indian stock market reacts when the Reserve Bank of India makes an unexpected interest rate decision.

We collected data on 63 monetary policy announcements between October 2016 and December 2026. Of these, 40 had verified economist poll data that met our main selection criteria. Fourteen decisions differed from expectations.

We analysed historical data for Nifty 50 and eight sector indices. On average, Nifty 50 moved by 0.59% on unexpected decision days and 0.78% on expected decision days. This difference was not statistically significant.

We also found no consistent relationship between the size of an interest rate surprise and the direction of daily market returns. Similar results were observed across most sectors and longer trading windows.

These findings suggest that interest rate surprises alone may not explain daily stock market movements. Other announcements and market conditions may also matter. However, our use of daily prices and the limited number of unexpected decisions restrict the conclusions we can draw.

---

## 1. Introduction

Central bank interest rate announcements attract close attention from investors. In the United States, Bernanke and Kuttner (2005) found that an unexpected 0.25 percentage point cut in the policy rate lifted broad stock indices by about 1% on average. Standard theory gives two main reasons: lower interest rates raise the present value of future company profits and reduce borrowing costs.

Research in India finds a weaker link. For 2004–2014, Prabu, Bhattacharyya, and Ray (2016) found that stocks fell slightly after unexpected rate hikes, but the average response was statistically weak. In a later sector study, Prabu, Bhattacharyya, and Ray (2020) saw clearer reactions in banking and real estate than in IT, metals, consumer staples, or pharmaceuticals, though the overall market link remained unclear. An RBI staff study by Gupta et al. (2024) likewise found that daily Indian stock returns moved mainly with shifts in expectations about *future* policy rather than the current rate move itself.

In October 2016, India created a six-member Monetary Policy Committee (MPC) to set its policy **repo rate** (the short-term rate at which the RBI lends to commercial banks). Across ten years through December 2026, the MPC announced 63 policy decisions.

Testing how stocks react requires knowing what economists expected *before* each meeting. Economic calendars sometimes overwrite forecasts later, and post-meeting articles often call outcomes "expected" in hindsight. Mixing post-decision summaries with pre-meeting polls adds bias. Free stock feeds also have gaps: Yahoo Finance drops 14 to 30 trading days per sector index compared with official exchange records.

We therefore checked every RBI rate record against official RBI press releases and pre-meeting Reuters and Moneycontrol polls, paired with official daily closing prices from the National Stock Exchange (`niftyindices.com`), following documented rules (`METHODOLOGY.md`).

We ask three simple questions:

1. **Move size:** Do stock indices move more on days with an unexpected rate decision than on days with an expected decision?
2. **Direction:** When the RBI sets the repo rate higher or lower than expected, do Nifty 50 and sector indices move in a clear direction on announcement day?
3. **Persistence:** Do any Day 0 moves continue or fade over the next one and five trading sessions?

In short, we do not find statistical evidence that scheduled repo-rate surprises cause bigger daily price swings or push stocks in a steady direction. Crucially, finding no statistical difference is **not** proof of zero effect. With only 14 unexpected decisions over ten years, moderate reactions could easily be hidden by ordinary daily market swings.

---

## 2. Data

### 2.1 RBI Decisions and Release Times

We started with two project input files (`data/rbi_rate_expectations_2016_2026.csv`, 67 meetings from February 2016 to December 2026; `data/rbi_alternative_expectations.csv`, 3 alternative poll numbers). Checking RBI press release archives (`BS_PressReleaseDisplay.aspx`) across all 123 calendar months from October 2016 to December 2026 confirmed every rate change and showed no omitted MPC meetings.

All 67 announcements took place on open NSE trading days before the 15:30 IST market close: morning releases around 10:30–11:28 IST in Feb–Aug 2016 (`n = 4`, kept separate as pre-MPC context), 14:30 IST in Oct 2016–Dec 2018 (`n = 14`), 11:45 IST in Feb 2019–Feb 2020 (`n = 7`), and 10:00 IST from Mar 2020–Dec 2026 (`n = 42`, except off-cycle May 4, 2022 at 14:00 IST with a 15:33 IST PDF upload checked separately). Thus Day 0 is the announcement date itself for every meeting.

### 2.2 Checking Pre-Meeting Polls and Selection Bias

We checked each source URL (accessed December 7, 2026) and sought open pre-meeting Reuters or Moneycontrol mirrors whenever original links failed (`HTTP 403`). Every forecast included in our main sample comes from an accessible article published strictly before the RBI announcement with text confirming the expected rate and poll count or median (`data/event_source_audit.csv`, `data/exclusions.csv`).

Across the 63 MPC meetings:
- **Main primary sample (`n = 40`):** Verified pre-announcement poll medians (**14 unexpected decisions** and **26 expected decisions**—consisting of **19 rate holds** and **7 expected rate cuts or hikes**).
- **Pre-meeting previews without poll counts (`n = 10`):** Published before the meeting but giving qualitative views or a single-bank forecast without survey counts.
- **Post-announcement recaps (`n = 9`):** Published or updated after the rate decision.
- **Blocked/unverified sources (`n = 2`):** Links returning access errors with no pre-meeting mirror (`2020-03-27` COVID emergency cut and `2020-12-04`).
- **Unscheduled meetings with no survey (`n = 2`):** Surprise inter-meeting announcements on `2020-05-22` and `2022-05-04`.

On August 5, 2022, a Reuters poll of 63 economists reported 14 expecting 5.15%, 20 expecting 5.25%, 3 expecting 5.30%, and 26 expecting 5.40%. While 5.40% was the most common single forecast (mode), the 32nd sorted forecast was **5.25%**, giving a +15 bps surprise against the actual 5.40% rate (we test the 5.40% mode in sensitivity checks).

Excluding 23 MPC announcements creates **selection bias**. In particular, unscheduled emergency or off-cycle decisions (`2020-03-27`, `2020-05-22`, `2022-05-04`) drop out of our main 40-meeting sample because pre-meeting surveys did not exist or could not be verified. Those unscheduled meetings often carry the largest market shocks, so omitting them tilts our main sample toward calmer scheduled dates. We address this in sensitivity checks using all 61 documented survey decisions and a separate 19-meeting dataset of market-based **Overnight Indexed Swap (OIS)** surprises from the RBI's 2022–23 Annual Report (Reserve Bank of India, 2023; Lloyd, 2018). An OIS contract lets banks swap fixed and overnight interest rates, so price moves around a meeting reflect market rate surprises.

| Sample / Category | Meetings | Unexpected | Expected | No Survey |
|---|---:|---:|---:|---:|
| **All Checked Events (`2016-02` to `2026-12`)** | **67** | **15** | **50** | **2** |
| Pre-MPC Context (`2016-02` to `2016-08`) | 4 | 0 | 4 | 0 |
| **MPC Era (`2016-10` to `2026-12`) Total** | **63** | **15** | **46** | **2** |
| — Verified Pre-Poll Median (**Main Sample**) | **40** | **14** | **26** | **0** |
| — Verified Preview (no poll count) | 10 | 0 | 10 | 0 |
| — All Verified Pre-Announcement MPC | 50 | 14 | 36 | 0 |
| — Post-Announcement Recap Only | 9 | 0 | 9 | 0 |
| — Unverified / Blocked (`403`, incl. `2020-03-27`) | 2 | 1 | 1 | 0 |
| — Broad Documented MPC Sample | 61 | 15 | 46 | 0 |
| — Unscheduled Missing Survey (`2020-05-22`, `2022-05-04`) | 2 | — | — | 2 |
| **Separate RBI OIS Swap Data (`2020-03` to `2023-02`)** | **19** | **16** | **3** | **0** |

*Table 1. Audit classification of all 67 RBI policy announcements. The 26 expected decisions in the main sample comprise 19 holds and 7 expected rate changes.*

![RBI Repo Rate Path and Surprises 2016-2026](../results/figures/fig1_event_timeline.png)  
*Figure 1. Official RBI repo rate path (Panel A) and survey-measured surprises in basis points (Panel B), 2016–2026.*

![Audit Status and Surprise Distribution](../results/figures/fig2_surprise_and_audit_coverage.png)  
*Figure 2. Audit status counts across all 67 meetings (Panel A) and surprise sizes in the 40-meeting main sample (Panel B).*

### 2.3 Official NSE Stock Index Data

We downloaded official daily closing levels directly from `niftyindices.com` (`2015-07-01` to `2026-12-04`, `2,832` trading days each, zero gaps) for **Nifty 50**, seven core sectors (**Bank, IT, Auto, Pharma, Realty, FMCG, Metal**), and **Nifty PSU Bank** (state-owned banks, included separately due to their large government bond holdings). We collected both price-only (`PRI`) and dividend-adjusted (`TRI`) series. Raw NSE files are omitted from Git per `niftyindices.com` terms; our download script (`src/download_indices.py`), SHA-256 hashes (`data/index_manifest.csv`), and Yahoo Finance comparison (`data/yfinance_crosscheck.csv`) are included. Because price histories end on December 4, 2026, the December 4, 2026 `+25 bps` surprise has Day $-1$ and Day $0$ data (`n = 40`), while its 1-day and 5-day post-event windows are right-censored (`n = 39`).

---

## 3. Method Overview

Full mathematical formulas appear in **Appendix A**. In plain terms, our analysis has four steps:

1. **Surprise in basis points (bps):** One percentage point equals 100 bps. Surprise equals $100 \times (\text{actual rate} - \text{expected rate})$. Positive surprises mean tighter policy than forecast; negative surprises mean easier policy; zero means no surprise.
2. **Stock returns and market adjustments:** Day $0$ is the meeting day. Daily returns measure the percentage change from the prior closing price (Day $-1$) to Day $0$. Multi-day `[0,+1]` and `[0,+5]` returns measure cumulative growth from Day $-1$ without filling missing values. None of the 5-day windows overlapped another MPC meeting. To check sector moves relative to the broad market, we also inspect sector returns minus Nifty 50 returns, and residuals from a prior-four-month market relationship (Appendix A).
3. **Comparing move size (`RQ1`):** We compare absolute Day $0$ moves (`|R_0|`, ignoring up/down direction) across the 14 unexpected decisions, 26 expected decisions, and `1,975` non-announcement weekdays from the same years. To check whether observed differences could arise by luck, we use two computer resampling checks (`seed = 20261207`, `10,000` draws): **bootstrap confidence intervals** (resampling meetings to gauge uncertainty) and **permutation tests** (randomly shuffling unexpected/expected labels 10,000 times to compute a two-sided *p*-value).
4. **Testing direction and multiple sectors (`RQ2` & `RQ3`):** We fit a straight line relating daily returns to surprise size (scaled per 25 bps) using robust (`HC3`) standard errors suited to small, uneven groups. Because testing seven sectors at once raises the chance of a lucky false positive, we apply the **Holm-Bonferroni correction** across the seven core sectors. One-day and five-day checks are treated as exploratory.

---

## 4. Results

### 4.1 Size of Daily Stock Moves (RQ1)

Table 2 and Figure 3 show Day $0$ absolute returns (`|R_0|`). Across every index, unexpected decisions did **not** show larger average daily moves than expected decisions. On **Nifty 50**, average daily movement was **0.59%** on unexpected days versus **0.78%** on expected days (difference `-0.19%`, 95% BCa CI `[-0.61, +0.33]`, permutation `p = 0.494`), similar to non-event weekdays (**0.66%**). On **Nifty Bank**, averages were **0.71%** vs. **0.95%** (`p = 0.518`). All Holm-adjusted sector *p*-values equal `1.000`. Wide confidence intervals mean modest true effects cannot be ruled out.

Large market moves still occurred on some expected-decision days—for example, `+3.78%` on `2026-04-08` (Nifty 50, `Bank +5.67%`) and `+2.05%` on `2024-06-07` right after national election results.

| Index | Unexpected Mean (Med.) [n=14] | Expected Mean (Med.) [n=26] | Non-Event Mean [n=1975] | Diff (U - E) | 95% BCa CI | Perm *p* | Holm *p* |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Nifty 50** (Market) | 0.59% (0.36%) | 0.78% (0.60%) | 0.66% | -0.19% | [-0.61, +0.33] | 0.494 | — |
| **Nifty Bank** | 0.71% (0.53%) | 0.95% (0.54%) | 0.87% | -0.24% | [-0.92, +0.18] | 0.518 | 1.000 |
| **Nifty IT** | 0.81% (0.69%) | 1.05% (0.82%) | 0.93% | -0.24% | [-0.65, +0.16] | 0.327 | 1.000 |
| **Nifty Auto** | 1.08% (0.79%) | 1.07% (0.76%) | 0.94% | +0.02% | [-0.76, +0.61] | 0.971 | 1.000 |
| **Nifty Pharma** | 0.81% (0.77%) | 0.83% (0.70%) | 0.85% | -0.02% | [-0.38, +0.40] | 0.935 | 1.000 |
| **Nifty Realty** | 1.37% (1.15%) | 1.40% (1.15%) | 1.33% | -0.03% | [-0.85, +0.83] | 0.951 | 1.000 |
| **Nifty FMCG** | 0.74% (0.66%) | 0.79% (0.60%) | 0.70% | -0.04% | [-0.39, +0.45] | 0.845 | 1.000 |
| **Nifty Metal** | 1.22% (0.99%) | 1.32% (1.18%) | 1.25% | -0.10% | [-0.71, +0.58] | 0.763 | 1.000 |
| *Nifty PSU Bank* | 1.46% (1.16%) | 1.51% (1.15%) | 1.42% | -0.04% | [-0.85, +0.78] | 0.923 | — |

*Table 2. Day 0 absolute returns across unexpected decisions (`n=14`), expected decisions (`n=26`), and non-event weekdays (`n=1,975`).*

![Absolute Returns Comparison](../results/figures/fig3_abs_returns_vs_hold_and_nonevent.png)  
*Figure 3. Average Day 0 absolute returns across indices with individual meeting points overlaid.*

### 4.2 Direction of Stock Moves (RQ2)

Table 3 and Figure 4 list every unexpected decision individually. Reactions varied sharply from meeting to meeting. An unexpected extra rate cut on June 6, 2025 (`-25 bps`) coincided with clear gains (`Nifty 50 +1.02%`, `Bank +1.47%`, `Realty +4.68%`). Yet an equally large `-25 bps` easing surprise on October 5, 2018 (an unexpected hold amid rising oil prices and currency pressure) coincided with heavy selling (`Nifty 50 -2.67%`, `Bank -1.51%`). Meanwhile, tightening surprises in June 2018 (`+25 bps`) and August 2020 (`+25 bps`) both saw broad market gains (`+0.86%` and `+0.89%`).

| Date | Prev → Act (%) | Exp (%) | Surp (bps) | Poll Sample | Nifty 50 R0 | Bank R0 | Realty R0 | Nifty 50 [0,+5] | Bank [0,+5] | RBI OIS |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| `2016-10-04` | 6.50 → 6.25 | 6.50 | -25 | 44 analysts | +0.36% | +0.43% | +0.38% | -1.89% | -3.24% | — |
| `2018-10-05` | 6.50 → 6.50 | 6.75 | -25 | 64 economists | -2.67% | -1.51% | -2.73% | -1.20% | +2.32% | — |
| `2019-02-07` | 6.50 → 6.25 | 6.50 | -25 | 65 economists | +0.06% | -0.06% | -0.07% | -2.86% | -1.58% | — |
| `2023-04-06` | 6.50 → 6.50 | 6.75 | -25 | 62 economists | +0.24% | +0.10% | +2.84% | +0.85% | +3.08% | — |
| `2025-06-06` | 6.00 → 5.50 | 5.75 | -25 | 61 economists | +1.02% | +1.47% | +4.68% | -0.13% | -0.42% | — |
| `2019-08-07` | 5.75 → 5.40 | 5.50 | -10 | 66 economists | -0.85% | -1.14% | -1.43% | +0.91% | +0.70% | — |
| `2022-06-08` | 4.40 → 4.90 | 4.80 | +10 | 15 (MC poll) | -0.37% | -0.14% | +1.89% | -4.41% | -4.73% | -2 bps |
| `2022-08-05` | 4.90 → 5.40 | 5.25 | +15 | 63 economists | +0.09% | +0.44% | +0.31% | +2.55% | +3.93% | +1 bps |
| `2016-12-07` | 6.25 → 6.25 | 6.00 | +25 | ~60 economists | -0.50% | -1.01% | -1.20% | +0.48% | -0.43% | — |
| `2017-02-08` | 6.25 → 6.25 | 6.00 | +25 | 46 participants | +0.01% | -0.40% | +0.75% | -0.50% | -0.80% | — |
| `2018-06-06` | 6.00 → 6.25 | 6.00 | +25 | 56 economists | +0.86% | +0.44% | +1.51% | +2.49% | +1.49% | — |
| `2019-12-05` | 5.15 → 5.15 | 4.90 | +25 | >70 economists | -0.21% | -0.83% | +0.18% | -0.59% | -0.98% | — |
| `2020-08-06` | 4.00 → 4.00 | 3.75 | +25 | ~2/3 Reuters | +0.89% | +0.62% | +1.09% | +1.79% | +3.19% | +7 bps |
| `2026-12-04` | 5.50 → 6.00 | 5.75 | +25 | 61 economists | +0.20% | +1.33% | +0.10% | censored | censored | — |
| *Unscheduled:* | | | | | | | | | | |
| `2020-05-22` | 4.40 → 4.00 | — | *missing* | — | -0.74% | -2.57% | -1.18% | +7.91% | +12.54% | 0 bps |
| `2022-05-04` | 4.00 → 4.40 | — | *missing* | — | -2.29% | -2.49% | -3.27% | -5.28% | -4.07% | +40 bps |

*Table 3. Event returns across all 14 main surprises and 2 unscheduled meetings lacking surveys.*

![Sector Returns Heatmap](../results/figures/fig4_sector_return_heatmap.png)  
*Figure 4. Day 0 returns (%) across all nine indices for each surprise meeting.*

Regression estimates show no statistically reliable linear slope across any index (Table 4 and Figure 5). On **Nifty 50**, a `+25 bps` tightening surprise corresponds to `+0.19%` (`95% CI [-0.44, +0.82]`, `p = 0.555`, $R^2 = 0.010$). On **Nifty Bank**, the slope is `-0.00%` (`p = 0.999`). Sector returns adjusted for Nifty 50 movements show small negative slopes in Pharma (`-0.51%`, `p = 0.072`), Realty (`-0.40%`), Auto (`-0.20%`), and Bank (`-0.19%`), but none survive Holm adjustment (`p >= 0.504`, Appendix Table A2).

| Index | Slope / +25 bps | HC3 95% CI | HC3 *p* | Holm *p* | $R^2$ |
|---|---:|---:|---:|---:|---:|
| **Nifty 50** | +0.19% | [-0.44, +0.82] | 0.555 | — | 0.010 |
| **Nifty Bank** | -0.00% | [-0.59, +0.59] | 0.999 | 1.000 | 0.000 |
| **Nifty IT** | +0.31% | [-0.23, +0.84] | 0.259 | 1.000 | 0.020 |
| **Nifty Auto** | -0.03% | [-0.95, +0.89] | 0.950 | 1.000 | 0.000 |
| **Nifty Pharma** | -0.30% | [-0.96, +0.35] | 0.363 | 1.000 | 0.027 |
| **Nifty Realty** | -0.19% | [-1.40, +1.03] | 0.763 | 1.000 | 0.003 |
| **Nifty FMCG** | +0.35% | [-0.29, +0.98] | 0.286 | 1.000 | 0.035 |
| **Nifty Metal** | +0.17% | [-0.89, +1.23] | 0.754 | 1.000 | 0.003 |
| *Nifty PSU Bank* | +0.31% | [-0.93, +1.55] | 0.628 | — | 0.007 |

*Table 4. Day 0 HC3 linear regression slopes per +25 bps surprise (`n = 40`).*

![Signed Surprise Scatter Plots](../results/figures/fig5_surprise_scatter_hc3.png)  
*Figure 5. Day 0 returns vs. surprise size for Nifty 50 and Nifty Bank (main surveys, `n=40`) and Nifty Bank against RBI OIS swap surprises (`n=19`, Panel C).*

### 4.3 Multi-Day Windows (RQ3)

Over `[0,+1]` and `[0,+5]` sessions (`n = 39`, excluding `2026-12-04`), move sizes and directional slopes stay close to chance (Appendix Table A2). Over five trading days (`[0,+5]`), Nifty 50 moved `1.59%` on average after unexpected decisions vs. `1.49%` after expected decisions (`p = 0.858`), while Nifty Bank moved `2.07%` vs. `1.84%` (`p = 0.749`). Day $-1$ pre-announcement tests also show no clear drift (`Nifty 50 p = 0.448`, `Bank p = 0.276`). Figure 6A displays Nifty Bank's path across sessions.

---

## 5. Sensitivity Checks and RBI Swap Data

Figure 6B and Appendix Table A1 show nearly identical Day 0 estimates when we expand the sample to 50 or 61 MPC meetings, use alternative forecasts, drop 2020, use Total Return Indices (`TRI`), or drop any one surprise event (`p` always `>= 0.385` for Nifty 50 and `>= 0.498` for Bank). In the 2022–2026 period (`n = 23`, 5 surprises), Auto (`p = 0.009`) and Realty (`p = 0.029`) show negative raw slopes driven mainly by the June 2025 cut rally, though neither passes Holm adjustment (`p = 0.064` and `0.177`).

Separately, **RBI Box III.2 2-month OIS surprises** (`n = 19`, `2020-03` to `2023-02`) yield a `-1.26%` Day 0 slope in Nifty Bank (`p = 0.170`, $R^2 = 0.206$; Figure 5C), driven entirely by two unscheduled meetings absent from surveys: the March 2020 emergency cut (`Bank +1.81%`, OIS `-24 bps`) and the May 4, 2022 off-cycle hike (`Nifty 50 -2.29%`, `Bank -2.49%`, `[0,+5]` `-5.28%`, OIS `+40 bps`). Excluding unscheduled events (`n = 16`) flips the OIS slope positive (`Nifty 50 +0.69%`, `Bank +0.25%`). Moving May 4, 2022 to May 5 (`15:33 IST` PDF upload check) removes the Bank drop (`-0.46%`, `p = 0.308`), confirming markets digested the hike during the `14:00 IST` announcement day.

![Event-Time Profile and Robustness Forest Plot](../results/figures/fig6_cumulative_persistence_and_robustness.png)  
*Figure 6. Nifty Bank cumulative returns from Day -1 to Day +5 (Panel A) and Day 0 regression slopes across alternative specifications (Panel B).*

---

## 6. Limitations

Four key limits shape how these results should be read:

1. **Lack of evidence is not evidence of zero effect:** With just 14 scheduled surprises in ten years (all within `±25 bps`), statistical power is low. Confidence intervals span roughly `±0.5` to `±1.4` percentage points per 25 bps, meaning modest stock reactions could easily exist without showing up as statistically significant.
2. **Selection bias from excluded meetings:** Dropping 23 MPC meetings omits unscheduled decisions (`2020-03-27`, `2020-05-22`, `2022-05-04`) that lacked verifiable pre-meeting surveys. Unscheduled meetings often carry larger surprises, so omitting them leaves a calmer scheduled sample.
3. **Daily close data and unmeasured policy details:** Daily close prices absorb global and domestic news from the rest of the day and cannot identify cause and effect. Earlier studies (Gürkaynak et al., 2005; Gupta et al., 2024) note that policy statements about future rates, liquidity actions, or wider macro news can move markets on policy days. Because we did not measure statement text or liquidity tools directly, those remain possible factors noted in prior research rather than findings tested here.
4. **Right-censoring and web links:** Post-meeting returns for `2026-12-04` cannot yet be observed, and external news links could change over time.

---

## 7. Conclusion

Across 40 verified RBI MPC meetings from October 2016 through December 2026, we found no statistical evidence that scheduled repo-rate surprises trigger larger daily stock moves or move Nifty 50 or sector indices in a steady direction. Only the unscheduled May 4, 2022 rate hike (measured using RBI OIS data) coincided with broad losses. Given the small number of scheduled surprises (`n = 14`), exclusion of unscheduled meetings from surveys, and daily closing-price windows, modest effects remain possible.

**AI Assistance & Data Note:** An AI coding assistant helped gather source URLs, write analysis scripts, and draft text under documented rules (`METHODOLOGY.md`) and automated checks (`tests/`). No sources, numbers, or results were fabricated. Code, SHA-256 hashes, and pinned packages (`requirements.txt`) are shared for re-running these checks, subject to external portal availability.

---

## References

- **Bernanke, B. S., & Kuttner, K. N. (2005).** What Explains the Stock Market's Reaction to Federal Reserve Policy? *The Journal of Finance*, 60(3), 1221–1257. DOI: `10.1111/j.1540-6261.2005.00760.x`
- **Efron, B., & Tibshirani, R. J. (1993).** *An Introduction to the Bootstrap*. Chapman & Hall / CRC.
- **Gupta, M., Pawar, A., Kumar, S., Borad, A., & Seet, S. K. (2024).** Equity Markets and Monetary Policy Surprises. *Reserve Bank of India Working Paper Series* No. 03/2024. URL: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=22443
- **Gürkaynak, R. S., Sack, B., & Swanson, E. T. (2005).** Do Actions Speak Louder Than Words? The Response of Asset Prices to Monetary Policy Actions and Statements. *International Journal of Central Banking*, 1(1), 55–93.
- **Holm, S. (1979).** A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
- **Kuttner, K. N. (2001).** Monetary Policy Surprises and Interest Rates: Evidence from the Fed Funds Futures Market. *Journal of Monetary Economics*, 47(3), 523–544. DOI: `10.1016/S0304-3932(01)00055-1`
- **Lloyd, S. P. (2018).** Overnight Index Swap Market-Based Measures of Monetary Policy Expectations. *Bank of England Staff Working Paper* No. 709.
- **MacKinnon, J. G., & White, H. (1985).** Some Heteroskedasticity-Consistent Covariance Matrix Estimators with Improved Finite Sample Properties. *Journal of Econometrics*, 29(3), 305–325. DOI: `10.1016/0304-4076(85)90158-7`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2016).** Is the Stock Market Impervious to Monetary Policy Announcements: Evidence from Emerging India. *International Review of Economics & Finance*, 46, 166–179. DOI: `10.1016/j.iref.2016.08.004`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2020).** Impact of Monetary Policy on the Indian Stock Market: Does the Devil Lie in the Detail? *Indian Economic Review*, 55(1), 27–50. DOI: `10.1007/s41775-020-00078-2`
- **Reserve Bank of India (2023).** Box III.2: Decoding Policy Expectations of Market Participants. *Annual Report 2022–23*, Chapter III. URL: https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1374

---

## Appendix A: Technical Formulas

**Surprise in basis points (`Decimal` math):**
$$\text{Surprise}_t = 100 \times \left(r_t^{\text{actual}} - r_t^{\text{expected}}\right)$$

**Compounded event-window returns (without forward-filling missing closes):**
$$R_{i, -1} = 100 \times \left(\frac{P_{i, t_0-1}}{P_{i, t_0-2}} - 1\right), \qquad R_{i, [0, +k]} = 100 \times \left(\frac{P_{i, t_0+k}}{P_{i, t_0-1}} - 1\right) \quad \text{for } k \in \{0, 1, 5\}$$

**Market-relative returns and prior four-month market model (`[-120, -21]`, min 60 obs):**
$$R_{i, 0}^{\text{rel}} = R_{i, 0} - R_{\text{Nifty50}, 0}, \qquad \text{AR}_{i, 0} = R_{i, 0} - \left(\hat{\alpha}_{i,t} + \hat{\beta}_{i,t} R_{\text{Nifty50}, 0}\right)$$

**HC3 linear regression and Holm-Bonferroni correction:**
$$R_{i, [0, +k]} = \gamma_0 + \gamma_1 \left(\frac{\text{Surprise}_t}{25}\right) + \varepsilon_{i,t}$$
Standard errors use MacKinnon and White (1985) HC3 covariance estimators. Across $m = 7$ core sectors ordered by *p*-value $p_{(1)} \le \dots \le p_{(7)}$, adjusted *p*-values are $p_{\text{Holm}, (j)} = \max_{r \le j} \min\left(1, (m - r + 1) p_{(r)}\right)$.

---

## Appendix B: Secondary Results and Sensitivity Checks

| Specification / Sample | *n* | Surprises | Nifty 50 Slope [95% CI] | N50 *p* | Nifty Bank Slope [95% CI] | Bank *p* |
|---|---:|---:|---:|---:|---:|---:|
| **Main Strict Pre-Poll Median MPC** | 40 | 14 | +0.19% [-0.44, +0.82] | 0.555 | -0.00% [-0.59, +0.59] | 0.999 |
| All Verified Pre-Announcement MPC | 50 | 14 | +0.19% [-0.42, +0.81] | 0.535 | +0.00% [-0.58, +0.59] | 0.987 |
| Broad Documented MPC | 61 | 15 | +0.17% [-0.38, +0.72] | 0.541 | -0.13% [-0.71, +0.46] | 0.676 |
| Broad MPC Scheduled-Only | 60 | 14 | +0.19% [-0.42, +0.80] | 0.535 | -0.00% [-0.58, +0.58] | 0.999 |
| Alternative Expectations (`alt` CSV) | 40 | 14 | +0.15% [-0.45, +0.75] | 0.627 | -0.05% [-0.61, +0.51] | 0.862 |
| Excluding 2020 COVID Year | 39 | 13 | +0.14% [-0.52, +0.80] | 0.678 | -0.04% [-0.67, +0.60] | 0.914 |
| Early Subperiod (`2016–2021`) | 17 | 9 | +0.47% [-0.42, +1.35] | 0.300 | +0.09% [-0.55, +0.74] | 0.777 |
| Recent Subperiod (`2022–2026`) | 23 | 5 | -0.33% [-0.83, +0.18] | 0.201 | -0.01% [-1.07, +1.06] | 0.987 |
| Total Return Index (`TRI`, Main MPC) | 40 | 14 | +0.19% [-0.44, +0.82] | 0.552 | -0.00% [-0.59, +0.59] | 0.999 |
| RBI Box III.2 OIS Scheduled Only | 16 | 14 | +0.69% [-0.74, +2.12] | 0.347 | +0.25% [-3.17, +3.67] | 0.885 |
| RBI Box III.2 OIS All Meetings | 19 | 16 | -0.72% [-3.19, +1.74] | 0.564 | -1.26% [-3.07, +0.54] | 0.170 |

*Table A1. Sensitivity of Day 0 HC3 OLS slopes per +25 bps surprise.*

| Index | Mkt-Rel. (*p*) | Mkt-Model (*p*) | `[0,+1]` (*p*) | `[0,+5]` (*p*) | Day -1 (*p*) | `[0,+5]` \|R\| Perm *p* |
|---|---:|---:|---:|---:|---:|---:|
| **Nifty 50** | — | — | +0.45% (0.251) | +0.75% (0.150) | -0.25% (0.448) | 0.858 |
| **Nifty Bank** | -0.19% (0.285) | -0.19% (0.325) | +0.03% (0.944) | +0.18% (0.810) | -0.26% (0.276) | 0.749 |
| **Nifty IT** | +0.12% (0.789) | +0.27% (0.384) | +0.50% (0.102) | +2.00% (0.066) | -0.13% (0.766) | 0.842 |
| **Nifty Auto** | -0.22% (0.416) | -0.20% (0.470) | +0.36% (0.575) | +0.46% (0.667) | -0.14% (0.727) | 0.980 |
| **Nifty Pharma** | -0.49% (0.084) | -0.51% (0.072) | -0.27% (0.481) | +0.48% (0.700) | -0.17% (0.721) | 0.689 |
| **Nifty Realty** | -0.38% (0.344) | -0.40% (0.288) | -0.17% (0.888) | -0.12% (0.930) | -0.73% (0.045) | 0.520 |
| **Nifty FMCG** | +0.16% (0.353) | +0.16% (0.316) | +0.78% (0.056) | +0.73% (0.115) | -0.19% (0.600) | 0.899 |
| **Nifty Metal** | -0.02% (0.947) | -0.14% (0.565) | +0.98% (0.331) | +0.35% (0.746) | -0.21% (0.673) | 0.787 |
| *Nifty PSU Bank* | +0.12% (0.772) | +0.07% (0.828) | -0.27% (0.758) | +0.91% (0.585) | -0.30% (0.439) | 0.600 |

*Table A2. Secondary benchmark-adjusted slopes, multi-day `[0,+1]` and `[0,+5]` slopes (`n=39`), pre-meeting Day -1 slopes (`n=40`), and `[0,+5]` absolute-return permutation p-values. All 7-sector Holm-adjusted p-values exceed 0.317. Four supplementary pre-MPC meetings (Feb–Aug 2016) all had zero surprise (`Nifty 50` Day 0: -1.33%, -2.01%, +0.08%, and -0.38%).*
