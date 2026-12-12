# Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026

**Author:** Abhijeet Nayak  
**Date:** December 12, 2026  
**Data cutoff:** December 4, 2026 (index closes). Independent audit through December 9, 2026.  
**Status:** Audit draft with preliminary concurrent-news sensitivity. Publication clearance pending.

**Keywords:** Reserve Bank of India, Monetary Policy Committee, repo rate surprises, economist polls, Overnight Indexed Swaps, Indian stock market, sector returns, event study  
**Repository:** https://github.com/abhi06032005/rbi-market-reaction-research  
**Code & Data:** Scripts, audit records, tests, figures, and result tables are included in this repository (`src/`, `data/`, `tests/`, `results/`, `paper/`).

---

## Abstract

We examine whether unexpected changes in the Reserve Bank of India's repo rate are associated with larger movements in Indian equities. We matched 63 Monetary Policy Committee decisions from October 2016 through December 2026 to official resolutions. An independent check retained 38 of the original 40 economist polls. In those 38 meetings, average absolute Nifty 50 returns were 0.40% on unexpected-decision days and 0.78% on expected-decision days. The difference was −0.38 percentage points. The bootstrap interval excluded zero, although the Welch and permutation tests did not reject equality. All 38 meetings, including April 8, 2026, enter the main analysis. In a separate sensitivity that omits April 8, the gap was −0.26 points and the interval included zero. Ceasefire news that day is a potential confounder. A preliminary seven-date news exclusion gives −0.08 pp (95% BCa [−0.35, +0.18]); an expanded nine-date exclusion gives −0.14 pp [−0.41, +0.14]. Both diagnostics are exploratory. We find no statistically significant evidence that unexpected decisions are associated with larger announcement-day moves. Signed estimates are imprecise and a pre-announcement association cautions against a causal interpretation. We discuss retrospective swaps separately because they incorporate subsequent interest rates. Fresh index histories were verified for 11 of 18 series, and redistribution rights remain unresolved.

---

## 1. Introduction

Central bank interest rate decisions attract close market attention. In the United States, Bernanke and Kuttner (2005) found that an unexpected `0.25` percentage point policy cut was associated with roughly a `1%` stock gain, whereas Gürkaynak, Sack, and Swanson (2005) found a distinct effect of forward guidance, particularly on longer-term U.S. Treasury yields.

Evidence from India suggests modest, context-dependent equity responses. For 2004–2014, Prabu, Bhattacharyya, and Ray (2016) found a weak overall link between unexpected RBI rate decisions and broad equity returns, while Prabu, Bhattacharyya, and Ray (2020) observed clearer announcement-day sensitivity in banking and real estate than in IT, metals, consumer staples, or pharmaceuticals. More recently, Khuntia and Hiremath (2019) reported that Indian stocks respond to unexpected scheduled announcements and unscheduled announcements. Lakdawala and Sengupta (2025) constructed high-frequency target and path (communication) shocks for RBI meetings using Overnight Indexed Swap (OIS) data and narrative analysis, finding that Indian bond and stock responses vary across governor regimes. Gupta et al. (2024) similarly reported that Indian equities respond primarily to changes in future policy expectations rather than headline rate changes alone.

India's six-member Monetary Policy Committee (MPC) announced 63 repo-rate decisions from October 2016 through December 2026. We pair verified economist polls with daily Nifty 50 and sector index closes. The audit tracks which expectations were public before each decision and preserves the original estimates for comparison.

Keeping economist polls strictly separate from retrospective market swap proxies, we ask three observational questions:

1. **Move size:** Do Nifty 50 and sector indices show larger Day 0 absolute returns on unexpected MPC days than on expected MPC days?
2. **Direction:** Is a higher- or lower-than-expected repo rate associated with negative or positive Day 0 returns?
3. **Timing:** Do patterns appear or reverse when separating cumulative windows including announcement day (`[0,+1]`, `[0,+5]`) from returns strictly after announcement day (`Day +1`, `[+1,+5]`)?

---

## 2. Data and Audit

### 2.1 RBI Announcements and Trading-Day Mapping

We matched the 63 public MPC repo-rate decisions to event-specific RBI resolutions. The preceding decision established the previous rate, and the first resolution explicitly stated its starting rate. The November 3, 2022 meeting under Section 45ZN concerned a report to the government. It did not produce a public repo-rate decision. Four pre-MPC events remain in a supplementary file.

The trading session was mapped using the decision date and the best time in the ledger. Evidence for precise times varies. RBI notices establish scheduled times for some meetings. Contemporaneous reporting places the May 4, 2022 address at 14:00 IST, before market close. The PDF creation time of 15:33 is document metadata. The August 6, 2020 address was scheduled for noon IST. This corrects the ledger's previous 10:00 value and leaves the daily session assignment unchanged. Daily close-to-close returns include trading before intraday announcements.

### 2.2 Rechecking Economist Polls and Retrospective OIS Proxies

The main sample contains all 38 meetings with a verified RBI decision and a verified poll published before the decision. It includes April 8, 2026. Eligibility depends on source verification and publication timing. Two of the 40 original poll observations did not meet this standard. The October 5, 2018 poll reported 35 of 64 expecting a hike without establishing that the median was a 25 bp hike. The August 6, 2020 report gave an approximate majority for a cut without an exact sample size, and contemporaneous polls disagreed. Both appear in the original comparison in Appendix B. The evidence ledger records source and timing checks.

The December 7, 2026 freeze (`data/event_source_audit.csv`, `data/exclusions.csv`) classified all `63` MPC decisions using `audit_status` labels in the CSV files into five groups:

- **Original pre-decision poll sample (`verified_pre_median`, `n = 40`):** Latest accessible pre-announcement Reuters, Bloomberg, or Moneycontrol report establishing an explicit median (`5`) or a reported majority (`35`) under the original classification. Across these `40` meetings, `14` differed from the RBI decision (`8` tightening and `6` easing) and `26` matched forecasts (`19` rate holds and `7` expected rate cuts or hikes).
- **Other verified pre-announcement sources (`verified_pre_other`, `n = 10`):** Early prior-round surveys (`2019-10-04`), single-bank research notes (`2020-02-06`), and pre-meeting qualitative previews or polls lacking a directly verified breakdown.
- **Retrospective recaps only (`retrospective_only`, `n = 9`):** Articles published or rewritten after the announcement.
- **Blocked / unverified links (`unverified`, `n = 2`):** Links returning `HTTP 403` access errors without an open pre-meeting mirror (`2020-03-27` emergency cut and `2020-12-04`; an inaccessible KELO link on `2022-08-05` was replaced by an Economic Times mirror, and blocked links on `2022-06-08`, `2023-10-06`, and `2024-10-09` were verified via open syndicated mirrors).
- **Unscheduled meetings lacking surveys (`missing`, `n = 2`):** Inter-meeting announcements on `2020-05-22` and `2022-05-04` with no pre-meeting poll.

**Selected cases.** The June 2022 Bloomberg poll reported a median of 4.80% across 37 economists. In the October 2023 Reuters poll, 70 of 71 expected 6.50%. The October 2024 Reuters poll reported 63 of 76 economists expecting 6.50%. Moneycontrol's September 2022 poll was first published at 14:08 IST and updated at 19:42 IST on September 28. Both times were before the September 30 decision. All 20 respondents forecast a 50 bp hike.

**Retrospective two-month market OIS proxies (kept separate):** Because unscheduled decisions lack pre-meeting surveys, we examine two RBI OIS datasets separately from economist polls: **RBI Box III.2** (`19` meetings, `2020-03` to `2023-02`, including `3` unscheduled meetings) and **Extended RBI Bulletin Nov 2023 Table 1** (John et al., 2023; `41` total rows = `1` pre-MPC on `2016-08-09` plus `40` MPC meetings, `37` scheduled). Both measure the `2-month MIBOR-OIS excess return`: the fixed rate on a two-month swap minus the realized compounded overnight MIBOR over the contract, summarized by the RBI as an average tied to each policy date (`surprise = -excess return`). Across `40` Bulletin MPC events, `36` have nonzero excess returns (`11` tightening, `25` easing) and `4` equal `0 bps`; `31` ordinary meetings show small `1–12 bps` drift, whereas the Bulletin highlights **five major surprises (`|excess return| >= 15 bps`)**: `2018-10-05` (`ER +15`, OIS `-15 bps`), `2020-03-27` (`+24 / -24 bps`), `2022-02-10` (`+17 / -17 bps`), `2022-05-04` (`-40 / +40 bps`), and `2022-09-30` (`-15 / +15 bps`). Crucially, because the realized floating leg incorporates rates observed after the announcement, these OIS values absorb post-meeting liquidity shifts, follow-on speeches, and macro news—so they are **retrospective proxies**, not clean announcement-time monetary shocks (unlike the intraday/event-window decompositions in Gürkaynak et al., 2005 and Lakdawala & Sengupta, 2025).

| Sample / Category | Meetings | Unexpected / Nonzero OIS | Expected / Zero OIS | No Survey |
|---|---:|---:|---:|---:|
| **All Checked Economist-Poll Events** (`2016-02` to `2026-12`) | **67** | **15** | **50** | **2** |
| Pre-MPC Context (`pre_MPC`, `2016-02` to `2016-08`) | 4 | 0 | 4 | 0 |
| **MPC Era Economist Polls (`2016-10` to `2026-12`) Total** | **63** | **15** | **46** | **2** |
| — Original Pre-Decision Poll Sample (`verified_pre_median`: `5` med., `35` maj.) | **40** | **14** (8 tight, 6 ease) | **26** (19 holds, 7 changes) | **0** |
| — Other Verified Pre-Announcement (`verified_pre_other`) | 10 | 0 | 10 | 0 |
| — All Verified Pre-Announcement MPC (`all_verified_pre_mpc`) | 50 | 14 | 36 | 0 |
| — Post-Announcement Recap Only (`retrospective_only`) | 9 | 0 | 9 | 0 |
| — Unverified / Blocked Links (`unverified`: `2020-03-27`, `2020-12-04`) | 2 | 1 | 1 | 0 |
| — Broad Documented MPC Sample (`broad_documented_mpc`) | 61 | 15 | 46 | 0 |
| — Unscheduled Missing Survey (`missing`: `2020-05-22`, `2022-05-04`) | 2 | — | — | 2 |
| **Retrospective Market OIS Proxy: RBI Box III.2** (`2020-03` to `2023-02`) | **19** | **16 nonzero** (`4` major; 4 tight, 12 ease) | **3** | **0** |
| **Retrospective Market OIS Proxy: RBI Bulletin MPC** (`2016-10` to `2023-02`) | **40** | **36 nonzero** (`5` major; 11 tight, 25 ease) | **4** | **0** |

*Table 1. Audit classification of all 67 announcements and separate retrospective 2-month OIS proxy samples (Bulletin Table 1 also includes `2016-08-09` pre-MPC, making 41 total rows; all 19 Box III.2 rows match Bulletin Table 1). Market OIS proxies are never pooled with economist polls.*

![Official RBI Repo Rate Path and Surprises](../results/figures/fig1_event_timeline.png)  
*Figure 1. Official RBI repo rate path (Panel A) and survey surprises in the original ledger in basis points (Panel B), 2016–2026.*

### 2.3 Selection Bias: Annual Coverage and Included vs. Excluded Meetings

The main sample covers 38 of 63 decisions. It contains no meetings in 2020 and three of seven in 2022, compared with 17 of 18 from 2024 through 2026. Figure 2 and Table 2 show how coverage varied in the original 40-meeting comparison. The main and original samples have different included-versus-excluded return comparisons, reported in Section 4.2.

![Audit Status and Surprise Distribution](../results/figures/fig2_surprise_and_audit_coverage.png)  
*Figure 2. Audit classification across all 67 events (Panel A) and the original poll sample’s surprise distribution (`n=40`, Panel B).*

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

*Table 2. Annual MPC poll coverage (2016–2026) comparing all 63 announcements with the 40 included and 23 excluded meetings in the original comparison. Average Nifty 50 Day 0 absolute returns are `0.715%` (`n=40` included) versus `0.649%` (`n=23` excluded: `0.585%` across 20 scheduled exclusions, `1.082%` across 3 unscheduled exclusions).*

### 2.4 Official NSE Stock Index Data

The original study used daily closing levels from `niftyindices.com` (`2015-07-01` to `2026-12-04`, `2,832` trading sessions each, identical recorded calendars) for **Nifty 50**, seven core sectors (**Bank, IT, Auto, Pharma, Realty, FMCG, Metal**), and **Nifty PSU Bank**, in both price-only (`PRI`) and total-return (`TRI`) versions. Eleven normalized series fetched during the audit matched the committed SHA-256 values. Written permission for automated collection or redistribution was not established, so collection was stopped. Seven series still require permitted histories for an independent replication. Boundaries and permissions are detailed in the reproducibility report. The December 4, 2026 surprise is included for Day −1 and Day 0. The price series end at its announcement-day close, leaving 37 verified meetings for later windows.

---

## 3. Method Overview and Deviations from Initial Plan

### 3.1 Statistical Framework

Full formulas appear in **Appendix A**. In brief, our empirical design has four components:

1. **Surprise in basis points (`bps`):** $\text{Surprise}_t = 100 \times (\text{actual rate} - \text{expected rate})$, computed via exact decimal arithmetic. Positive values mean tighter-than-expected policy.
2. **Return windows (cumulative vs. strictly post-Day-0):** Day `0` return `R_0` measures the percentage close-to-close change from Day `-1` to Day `0`. Cumulative multi-day windows `[0,+1]` (`2` sessions) and `[0,+5]` (`6` sessions) compound returns from `Day -1` close and therefore **include** Day `0`. To examine continuation or reversal strictly *after* announcement day, we separately measure `Day +1` (`Day 0` close to `Day +1` close) and **`[+1,+5]`** (`5` sessions from `Day 0` close to `Day +5` close). No `[0,+5]` window overlapped another MPC meeting. We also compute sector returns minus Nifty 50 (`market-relative`) and OLS market-model residuals estimated over `[-120, -21]`.
3. **Move-size tests.** We subtract the mean absolute Day 0 Nifty 50 return for the 26 expected decisions from the mean for the 12 unexpected decisions. We report the gap in percentage points with a 95% bias-corrected and accelerated (BCa) bootstrap interval, a two-sided Welch test and a two-sided permutation test. Bootstrap and permutation calculations use 10,000 draws and seed 20261207. The permutation test assumes exchangeability, meaning that the two labels could be shuffled under its null. We apply the same methods to the April 8 sensitivity and to each single-meeting omission. The main estimate uses all 38 meetings.
4. **Return slopes, volatility controls, and multiplicity (`RQ2` & `RQ3`):** Using OLS with `HC3` small-sample robust standard errors, we estimate announcement-day associations per `+25 bps` (`pp`, `95% CI`). As an added check, we control for **prior 20-session Nifty 50 realized volatility (`[-20, -1]`)**, strictly excluding Day `0`. Inference for the 38-meeting sample uses a Student t reference with residual degrees of freedom. Holm-Bonferroni adjustment in the original analysis is applied across the `7` core sectors (`PSU Bank` and multi-day windows remain exploratory). Throughout, wide CIs and high *p*-values are **not** interpreted as proof of zero effect.

### 3.2 Actual Deviations from Initial Plan (`METHODOLOGY.md`)

Four practical deviations from `METHODOLOGY.md` are documented transparently:
- **Poll majority equivalence:** While `METHODOLOGY.md` emphasized explicit medians over modes, `5` baseline polls report explicit or derived medians and `35` report strict `>50%` majority or unanimous counts (e.g., `26/44` or `56/61`, which mathematically pin down the sample median without printing the word "median").
- **Extended RBI Bulletin OIS proxy check:** Beyond Annual Report Box III.2 (`n = 19`), we added RBI Nov 2023 Bulletin Table 1 (`n = 40` MPC / `41`), explicitly labeling both as retrospective 2-month OIS proxies.
- **Additional statistical checks:** The original analysis adjusted the two-sample BCa jackknife scaling to match `scipy.stats.bootstrap` and added Welch's *t*-test, prior 20-day volatility controls, and `[+1,+5]` post-Day-0 return separation.
- **Access & cutoff adaptations:** Seven recent RBI PDFs (`2025-12` to `2026-12`) hit `rbidocs` anti-bot challenges and were checked on `www.rbi.org.in` HTML press release pages; `2026-12-04` multi-day returns are cut off at the December 4 NSE data end date.

---

## 4. Results

### 4.1 Main Analysis and April 8 Sensitivity

The main analysis includes all 38 verified meetings, including April 8, 2026. The separate April 8 sensitivity tests how much the result depends on one session with major concurrent news.

| Nifty 50, announcement day | Main analysis | Sensitivity excluding April 8 |
|---|---:|---:|
| Meetings | 38 | 37 |
| Unexpected / expected | 12 / 26 | 12 / 25 |
| Mean absolute return, unexpected | 0.397% | 0.397% |
| Mean absolute return, expected | 0.780% | 0.660% |
| Difference, unexpected minus expected | −0.384 pp | −0.264 pp |
| 95% BCa bootstrap interval | [−0.831, −0.078] pp | [−0.555, +0.017] pp |
| Welch p-value, two-sided | 0.051 | 0.089 |
| Permutation p-value, two-sided | 0.127 | 0.140 |

*Table 3. Nifty 50 announcement-day absolute returns. The difference is in percentage points (pp). Both columns use the same estimation and testing methods.*

On April 8, 2026, the RBI held its repo rate at 5.25%, as expected. Reuters reported a two-week US–Iran ceasefire, falling oil prices, rising Asian equities and a 3.45% Nifty 50 gain as of 10:11 IST. Official U.S. and European Council statements corroborate the ceasefire. Associated Press independently reported the oil and Asian equity moves. Moneycontrol reported lower oil futures at 08:18 IST. NDTV Profit reported that the Nifty 50 was up as much as 3.5% at 09:15 IST and recorded the RBI decision at 10:00 IST. The April 8 Government of India market monitor confirms the prior close of 23,123.65 and the new close of 23,997.35 (+3.78%). The ceasefire is a potential confounder. The timing and the daily returns cannot establish what caused the observed equity move.

[Reuters](https://www.marketscreener.com/news/indian-shares-hold-gains-after-rbi-rate-pause-iran-ceasefire-lifts-sentiment-ce7e50dada81f02d) | [RBI resolution](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62514) | [U.S. statement](https://www.govinfo.gov/content/pkg/DCPD-202600236/html/DCPD-202600236.htm) | [European Council statement](https://www.consilium.europa.eu/en/press/press-releases/2026/04/08/leaders-statement-on-the-two-week-ceasefire-concluded-between-the-united-states-and-iran/) | [Associated Press](https://halifax.citynews.ca/2026/04/08/asian-benchmarks-jump-after-oil-prices-sink-in-response-to-the-iran-ceasefire/) | [NDTV Profit](https://www.ndtvprofit.com/markets/stock-market-live-updates-share-market-news-today-sensex-nifty-gift-nifty-us-iran-ceasefire-impact-q4-updates-rbi-mpc-rate-decision-fno-11326010) | [Moneycontrol pre-open coverage](https://www.moneycontrol.com/news/business/markets/gift-nifty-jumps-3-on-us-iran-ceasefire-signals-strong-opening-for-sensex-nifty50-13882978.html) | [April 8 Government of India market monitor](https://dipam.gov.in/dipam_docs/mrktMnitr/Market_Monitor-08.04.2026.pdf)

April 8 was an expected decision with a large return. Omitting it lowers the expected group’s mean from 0.780% to 0.660% and leaves the unexpected group’s mean unchanged. The estimated gap moves 0.120 pp toward zero. The bias-corrected and accelerated (BCa) bootstrap resamples observations within each group. Changing the expected group changes the center and shape of that resampling distribution. The expected group also becomes less variable. The interval narrows, and the smaller gap puts its upper bound just above zero.

Welch’s test estimates uncertainty using the variance of each group. The permutation test shuffles group labels and assumes they are exchangeable under the null. Neither test is the direct counterpart of the BCa interval, so their 5% decisions can differ. In the main analysis, Welch is close to 0.05 and the permutation p-value is higher. Both p-values remain above 0.05 in the April 8 sensitivity. Taken together, these checks show how much a large return on one day can affect a daily comparison. They provide no basis for attributing the day’s return exclusively to monetary policy.

We recalculated the gap, BCa interval and both p-values after omitting each expected and each unexpected meeting in turn. The gap ranged from −0.440 pp (omitting the unexpected decision on June 6, 2025) to −0.264 pp (omitting the expected decision on April 8, 2026). April 8 was the only omission that moved the BCa interval across zero. Welch p-values fell below 0.05 in 13 of 38 checks, while all permutation p-values remained above 0.05. These overlapping samples show the influence of individual meetings. All 38 verified meetings remain in the main estimate.

![Nifty 50 main estimate and April 8 sensitivity](../results/figures/nifty50_day0_sensitivity.png)
*Figure 3. Differences in mean absolute return with 95% BCa intervals. A negative gap means smaller moves on unexpected-decision days. The first two rows compare the complete verified sample with the April 8 omission. The remaining rows show other comparisons.*

### 4.1.1 Exploratory concurrent-news sensitivity

The preliminary news review found additional plausible non-RBI influences: DHFL credit stress (June 6, 2019), Omicron relief (December 8, 2021), overnight Powell remarks (February 8, 2023), election aftermath (June 7, 2024), yen carry-trade unwinding (August 8, 2024), and US tariffs (April 9, 2025), in addition to the April 8, 2026 ceasefire. All seven were expected decisions. A broader diagnostic adds the global equity rout (February 7, 2018) and US-China trade tensions (August 7, 2019), the latter an unexpected decision. The source ledger records contemporaneous reporting and timing limitations.

| Specification | n (unexpected / expected) | Gap (pp) | 95% BCa interval (pp) | Welch p | Permutation p |
|---|---:|---:|---:|---:|---:|
| All verified meetings | 38 (12 / 26) | −0.384 | [−0.831, −0.078] | 0.051 | 0.127 |
| Exclude April 8, 2026 | 37 (12 / 25) | −0.264 | [−0.555, +0.017] | 0.089 | 0.140 |
| Exclude seven initial flagged dates | 31 (12 / 19) | −0.081 | [−0.350, +0.182] | 0.567 | 0.585 |
| Expanded nine-date exclusion | 29 (11 / 18) | −0.137 | [−0.405, +0.139] | 0.346 | 0.385 |

We apply the existing statistical procedure to the frozen Nifty 50 return panel: 10,000 BCa bootstrap and absolute-gap permutation draws, seed 20261207, and Welch's unequal-variance test. The gap magnitude falls by about 79% in the seven-date diagnostic and 64% in the expanded diagnostic; both intervals cross zero. The exclusions are exploratory and post hoc. Only 15 of 63 MPC dates have preliminary source notes, including two outside the primary sample and four context-only dates; 48 are explicitly unscreened. We do not interpret these results as causal estimates or a systematic control for news. The baseline remains unchanged. A common, outcome-blind review of all decision dates, with documented event timing, is needed to improve this diagnostic.

[News source ledger](../data/news_overlap_audit.csv) · [Audit methods](../NEWS_OVERLAP_AUDIT.md) · [Aggregate results](../results/tables/nifty50_news_overlap_sensitivity.csv)

### 4.2 Other Results for the Verified Sample

In the main sample, the signed Nifty 50 slope was −0.15 pp per +25 bps (HC3 Student t p = 0.358). The Nifty Bank absolute-return gap was −0.30 pp (BCa interval [−1.01, +0.12] pp).

The non-event Nifty 50 benchmark is 0.663% across 1,975 sessions, which include eight special weekend sessions. A literal weekday restriction gives 0.665% across 1,967 sessions. The source-qualified included and excluded meetings averaged 0.659% and 0.740%, respectively. The order reverses relative to the original coverage comparison.

The signed Day −1 slope in the 38-meeting sample is −0.57 pp per +25 bps (HC3 Student t p = 0.0003, exploratory). It may reflect anticipation, common news, sample selection or influential events. The prior-day association and the changes in signed estimates across samples weaken an announcement-based interpretation. Cumulative Day 0 through Day +5 and post-announcement Days +1 through +5 have 37 complete source-qualified events. The signed slopes in those windows were +0.58 and +0.74 pp per +25 bps (p = 0.377 and 0.216). Hours and calendar completeness still need review before submission.

---

## 5. Limitations

1. **Small sample.** The 38 verified meetings contain 12 surprises. Estimates across indices and return windows can be imprecise, and a single large observation can shift the result.
2. **Uneven coverage.** The main sample has no verified meetings in 2020 and three of seven in 2022. The included and excluded days may differ in ways that affect comparisons across economic conditions.
3. **Daily closes and unmeasured statement guidance:** Close-to-close returns capture the full trading day, including moves before the policy decision. The April 8 sensitivity illustrates how global news can affect a daily comparison, even when the repo rate matches forecasts. Lakdawala and Sengupta (2025) and Gupta et al. (2024) find that measures of the expected path of monetary policy are associated with asset prices. The poll surprise here measures the current decision only.
4. **Retrospective OIS horizon contamination:** Two-month MIBOR-OIS excess returns incorporate realized overnight rates across two post-meeting months and are therefore retrospective proxies rather than clean announcement-window surprises.
5. **End-of-sample cutoff and link decay:** Post-meeting sessions for `2026-12-04` are cut off on December 4, 2026; seven recent `rbidocs` PDFs triggered bot-challenge pages (verified via `www.rbi.org.in` HTML releases), and the evidence ledger identifies alternative copies used during the independent check.

---

## 6. Conclusion

We find no statistically significant evidence that unexpected repo decisions are associated with larger Nifty 50 announcement-day moves in the source-qualified sample. The all-38 main analysis gives a gap of −0.384 pp (95% BCa [−0.831, −0.078]). The separate 37-meeting April 8 sensitivity gives −0.264 pp (95% BCa [−0.555, +0.017]). Welch p-values were 0.051 and 0.089, and permutation p-values were 0.127 and 0.140. The ceasefire was concurrent news that may have affected equities independently of the RBI decision. Close-to-close returns cannot isolate its contribution or the effect of monetary policy. The additional news-overlap diagnostics yield gaps of −0.081 pp (seven dates omitted) and −0.137 pp (nine omitted); both intervals include zero. The review is incomplete and post hoc, so the attenuation does not identify the causal contribution of news. The signed results are imprecise and estimates also vary before and after the announcement day. The retrospective OIS results are sensitive to off-cycle events and cannot identify what traders learned at the time of the decision. Full independent data replication and redistribution clearance remain open.

**AI Assistance.** AI tools assisted with source retrieval and checking, writing, statistical coding, analysis and production. The audit describes the checks actually performed. The article has not undergone external peer review, and the author remains responsible for submission.


---

## References

- **Bernanke, B. S., & Kuttner, K. N. (2005).** What Explains the Stock Market's Reaction to Federal Reserve Policy? *The Journal of Finance*, 60(3), 1221–1257. DOI: `10.1111/j.1540-6261.2005.00760.x`
- **Efron, B., & Tibshirani, R. J. (1993).** *An Introduction to the Bootstrap*. Chapman & Hall. DOI: `10.1201/9780429246593`.
- **Gupta, M., Pawar, A., Kumar, S., Borad, A., & Seet, S. K. (2024).** Equity Markets and Monetary Policy Surprises. *Reserve Bank of India Working Paper Series* No. 03/2024. URL: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=22443
- **Gürkaynak, R. S., Sack, B., & Swanson, E. T. (2005).** Do Actions Speak Louder Than Words? The Response of Asset Prices to Monetary Policy Actions and Statements. *International Journal of Central Banking*, 1(1), 55–93.
- **Holm, S. (1979).** A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
- **John, J., Talwar, B. A., Sachdeva, P., & Bhattacharyya, I. (2023).** Reading the Market's Mind: Decoding Monetary Policy Expectations from Financial Data. *Reserve Bank of India Bulletin*, November 2023. URL: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=22190
- **Khuntia, S., & Hiremath, G. S. (2019).** Monetary Policy Announcements and Stock Returns: Some Further Evidence from India. *Journal of Quantitative Economics*, 17(4), 801–827. DOI: `10.1007/s40953-019-00158-y`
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

## Appendix B: Original Analysis and Retrospective OIS Checks

This appendix preserves the original 40-meeting poll analysis as a historical comparison. The main results use the 38 verified meetings in Section 4. The OIS checks use their own, separate data as described below.

### B.1 Size of Announcement-Day Moves (`RQ1`)

Table B1 and Figure B1 summarize Day `0` absolute returns (`|R_0|`). Across **eight of the nine indices**, average absolute moves were slightly smaller on unexpected days than on expected days; **Nifty Auto** was the sole exception (`1.08%` vs. `1.07%`, difference **`+0.02 pp`**, `95% BCa CI [-0.76, +0.60] pp`, permutation `p = 0.971`, Welch `p = 0.959`).

On **Nifty 50**, average Day `0` movement was `0.59%` on unexpected days versus `0.78%` on expected days (difference **`-0.19 pp`**, `95% CI [-0.61, +0.33] pp`, permutation `p = 0.494`, Welch `p = 0.452`), near non-event sessions (`0.66%`). On **Nifty Bank**, averages were `0.71%` vs. `0.95%` (difference **`-0.24 pp`**, `95% CI [-0.92, +0.18] pp`, permutation `p = 0.518`, Welch `p = 0.376`). Every Holm-adjusted *p*-value across core sectors equals `1.000`, and wide confidence intervals leaving `±0.4` to `±0.9 pp` shifts plausible mean these data cannot rule out modest differences. Notable swings also occurred on expected days, including `+3.78%` on `2026-04-08` (`Bank +5.67%`) and a Nifty 50 decline on `2019-06-06` (`Nifty 50 -1.48%`).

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

*Table B1. Day 0 absolute returns across unexpected decisions (`n=14`), expected decisions (`n=26`), and non-event sessions (`n=1,975`), with differences and confidence intervals in percentage points (`pp`).*

![Absolute Returns Comparison](../results/figures/fig3_abs_returns_vs_hold_and_nonevent.png)  
*Figure B1. Average Day 0 absolute returns and individual meeting returns in the original 40-meeting comparison.*

### B.2 Direction of Announcement-Day Returns (`RQ2`)

Table B2 and Figure B2 list the `14` surprises in the original sample plus the `2` unscheduled meetings lacking polls. Individual-meeting announcement-day associations varied sharply across episodes: June 6, 2025 (`-25 bps`) coincided with broad gains (`Nifty 50 +1.02%`, `Realty +4.68%`), whereas October 5, 2018 (`-25 bps`) coincided with losses across 8 of 9 indices (`Nifty 50 -2.67%`, `Realty -2.73%`) and August 7, 2019 (`-10 bps`) saw losses in 7 of 9 (`Nifty 50 -0.85%`). Tightening surprises in June 2018 (`+0.86%`) and August 2020 (`+0.89%`) accompanied gains, while December 2016 (`+25 bps`) accompanied declines in 7 of 9 indices (`-0.50%`).

| Date | Prev → Act (%) | Exp (%) | Surp (bps) | Poll Sample | Nifty 50 R0 | Bank R0 | Realty R0 | Nifty 50 [0,+5] | Bank [0,+5] | Proxy OIS (Box III.2) |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| `2016-10-04` | 6.50 → 6.25 | 6.50 | -25 | 44 analysts | +0.36% | +0.43% | +0.38% | -1.89% | -3.24% | — |
| `2018-10-05` | 6.50 → 6.50 | 6.75 | -25 | 64 economists | -2.67% | -1.51% | -2.73% | -1.20% | +2.32% | — |
| `2019-02-07` | 6.50 → 6.25 | 6.50 | -25 | 65 economists | +0.06% | -0.06% | -0.07% | -2.86% | -1.58% | — |
| `2023-04-06` | 6.50 → 6.50 | 6.75 | -25 | 62 economists | +0.24% | +0.10% | +2.84% | +0.85% | +3.08% | — |
| `2025-06-06` | 6.00 → 5.50 | 5.75 | -25 | 61 economists | +1.02% | +1.47% | +4.68% | -0.13% | -0.42% | — |
| `2019-08-07` | 5.75 → 5.40 | 5.50 | -10 | 66 economists | -0.85% | -1.14% | -1.43% | +0.91% | +0.70% | — |
| `2022-06-08` | 4.40 → 4.90 | 4.80 | +10 | 37 (Bloomberg) | -0.37% | -0.14% | +1.89% | -4.41% | -4.73% | -2 bps |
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

*Table B2. Individual event returns across all 14 poll surprises in the original sample (`8` tightening, `6` easing) and 2 unscheduled meetings lacking polls. `[0,+5]` reports cumulative six-session returns including Day 0 (`2026-12-04` is cut off by the December 4 data limit); rightmost column shows retrospective Box III.2 2-month OIS proxies.*

![Sector Returns Heatmap](../results/figures/fig4_sector_return_heatmap.png)  
*Figure B2. Day 0 returns (%) across nine indices for unexpected decisions in the original sample, plus two unscheduled decisions.*

Linear HC3 regressions show no statistically reliable Day `0` association across any index (Table B3 and Figure B3). On **Nifty 50**, a `+25 bps` surprise carries a slope of **`+0.19 pp`** (`95% CI [-0.44, +0.82] pp`, `p = 0.555`, $R^2 = 0.010$). On **Nifty Bank**, the slope is **`-0.00 pp`** (`95% CI [-0.59, +0.59] pp`, `p = 0.999`). Sector returns minus Nifty 50 show small negative slopes in Pharma (`-0.51 pp`, `p = 0.072`), Realty (`-0.40 pp`), Auto (`-0.20 pp`), and Bank (`-0.19 pp`), with all Holm-adjusted *p*-values `>= 0.504` (Appendix Table B5).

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

*Table B3. Day 0 HC3 linear regression slopes in percentage points (`pp`) per +25 bps economist-poll surprise (`n = 40`).*

![Signed Surprise Scatter Plots](../results/figures/fig5_surprise_scatter_hc3.png)  
*Figure B3. Day 0 returns vs. surprise size for Nifty 50 and Nifty Bank (original economist poll sample, `n=40`, Panels A–B) and Nifty Bank against Box III.2 retrospective OIS proxies (`n=19`, Panel C).*

### B.3 Cumulative (`[0,+5]`) vs. Post-Announcement (`Day +1`, `[+1,+5]`) Windows (`RQ3`)

Separating cumulative windows that include Day `0` from post-announcement returns after Day `0` close (`n = 39`, excluding `2026-12-04`) shows neither persistent drift nor sharp reversal (Figure B4, panel A, and Table B5):
- **Cumulative six sessions (`[0,+5]`, from Day `-1` close):** Nifty 50 absolute moves averaged `1.59%` after unexpected vs. `1.49%` after expected decisions (difference `+0.09 pp`, `95% CI [-0.83, +0.95]`, permutation `p = 0.858`, Welch `p = 0.841`), with signed slope `+0.75 pp / +25 bps` (`95% CI [-0.27, +1.78]`, `p = 0.150`); Nifty Bank averaged `2.07%` vs. `1.84%` (`+0.23 pp`, `p = 0.749`), signed slope `+0.18 pp` (`p = 0.810`).
- **Strictly post-Day-0 (`[+1,+5]`, from Day `0` close, plus `Day +1`):** Excluding Day `0` itself, Nifty 50 `[+1,+5]` absolute moves averaged `1.62%` vs. `1.30%` (`+0.33 pp`, `95% CI [-0.56, +1.03]`, permutation `p = 0.537`, Welch `p = 0.437`), with signed slope `+0.54 pp` (`95% CI [-0.48, +1.56]`, `p = 0.301`; `Day +1` slope `+0.24 pp`, `p = 0.340`). Nifty Bank `[+1,+5]` signed slope was `+0.27 pp` (`95% CI [-1.30, +1.85]`, `p = 0.735`), and IT showed `+1.82 pp` (`[-0.36, +4.00]`, `p = 0.102`, Holm `p = 0.717`). Pre-meeting `Day -1` slopes were also flat (`Nifty 50 -0.25 pp`, `p = 0.448`; `Bank -0.26 pp`, `p = 0.276`).

---

### B.4 Original Sensitivity Checks and Retrospective OIS Proxies

Panel B of Figure B4 and Table B4 report the original poll regressions and separate OIS checks.

- **Controlling for prior 20-session market volatility (`[-20, -1]`, excluding Day `0`, `n = 40`):** Prior volatility strongly explains Day `0` Nifty 50 move size (`beta = +1.42`, `p = 0.012`), yet the surprise vs. expected move-size difference remains small and imprecise (`Nifty 50 -0.21 pp`, `95% CI [-0.69, +0.27]`, `p = 0.384`; `Nifty Bank -0.27 pp`, `95% CI [-0.85, +0.31]`, `p = 0.355`; all Holm `p = 1.000`). Signed Day `0` surprise slopes are likewise unchanged (`Nifty 50 +0.18 pp`, `95% CI [-0.47, +0.83]`, `p = 0.589`; `Nifty Bank -0.01 pp`, `95% CI [-0.58, +0.56]`, `p = 0.968`).
- **Other survey checks:** Expanding to `n = 50` or `n = 61`, dropping unscheduled meetings (`n = 60`), substituting the `3` alternative polls (`Nifty 50 +0.15 pp`, `Bank -0.05 pp`), dropping `2020`, using `TRI`, or leaving out any single surprise all keep `p >= 0.385` for Nifty 50 and `>= 0.498` for Bank. In `2022–2026` (`n = 23`), Auto (`-1.03 pp`, `p = 0.009`) and Realty (`-1.84 pp`, `p = 0.029`) reflect the June 2025 cut rally and do not pass Holm correction (`p = 0.064` and `0.177`).

Separately, **retrospective 2-month MIBOR-OIS proxies** yield similar results once unscheduled decisions are separated:

- **Box III.2 OIS proxy (`n = 19`, `2020-03` to `2023-02`):** Yields a `-1.26 pp` Nifty Bank slope (`95% CI [-3.07, +0.54]`, `p = 0.170`, Figure B3, panel C), driven by two excluded unscheduled moves: `2020-03-27` (`Bank +1.81%`, OIS `-24 bps`) and `2022-05-04` (`Nifty 50 -2.29%`, `Bank -2.49%`, OIS `+40 bps`). Among `16` scheduled meetings (`14` nonzero), slopes flip positive (`Nifty 50 +0.69 pp, p = 0.347`; `Bank +0.25 pp, p = 0.885`), and the counterfactual May 5 alignment attenuates the Bank estimate (`-0.46 pp, p = 0.308`).
- **Extended Bulletin Nov 2023 OIS proxy (`n = 40` MPC, `2016-10` to `2023-02`):** Regressing Day `0` returns across all `36` nonzero Bulletin entries (`31` small `1–12 bps` drift values plus the `5` Bulletin major surprises `>= 15 bps`) produces a `-1.24 pp` Bank slope (`95% CI [-2.37, -0.11]`, raw `p = 0.031`, **Holm-adjusted `p = 0.219`**, $R^2 = 0.133$) and `-0.51 pp` in Nifty 50 (`p = 0.552`). Adding pre-MPC `2016-08-09` (`n = 41`) gives similar estimates (`Bank -1.21 pp, Holm p = 0.224`), while over `[0,+5]` (`n = 40`) the Bank slope is closer to zero (`-0.12 pp, p = 0.960`). Most importantly, removing the `3` unscheduled meetings (`n = 37`, `34` nonzero—dropping major surprises `2020-03-27` and `2022-05-04`) reduces Bank's slope to `-0.63 pp` (`p = 0.617`, Holm `p = 1.000`) and shifts Nifty 50 to `+0.40 pp` (`p = 0.634`); shifting May 4 to May 5 (`n = 40`) likewise yields `Bank -0.60 pp` (`p = 0.369`, Holm `p = 1.000`). Even with `40` meetings, this retrospective OIS association hinges on May 4, 2022 and fails multi-sector correction.

![Cumulative Persistence and Sensitivity Forest Plot](../results/figures/fig6_cumulative_persistence_and_robustness.png)  
*Figure B4. Nifty Bank cumulative returns in the original sample from Day `-1` to Day `+5` (Panel A) and Day 0 OLS slopes across survey and retrospective OIS proxy checks (Panel B).*

| Specification / Sample | *n* | Nonzero | Nifty 50 Slope (pp) [95% CI] | N50 *p* | Nifty Bank Slope (pp) [95% CI] | Bank *p* |
|---|---:|---:|---:|---:|---:|---:|
| **Original Pre-Decision Poll Sample (MPC)** | 40 | 14 | +0.19 pp [-0.44, +0.82] | 0.555 | -0.00 pp [-0.59, +0.59] | 0.999 |
| Prior 20-Day Volatility Control ([-20, -1]) | 40 | 14 | +0.18 pp [-0.47, +0.83] | 0.589 | -0.01 pp [-0.58, +0.56] | 0.968 |
| All Verified Pre-Announcement MPC | 50 | 14 | +0.19 pp [-0.42, +0.81] | 0.535 | +0.00 pp [-0.58, +0.59] | 0.987 |
| Broad Documented MPC | 61 | 15 | +0.17 pp [-0.38, +0.72] | 0.541 | -0.13 pp [-0.71, +0.46] | 0.676 |
| Broad MPC Scheduled-Only | 60 | 14 | +0.19 pp [-0.42, +0.80] | 0.535 | -0.00 pp [-0.58, +0.58] | 0.999 |
| Alternative Economist Polls (`alt` CSV) | 40 | 14 | +0.15 pp [-0.45, +0.75] | 0.627 | -0.05 pp [-0.61, +0.51] | 0.862 |
| Excluding 2020 COVID Year | 39 | 13 | +0.14 pp [-0.52, +0.80] | 0.678 | -0.04 pp [-0.67, +0.60] | 0.914 |
| Early Subperiod (2016–2021) | 17 | 9 | +0.47 pp [-0.42, +1.35] | 0.300 | +0.09 pp [-0.55, +0.74] | 0.777 |
| Recent Subperiod (2022–2026) | 23 | 5 | -0.33 pp [-0.83, +0.18] | 0.201 | -0.01 pp [-1.07, +1.06] | 0.987 |
| Total Return Index (`TRI`, Original Poll Sample) | 40 | 14 | +0.19 pp [-0.44, +0.82] | 0.552 | -0.00 pp [-0.59, +0.59] | 0.999 |
| Retrospective OIS Proxy: Box III.2 Scheduled Only | 16 | 14 | +0.69 pp [-0.74, +2.12] | 0.347 | +0.25 pp [-3.17, +3.67] | 0.885 |
| Retrospective OIS Proxy: Box III.2 All Meetings | 19 | 16 | -0.72 pp [-3.19, +1.74] | 0.564 | -1.26 pp [-3.07, +0.54] | 0.170 |
| Retrospective OIS Proxy: Bulletin Scheduled MPC | 37 | 34 | +0.40 pp [-1.24, +2.03] | 0.634 | -0.63 pp [-3.11, +1.84] | 0.617 |
| Retrospective OIS Proxy: Bulletin All MPC (`2016–2023`) | 40 | 36 | -0.51 pp [-2.17, +1.16] | 0.552 | -1.24 pp [-2.37, -0.11] | 0.031 |
| Retrospective OIS Proxy: Bulletin MPC (May 4 -> May 5) | 40 | 36 | +0.12 pp [-0.60, +0.84] | 0.745 | -0.60 pp [-1.89, +0.70] | 0.369 |

*Table B4. Sensitivity of Day 0 HC3 OLS slopes in percentage points (`pp`) per +25 bps surprise (`Holm p = 0.219` for Bulletin All MPC Nifty Bank; `>= 0.470` across all other shown specs). Retrospective OIS proxy `Nonzero` values count all non-zero 2-month excess returns (`31` small `1–12 bps` drift values plus the `5` major Bulletin surprises `|ER| >= 15 bps`).*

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

*Table B5. Secondary benchmark-adjusted slopes, cumulative windows including Day 0 (`[0,+1]`, `[0,+5]`, `n=39`), strictly post-announcement windows after Day 0 close (`[+1,+5]`, `Day +1`, `n=39`), and `[+1,+5]` absolute-return permutation *p*-values (`[0,+5]` `|R|` permutation *p* `>= 0.520`, pre-meeting `Day -1` Nifty 50 `-0.25 pp, p=0.448`, Bank `-0.26 pp, p=0.276`). All Holm-adjusted *p*-values across the 7 core sectors are `>= 0.390`.*
