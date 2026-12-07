# Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026

**Author:** Abhijeet Nayak  
**Date:** December 7, 2026  
**Data Cutoff:** December 4, 2026 (NSE index prices); December 7, 2026 (RBI, poll, and OIS audit)  
**Keywords:** Reserve Bank of India, Monetary Policy Committee, repo rate surprises, economist polls, Overnight Indexed Swaps, Indian stock market, sector returns, event study  
**Repository:** https://github.com/abhi06032005/rbi-market-reaction-research  
**Code & Data:** Scripts, audit records, tests, figures, and result tables are included in this repository (`src/`, `data/`, `tests/`, `results/`, `paper/`).

---

## Abstract

This study examines the announcement-day association between unexpected Reserve Bank of India repo rate decisions and Indian stock returns from 2016 through 2026.

We audited all 63 Monetary Policy Committee meetings against RBI releases and Reuters and Moneycontrol polls. Forty meetings form the pre-decision baseline sample (14 surprises: 8 higher and 6 lower than expected; 26 matching forecasts), while 23 lack pre-meeting polls or counts. Using official daily closes for Nifty 50 and eight sector indices, we compare announcement-day moves against ordinary weekdays and separately examine retrospective two-month swap proxies.

On average, unexpected decisions did not coincide with bigger stock swings. Nifty 50 moved `0.59%` on unexpected days versus `0.78%` on expected days (difference `-0.19` percentage points, `95% CI [-0.61, +0.33]`). Eight indices moved slightly less on unexpected days, while Nifty Auto moved slightly more (`+0.02` percentage points). Surprises showed no steady link with Day 0 or post-announcement `[+1,+5]` returns, even after controlling for prior 20-day volatility. With 14 surprises and daily closes, null results do not prove zero effect.

---

## 1. Introduction

Central bank interest rate decisions attract close market attention. In the United States, Bernanke and Kuttner (2005) found that an unexpected `0.25` percentage point policy cut was associated with roughly a `1%` stock gain, whereas Gürkaynak, Sack, and Swanson (2005) showed that statements about future policy often move asset prices more than the current rate decision itself.

Evidence from India suggests modest, context-dependent equity responses. For 2004–2014, Prabu, Bhattacharyya, and Ray (2016) found a weak overall link between unexpected RBI rate decisions and broad equity returns, while Prabu, Bhattacharyya, and Ray (2020) observed clearer announcement-day sensitivity in banking and real estate than in IT, metals, consumer staples, or pharmaceuticals. More recently, Lakdawala and Sengupta (2025) constructed daily target and path (communication) shocks for RBI meetings using Overnight Indexed Swap (OIS) data and narrative analysis, showing that Indian bond and stock markets react mainly to policy path cues with differences across governor regimes. Gupta et al. (2024) similarly reported that Indian equities respond primarily to changes in future policy expectations rather than headline rate changes alone.

Since October 2016, India's six-member Monetary Policy Committee (MPC) has held `63` repo rate announcements through December 2026. Rather than claiming a new econometric method, this study contributes an updated, source-audited 10-year MPC event dataset paired with direct official National Stock Exchange (`niftyindices.com`) closing history for **Nifty 50** and eight sector indices (`Bank`, `IT`, `Auto`, `Pharma`, `Realty`, `FMCG`, `Metal`, and `PSU Bank`). Audits matter here: many accessible news articles rewrite expectations *after* an announcement, free equity feeds such as Yahoo Finance omit `14` to `30` trading sessions per sector index compared with official NSE history, and retrospective swap series reflect weeks of post-meeting rate movements.

Keeping economist polls strictly separate from retrospective market swap proxies, we ask three observational questions:

1. **Move size:** Do Nifty 50 and sector indices show larger Day 0 absolute returns on unexpected MPC days than on expected MPC days?
2. **Direction:** Is a higher- or lower-than-expected repo rate associated with negative or positive Day 0 returns?
3. **Timing:** Do patterns appear or reverse when separating cumulative windows including announcement day (`[0,+1]`, `[0,+5]`) from returns strictly after announcement day (`Day +1`, `[+1,+5]`)?

---

## 2. Data and Audit

### 2.1 RBI Announcements and Trading-Day Mapping

We started from two project input files (`data/rbi_rate_expectations_2016_2026.csv`, `67` events from February 2016 to December 2026; `data/rbi_alternative_expectations.csv`, `3` competing polls). Checking RBI Press Release indexes (`BS_PressReleaseDisplay.aspx`) across all `123` calendar months from October 2016 to December 2026 confirmed every MPC decision (`63` announcements) with zero missing meetings. Sixty policy PDFs downloaded cleanly from `rbidocs.rbi.org.in`; the final seven PDFs (December 2025–December 2026) returned an anti-bot challenge page, so those decisions were verified on `www.rbi.org.in` press release pages and the RBI Annual Policy calendar.

All `67` announcements occurred during open NSE trading hours before the `15:30 IST` close (`10:30–11:28 IST` in Feb–Aug 2016, `14:30 IST` in Oct 2016–Dec 2018, `11:45 IST` in Feb 2019–Feb 2020, and `10:00 IST` from Mar 2020–Dec 2026, except off-cycle May 4, 2022 at `14:00 IST`, whose `15:33 IST` PDF upload timestamp is checked in Section 5). Day `0` is therefore the announcement date itself for every meeting.

### 2.2 Rechecking Economist Polls and Retrospective OIS Proxies

Auditing every source URL through December 7, 2026 (`data/event_source_audit.csv`, `data/exclusions.csv`) separated all `63` MPC decisions using economist polls into five groups:

- **Pre-decision poll baseline (`n = 40`):** Latest accessible pre-announcement Reuters, Bloomberg (via Mint), or Moneycontrol poll report. Across these `40` meetings, `14` differed from the RBI decision (`8` tightening and `6` easing) and `26` matched forecasts (`19` rate holds and `7` expected rate cuts or hikes).
- **Pre-meeting previews without poll counts (`n = 10`):** Published before the announcement using qualitative phrasing or a single-bank note without a survey tally.
- **Post-announcement recaps (`n = 9`):** Published or rewritten after the decision.
- **Blocked/unverified sources (`n = 2`):** Links returning access errors without an open pre-meeting mirror (`2020-03-27` emergency cut and `2020-12-04`; across the entire audit, four links returned 403/429 errors, and one KELO mirror on `2022-08-05` was replaced by an accessible Economic Times mirror).
- **Unscheduled meetings lacking surveys (`n = 2`):** Inter-meeting announcements on `2020-05-22` and `2022-05-04`.

**Strict verification of medians and majorities:** In line with `METHODOLOGY.md`, we rechecked whether every baseline poll in `n = 40` actually establishes an explicit median or a strict `>50%` majority forecast rather than relying on an unspecified consensus. Across the `40` baseline meetings:
- **`4`** establish an explicit or full-distribution-derived median (`2016-12-07`, `2017-04-06` also unanimous `60/60`, `2019-12-05`, and `2022-08-05`).
- **`33`** establish a strict `>50%` majority or unanimous count pointing to one exact repo rate (mathematically pinning down the sample median), including `2018-06-06` (`30/56` vs. `26/56`), `2020-08-06` (Hans India Reuters report quoting *"around two-thirds"*, without exact `N`), `2021-12-08` (`all 28` in Bloomberg alongside a 50-economist Reuters consensus inside Mint), `2022-09-30` (Moneycontrol verbatim `"all 20 economists"`, though URL returns `403`), and `2026-12-04` (`56 of 61` in a Nov 13–20, 2026 Reuters poll, Moneycontrol URL `403`).
- **`3` Moneycontrol entries (`2022-06-08` `n=15`, `2023-10-06` `n>=10`, `2024-10-09` `n=12`) do not establish a median or `>50%` breakdown in preserved quotes:** Their accessible snippets state only *"is likely to"* or *"is expected to"* (an unspecified consensus), their Moneycontrol URLs return HTTP `403` to automated checks, and `2023-10-06` carries a post-decision webpage update note. We do **not** treat those three rows as verified medians: `data/event_source_audit.csv` flags them separately, and Section 5 tests an `n = 37` strict sensitivity subset excluding all three. *(External search corroborates a separate `70 of 71` Reuters poll for `2023-10-06`, while for `2022-06-08` the alternative May 16 Reuters distribution of `53` respondents yields a `+35 bps` median of `4.75%`.)*

Checking `data/rbi_alternative_expectations.csv` (`3` entries) confirms the primary baseline uses the latest pre-announcement poll median on `2022-06-08` (June 6 over May 16 Reuters) and `2024-12-06` (November 28 `6.50%` over October 30 `6.25%`), and follows `METHODOLOGY.md`'s median (`5.25%`) over the mode (`5.40%`) on `2022-08-05`.

**Retrospective two-month market OIS proxies (kept separate):** Because unscheduled decisions lack pre-meeting surveys, we examine two RBI OIS datasets separately from economist polls: **RBI Box III.2** (`19` meetings, `2020-03` to `2023-02`, including `3` unscheduled meetings) and **Extended RBI Bulletin Nov 2023 Table 1** (John et al., 2023; `41` total rows = `1` pre-MPC on `2016-08-09` plus `40` MPC meetings, `37` scheduled). Both measure the `2-month MIBOR-OIS excess return`: the pre-meeting fixed 2-month OIS rate minus the realized compounded daily overnight MIBOR observed over the following two months (`surprise = -excess return`). Across `40` Bulletin MPC events, `36` have nonzero excess returns (`11` tightening, `25` easing) and `4` equal `0 bps`; `31` ordinary meetings show small `1–12 bps` drift, whereas the Bulletin highlights **five major surprises (`|excess return| >= 15 bps`)**: `2018-10-05` (`ER +15`, OIS `-15 bps`), `2020-03-27` (`+24 / -24 bps`), `2022-02-10` (`+17 / -17 bps`), `2022-05-04` (`-40 / +40 bps`), and `2022-09-30` (`-15 / +15 bps`). Crucially, because realized floating rates cover two months **after** the announcement, these OIS values absorb post-meeting liquidity shifts, follow-on speeches, and macro news—so they are **retrospective proxies**, not clean announcement-time monetary shocks (unlike the intraday/event-window decompositions in Gürkaynak et al., 2005 and Lakdawala & Sengupta, 2025).

| Sample / Category | Meetings | Unexpected / Nonzero OIS | Expected / Zero OIS | No Survey |
|---|---:|---:|---:|---:|
| **All Checked Economist-Poll Events** (`2016-02` to `2026-12`) | **67** | **15** | **50** | **2** |
| Pre-MPC Context (`2016-02` to `2016-08`) | 4 | 0 | 4 | 0 |
| **MPC Era Economist Polls (`2016-10` to `2026-12`) Total** | **63** | **15** | **46** | **2** |
| — Pre-Decision Poll Baseline (`37` verified median/majority + `3` MC consensus) | **40** | **14** (8 tight, 6 ease) | **26** (19 holds, 7 changes) | **0** |
| — Verified Preview (no poll count) | 10 | 0 | 10 | 0 |
| — All Verified Pre-Announcement MPC | 50 | 14 | 36 | 0 |
| — Post-Announcement Recap Only | 9 | 0 | 9 | 0 |
| — Unverified / Blocked (403, incl. `2020-03-27`) | 2 | 1 | 1 | 0 |
| — Broad Documented MPC Sample | 61 | 15 | 46 | 0 |
| — Unscheduled Missing Survey (`2020-05-22`, `2022-05-04`) | 2 | — | — | 2 |
| **Retrospective Market OIS Proxy: RBI Box III.2** (`2020-03` to `2023-02`) | **19** | **16 nonzero** (`4` major; 4 tight, 12 ease) | **3** | **0** |
| **Retrospective Market OIS Proxy: RBI Bulletin MPC** (`2016-10` to `2023-02`) | **40** | **36 nonzero** (`5` major; 11 tight, 25 ease) | **4** | **0** |

*Table 1. Audit classification of all 67 announcements and separate retrospective 2-month OIS proxy samples (Bulletin Table 1 also includes `2016-08-09` pre-MPC, making 41 total rows; all 19 Box III.2 rows match Bulletin Table 1). Market OIS proxies are never pooled with economist polls.*

![Official RBI Repo Rate Path and Surprises](../results/figures/fig1_event_timeline.png)  
*Figure 1. Official RBI repo rate path (Panel A) and economist-survey surprises in basis points (Panel B), 2016–2026.*

### 2.3 Selection Bias: Annual Coverage and Included vs. Excluded Meetings

![Audit Status and Surprise Distribution](../results/figures/fig2_surprise_and_audit_coverage.png)  
*Figure 2. Audit classification across all 67 events (Panel A) and baseline surprise distribution (`n=40`, Panel B).*

Inclusion in the `40`-meeting baseline varies sharply across years (Table 2). While `2016` (`2/2`), `2024` (`6/6`), `2025` (`5/6`), and `2026` (`6/6`) achieve near-complete coverage (`17` of `18` meetings in `2024–2026`), only `1` of `6` meetings in `2020` (`16.7%`) and `3` of `7` in `2022` (`42.9%`) had verifiable pre-decision polls—so COVID-era policy shifts and post-pandemic tightening pivots are underrepresented.

Comparing the `40` included and `23` excluded MPC meetings directly (`results/tables/selection_bias_comparison.csv`) shows why excluding `23` meetings does **not** simply create a uniformly calmer sample:
- On **Nifty 50 Day 0**, average absolute returns were actually **higher** in the `40` included meetings (**`0.715%`**, median `0.569%`, SD `0.777%`) than in the `23` excluded meetings (**`0.649%`**, median `0.456%`, SD `0.545%`; difference `+0.07 pp`, Welch `p = 0.696`), with mean signed returns of `+0.18%` vs. `-0.05%`.
- That Day 0 average reflects offsetting groups inside the exclusions: the `20` **excluded scheduled** meetings were relatively quiet on Nifty 50 Day 0 (`0.585%` mean `|R_0|`), whereas the `3` **excluded unscheduled** meetings (`2020-03-27`, `2020-05-22`, `2022-05-04`) averaged **`1.082%`** on Day 0 (driven by May 4, 2022 `-2.29%`) and **`4.978%`** over six sessions `[0,+5]`.
- Outside Nifty 50 Day 0, excluded events did coincide with higher prior 20-day Nifty 50 volatility (`1.071%` vs. `0.891%`, Welch `p = 0.383`), larger Nifty Bank Day 0 moves (`1.126%` vs. `0.868%`, Welch `p = 0.309`), and larger six-session Nifty 50 moves (`1.818%` vs. `1.525%`), while actual rate-change frequency was similar (`15/40 = 37.5%` included vs. `8/23 = 34.8%` excluded).

| Year | Total | Incl. | Excl. | Cov. | Surp. | Incl. Chg | Excl. Chg | Excl. Unsch. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `2016` | 2 | 2 | 0 | 100.0% | 2 | 1 | 0 | 0 |
| `2017` | 6 | 4 | 2 | 66.7% | 1 | 0 | 1 | 0 |
| `2018` | 6 | 3 | 3 | 50.0% | 2 | 1 | 1 | 0 |
| `2019` | 6 | 4 | 2 | 66.7% | 3 | 3 | 2 | 0 |
| `2020` | 6 | 1 | 5 | 16.7% | 1 | 0 | 2 | 2 |
| `2021` | 6 | 3 | 3 | 50.0% | 0 | 0 | 0 | 0 |
| `2022` | 7 | 3 | 4 | 42.9% | 2 | 3 | 2 | 1 |
| `2023` | 6 | 3 | 3 | 50.0% | 1 | 1 | 0 | 0 |
| `2024` | 6 | 6 | 0 | 100.0% | 0 | 0 | 0 | 0 |
| `2025` | 6 | 5 | 1 | 83.3% | 1 | 4 | 0 | 0 |
| `2026` | 6 | 6 | 0 | 100.0% | 1 | 2 | 0 | 0 |
| **Total** | **63** | **40** | **23** | **63.5%** | **14** | **15** | **8** | **3** |

*Table 2. Annual MPC poll coverage (2016–2026) comparing all 63 announcements against the 40 baseline and 23 excluded meetings. Average Nifty 50 Day 0 absolute returns are `0.715%` (`n=40` included) versus `0.649%` (`n=23` excluded: `0.585%` across 20 scheduled exclusions, `1.082%` across 3 unscheduled exclusions).*

### 2.4 Official NSE Stock Index Data

We downloaded official daily closing levels directly from `niftyindices.com` (`2015-07-01` to `2026-12-04`, `2,832` trading sessions each, zero missing days) for **Nifty 50**, seven core sectors (**Bank, IT, Auto, Pharma, Realty, FMCG, Metal**), and **Nifty PSU Bank**, in both price-only (`PRI`) and total-return (`TRI`) versions. Raw NSE files are omitted from Git per `niftyindices.com` terms; our download script (`src/download_indices.py`) verifies downloaded series against preserved original SHA-256 digests (`data/index_manifest.csv`, `data/index_manifest.json`) without overwriting the original checksums. Because index prices end on December 4, 2026, the December 4, 2026 `+25 bps` surprise has Day `-1` and Day `0` closes (`n = 40`) while its post-meeting windows are cut off (`n = 39`: `7` tightening, `6` easing).

---

## 3. Method Overview and Deviations from Initial Plan

### 3.1 Statistical Framework

Full formulas appear in **Appendix A**. In brief, our empirical design has four components:

1. **Surprise in basis points (`bps`):** $\text{Surprise}_t = 100 \times (\text{actual rate} - \text{expected rate})$, computed via exact decimal arithmetic. Positive values mean tighter-than-expected policy.
2. **Return windows (cumulative vs. strictly post-Day-0):** Day `0` return `R_0` measures the percentage close-to-close change from Day `-1` to Day `0`. Cumulative multi-day windows `[0,+1]` (`2` sessions) and `[0,+5]` (`6` sessions) compound returns from `Day -1` close and therefore **include** Day `0`. To examine continuation or reversal strictly *after* announcement day, we separately measure `Day +1` (`Day 0` close to `Day +1` close) and **`[+1,+5]`** (`5` sessions from `Day 0` close to `Day +5` close). No `[0,+5]` window overlapped another MPC meeting. We also compute sector returns minus Nifty 50 (`market-relative`) and OLS market-model residuals estimated over `[-120, -21]`.
3. **Move-size tests (`RQ1`):** Comparing Day `0` `|R_0|` across `14` unexpected and `26` expected meetings (plus `1,975` non-event weekdays), we report mean differences in **percentage points (`pp`)**, `95% BCa` bootstrap intervals (`seed = 20261207`, `10,000` event draws, using two-sample Efron Eq. 15.36 jackknife weighting validated against `scipy.stats.bootstrap`), **two-sided permutation *p*-values**, and **Welch's *t*-test *p*-values** allowing unequal variance. Note that permutation shuffling relies on **exchangeability**: under the null hypothesis, surprise and expected labels are assumed interchangeable across meetings, which can be strained if surprises cluster during unusually volatile macro episodes.
4. **Return slopes, volatility controls, and multiplicity (`RQ2` & `RQ3`):** Using OLS with `HC3` small-sample robust standard errors, we estimate announcement-day associations per `+25 bps` (`pp`, `95% CI`). As an added check, we control for **prior 20-session Nifty 50 realized volatility (`[-20, -1]`)**, strictly excluding Day `0`. Holm-Bonferroni adjustment is applied across the `7` core sectors (`PSU Bank` and multi-day windows remain exploratory). Throughout, wide CIs and high *p*-values are **not** interpreted as proof of zero effect.

### 3.2 Actual Deviations from Initial Plan (`METHODOLOGY.md`)

Four practical deviations from `METHODOLOGY.md` are documented transparently:
- **Poll majority equivalence and 3 unquantified Moneycontrol rows:** While `METHODOLOGY.md` emphasized medians over modes, `33` baseline articles report `>50%` majority/unanimous counts (`e.g., 26/44` or `56/61`, which mathematically equal the median) rather than printing the word "median", and `3` Moneycontrol baseline rows lack explicit counts (`2022-06-08`, `2023-10-06`, `2024-10-09`); all `3` are tested separately via an `n = 37` strict sensitivity subset.
- **Extended RBI Bulletin OIS proxy check:** Beyond Annual Report Box III.2 (`n = 19`), we added RBI Nov 2023 Bulletin Table 1 (`n = 40` MPC / `41`), explicitly labeling both as retrospective 2-month OIS proxies.
- **Additional statistical checks:** Peer-review revision fixed the two-sample BCa jackknife scaling to match `scipy.stats.bootstrap` and added Welch's *t*-test, prior 20-day volatility controls, and `[+1,+5]` post-Day-0 return separation.
- **Access & cutoff adaptations:** Seven recent RBI PDFs (`2025-12` to `2026-12`) hit `rbidocs` anti-bot challenges and were checked on `www.rbi.org.in` HTML press release pages; `2026-12-04` multi-day returns are cut off at the December 4 NSE data end date.

---

## 4. Results

### 4.1 Size of Announcement-Day Moves (`RQ1`)

Table 3 and Figure 3 summarize Day `0` absolute returns (`|R_0|`). Across **eight of the nine indices**, average absolute moves were slightly smaller on unexpected days than on expected days; **Nifty Auto** was the sole exception (`1.08%` vs. `1.07%`, difference **`+0.02 pp`**, `95% BCa CI [-0.76, +0.60] pp`, permutation `p = 0.971`, Welch `p = 0.959`).

On **Nifty 50**, average Day `0` movement was `0.59%` on unexpected days versus `0.78%` on expected days (difference **`-0.19 pp`**, `95% CI [-0.61, +0.33] pp`, permutation `p = 0.494`, Welch `p = 0.452`), near non-event weekdays (`0.66%`). On **Nifty Bank**, averages were `0.71%` vs. `0.95%` (difference **`-0.24 pp`**, `95% CI [-0.92, +0.18] pp`, permutation `p = 0.518`, Welch `p = 0.376`). Every Holm-adjusted *p*-value across core sectors equals `1.000`, and wide confidence intervals leaving `±0.4` to `±0.9 pp` shifts plausible mean these data cannot rule out modest differences. Notable swings also occurred on expected days, including `+3.78%` on `2026-04-08` (`Bank +5.67%`), `+2.05%` on `2024-06-07` near national election results, and a broad decline on `2019-06-06` (`Nifty 50 -1.48%`).

| Index | Unexpected Mean (Med.) [n=14] | Expected Mean (Med.) [n=26] | Non-Event Mean [n=1975] | Diff (U - E) (pp) | 95% BCa CI (pp) | Perm *p* | Welch *p* | Holm *p* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Nifty 50** (Market) | 0.59% (0.36%) | 0.78% (0.60%) | 0.66% | -0.19 pp | [-0.61, +0.33] | 0.494 | 0.452 | — |
| **Nifty Bank** | 0.71% (0.53%) | 0.95% (0.54%) | 0.87% | -0.24 pp | [-0.92, +0.18] | 0.518 | 0.376 | 1.000 |
| **Nifty IT** | 0.81% (0.69%) | 1.05% (0.82%) | 0.93% | -0.24 pp | [-0.65, +0.16] | 0.327 | 0.264 | 1.000 |
| **Nifty Auto** | 1.08% (0.79%) | 1.07% (0.76%) | 0.94% | +0.02 pp | [-0.76, +0.60] | 0.971 | 0.959 | 1.000 |
| **Nifty Pharma** | 0.81% (0.77%) | 0.83% (0.70%) | 0.85% | -0.02 pp | [-0.38, +0.40] | 0.935 | 0.933 | 1.000 |
| **Nifty Realty** | 1.37% (1.15%) | 1.40% (1.15%) | 1.33% | -0.03 pp | [-0.86, +0.82] | 0.951 | 0.947 | 1.000 |
| **Nifty FMCG** | 0.74% (0.66%) | 0.79% (0.60%) | 0.70% | -0.04 pp | [-0.39, +0.44] | 0.845 | 0.841 | 1.000 |
| **Nifty Metal** | 1.22% (0.99%) | 1.32% (1.18%) | 1.25% | -0.10 pp | [-0.71, +0.58] | 0.763 | 0.769 | 1.000 |
| *Nifty PSU Bank* | 1.46% (1.16%) | 1.51% (1.15%) | 1.42% | -0.04 pp | [-0.86, +0.77] | 0.923 | 0.921 | — |

*Table 3. Day 0 absolute returns across unexpected decisions (`n=14`), expected decisions (`n=26`), and non-event weekdays (`n=1,975`), with differences and confidence intervals in percentage points (`pp`).*

![Absolute Returns Comparison](../results/figures/fig3_abs_returns_vs_hold_and_nonevent.png)  
*Figure 3. Average Day 0 absolute returns across indices with individual meeting points overlaid.*

### 4.2 Direction of Announcement-Day Returns (`RQ2`)

Table 4 and Figure 4 list all `14` baseline surprises plus the `2` unscheduled meetings lacking polls. Individual-meeting announcement-day associations varied sharply across episodes: June 6, 2025 (`-25 bps`) coincided with broad gains (`Nifty 50 +1.02%`, `Realty +4.68%`), whereas October 5, 2018 (`-25 bps`) coincided with losses across 8 of 9 indices (`Nifty 50 -2.67%`, `Realty -2.73%`) and August 7, 2019 (`-10 bps`) saw losses in 7 of 9 (`Nifty 50 -0.85%`). Tightening surprises in June 2018 (`+0.86%`) and August 2020 (`+0.89%`) accompanied gains, while December 2016 (`+25 bps`) accompanied declines in 7 of 9 indices (`-0.50%`).

| Date | Prev → Act (%) | Exp (%) | Surp (bps) | Poll Sample | Nifty 50 R0 | Bank R0 | Realty R0 | Nifty 50 [0,+5] | Bank [0,+5] | Proxy OIS (Box III.2) |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| `2016-10-04` | 6.50 → 6.25 | 6.50 | -25 | 44 analysts | +0.36% | +0.43% | +0.38% | -1.89% | -3.24% | — |
| `2018-10-05` | 6.50 → 6.50 | 6.75 | -25 | 64 economists | -2.67% | -1.51% | -2.73% | -1.20% | +2.32% | — |
| `2019-02-07` | 6.50 → 6.25 | 6.50 | -25 | 65 economists | +0.06% | -0.06% | -0.07% | -2.86% | -1.58% | — |
| `2023-04-06` | 6.50 → 6.50 | 6.75 | -25 | 62 economists | +0.24% | +0.10% | +2.84% | +0.85% | +3.08% | — |
| `2025-06-06` | 6.00 → 5.50 | 5.75 | -25 | 61 economists | +1.02% | +1.47% | +4.68% | -0.13% | -0.42% | — |
| `2019-08-07` | 5.75 → 5.40 | 5.50 | -10 | 66 economists | -0.85% | -1.14% | -1.43% | +0.91% | +0.70% | — |
| `2022-06-08` | 4.40 → 4.90 | 4.80 | +10 | 15 (MC, no count) | -0.37% | -0.14% | +1.89% | -4.41% | -4.73% | -2 bps |
| `2022-08-05` | 4.90 → 5.40 | 5.25 | +15 | 63 economists | +0.09% | +0.44% | +0.31% | +2.55% | +3.93% | +1 bps |
| `2016-12-07` | 6.25 → 6.25 | 6.00 | +25 | ~60 economists | -0.50% | -1.01% | -1.20% | +0.48% | -0.43% | — |
| `2017-02-08` | 6.25 → 6.25 | 6.00 | +25 | 46 participants | +0.01% | -0.40% | +0.75% | -0.50% | -0.80% | — |
| `2018-06-06` | 6.00 → 6.25 | 6.00 | +25 | 56 economists | +0.86% | +0.44% | +1.51% | +2.49% | +1.49% | — |
| `2019-12-05` | 5.15 → 5.15 | 4.90 | +25 | >70 economists | -0.21% | -0.83% | +0.18% | -0.59% | -0.98% | — |
| `2020-08-06` | 4.00 → 4.00 | 3.75 | +25 | ~2/3 Reuters | +0.89% | +0.62% | +1.09% | +1.79% | +3.19% | +7 bps |
| `2026-12-04` | 5.50 → 6.00 | 5.75 | +25 | 61 economists | +0.20% | +1.33% | +0.10% | cut off | cut off | — |
| *Unscheduled:* | | | | | | | | | | |
| `2020-05-22` | 4.40 → 4.00 | — | *missing* | — | -0.74% | -2.57% | -1.18% | +7.91% | +12.54% | 0 bps |
| `2022-05-04` | 4.00 → 4.40 | — | *missing* | — | -2.29% | -2.49% | -3.27% | -5.28% | -4.07% | +40 bps |

*Table 4. Individual event returns across all 14 baseline poll surprises (`8` tightening, `6` easing) and 2 unscheduled meetings lacking polls. `[0,+5]` reports cumulative six-session returns including Day 0 (`2026-12-04` is cut off by the December 4 data limit); rightmost column shows retrospective Box III.2 2-month OIS proxies.*

![Sector Returns Heatmap](../results/figures/fig4_sector_return_heatmap.png)  
*Figure 4. Day 0 returns (%) across all nine indices for each surprise meeting.*

Linear HC3 regressions show no statistically reliable Day `0` association across any index (Table 5 and Figure 5). On **Nifty 50**, a `+25 bps` surprise carries a slope of **`+0.19 pp`** (`95% CI [-0.44, +0.82] pp`, `p = 0.555`, $R^2 = 0.010$). On **Nifty Bank**, the slope is **`-0.00 pp`** (`95% CI [-0.59, +0.59] pp`, `p = 0.999`). Sector returns minus Nifty 50 show small negative slopes in Pharma (`-0.51 pp`, `p = 0.072`), Realty (`-0.40 pp`), Auto (`-0.20 pp`), and Bank (`-0.19 pp`), with all Holm-adjusted *p*-values `>= 0.504` (Appendix Table A2).

| Index | Slope / +25 bps (pp) | HC3 95% CI (pp) | HC3 *p* | Holm *p* | $R^2$ |
|---|---:|---:|---:|---:|---:|
| **Nifty 50** | +0.19 pp | [-0.44, +0.82] | 0.555 | — | 0.010 |
| **Nifty Bank** | -0.00 pp | [-0.59, +0.59] | 0.999 | 1.000 | 0.000 |
| **Nifty IT** | +0.31 pp | [-0.23, +0.84] | 0.259 | 1.000 | 0.020 |
| **Nifty Auto** | -0.03 pp | [-0.95, +0.89] | 0.950 | 1.000 | 0.000 |
| **Nifty Pharma** | -0.30 pp | [-0.96, +0.35] | 0.363 | 1.000 | 0.027 |
| **Nifty Realty** | -0.19 pp | [-1.40, +1.03] | 0.763 | 1.000 | 0.003 |
| **Nifty FMCG** | +0.35 pp | [-0.29, +0.98] | 0.286 | 1.000 | 0.035 |
| **Nifty Metal** | +0.17 pp | [-0.89, +1.23] | 0.754 | 1.000 | 0.003 |
| *Nifty PSU Bank* | +0.31 pp | [-0.93, +1.55] | 0.628 | — | 0.007 |

*Table 5. Day 0 HC3 linear regression slopes in percentage points (`pp`) per +25 bps economist-poll surprise (`n = 40`).*

![Signed Surprise Scatter Plots](../results/figures/fig5_surprise_scatter_hc3.png)  
*Figure 5. Day 0 returns vs. surprise size for Nifty 50 and Nifty Bank (economist surveys, `n=40`, Panels A–B) and Nifty Bank against Box III.2 retrospective OIS proxies (`n=19`, Panel C).*

### 4.3 Cumulative (`[0,+5]`) vs. Post-Announcement (`Day +1`, `[+1,+5]`) Windows (`RQ3`)

Separating cumulative windows that include Day `0` from post-announcement returns after Day `0` close (`n = 39`, excluding `2026-12-04`) shows neither persistent drift nor sharp reversal (Figure 6A; Appendix Table A2):
- **Cumulative six sessions (`[0,+5]`, from Day `-1` close):** Nifty 50 absolute moves averaged `1.59%` after unexpected vs. `1.49%` after expected decisions (difference `+0.09 pp`, `95% CI [-0.83, +0.95]`, permutation `p = 0.858`, Welch `p = 0.841`), with signed slope `+0.75 pp / +25 bps` (`95% CI [-0.27, +1.78]`, `p = 0.150`); Nifty Bank averaged `2.07%` vs. `1.84%` (`+0.23 pp`, `p = 0.749`), signed slope `+0.18 pp` (`p = 0.810`).
- **Strictly post-Day-0 (`[+1,+5]`, from Day `0` close, plus `Day +1`):** Excluding Day `0` itself, Nifty 50 `[+1,+5]` absolute moves averaged `1.62%` vs. `1.30%` (`+0.33 pp`, `95% CI [-0.56, +1.03]`, permutation `p = 0.537`, Welch `p = 0.437`), with signed slope `+0.54 pp` (`95% CI [-0.48, +1.56]`, `p = 0.301`; `Day +1` slope `+0.24 pp`, `p = 0.340`). Nifty Bank `[+1,+5]` signed slope was `+0.27 pp` (`95% CI [-1.30, +1.85]`, `p = 0.735`), and IT showed `+1.82 pp` (`[-0.36, +4.00]`, `p = 0.102`, Holm `p = 0.717`). Pre-meeting `Day -1` slopes were also flat (`Nifty 50 -0.25 pp`, `p = 0.448`; `Bank -0.26 pp`, `p = 0.276`).

---

## 5. Sensitivity Checks, Volatility Controls, and Retrospective OIS Proxies

Figure 6B and Appendix Table A1 show that announcement-day survey slopes remain statistically indistinct across every sensitivity check:

- **Excluding the 3 unquantified Moneycontrol consensus rows (`n = 37`, `13` surprises):** Removing `2022-06-08`, `2023-10-06`, and `2024-10-09` yields virtually identical estimates (`Nifty 50 +0.21 pp`, `95% CI [-0.42, +0.84]`, `p = 0.518`; `Bank +0.01 pp`, `95% CI [-0.59, +0.61]`, `p = 0.970`).
- **Controlling for prior 20-session market volatility (`[-20, -1]`, excluding Day `0`, `n = 40`):** Prior volatility strongly explains Day `0` Nifty 50 move size (`beta = +1.42`, `p = 0.012`), yet the surprise vs. expected move-size difference remains small and imprecise (`Nifty 50 -0.21 pp`, `95% CI [-0.69, +0.27]`, `p = 0.384`; `Nifty Bank -0.27 pp`, `95% CI [-0.85, +0.31]`, `p = 0.355`; all Holm `p = 1.000`). Signed Day `0` surprise slopes are likewise unchanged (`Nifty 50 +0.18 pp`, `95% CI [-0.47, +0.83]`, `p = 0.589`; `Nifty Bank -0.01 pp`, `95% CI [-0.58, +0.56]`, `p = 0.968`).
- **Other survey checks:** Expanding to `n = 50` or `n = 61`, dropping unscheduled meetings (`n = 60`), substituting the `3` alternative polls (`Nifty 50 +0.15 pp`, `Bank -0.05 pp`), dropping `2020`, using `TRI`, or leaving out any single surprise all keep `p >= 0.385` for Nifty 50 and `>= 0.498` for Bank. In `2022–2026` (`n = 23`), Auto (`-1.03 pp`, `p = 0.009`) and Realty (`-1.84 pp`, `p = 0.029`) reflect the June 2025 cut rally and do not pass Holm correction (`p = 0.064` and `0.177`).

Separately, **retrospective 2-month MIBOR-OIS proxies** yield similar results once unscheduled decisions are separated:

- **Box III.2 OIS proxy (`n = 19`, `2020-03` to `2023-02`):** Yields a `-1.26 pp` Nifty Bank slope (`95% CI [-3.07, +0.54]`, `p = 0.170`, Figure 5C), driven by two excluded unscheduled moves: `2020-03-27` (`Bank +1.81%`, OIS `-24 bps`) and `2022-05-04` (`Nifty 50 -2.29%`, `Bank -2.49%`, OIS `+40 bps`). Among `16` scheduled meetings (`14` nonzero), slopes flip positive (`Nifty 50 +0.69 pp, p = 0.347`; `Bank +0.25 pp, p = 0.885`), and shifting May 4 to May 5 (`15:33 IST` PDF check) erases the Bank pattern (`-0.46 pp, p = 0.308`).
- **Extended Bulletin Nov 2023 OIS proxy (`n = 40` MPC, `2016-10` to `2023-02`):** Regressing Day `0` returns across all `36` nonzero Bulletin entries (`31` small `1–12 bps` drift values plus the `5` Bulletin major surprises `>= 15 bps`) produces a `-1.24 pp` Bank slope (`95% CI [-2.37, -0.11]`, raw `p = 0.031`, **Holm-adjusted `p = 0.219`**, $R^2 = 0.133$) and `-0.51 pp` in Nifty 50 (`p = 0.552`). Adding pre-MPC `2016-08-09` (`n = 41`) gives similar estimates (`Bank -1.21 pp, Holm p = 0.224`), while over `[0,+5]` (`n = 40`) the Bank slope vanishes (`-0.12 pp, p = 0.960`). Most importantly, removing the `3` unscheduled meetings (`n = 37`, `34` nonzero—dropping major surprises `2020-03-27` and `2022-05-04`) reduces Bank's slope to `-0.63 pp` (`p = 0.617`, Holm `p = 1.000`) and shifts Nifty 50 to `+0.40 pp` (`p = 0.634`); shifting May 4 to May 5 (`n = 40`) likewise yields `Bank -0.60 pp` (`p = 0.369`, Holm `p = 1.000`). Even with `40` meetings, this retrospective OIS association hinges on May 4, 2022 and fails multi-sector correction.

![Cumulative Persistence and Sensitivity Forest Plot](../results/figures/fig6_cumulative_persistence_and_robustness.png)  
*Figure 6. Nifty Bank cumulative returns from Day `-1` to Day `+5` (Panel A) and Day 0 OLS slopes across survey and retrospective OIS proxy checks (Panel B).*

---

## 6. Limitations

Five limitations govern interpretation:

1. **Low statistical power:** With only `14` scheduled survey surprises (`n = 13` strictly verified median/majority) within `±25 bps`, `95%` confidence intervals span `±0.4` to `±1.4 pp`. Insignificant *p*-values do not prove zero market reaction.
2. **Uneven sample coverage and excluded events:** Coverage drops to `1/6` in `2020` and `3/7` in `2022`, and `3` unscheduled meetings (`2020-03-27`, `2020-05-22`, `2022-05-04`) lack pre-decision polls (`3` excluded Moneycontrol polls also lack verifiable count breakdowns in accessible snippets). As Section 2.3 shows, exclusions are uneven rather than uniformly quieter on Nifty 50 Day 0 (`0.715%` included vs. `0.649%` excluded).
3. **Daily closes and unmeasured statement guidance:** Daily closes bundle policy announcements with global and domestic trading-day news. Lakdawala and Sengupta (2025) and Gupta et al. (2024) show that RBI policy path communication drives market pricing beyond headline repo moves; because we do not code statement text or intraday quotes, path shocks remain unmeasured.
4. **Retrospective OIS horizon contamination:** Two-month MIBOR-OIS excess returns incorporate realized overnight rates across two post-meeting months and are therefore retrospective proxies rather than clean announcement-window surprises.
5. **End-of-sample cutoff and link decay:** Post-meeting sessions for `2026-12-04` are cut off on December 4, 2026; seven recent `rbidocs` PDFs triggered bot-challenge pages (verified via `www.rbi.org.in` HTML releases), and Moneycontrol/NDTV Profit URLs returned HTTP `403` to automated scripts.

---

## 7. Conclusion

Across `40` pre-announcement poll MPC meetings from October 2016 through December 2026 (`37` strictly verified median/majority plus `3` consensus polls, tested separately), we find no statistical evidence that scheduled repo rate surprises are associated with larger announcement-day stock moves or systematic directional gains or losses on Nifty 50 or NSE sector indices—either on Day `0`, in cumulative `[0,+5]` windows, in strictly post-announcement `[+1,+5]` windows, or after controlling for prior 20-day volatility. Broad sell-offs occurred on some surprise days (`2018-10-05`, `2019-08-07`, `2016-12-07`, unscheduled `2022-05-04`) as well as expected days (`2019-06-06`), but offset across the decade, while retrospective 2-month OIS proxy links depend on off-cycle May 4, 2022 and fail Holm adjustment.

**AI Assistance & Verification Note:** AI coding and research assistants helped check accessible RBI and news URLs, write and revise data-audit, statistical, figure, PDF-build, and table-verification scripts, cross-check table numbers against CSV outputs, and draft plain-English text under documented rules (`METHODOLOGY.md`) and automated tests (`tests/`). The author (Abhijeet Nayak) defined the study scope, provided author attribution, directed peer-review revisions, and holds responsibility for final submission; automated tests verified internal CSV-to-manuscript consistency and accessible links, while an independent line-by-line human verification of all raw articles, scripts, and results remains required before formal journal or preprint submission. Replication scripts and preserved original SHA-256 index manifests (`data/index_manifest.csv`) are included, subject to third-party portal availability (`niftyindices.com`, `rbi.org.in`).

---

## References

- **Bernanke, B. S., & Kuttner, K. N. (2005).** What Explains the Stock Market's Reaction to Federal Reserve Policy? *The Journal of Finance*, 60(3), 1221–1257. DOI: `10.1111/j.1540-6261.2005.00760.x`
- **Efron, B., & Tibshirani, R. J. (1993).** *An Introduction to the Bootstrap*. Chapman & Hall / CRC.
- **Gupta, M., Pawar, A., Kumar, S., Borad, A., & Seet, S. K. (2024).** Equity Markets and Monetary Policy Surprises. *Reserve Bank of India Working Paper Series* No. 03/2024. URL: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=22443
- **Gürkaynak, R. S., Sack, B., & Swanson, E. T. (2005).** Do Actions Speak Louder Than Words? The Response of Asset Prices to Monetary Policy Actions and Statements. *International Journal of Central Banking*, 1(1), 55–93.
- **Holm, S. (1979).** A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
- **John, J., Talwar, B. A., Sachdeva, P., & Bhattacharyya, I. (2023).** Reading the Market's Mind: Decoding Monetary Policy Expectations from Financial Data. *Reserve Bank of India Bulletin*, November 2023. URL: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=22190
- **Kuttner, K. N. (2001).** Monetary Policy Surprises and Interest Rates: Evidence from the Fed Funds Futures Market. *Journal of Monetary Economics*, 47(3), 523–544. DOI: `10.1016/S0304-3932(01)00055-1`
- **Lakdawala, A., & Sengupta, R. (2025).** Measuring Monetary Policy Shocks in Emerging Economies: Evidence from India. *Journal of Money, Credit and Banking*, 57(2–3), 407–437. DOI: `10.1111/jmcb.13144`
- **Lloyd, S. P. (2018).** Overnight Index Swap Market-Based Measures of Monetary Policy Expectations. *Bank of England Staff Working Paper* No. 709.
- **MacKinnon, J. G., & White, H. (1985).** Some Heteroskedasticity-Consistent Covariance Matrix Estimators with Improved Finite Sample Properties. *Journal of Econometrics*, 29(3), 305–325. DOI: `10.1016/0304-4076(85)90158-7`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2016).** Is the Stock Market Impervious to Monetary Policy Announcements: Evidence from Emerging India. *International Review of Economics & Finance*, 46, 166–179. DOI: `10.1016/j.iref.2016.09.007`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2020).** Impact of Monetary Policy on the Indian Stock Market: Does the Devil Lie in the Detail? *Indian Economic Review*, 55(1), 27–50. DOI: `10.1007/s41775-020-00078-2`
- **Reserve Bank of India (2023).** Box III.2: Decoding Policy Expectations of Market Participants. *Annual Report 2022–23*, Chapter III. URL: https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1374

---

## Appendix A: Technical Formulas

**Surprise in basis points (`Decimal` math):**

$$\text{Surprise}_t = 100 \times \left(r_t^{\text{actual}} - r_t^{\text{expected}}\right)$$

**Event-window compounded returns (cumulative `[0,+k]` vs. post-Day-0 `[+1,+5]`, without forward-filling):**

$$R_{i, [0,+k]} = 100 \times \left(\frac{P_{i, t_0+k}}{P_{i, t_0-1}} - 1\right) \text{ for } k \in \{0, 1, 5\}, \qquad R_{i, [+1,+5]} = 100 \times \left(\frac{P_{i, t_0+5}}{P_{i, t_0}} - 1\right)$$

**Prior 20-session market volatility (`[-20, -1]`, excluding Day 0) and market-model residual (`[-120, -21]`):**

$$R_{i, 0}^{\text{rel}} = R_{i, 0} - R_{\text{Nifty50}, 0}, \qquad \text{AR}_{i, 0} = R_{i, 0} - \left(\hat{\alpha}_{i,t} + \hat{\beta}_{i,t} R_{\text{Nifty50}, 0}\right)$$

**HC3 linear regression, two-sample BCa weighting, and Holm-Bonferroni correction:**

$$R_{i, w} = \gamma_0 + \gamma_1 \left(\frac{\text{Surprise}_t}{25}\right) + \varepsilon_{i, t}$$

Standard errors use MacKinnon and White (1985) `HC3` covariance estimators; volatility-controlled specifications add prior 20-day Nifty 50 SD. Two-sample BCa confidence intervals use Efron & Tibshirani (1993, Eq. 15.36) sample-weighted jackknife influence (`scipy.stats.bootstrap`). Across $m = 7$ core sectors ordered by *p*-value $p_{(1)} \le \dots \le p_{(7)}$, Holm-adjusted *p*-values equal $p_{\text{Holm}, (j)} = \max_{r \le j} \min(1, (m - r + 1) p_{(r)})$.

---

## Appendix B: Secondary Results and Sensitivity Checks

| Specification / Sample | *n* | Nonzero | Nifty 50 Slope (pp) [95% CI] | N50 *p* | Nifty Bank Slope (pp) [95% CI] | Bank *p* |
|---|---:|---:|---:|---:|---:|---:|
| **Baseline Pre-Decision Poll Sample (MPC)** | 40 | 14 | +0.19 pp [-0.44, +0.82] | 0.555 | -0.00 pp [-0.59, +0.59] | 0.999 |
| Verified Median/Majority Only (excl. 3 MC consensus) | 37 | 13 | +0.21 pp [-0.42, +0.84] | 0.518 | +0.01 pp [-0.59, +0.61] | 0.970 |
| Prior 20-Day Volatility Control ([-20, -1]) | 40 | 14 | +0.18 pp [-0.47, +0.83] | 0.589 | -0.01 pp [-0.58, +0.56] | 0.968 |
| All Verified Pre-Announcement MPC | 50 | 14 | +0.19 pp [-0.42, +0.81] | 0.535 | +0.00 pp [-0.58, +0.59] | 0.987 |
| Broad Documented MPC | 61 | 15 | +0.17 pp [-0.38, +0.72] | 0.541 | -0.13 pp [-0.71, +0.46] | 0.676 |
| Broad MPC Scheduled-Only | 60 | 14 | +0.19 pp [-0.42, +0.80] | 0.535 | -0.00 pp [-0.58, +0.58] | 0.999 |
| Alternative Economist Polls (`alt` CSV) | 40 | 14 | +0.15 pp [-0.45, +0.75] | 0.627 | -0.05 pp [-0.61, +0.51] | 0.862 |
| Excluding 2020 COVID Year | 39 | 13 | +0.14 pp [-0.52, +0.80] | 0.678 | -0.04 pp [-0.67, +0.60] | 0.914 |
| Early Subperiod (2016–2021) | 17 | 9 | +0.47 pp [-0.42, +1.35] | 0.300 | +0.09 pp [-0.55, +0.74] | 0.777 |
| Recent Subperiod (2022–2026) | 23 | 5 | -0.33 pp [-0.83, +0.18] | 0.201 | -0.01 pp [-1.07, +1.06] | 0.987 |
| Total Return Index (`TRI`, Main MPC) | 40 | 14 | +0.19 pp [-0.44, +0.82] | 0.552 | -0.00 pp [-0.59, +0.59] | 0.999 |
| Retrospective OIS Proxy: Box III.2 Scheduled Only | 16 | 14 | +0.69 pp [-0.74, +2.12] | 0.347 | +0.25 pp [-3.17, +3.67] | 0.885 |
| Retrospective OIS Proxy: Box III.2 All Meetings | 19 | 16 | -0.72 pp [-3.19, +1.74] | 0.564 | -1.26 pp [-3.07, +0.54] | 0.170 |
| Retrospective OIS Proxy: Bulletin Scheduled MPC | 37 | 34 | +0.40 pp [-1.24, +2.03] | 0.634 | -0.63 pp [-3.11, +1.84] | 0.617 |
| Retrospective OIS Proxy: Bulletin All MPC (`2016–2023`) | 40 | 36 | -0.51 pp [-2.17, +1.16] | 0.552 | -1.24 pp [-2.37, -0.11] | 0.031 |
| Retrospective OIS Proxy: Bulletin MPC (May 4 -> May 5) | 40 | 36 | +0.12 pp [-0.60, +0.84] | 0.745 | -0.60 pp [-1.89, +0.70] | 0.369 |

*Table A1. Sensitivity of Day 0 HC3 OLS slopes in percentage points (`pp`) per +25 bps surprise (`Holm p = 0.219` for Bulletin All MPC Nifty Bank; `>= 0.470` across all other shown specs). Retrospective OIS proxy `Nonzero` values count all non-zero 2-month excess returns (`31` small `1–12 bps` drift values plus the `5` major Bulletin surprises `|ER| >= 15 bps`).*

| Index | Mkt-Rel. (*p*) | Mkt-Model (*p*) | `[0,+1]` (*p*) | `[0,+5]` (*p*) | `[+1,+5]` Post (*p*) | `Day +1` (*p*) | `[+1,+5]` \|R\| Perm *p* |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Nifty 50** | — | — | +0.45 pp (0.251) | +0.75 pp (0.150) | +0.54 pp (0.301) | +0.24 pp (0.340) | 0.537 |
| **Nifty Bank** | -0.19 pp (0.285) | -0.19 pp (0.325) | +0.03 pp (0.944) | +0.18 pp (0.810) | +0.27 pp (0.735) | +0.13 pp (0.634) | 0.355 |
| **Nifty IT** | +0.12 pp (0.789) | +0.27 pp (0.384) | +0.50 pp (0.102) | +2.00 pp (0.066) | +1.82 pp (0.102) | +0.32 pp (0.410) | 0.676 |
| **Nifty Auto** | -0.22 pp (0.416) | -0.20 pp (0.470) | +0.36 pp (0.575) | +0.46 pp (0.667) | +0.38 pp (0.739) | +0.28 pp (0.606) | 0.318 |
| **Nifty Pharma** | -0.49 pp (0.084) | -0.51 pp (0.072) | -0.27 pp (0.481) | +0.48 pp (0.700) | +0.76 pp (0.473) | +0.03 pp (0.922) | 0.813 |
| **Nifty Realty** | -0.38 pp (0.344) | -0.40 pp (0.288) | -0.17 pp (0.888) | -0.12 pp (0.930) | +0.04 pp (0.970) | +0.01 pp (0.993) | 0.972 |
| **Nifty FMCG** | +0.16 pp (0.353) | +0.16 pp (0.316) | +0.78 pp (0.056) | +0.73 pp (0.115) | +0.42 pp (0.390) | +0.47 pp (0.086) | 0.626 |
| **Nifty Metal** | -0.02 pp (0.947) | -0.14 pp (0.565) | +0.98 pp (0.331) | +0.35 pp (0.746) | +0.12 pp (0.891) | +0.76 pp (0.185) | 0.753 |
| *Nifty PSU Bank* | +0.12 pp (0.772) | +0.07 pp (0.828) | -0.27 pp (0.758) | +0.91 pp (0.585) | +0.71 pp (0.636) | -0.46 pp (0.435) | 0.212 |

*Table A2. Secondary benchmark-adjusted slopes, cumulative windows including Day 0 (`[0,+1]`, `[0,+5]`, `n=39`), strictly post-announcement windows after Day 0 close (`[+1,+5]`, `Day +1`, `n=39`), and `[+1,+5]` absolute-return permutation *p*-values (`[0,+5]` `|R|` permutation *p* `>= 0.520`, pre-meeting `Day -1` Nifty 50 `-0.25 pp, p=0.448`, Bank `-0.26 pp, p=0.276`). All Holm-adjusted *p*-values across the 7 core sectors are `>= 0.390`.*
