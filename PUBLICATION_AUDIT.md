# Independent publication audit

**Decision: MAJOR REVISION REQUIRED**  
**Audit date:** December 9, 2026  
**Research freeze reviewed:** `61ec5ce`

The proposed contribution is a reproducible extension of India’s poll-based repo-rate literature. The research can support statements about close-to-close associations in the observed sample. A public preprint still needs complete permitted price histories, a full independent rebuild and a decision on the permitted distribution of the existing return panels and derived exhibits.

## What the evidence established

| Area | Status | Evidence and action |
|---|---|---|
| RBI dates, rates and changes | PASS | Matched all 63 dated decisions to the RBI’s event-specific resolutions assembled from 11 fiscal-year archives. Checked consecutive rates and the starting rate. The 64th numbered MPC meeting was the December 2026 decision. The November 3, 2022 meeting concerned a statutory report and had no public rate decision. |
| Exact announcement times | UNVERIFIED | Row-level statuses distinguish the stated schedules from exact release evidence. Many minutes remain unverified, and an official scheduled time does not establish the precise moment the repo decision became public. May 4, 2022 was an intraday announcement at about 14:00 IST. August 6, 2020 was scheduled for noon, correcting the ledger’s 10:00 value without shifting Day 0. |
| Economist polls | PASS for 38, UNVERIFIED for 2 | The source-qualified baseline excludes October 5, 2018 and August 6, 2020. The first article counts people expecting any hike but does not establish a median hike of exactly 25 bp. The second reports an approximate majority for a cut, omits the sample size, and competes with a contemporaneous poll predicting a hold. The frozen 40-row comparison is retained. |
| Moneycontrol September 2022 | PASS | The original publisher metadata reports first publication at 14:08:03 and modification at 19:42:14 IST on September 28. Both precede the September 30 decision. All 20 forecasters expected the 50 bp hike. |
| April 2026 ceasefire | PASS | Reuters reported a ceasefire, falling crude prices and strong Asian equity gains before the close. The Nifty 50 had already risen 3.45% by 10:11 IST. Independently reported closing prices confirm the close-to-close move. The draft reports the sensitivity and retains the meeting in the baseline. |
| Index histories | PASS for 11, UNVERIFIED for 7 | Eleven fresh files matched original SHA-256 hashes. This covered six PRI and five TRI series. Hash equality verifies the frozen normalized files. An exchange-wide calendar and full third-party price history remain unverified. |
| OIS transcription | PASS | All 19 Box III.2 and 41 Bulletin Table 1 entries agree with the published changes and excess returns, including the Bulletin’s one pre-MPC row. Both tables group March 27, 2020 under fiscal 2020–21. The Gregorian date is confirmed by the resolution. Table 1 supplies the numeric study series. The values are retrospective, in basis points, and the project reverses the ER sign for its tightening-positive proxy. Underlying contract data were unavailable. |
| Full clean build | UNVERIFIED | Installed the pinned environment from scratch. The independent audit ran on the available 11 histories. The all-index build requires the other seven permitted histories. |
| Data and quotation rights | UNVERIFIED | Nifty Indices terms require written permission for automated collection and use of site material. NSE Data’s non-display policy addresses external redistribution of derived data. No applicable permission or licence was supplied. Long poll excerpts were removed from the working audit ledger. The supplied research inputs and original history remain preserved. |

For individual evidence, source URLs, discrepancies, corrections and remaining limitations see [SOURCE_VERIFICATION.csv](SOURCE_VERIFICATION.csv). The PASS designation for a source claim records the evidence actually checked. See [REPRODUCIBILITY_REPORT.md](REPRODUCIBILITY_REPORT.md) for statistical and internal replication checks.

## Statistical assessment

The main analysis includes all 38 verified poll meetings. The 37-meeting April 8 omission is a separate sensitivity.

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

April 8 was an expected decision with a 3.78% close-to-close move. The reported ceasefire and oil-price drop preceded the RBI decision. A large share of the daily increase was already visible before the live rate announcement. The timeline supports treating the news as a potential confounder. Daily prices cannot identify the contribution of the ceasefire or the policy decision. [Contemporaneous Reuters report](https://www.marketscreener.com/news/indian-shares-hold-gains-after-rbi-rate-pause-iran-ceasefire-lifts-sentiment-ce7e50dada81f02d) · [U.S. statement](https://www.govinfo.gov/content/pkg/DCPD-202600236/html/DCPD-202600236.htm) · [European Council statement](https://www.consilium.europa.eu/en/press/press-releases/2026/04/08/leaders-statement-on-the-two-week-ceasefire-concluded-between-the-united-states-and-iran/) · [Associated Press market report](https://halifax.citynews.ca/2026/04/08/asian-benchmarks-jump-after-oil-prices-sink-in-response-to-the-iran-ceasefire/) · [NDTV Profit live chronology](https://www.ndtvprofit.com/markets/stock-market-live-updates-share-market-news-today-sensex-nifty-gift-nifty-us-iran-ceasefire-impact-q4-updates-rbi-mpc-rate-decision-fno-11326010) · [RBI resolution](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62514)

Leaving out April 8 lowers the expected group’s mean by 0.120 pp and leaves the unexpected mean unchanged. The BCa procedure resamples each group to estimate uncertainty, so its interval changes with the sample and crosses zero after the omission. Welch uses group-specific variance and a t reference distribution. The permutation test uses a distribution from shuffling labels. Neither test inverts the BCa interval, and both p-values stay above 0.05 in both columns.

We estimated the gap, BCa interval, Welch p-value and permutation p-value after omitting each of the 38 verified meetings in turn. The gaps ranged from −0.440 pp (June 6, 2025 omitted) to −0.264 pp (April 8 omitted). Compared with the main result, April 8 was the only omission that changed whether the BCa interval included zero. Welch p-values fell below 0.05 for 13 omissions, and all permutation p-values stayed above 0.05. These overlapping diagnostic samples do not determine eligibility in the main analysis.

Day 0 signed estimates are imprecise. The Day −1 signed slope in the qualified sample was −0.566 pp per +25 bp (HC3 Student t p = 0.00031, exploratory). Its nominal p-value stayed below 0.003 in the single-row exclusions. The pre-event result warrants investigation of anticipation and common news. Source selection, changing rate regimes and event dependence remain plausible. The paper avoids causal attribution to the repo change.

Day 0 and later-window estimates have separate denominators. Full details are in the robustness tables. Source-label exclusions are imperfect because publishers may syndicate a different provider. There is one unexpected decision left after excluding Reuters-labeled sources. Inference for that comparison is too sparse. The 2020–2021 omission and early/recent split preserve the negative absolute-return gap in the qualified sample. Signed slopes and inference vary across periods. The two-month OIS checks are separate from the poll study and remain particularly sensitive to off-cycle events.

## Publication blockers

1. Obtain rights covering the source histories and determine what may be distributed, including the existing event-level returns and exhibits.
2. Replicate all 18 histories in a clean checkout. Verify the remaining seven hashes, cover missing or special sessions against official calendars and resolve any differences from an independent price source.
3. Complete source-level timing checks wherever same-day sequencing or ambiguous trading-session mapping matters. Investigate the Day −1 association with a design fixed before further testing.
4. Have the author verify source interpretations and review the exact submission version. AI-assisted research and checks do not constitute peer review or independent human verification.

## Ratings

| Criterion | Score |
|---|---:|
| Factual accuracy | 7/10 |
| Data integrity | 6/10 |
| Statistical validity | 6/10 |
| Research contribution | 6/10 |
| Reproducibility | 5/10 |
| Writing quality | 7/10 |
| Publication readiness | 4/10 |

The scores apply to the audit draft and its current evidence. Existing work on Indian target and path factors narrows the contribution to the updated poll-based comparison and its documented coverage.


## December 12 addendum: concurrent news

The preliminary news review found additional plausible non-RBI influences: DHFL credit stress (June 6, 2019), Omicron relief (December 8, 2021), overnight Powell remarks (February 8, 2023), election aftermath (June 7, 2024), yen carry-trade unwinding (August 8, 2024), and US tariffs (April 9, 2025), in addition to the April 8, 2026 ceasefire. All seven were expected decisions. A broader diagnostic adds the global equity rout (February 7, 2018) and US-China trade tensions (August 7, 2019), the latter an unexpected decision. The source ledger records contemporaneous reporting and timing limitations.

| Specification | n (unexpected / expected) | Gap (pp) | 95% BCa interval (pp) | Welch p | Permutation p |
|---|---:|---:|---:|---:|---:|
| All verified meetings | 38 (12 / 26) | −0.384 | [−0.831, −0.078] | 0.051 | 0.127 |
| Exclude April 8, 2026 | 37 (12 / 25) | −0.264 | [−0.555, +0.017] | 0.089 | 0.140 |
| Exclude seven initial flagged dates | 31 (12 / 19) | −0.081 | [−0.350, +0.182] | 0.567 | 0.585 |
| Expanded nine-date exclusion | 29 (11 / 18) | −0.137 | [−0.405, +0.139] | 0.346 | 0.385 |

We apply the existing statistical procedure to the frozen Nifty 50 return panel: 10,000 BCa bootstrap and absolute-gap permutation draws, seed 20261207, and Welch's unequal-variance test. The gap magnitude falls by about 79% in the seven-date diagnostic and 64% in the expanded diagnostic; both intervals cross zero. The exclusions are exploratory and post hoc. Only 15 of 63 MPC dates have preliminary source notes, including two outside the primary sample and four context-only dates; 48 are explicitly unscreened. We do not interpret these results as causal estimates or a systematic control for news. The baseline remains unchanged. A common, outcome-blind review of all decision dates, with documented event timing, is needed to improve this diagnostic.

See [preliminary news audit](NEWS_OVERLAP_AUDIT.md). The publication decision remains MAJOR REVISION REQUIRED; the existing PDF predates this addendum.
