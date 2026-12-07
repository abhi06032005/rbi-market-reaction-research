# How Do Unexpected RBI Interest Rate Decisions Affect Indian Sector Stocks? (2016–2026)

**Author:** Abhijeet Nayak  
**Date:** December 7, 2026  
**Data Cutoff:** December 4, 2026 (NSE index prices); December 7, 2026 (RBI, poll, and OIS audit)  
**Keywords:** Reserve Bank of India, Monetary Policy Committee, repo rate surprises, economist polls, Overnight Indexed Swaps, Indian stock market, sector returns, event study  
**Repository:** https://github.com/abhi06032005/rbi-market-reaction-research  
**Code & Data:** Scripts, audit records, tests, figures, and result tables are included in this repository (`src/`, `data/`, `tests/`, `results/`, `paper/`).

---

## Abstract

This study checks whether Indian stocks move differently when the Reserve Bank of India makes an unexpected interest rate decision.

We reviewed 63 Monetary Policy Committee meetings from October 2016 to December 2026 against official central bank releases and pre-meeting Reuters and Moneycontrol economist polls. Forty meetings had verified pre-meeting poll medians: 14 differed from forecasts (8 higher and 6 lower than expected), while 26 matched forecasts. Using official daily closing prices for Nifty 50 and eight sector indices, we compare announcement-day moves across unexpected days, expected days, and ordinary weekdays, and also examine separate market swap data.

On average, unexpected decisions did not bring bigger daily stock swings. Nifty 50 moved 0.59% on unexpected days versus 0.78% on expected days, a difference of -0.19 percentage points. Eight indices moved slightly less on unexpected days, while Nifty Auto moved slightly more (+0.02 percentage points). Rate surprises showed no steady link with same-day returns or returns over the next six trading sessions.

Broad sell-offs still occurred on a few individual days. With only 14 scheduled surprises and daily prices, small or moderate real effects remain possible.

---

## 1. Introduction

Central bank rate decisions receive close investor attention. In the United States, Bernanke and Kuttner (2005) found that an unexpected 0.25 percentage point cut in the policy rate was associated with an average stock gain of roughly 1%. Standard finance logic gives two reasons: lower interest rates increase the present value of future profits and ease borrowing costs.

Evidence for India is weaker. For 2004–2014, Prabu, Bhattacharyya, and Ray (2016) found slightly lower equity returns after unexpected rate hikes, but the overall statistical link was weak. In a sector study, Prabu, Bhattacharyya, and Ray (2020) observed clearer reactions in banking and real estate than in IT, metals, consumer staples, or pharmaceuticals. An RBI staff paper by Gupta et al. (2024) likewise reported that Indian equity returns moved mainly with changes in expectations about *future* policy rather than the same-day rate change itself.

In October 2016, India adopted a six-member Monetary Policy Committee (MPC) to set the **repo rate** (the main short-term rate at which the RBI lends to banks). Across ten years through December 2026, the MPC held 63 policy announcements.

Measuring policy surprises carefully requires separating **economist survey expectations** (polls collected days before the meeting) from **market-implied expectations** (interest-rate swap prices traded right before and after the decision), and excluding post-meeting articles that rewrite forecasts in hindsight. Free stock feeds also omit trading days: Yahoo Finance misses 14 to 30 trading sessions per sector index compared with official NSE history.

We checked every RBI decision against official RBI archives and pre-meeting Reuters and Moneycontrol polls, paired with official daily closing data from `niftyindices.com` under documented rules (`METHODOLOGY.md`). We ask three observational questions:

1. **Move size:** Do stock indices move more on days with an unexpected rate decision than on expected decision days?
2. **Direction:** When the repo rate is set higher or lower than expected, do Nifty 50 and sector indices tend to rise or fall on announcement day?
3. **Multi-day windows:** Do any Day 0 patterns appear or fade across the **two-session (`[0,+1]`)** and **six-session (`[0,+5]`)** post-announcement windows?

Overall, we find no statistical evidence that scheduled repo-rate surprises are associated with larger daily price swings or steady up-or-down returns. Importantly, finding no statistical difference is **not** proof of zero effect: with 14 unexpected scheduled decisions over ten years, moderate responses can be masked by ordinary daily stock swings.

---

## 2. Data

### 2.1 RBI Decisions and Release Times

We began with two project input files (`data/rbi_rate_expectations_2016_2026.csv`, 67 announcements from February 2016 to December 2026; `data/rbi_alternative_expectations.csv`, 3 alternative poll entries). Reviewing RBI Press Release indexes (`BS_PressReleaseDisplay.aspx`) across all 123 calendar months from October 2016 to December 2026 confirmed every rate decision and verified zero missing MPC meetings. Sixty policy PDFs downloaded cleanly from `rbidocs.rbi.org.in`; the final seven PDFs (December 2025 to December 2026) triggered an automated anti-bot challenge page on `rbidocs.rbi.org.in`, so those decisions were verified directly on `www.rbi.org.in` press release pages and the RBI Annual Policy calendar.

Every announcement occurred on an open NSE trading day before the 15:30 IST close: morning releases around 10:30–11:28 IST in Feb–Aug 2016 (`n = 4`, kept separately as pre-MPC context), 14:30 IST in Oct 2016–Dec 2018 (`n = 14`), 11:45 IST in Feb 2019–Feb 2020 (`n = 7`), and 10:00 IST from Mar 2020–Dec 2026 (`n = 42`, except the off-cycle May 4, 2022 hike at 14:00 IST, whose 15:33 IST PDF upload timestamp is checked in sensitivity tests). Thus Day 0 is the announcement date itself for all 67 meetings.

### 2.2 Distinguishing Economist Polls from Market-Implied OIS Expectations

We audited every source URL through December 7, 2026 (`data/event_source_audit.csv`, `data/exclusions.csv`). Each forecast in our main sample comes from an accessible pre-meeting Reuters or Moneycontrol report confirming the poll count and median forecast. Across the 63 MPC announcements using **economist survey expectations**:

- **Main primary sample (`n = 40`):** Verified pre-announcement poll medians (**14 unexpected decisions**: **8 tightening** and **6 easing**; **26 expected decisions**: **19 rate holds** and **7 expected rate cuts or hikes**).
- **Pre-meeting previews without poll counts (`n = 10`):** Published before the decision using qualitative phrasing or a single-bank note without a survey tally.
- **Post-announcement recaps (`n = 9`):** Published or rewritten after the announcement.
- **Blocked/unverified sources (`n = 2`):** Links returning access errors without an open pre-meeting mirror (`2020-03-27` emergency cut and `2020-12-04`). Across the whole dataset re-audit, four third-party news links returned `403` or `429` access errors (`2019-04-04`, `2020-03-27`, `2020-12-04`, and a backup KELO mirror on `2022-08-05` replaced by a live Economic Times mirror).
- **Unscheduled meetings with no survey (`n = 2`):** Inter-meeting decisions on `2020-05-22` and `2022-05-04`.

We also checked all **3 entries in `data/rbi_alternative_expectations.csv`** against the rule of keeping the **latest credible pre-announcement poll median**:
1. **`2022-06-08` (`+50 bps` hike to `4.90%`):** Primary keeps the **June 6, 2022 Moneycontrol poll median (`4.80%`, `n = 15`, surprise `+10 bps`)** over an earlier **May 16, 2022 Reuters poll (`4.75%`, `n = 53`, surprise `+15 bps`)** because June 6 is 21 days closer to the meeting after major interim inflation and fiscal releases.
2. **`2022-08-05` (`+50 bps` hike to `5.40%`):** Primary keeps the **August 1–2, 2022 Reuters poll median (`5.25%`, `n = 63`, surprise `+15 bps`)** over the **mode (`5.40%`, `26/63`)** from that same poll, following `METHODOLOGY.md`'s median rule.
3. **`2024-12-06` (`hold` at `6.50%`):** Primary keeps the **November 28, 2024 Reuters poll (`6.50%`, surprise `0 bps`)** over an earlier **October 30, 2024 Reuters poll (`6.25%`, surprise `+25 bps`)** because November 28 is the latest pre-announcement survey.

Excluding 23 MPC announcements from the main survey sample creates **selection bias**: unscheduled decisions (`2020-03-27`, `2020-05-22`, `2022-05-04`), which often occur in stressful markets, drop out because verifiable pre-meeting polls do not exist. To check those missing events without mixing different measurement tools, we keep **economist survey expectations** strictly separate from **market-implied expectations** measured from **2-month MIBOR-OIS excess returns** (John et al., 2023; Reserve Bank of India, 2023; Lloyd, 2018).

In a 2-month MIBOR-OIS contract, the **fixed leg** is the swap rate agreed before the meeting (incorporating expected daily overnight rates over the next two months), and the **floating leg** is the **realized compounded daily overnight MIBOR** actually observed over those two months (adjusted for business-day holidays). The RBI Bulletin defines **excess return** as the pre-meeting fixed rate minus that realized floating leg (`fixed leg - realized floating leg`), so `surprise = -excess return`. A **positive excess return** means realized overnight rates stayed **lower (easier)** than expected—an easing surprise—while a **negative excess return** means realized overnight rates turned out **higher (tighter)** than expected—a tightening surprise:

- **RBI Box III.2 OIS data (Reserve Bank of India, 2023):** Covers **19 MPC meetings** (`2020-03` to `2023-02`, including `3` unscheduled decisions; `16` have nonzero excess returns and `3` equal `0 bps`).
- **Extended RBI Bulletin OIS data (John et al., 2023, Table 1):** Uses the exact same 2-month MIBOR-OIS excess return method and extends back to August 2016 (`41` total rows = `1` pre-MPC on `2016-08-09` plus **`40` MPC announcements** from `2016-10` to `2023-02`, of which `37` are scheduled). All 19 overlapping Box III.2 rows match Table 1 identically (`data/rbi_bulletin_2023_ois.csv`). Because Bulletin Table 2 remarks cite slightly rounded numbers on two dates, we use only Table 1's exact basis-point series.
- **Nonzero OIS values vs. five major Bulletin surprises:** Across the `40` Bulletin MPC meetings, **`36` rows have nonzero excess returns** (`11` tightening `>0`, `25` easing `<0`) and `4` equal `0 bps`. Small `1–12 bps` gaps appear on `31` ordinary meetings because realized overnight rates rarely hit the swap fixed rate to the exact single basis point. In contrast, the RBI Bulletin classifies **only five meetings (`|excess return| >= 15 bps`) as major market surprises**: `2018-10-05` (`ER +15 bps`, OIS surprise `-15 bps`, unexpected hold), `2020-03-27` (`+24 bps` / `-24 bps`, COVID emergency cut), `2022-02-10` (`+17 bps` / `-17 bps`, hold against tightening bets), `2022-05-04` (`-40 bps` / `+40 bps`, off-cycle hike), and `2022-09-30` (`-15 bps` / `+15 bps`, `50 bps` hike vs. `~35 bps` expected). Four of these five occur inside the Box III.2 period.

| Sample / Category | Meetings | Unexpected / Nonzero OIS | Expected / Zero OIS | No Survey |
|---|---:|---:|---:|---:|
| **All Checked Economist-Poll Events (`2016-02` to `2026-12`)** | **67** | **15** | **50** | **2** |
| Pre-MPC Context (`2016-02` to `2016-08`) | 4 | 0 | 4 | 0 |
| **MPC Era Economist Polls (`2016-10` to `2026-12`) Total** | **63** | **15** | **46** | **2** |
| — Verified Pre-Poll Median (**Main Survey Sample**) | **40** | **14** *(8 tight, 6 ease)* | **26** *(19 holds, 7 changes)* | **0** |
| — Verified Preview (no poll count) | 10 | 0 | 10 | 0 |
| — All Verified Pre-Announcement MPC | 50 | 14 | 36 | 0 |
| — Post-Announcement Recap Only | 9 | 0 | 9 | 0 |
| — Unverified / Blocked (`403`, incl. `2020-03-27`) | 2 | 1 | 1 | 0 |
| — Broad Documented MPC Sample | 61 | 15 | 46 | 0 |
| — Unscheduled Missing Survey (`2020-05-22`, `2022-05-04`) | 2 | — | — | 2 |
| **Separate Market OIS: RBI Box III.2 (`2020-03` to `2023-02`)** | **19** | **16 nonzero** *(4 major; 4 tight, 12 ease)* | **3** | **0** |
| **Separate Market OIS: RBI Bulletin MPC (`2016-10` to `2023-02`)** | **40** | **36 nonzero** *(5 major; 11 tight, 25 ease)* | **4** | **0** |

*Table 1. Classification of all 67 policy announcements and separate market-implied OIS samples. Bulletin Table 1 also includes one pre-MPC meeting (`2016-08-09`, `OIS +9 bps`), making 41 total rows; all 19 Box III.2 rows are a subset of Bulletin Table 1. For OIS data, column 3 reports all nonzero excess-return values (`36` in Bulletin MPC, including `31` small `1–12 bps` deviations) alongside the **five major surprises** (`|excess return| >= 15 bps`) identified in the RBI Bulletin. Market OIS data are never pooled with economist surveys.*

![RBI Repo Rate Path and Surprises 2016-2026](../results/figures/fig1_event_timeline.png)  
*Figure 1. Official RBI repo rate path (Panel A) and economist-survey surprises in basis points (Panel B), 2016–2026.*

![Audit Status and Surprise Distribution](../results/figures/fig2_surprise_and_audit_coverage.png)  
*Figure 2. Audit classification across all 67 meetings (Panel A) and economist-poll surprise sizes in the 40-meeting main sample (Panel B: 8 tightening, 6 easing, 26 expected).*

### 2.3 Official NSE Stock Index Data

We downloaded official daily closing prices directly from `niftyindices.com` (`2015-07-01` to `2026-12-04`, `2,832` trading days each, zero gaps) for **Nifty 50**, seven core sectors (**Bank, IT, Auto, Pharma, Realty, FMCG, Metal**), and **Nifty PSU Bank** (state-owned banks, included separately for their large government bond holdings). We collected both price-only (`PRI`) and dividend-adjusted (`TRI`) series. Raw NSE files are omitted from Git per `niftyindices.com` terms; our download script (`src/download_indices.py`), preserved original SHA-256 checksums (`data/index_manifest.csv` and `data/index_manifest.json`), and Yahoo Finance comparison (`data/yfinance_crosscheck.csv`) are included. During replication, `src/download_indices.py` fetches the frozen `2015-07-01` to `2026-12-04` series and verifies SHA-256 hashes against the preserved manifest without overwriting the original checksums. Because our NSE price history stops on December 4, 2026, the December 4, 2026 `+25 bps` tightening surprise has Day `-1` and Day `0` data (`n = 40`), while its two-session `[0,+1]` and six-session `[0,+5]` windows are cut off by the end of the dataset (`n = 39`: `7` tightening and `6` easing surprises).

---

## 3. Method Overview

Full mathematical formulas appear in **Appendix A**. In plain words, our analysis follows four steps:

1. **Surprise in basis points (bps):** One percentage point equals 100 bps. Surprise equals $100 \times (\text{actual rate} - \text{expected rate})$. Positive values mean a tighter decision than expected; negative values mean an easier decision; zero means an expected decision.
2. **Returns across trading sessions:** Day `0` is the meeting date. Daily returns measure the percentage change from the previous close (Day `-1`) to Day `0` close. Window `[0,+1]` covers **two trading sessions** (Day `0` and Day `+1`), and window `[0,+5]` covers **six trading sessions** (Day `0` through Day `+5`, compounded from Day `-1` close) without filling missing closes. None of the six-session `[0,+5]` windows overlapped another MPC meeting. To separate sector moves from the wider market, we also test sector returns minus Nifty 50 (`market-relative`) and residuals from a prior four-month market relationship (`[-120, -21]`).
3. **Comparing move size (`RQ1`):** We compare Day `0` absolute moves (`|R_0|`, ignoring up/down sign) across the 14 unexpected decisions, 26 expected decisions, and `1,975` non-announcement weekdays. Return differences are reported in **percentage points (`pp`)**. Using `seed = 20261207` and `10,000` random draws, we compute **adjusted bootstrap confidence intervals (`BCa CI`)** (resampling meetings to show estimation uncertainty while adjusting for skew) and **permutation tests** (randomly shuffling unexpected and expected labels 10,000 times to find the two-sided *p*-value—assuming labels could fall in any order if surprises had no link to returns).
4. **Testing return slopes and multiple sectors (`RQ2` & `RQ3`):** We fit straight lines relating returns to surprise size (scaled per `+25 bps`, reported in `pp`) using **small-sample robust standard errors (`HC3`)** that allow day-to-day volatility to vary across meetings. Because testing seven core sectors at once raises the chance of false alarms, we apply the **Holm-Bonferroni step-by-step adjustment** across the seven core sectors (`PSU Bank` and multi-day `[0,+1]` / `[0,+5]` windows are treated separately as exploratory checks).

---

## 4. Results

### 4.1 Size of Daily Stock Moves (RQ1)

Table 2 and Figure 3 summarize Day `0` absolute returns (`|R_0|`). Across **eight of the nine indices**, unexpected decisions had slightly smaller average daily moves than expected decisions; **Nifty Auto** was the sole exception, with a slightly larger average move on unexpected days (**1.08%** vs. **1.07%**, difference **`+0.02 pp`**, `95% CI [-0.76, +0.61] pp`, permutation `p = 0.971`).

On **Nifty 50**, average daily movement was **0.59%** on unexpected days versus **0.78%** on expected days (difference **`-0.19 pp`**, `95% CI [-0.61, +0.33] pp`, permutation `p = 0.494`), close to non-event weekdays (**0.66%**). On **Nifty Bank**, averages were **0.71%** vs. **0.95%** (difference **`-0.24 pp`**, `p = 0.518`). All Holm-adjusted sector *p*-values equal `1.000`. Wide confidence intervals show that modest true differences cannot be ruled out.

Several large moves also occurred on expected-decision days—for instance, `+3.78%` on `2026-04-08` (Nifty 50; `Bank +5.67%`), `+2.05%` on `2024-06-07` shortly after national election results, and a broad drop on `2019-06-06` (`Nifty 50 -1.48%`, all 9 indices negative on an expected `-25 bps` cut).

| Index | Unexpected Mean (Med.) [n=14] | Expected Mean (Med.) [n=26] | Non-Event Mean [n=1975] | Diff (U - E) (pp) | 95% BCa CI (pp) | Perm *p* | Holm *p* |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Nifty 50** (Market) | 0.59% (0.36%) | 0.78% (0.60%) | 0.66% | -0.19 pp | [-0.61, +0.33] | 0.494 | — |
| **Nifty Bank** | 0.71% (0.53%) | 0.95% (0.54%) | 0.87% | -0.24 pp | [-0.92, +0.18] | 0.518 | 1.000 |
| **Nifty IT** | 0.81% (0.69%) | 1.05% (0.82%) | 0.93% | -0.24 pp | [-0.65, +0.16] | 0.327 | 1.000 |
| **Nifty Auto** | 1.08% (0.79%) | 1.07% (0.76%) | 0.94% | +0.02 pp | [-0.76, +0.61] | 0.971 | 1.000 |
| **Nifty Pharma** | 0.81% (0.77%) | 0.83% (0.70%) | 0.85% | -0.02 pp | [-0.38, +0.40] | 0.935 | 1.000 |
| **Nifty Realty** | 1.37% (1.15%) | 1.40% (1.15%) | 1.33% | -0.03 pp | [-0.85, +0.83] | 0.951 | 1.000 |
| **Nifty FMCG** | 0.74% (0.66%) | 0.79% (0.60%) | 0.70% | -0.04 pp | [-0.39, +0.45] | 0.845 | 1.000 |
| **Nifty Metal** | 1.22% (0.99%) | 1.32% (1.18%) | 1.25% | -0.10 pp | [-0.71, +0.58] | 0.763 | 1.000 |
| *Nifty PSU Bank* | 1.46% (1.16%) | 1.51% (1.15%) | 1.42% | -0.04 pp | [-0.85, +0.78] | 0.923 | — |

*Table 2. Day 0 absolute returns across unexpected decisions (`n=14`), expected decisions (`n=26`), and non-event weekdays (`n=1,975`), with differences and confidence intervals in percentage points (`pp`).*

![Absolute Returns Comparison](../results/figures/fig3_abs_returns_vs_hold_and_nonevent.png)  
*Figure 3. Average Day 0 absolute returns across indices with individual meeting points overlaid.*

### 4.2 Direction of Stock Moves (RQ2)

Table 3 and Figure 4 show every unexpected decision individually. Moves differed sharply across meetings. The `-25 bps` easing surprise on June 6, 2025 coincided with broad gains (`Nifty 50 +1.02%`, `Bank +1.47%`, `Realty +4.68%`). Yet an equally large `-25 bps` easing surprise on October 5, 2018 (an unexpected hold amid high oil prices and currency pressure) coincided with heavy losses across 8 of 9 indices (`Nifty 50 -2.67%`, `Bank -1.51%`, `Realty -2.73%`), and August 7, 2019 (`-10 bps`) saw losses in 7 of 9 indices (`Nifty 50 -0.85%`, `Bank -1.14%`). Conversely, `+25 bps` tightening surprises in June 2018 (`+0.86%`) and August 2020 (`+0.89%`) coincided with broad gains, whereas December 2016 (`+25 bps`) saw 7 of 9 indices decline (`Nifty 50 -0.50%`).

| Date | Prev → Act (%) | Exp (%) | Surp (bps) | Poll Sample | Nifty 50 R0 | Bank R0 | Realty R0 | Nifty 50 [0,+5] | Bank [0,+5] | Market OIS (Box III.2) |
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
| `2026-12-04` | 5.50 → 6.00 | 5.75 | +25 | 61 economists | +0.20% | +1.33% | +0.10% | cut off | cut off | — |
| *Unscheduled:* | | | | | | | | | | |
| `2020-05-22` | 4.40 → 4.00 | — | *missing* | — | -0.74% | -2.57% | -1.18% | +7.91% | +12.54% | 0 bps |
| `2022-05-04` | 4.00 → 4.40 | — | *missing* | — | -2.29% | -2.49% | -3.27% | -5.28% | -4.07% | +40 bps |

*Table 3. Event returns across all 14 main economist-poll surprises (`8` tightening, `6` easing) and 2 unscheduled meetings lacking polls. `[0,+5]` shows six-session returns; `2026-12-04` post-meeting sessions are cut off by our December 4 price-data end date.*

![Sector Returns Heatmap](../results/figures/fig4_sector_return_heatmap.png)  
*Figure 4. Day 0 returns (%) across all nine indices for each surprise meeting.*

Linear regressions find no statistically reliable Day 0 slope across any index (Table 4 and Figure 5). On **Nifty 50**, a `+25 bps` tightening surprise corresponds to **`+0.19 pp`** (`95% CI [-0.44, +0.82] pp`, `p = 0.555`, $R^2 = 0.010$). On **Nifty Bank**, the slope is **`-0.00 pp`** (`p = 0.999`). Sector returns adjusted for Nifty 50 moves show small negative slopes in Pharma (`-0.51 pp`, `p = 0.072`), Realty (`-0.40 pp`), Auto (`-0.20 pp`), and Bank (`-0.19 pp`), but none pass Holm adjustment (`p >= 0.504`, Appendix Table A2).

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

*Table 4. Day 0 HC3 linear regression slopes in percentage points (`pp`) per +25 bps economist-poll surprise (`n = 40`).*

![Signed Surprise Scatter Plots](../results/figures/fig5_surprise_scatter_hc3.png)  
*Figure 5. Day 0 returns vs. surprise size for Nifty 50 and Nifty Bank (economist surveys, `n=40`, Panels A–B) and Nifty Bank against Box III.2 market-implied OIS surprises (`n=19`, Panel C).*

### 4.3 Multi-Day Windows (RQ3)

Over two-session (`[0,+1]`) and six-session (`[0,+5]`) windows (`n = 39`, excluding `2026-12-04`, leaving `7` tightening and `6` easing surprises), move sizes and return slopes stay indistinguishable from chance (Appendix Table A2). Across the **six trading sessions in `[0,+5]`**, Nifty 50 moved `1.59%` on average after unexpected decisions vs. `1.49%` after expected decisions (difference `+0.09 pp`, `p = 0.858`), while Nifty Bank moved `2.07%` vs. `1.84%` (`+0.23 pp`, `p = 0.749`). Pre-announcement Day `-1` return slopes also show no broad drift (`Nifty 50 -0.25 pp, p = 0.448`; `Bank -0.26 pp, p = 0.276`). Figure 6A displays Nifty Bank's cumulative path across sessions.

---

## 5. Sensitivity Checks and Market-Implied RBI Swap Data

Figure 6B and Appendix Table A1 show that Day 0 economist-poll slopes remain small and statistically insignificant whether we expand the sample to 50 or 61 MPC meetings, drop unscheduled meetings, test the 3 alternative polls (`n = 40`, `Nifty 50 +0.15 pp`, `Bank -0.05 pp`), drop 2020, use Total Return Indices (`TRI`), or drop any single surprise meeting (`p >= 0.385` for Nifty 50 and `>= 0.498` for Bank). In the 2022–2026 period (`n = 23`, 5 surprises), Auto (`-1.03 pp`, `p = 0.009`) and Realty (`-1.84 pp`, `p = 0.029`) show negative raw slopes reflecting mainly the June 2025 cut rally, though neither passes Holm adjustment (`p = 0.064` and `0.177`).

Separately, regressions on **market-implied 2-month MIBOR-OIS surprises** (`-excess return`) yield similar conclusions once unscheduled meetings are separated:

- **RBI Box III.2 OIS (`n = 19`, `2020-03` to `2023-02`):** Yields a `-1.26 pp` Day 0 slope per `+25 bps` in Nifty Bank (`95% CI [-3.07, +0.54] pp`, `p = 0.170`, $R^2 = 0.206$; Figure 5C), reflecting mainly two unscheduled meetings missing from economist polls: the March 2020 emergency cut (`Bank +1.81%`, `OIS -24 bps`) and the May 4, 2022 off-cycle hike (`Nifty 50 -2.29%`, `Bank -2.49%`, six-session `[0,+5] -5.28%`, `OIS +40 bps`). Excluding the `3` unscheduled events (`n = 16`, `14` nonzero) flips both slopes positive (`Nifty 50 +0.69 pp`, `p = 0.347`; `Bank +0.25 pp`, `p = 0.885`). Shifting May 4, 2022 to May 5 (`15:33 IST` PDF upload check) removes the Bank link (`-0.46 pp`, `p = 0.308`), consistent with the May 4 `14:00 IST` announcement arriving before the `15:30 IST` close (though daily closes cannot isolate announcement-hour trades from other May 4 news).
- **Extended RBI Bulletin Nov 2023 OIS (`n = 40` MPC announcements, `2016-10` to `2023-02`):** Regressing Day 0 returns across the full continuous Bulletin excess-return series (`36` nonzero entries, including `31` small `1–12 bps` deviations alongside the `5` major RBI-identified surprises `>= 15 bps`) yields a Nifty Bank slope of **`-1.24 pp`** per `+25 bps` (`95% CI [-2.37, -0.11] pp`, raw `p = 0.031`, **Holm-adjusted `p = 0.219`**, $R^2 = 0.133$), and **`-0.51 pp`** in Nifty 50 (`p = 0.552`, $R^2 = 0.044$). Including the pre-MPC `2016-08-09` row (`n = 41`) gives nearly identical values (`Bank -1.21 pp`, raw `p = 0.032`, Holm `p = 0.224`), and over six-session `[0,+5]` windows (`n = 40`) the Bank slope vanishes (`-0.12 pp`, `p = 0.960`). Most importantly, removing the `3` unscheduled meetings (`n = 37` scheduled MPC meetings, `34` nonzero—dropping two of the five major Bulletin surprises, `2020-03-27` and `2022-05-04`) shrinks Bank's slope to `-0.63 pp` (`p = 0.617`, Holm `p = 1.000`) and turns Nifty 50 positive (`+0.40 pp`, `p = 0.634`); shifting May 4, 2022 to May 5 (`n = 40`) likewise removes statistical significance (`Bank -0.60 pp`, `p = 0.369`, Holm `p = 1.000`; `Nifty 50 +0.12 pp`, `p = 0.745`). Thus even across 40 MPC meetings, market-implied OIS links depend heavily on off-cycle May 4, 2022 and do not pass multiple-sector correction.

![Event-Time Profile and Sensitivity Plot](../results/figures/fig6_cumulative_persistence_and_robustness.png)  
*Figure 6. Nifty Bank cumulative returns from Day -1 to Day +5 (Panel A: `n=8` tightening on Day -1/0 and `n=7` on Day +1..+5; `n=6` easing; `n=26` expected) and Day 0 OLS slopes across economist-poll and market-OIS sensitivity checks (Panel B).*

---

## 6. Limitations

Four limits shape how these results should be read:

1. **Low statistical power:** With 14 scheduled survey surprises in ten years (all within `±25 bps`), confidence intervals span roughly `±0.5` to `±1.4 pp` per 25 bps. Lack of statistical significance is not proof of zero true effect.
2. **Selection bias in excluded meetings:** Omitting 23 MPC announcements drops unscheduled decisions (`2020-03-27`, `2020-05-22`, `2022-05-04`) that lacked verifiable pre-meeting polls and tend to carry larger shocks.
3. **Daily closing prices and unmeasured policy details:** Daily closes absorb domestic and global news from the entire trading session and cannot isolate intraday trades around 10:00–14:30 IST. Prior studies (Gürkaynak et al., 2005; Gupta et al., 2024) emphasize guidance on future policy, liquidity measures, and global spillovers; because we did not score statement text or liquidity tools directly, those remain unmeasured possibilities noted from the literature.
4. **End-of-sample cutoff and external web links:** Post-meeting returns for `2026-12-04` are cut off because our stock dataset ends on December 4, 2026. External links can also expire or block automated checks: during re-verification, `rbidocs.rbi.org.in` served an anti-bot challenge for the final seven 2025–2026 PDFs (checked instead on `www.rbi.org.in` press release pages), and four third-party news links returned `403` or `429` access errors.

---

## 7. Conclusion

Across 40 verified RBI MPC meetings from October 2016 through December 2026, we find no statistical evidence that scheduled economist-poll repo-rate surprises are associated with larger daily stock moves or consistent up-or-down equity returns across Nifty 50 or NSE sectors. Broad announcement-day sell-offs occurred on individual surprise meetings—both scheduled survey surprises (`2018-10-05`, `2019-08-07`, `2016-12-07`) and the unscheduled May 4, 2022 hike (`OIS +40 bps`)—as well as on some expected meetings (`2019-06-06`). Across all 40 scheduled meetings, however, these moves offset one another, and extended 40-meeting market-implied OIS data likewise show no statistically reliable sector pattern once off-cycle meetings are excluded or sectors are adjusted for multiple testing.

**AI Assistance & Verification Note:** AI coding and research assistants helped check official RBI and news URLs, write and update the data-audit, statistical, figure, PDF-build, and table-test scripts, cross-check table values against CSV outputs, and draft plain-English prose under documented rules (`METHODOLOGY.md`) and automated checks (`tests/`). The author (Abhijeet Nayak) defined the project scope, provided author attribution, requested targeted audit fixes and sensitivity checks, and oversees publication readiness; automated scripts verified accessible links and internal numerical consistency, whereas an independent line-by-line manual audit by the human author remains required before formal submission. Scripts and preserved SHA-256 index manifests (`data/index_manifest.csv`) are shared for replication, subject to third-party web portal availability (`niftyindices.com` and `rbi.org.in`).

---

## References

- **Bernanke, B. S., & Kuttner, K. N. (2005).** What Explains the Stock Market's Reaction to Federal Reserve Policy? *The Journal of Finance*, 60(3), 1221–1257. DOI: `10.1111/j.1540-6261.2005.00760.x`
- **Efron, B., & Tibshirani, R. J. (1993).** *An Introduction to the Bootstrap*. Chapman & Hall / CRC.
- **Gupta, M., Pawar, A., Kumar, S., Borad, A., & Seet, S. K. (2024).** Equity Markets and Monetary Policy Surprises. *Reserve Bank of India Working Paper Series* No. 03/2024. URL: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=22443
- **Gürkaynak, R. S., Sack, B., & Swanson, E. T. (2005).** Do Actions Speak Louder Than Words? The Response of Asset Prices to Monetary Policy Actions and Statements. *International Journal of Central Banking*, 1(1), 55–93.
- **Holm, S. (1979).** A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
- **John, J., Talwar, B. A., Sachdeva, P., & Bhattacharyya, I. (2023).** Reading the Market's Mind: Decoding Monetary Policy Expectations from Financial Data. *Reserve Bank of India Bulletin*, November 2023. URL: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=22190
- **Kuttner, K. N. (2001).** Monetary Policy Surprises and Interest Rates: Evidence from the Fed Funds Futures Market. *Journal of Monetary Economics*, 47(3), 523–544. DOI: `10.1016/S0304-3932(01)00055-1`
- **Lloyd, S. P. (2018).** Overnight Index Swap Market-Based Measures of Monetary Policy Expectations. *Bank of England Staff Working Paper* No. 709.
- **MacKinnon, J. G., & White, H. (1985).** Some Heteroskedasticity-Consistent Covariance Matrix Estimators with Improved Finite Sample Properties. *Journal of Econometrics*, 29(3), 305–325. DOI: `10.1016/0304-4076(85)90158-7`
- **Prabu, A. E., Bhattacharyya, I., & Ray, P. (2016).** Is the Stock Market Impervious to Monetary Policy Announcements: Evidence from Emerging India. *International Review of Economics & Finance*, 46, 166–179. DOI: `10.1016/j.iref.2016.09.007`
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

| Specification / Sample | *n* | Nonzero | Nifty 50 Slope (pp) [95% CI] | N50 *p* | Nifty Bank Slope (pp) [95% CI] | Bank *p* |
|---|---:|---:|---:|---:|---:|---:|
| **Main Strict Pre-Poll Median MPC** | 40 | 14 | +0.19 pp [-0.44, +0.82] | 0.555 | -0.00 pp [-0.59, +0.59] | 0.999 |
| All Verified Pre-Announcement MPC | 50 | 14 | +0.19 pp [-0.42, +0.81] | 0.535 | +0.00 pp [-0.58, +0.59] | 0.987 |
| Broad Documented MPC | 61 | 15 | +0.17 pp [-0.38, +0.72] | 0.541 | -0.13 pp [-0.71, +0.46] | 0.676 |
| Broad MPC Scheduled-Only | 60 | 14 | +0.19 pp [-0.42, +0.80] | 0.535 | -0.00 pp [-0.58, +0.58] | 0.999 |
| Alternative Economist Polls (`alt` CSV) | 40 | 14 | +0.15 pp [-0.45, +0.75] | 0.627 | -0.05 pp [-0.61, +0.51] | 0.862 |
| Excluding 2020 COVID Year | 39 | 13 | +0.14 pp [-0.52, +0.80] | 0.678 | -0.04 pp [-0.67, +0.60] | 0.914 |
| Early Subperiod (`2016–2021`) | 17 | 9 | +0.47 pp [-0.42, +1.35] | 0.300 | +0.09 pp [-0.55, +0.74] | 0.777 |
| Recent Subperiod (`2022–2026`) | 23 | 5 | -0.33 pp [-0.83, +0.18] | 0.201 | -0.01 pp [-1.07, +1.06] | 0.987 |
| Total Return Index (`TRI`, Main MPC) | 40 | 14 | +0.19 pp [-0.44, +0.82] | 0.552 | -0.00 pp [-0.59, +0.59] | 0.999 |
| Market OIS: Box III.2 Scheduled Only | 16 | 14 | +0.69 pp [-0.74, +2.12] | 0.347 | +0.25 pp [-3.17, +3.67] | 0.885 |
| Market OIS: Box III.2 All Meetings | 19 | 16 | -0.72 pp [-3.19, +1.74] | 0.564 | -1.26 pp [-3.07, +0.54] | 0.170 |
| Market OIS: Bulletin Scheduled MPC | 37 | 34 | +0.40 pp [-1.24, +2.03] | 0.634 | -0.63 pp [-3.11, +1.84] | 0.617 |
| Market OIS: Bulletin All MPC (`2016–2023`) | 40 | 36 | -0.51 pp [-2.17, +1.16] | 0.552 | -1.24 pp [-2.37, -0.11] | 0.031 |
| Market OIS: Bulletin MPC (May 4 -> May 5) | 40 | 36 | +0.12 pp [-0.60, +0.84] | 0.745 | -0.60 pp [-1.89, +0.70] | 0.369 |

*Table A1. Sensitivity of Day 0 HC3 OLS slopes in percentage points (`pp`) per +25 bps surprise (`Holm p = 0.219` for Bulletin All MPC Nifty Bank; `>= 0.470` across all other shown specs). For OIS rows, `Nonzero` counts all non-zero excess returns (which include minor `1–12 bps` drift alongside the 5 major surprises `|ER| >= 15 bps`).*

| Index | Mkt-Rel. (*p*) | Mkt-Model (*p*) | `[0,+1]` (*p*) | `[0,+5]` (*p*) | Day -1 (*p*) | `[0,+5]` \|R\| Perm *p* |
|---|---:|---:|---:|---:|---:|---:|
| **Nifty 50** | — | — | +0.45 pp (0.251) | +0.75 pp (0.150) | -0.25 pp (0.448) | 0.858 |
| **Nifty Bank** | -0.19 pp (0.285) | -0.19 pp (0.325) | +0.03 pp (0.944) | +0.18 pp (0.810) | -0.26 pp (0.276) | 0.749 |
| **Nifty IT** | +0.12 pp (0.789) | +0.27 pp (0.384) | +0.50 pp (0.102) | +2.00 pp (0.066) | -0.13 pp (0.766) | 0.842 |
| **Nifty Auto** | -0.22 pp (0.416) | -0.20 pp (0.470) | +0.36 pp (0.575) | +0.46 pp (0.667) | -0.14 pp (0.727) | 0.980 |
| **Nifty Pharma** | -0.49 pp (0.084) | -0.51 pp (0.072) | -0.27 pp (0.481) | +0.48 pp (0.700) | -0.17 pp (0.721) | 0.689 |
| **Nifty Realty** | -0.38 pp (0.344) | -0.40 pp (0.288) | -0.17 pp (0.888) | -0.12 pp (0.930) | -0.73 pp (0.045) | 0.520 |
| **Nifty FMCG** | +0.16 pp (0.353) | +0.16 pp (0.316) | +0.78 pp (0.056) | +0.73 pp (0.115) | -0.19 pp (0.600) | 0.899 |
| **Nifty Metal** | -0.02 pp (0.947) | -0.14 pp (0.565) | +0.98 pp (0.331) | +0.35 pp (0.746) | -0.21 pp (0.673) | 0.787 |
| *Nifty PSU Bank* | +0.12 pp (0.772) | +0.07 pp (0.828) | -0.27 pp (0.758) | +0.91 pp (0.585) | -0.30 pp (0.439) | 0.600 |

*Table A2. Secondary benchmark-adjusted slopes, two-session `[0,+1]` and six-session `[0,+5]` slopes (`n=39`, `pp / +25 bps`), pre-meeting Day -1 slopes (`n=40`, `pp / +25 bps`), and six-session `[0,+5]` absolute-return permutation p-values. Across the 7 core sectors shown here, all Holm-adjusted p-values are at least 0.318 (Day -1 Realty; exploratory two-session market-relative Pharma has Holm p = 0.103). Four supplementary pre-MPC meetings (Feb–Aug 2016) all had zero survey surprise (`Nifty 50` Day 0: -1.33%, -2.01%, +0.08%, and -0.38%).*
