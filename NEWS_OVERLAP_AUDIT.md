# Preliminary concurrent-news audit — December 12, 2026

**Status: exploratory and incomplete; not publication clearance.** The original 38-event primary sample remains unchanged. The [source ledger](data/news_overlap_audit.csv) contains all 63 MPC decision dates: nine flagged primary dates, two overlaps outside the primary sample, four context-only dates and 48 not screened. Unknown is not news-free.

A potential overlap is a non-RBI development during the prior-close-to-current-close window or an acute continuing event explicitly reported as relevant in that session. Record event time separately from publication time; post-close releases do not count for Day 0. Some precise times are unknown. Routine global cues without a distinct shock are context only. The seven initial dates were selected after inspecting the results; the broader diagnostic includes a surprise decision (August 7, 2019) and a low-return expected decision (February 7, 2018). Neither set is outcome-blind.

| Specification | n (unexpected / expected) | Gap (pp) | 95% BCa interval (pp) | Welch p | Permutation p |
|---|---:|---:|---:|---:|---:|
| All verified meetings | 38 (12 / 26) | −0.384 | [−0.831, −0.078] | 0.051 | 0.127 |
| Exclude April 8, 2026 | 37 (12 / 25) | −0.264 | [−0.555, +0.017] | 0.089 | 0.140 |
| Exclude seven initial flagged dates | 31 (12 / 19) | −0.081 | [−0.350, +0.182] | 0.567 | 0.585 |
| Expanded nine-date exclusion | 29 (11 / 18) | −0.137 | [−0.405, +0.139] | 0.346 | 0.385 |

The seven-date diagnostic reduces the gap magnitude by about 79%; the nine-date diagnostic by about 64%. Both intervals cross zero. The source ledger documents DHFL credit stress, Omicron relief, Powell remarks, election aftermath, carry-trade unwinding, tariffs and the ceasefire, as well as the two broader flags. It does not establish how much of a daily return was caused by any particular event. These are selected-exclusion sensitivities, not causal estimates or a completed news control.

## Reproduce

Run `python -m src.news_overlap_sensitivity --output audit-local/news_overlap_sensitivity.csv` with the pinned environment. Calculations use the frozen price-return panel, the original source qualification, 10,000 BCa and permutation draws and seed 20261207. The [aggregate snapshot](results/tables/nifty50_news_overlap_sensitivity.csv) was calculated from the frozen 38 returns using SciPy 1.17.0; baseline and ceasefire-only values reproduce the existing audit. No fresh price download or full independent pipeline run was performed.

## Remaining work

Review every remaining date using a common search protocol, preferably blinded to returns and surprises. Record search queries, event timing in IST, independent corroboration and disagreements. Freeze eligibility before recomputing an updated sensitivity. Do not classify unscreened dates as clean. The existing price-data rights and clean-build blockers remain. Rebuild the manuscript PDF before submission.
