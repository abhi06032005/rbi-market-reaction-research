# Publication-Readiness Audit Report: Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026

This report documents the original analysis. See the independent publication audit in the repository root for the source-qualified sample and publication decision.

Programmatically generated from verified repository data (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/rbi_bulletin_2023_ois.csv`, `data/index_manifest.csv`, and `results/tables/`).

## 1. Verified Facts and Quantitative Results
- **Calendar Completeness**: All 123 calendar months from October 2016 to December 2026 were checked against RBI Press Release archives (`67` total rows: `63` MPC announcements from `2016-10-04` to `2026-12-04`, plus `4` pre-MPC supplementary events in 2016).
- **MPC Poll Classification Breakdown**:
  - `verified_pre_median`: **40** events (**14** nonzero surprises)
  - `verified_pre_other`: **10** events (**0** nonzero surprises)
  - `retrospective_only`: **9** events (**0** nonzero surprises)
  - `unverified`: **2** events (**1** nonzero surprises)
  - `missing`: **2** events (**0** nonzero surprises)
- **Complete Baseline Median/Majority Verification (`40` of `40`)**: Within the **40** `verified_pre_median` baseline meetings (**14** surprises: **8** tightening, **6** easing; **26** expected: **19** holds, **7** expected changes), **5** establish explicit or distribution-derived medians and **35** establish strict `>50%` majority or unanimous counts (`0` remaining unquantified consensus rows). The final source-verification pass confirmed: `2022-06-08` via Bloomberg median of `37` economists at `4.80%` (`2022-06-07T07:59:48+05:30` ET BFSI mirror of Moneycontrol Decision Guide `8649931`), `2023-10-06` via Reuters `70 of 71` economists at `6.50%` (`2023-10-04T13:04:53+05:30` Financial Express mirror of Investing.com AU `2991313`), and `2024-10-09` via Reuters `>80%` of `76` economists (`63` hold vs. `13` cut) at `6.50%` (`2024-10-07T15:43:00+05:30` Times of India mirror of `reuters.com` `2024-10-07`).
- **Multi-Day Windows & Cutoff**: `2026-12-04` post-meeting sessions are cut off at `2026-12-04`, giving **39** events (**13** surprises) for `[0,+1]`, `[0,+5]`, `Day +1`, and `[+1,+5]`.
- **Alternative Economist Forecasts (`data/rbi_alternative_expectations.csv`)**: **3** competing entries checked under the latest pre-announcement poll rule (`2022-06-08` June 7 Bloomberg `4.80%` over May 16 Reuters `4.75%`; `2022-08-05` median `5.25%` over mode `5.40%`; `2024-12-06` Nov 28 `6.50%` over Oct 30 `6.25%`).
- **Retrospective 2-Month Market OIS Proxies (Never Pooled with Surveys)**: In a 2-month MIBOR-OIS contract, excess return equals the pre-meeting fixed rate minus realized compounded overnight MIBOR (`surprise = -excess_return`), which reflects two post-meeting months of overnight rates. Box III.2 covers **19** MPC announcements (`16` nonzero), and RBI Bulletin Nov 2023 (`Id=22190`) covers **41** announcements (**40** MPC, **37** scheduled, **36** nonzero entries: **11** tightening, **25** easing), matching all 19 Box III.2 rows identically. Thirty-one ordinary MPC entries show `1–12 bps` drift, whereas the Bulletin identifies **5 major market surprises** (`|ER| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, `2022-09-30`).
- **Exclusions Logged**: **28** entries; `n_shifted_day0_events = 0`, `overlapping_window_events = 0`, `est_window_short_events = 0`.
- **NSE Data Integrity**: Direct `niftyindices.com` EOD closes (`18` series across `9` indices, `2015-07-01` to `2026-12-04`, `2832` rows each, `0` date gaps vs. Nifty 50) verified against preserved original SHA-256 checksums without overwriting manifests. Yahoo Finance omits `14–30` trading days per index:

| Index Slug | YF Ticker | NI Rows | YF Rows | Missing in YF | Max % Close Diff | Corr |
|---|---:|---:|---:|---:|---:|---:|
| `nifty_50` | `^NSEI` | 2832 | 2815 | 17 | 0.000005% | 1.0000 |
| `nifty_bank` | `^NSEBANK` | 2832 | 2818 | 14 | 0.125106% | 1.0000 |
| `nifty_it` | `^CNXIT` | 2832 | 2818 | 14 | 0.058943% | 1.0000 |
| `nifty_auto` | `^CNXAUTO` | 2832 | 2803 | 29 | 0.203373% | 1.0000 |
| `nifty_pharma` | `^CNXPHARMA` | 2832 | 2817 | 15 | 0.099882% | 1.0000 |
| `nifty_realty` | `^CNXREALTY` | 2832 | 2803 | 29 | 0.066077% | 1.0000 |
| `nifty_fmcg` | `^CNXFMCG` | 2832 | 2802 | 30 | 0.140656% | 1.0000 |
| `nifty_metal` | `^CNXMETAL` | 2832 | 2803 | 29 | 0.051995% | 1.0000 |
| `nifty_psu_bank` | `^CNXPSUBANK` | 2832 | 2803 | 29 | 0.200261% | 1.0000 |

### 1A. Annual Coverage and Selection-Bias Check (`63` MPC vs. `40` Included vs. `23` Excluded)
- **Verified Nifty 50 Day 0 Comparison**: Average `|R_0|` is **0.715%** for the `40` included meetings (median `0.569%`, SD `0.777%`) versus **0.649%** for the `23` excluded meetings (median `0.456%`, SD `0.545%`; Welch `p = 0.696`). This refutes any blanket claim that exclusions create a calmer Day 0 Nifty 50 sample: `20` scheduled exclusions averaged `0.585%`, offsetting `3` unscheduled exclusions (`1.082%` Day 0, `4.978%` `[0,+5]`). Prior 20-day volatility (`1.071%` vs. `0.891%`, `p = 0.383`), Bank Day 0 `|R_0|` (`1.126%` vs. `0.868%`, `p = 0.309`), and Nifty 50 `[0,+5]` `|R|` (`1.818%` vs. `1.525%`) were higher among excluded events.

| Year | Total MPC | Included (`n=40`) | Excluded (`n=23`) | Coverage | Incl. Surprises | Incl. Rate Chg | Excl. Rate Chg | Excl. Unsched. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2016 | 2 | 2 | 0 | 100.0% | 2 | 1 | 0 | 0 |
| 2017 | 6 | 4 | 2 | 66.7% | 1 | 0 | 1 | 0 |
| 2018 | 6 | 3 | 3 | 50.0% | 2 | 1 | 1 | 0 |
| 2019 | 6 | 4 | 2 | 66.7% | 3 | 3 | 2 | 0 |
| 2020 | 6 | 1 | 5 | 16.7% | 1 | 0 | 2 | 2 |
| 2021 | 6 | 3 | 3 | 50.0% | 0 | 0 | 0 | 0 |
| 2022 | 7 | 3 | 4 | 42.9% | 2 | 3 | 2 | 1 |
| 2023 | 6 | 3 | 3 | 50.0% | 1 | 1 | 0 | 0 |
| 2024 | 6 | 6 | 0 | 100.0% | 0 | 0 | 0 | 0 |
| 2025 | 6 | 5 | 1 | 83.3% | 1 | 4 | 0 | 0 |
| 2026 | 6 | 6 | 0 | 100.0% | 1 | 2 | 0 | 0 |

### 1B. Day 0 Absolute Return Magnitudes (`n = 40`, Efron Eq. 15.36 BCa CI, Welch *t*-Test)
| Index | Unexpected Mean (n=14) | Expected Mean (n=26) | Non-Event Mean (n=1975) | Diff (U-E) (pp) | BCa 95% CI (pp) | Perm p | Welch p | Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nifty 50 | 0.59% | 0.78% | 0.66% | -0.19 pp | [-0.61, +0.33] | 0.494 | 0.452 | - |
| Nifty Bank | 0.71% | 0.95% | 0.87% | -0.24 pp | [-0.92, +0.18] | 0.518 | 0.376 | 1.000 |
| Nifty IT | 0.81% | 1.05% | 0.93% | -0.24 pp | [-0.65, +0.16] | 0.327 | 0.264 | 1.000 |
| Nifty Auto | 1.08% | 1.07% | 0.94% | +0.02 pp | [-0.76, +0.60] | 0.971 | 0.959 | 1.000 |
| Nifty Pharma | 0.81% | 0.83% | 0.85% | -0.02 pp | [-0.38, +0.40] | 0.935 | 0.933 | 1.000 |
| Nifty Realty | 1.37% | 1.40% | 1.33% | -0.03 pp | [-0.86, +0.82] | 0.951 | 0.947 | 1.000 |
| Nifty FMCG | 0.74% | 0.79% | 0.70% | -0.04 pp | [-0.39, +0.44] | 0.845 | 0.841 | 1.000 |
| Nifty Metal | 1.22% | 1.32% | 1.25% | -0.10 pp | [-0.71, +0.58] | 0.763 | 0.769 | 1.000 |
| Nifty PSU Bank | 1.46% | 1.51% | 1.42% | -0.04 pp | [-0.86, +0.77] | 0.923 | 0.921 | - |

### 1C. Signed Surprise Regressions (`ret_0`, HC3 SEs) and Prior 20-Day Volatility Control
| Index | Slope / +25 bps (pp) | HC3 SE (pp) | 95% HC3 CI (pp) | HC3 p | Holm p | Vol-Ctrl Slope (p) | R² |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nifty 50 | +0.19 pp | 0.32 pp | [-0.44, +0.82] | 0.555 | - | +0.18 pp (0.589) | 0.0097 |
| Nifty Bank | -0.00 pp | 0.30 pp | [-0.59, +0.59] | 0.999 | 1.000 | -0.01 pp (0.968) | 0.0000 |
| Nifty IT | +0.31 pp | 0.27 pp | [-0.23, +0.84] | 0.259 | 1.000 | +0.30 pp (0.275) | 0.0204 |
| Nifty Auto | -0.03 pp | 0.47 pp | [-0.95, +0.89] | 0.950 | 1.000 | -0.05 pp (0.927) | 0.0001 |
| Nifty Pharma | -0.30 pp | 0.34 pp | [-0.96, +0.35] | 0.363 | 1.000 | -0.30 pp (0.370) | 0.0270 |
| Nifty Realty | -0.19 pp | 0.62 pp | [-1.40, +1.03] | 0.763 | 1.000 | -0.20 pp (0.751) | 0.0031 |
| Nifty FMCG | +0.35 pp | 0.32 pp | [-0.29, +0.98] | 0.286 | 1.000 | +0.34 pp (0.308) | 0.0350 |
| Nifty Metal | +0.17 pp | 0.54 pp | [-0.89, +1.23] | 0.754 | 1.000 | +0.16 pp (0.768) | 0.0034 |
| Nifty PSU Bank | +0.31 pp | 0.63 pp | [-0.93, +1.55] | 0.628 | - | +0.30 pp (0.647) | 0.0071 |

### 1D. Retrospective 2-Month Market OIS Proxy Sensitivity (Box III.2 vs. Bulletin Nov 2023)
| OIS Proxy Specification | Index | n | Nonzero OIS | Slope / +25 bps (pp) | 95% HC3 CI (pp) | HC3 p | Holm p | R² |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Box III.2 OIS All (`2020-03` to `2023-02`) | Nifty 50 | 19 | 16 | -0.72 pp | [-3.19, +1.74] | 0.564 | - | 0.1720 |
| Box III.2 OIS All (`2020-03` to `2023-02`) | Nifty Bank | 19 | 16 | -1.26 pp | [-3.07, +0.54] | 0.170 | 1.000 | 0.2056 |
| Box III.2 OIS Scheduled Only | Nifty 50 | 16 | 14 | +0.69 pp | [-0.74, +2.12] | 0.347 | - | 0.0994 |
| Box III.2 OIS Scheduled Only | Nifty Bank | 16 | 14 | +0.25 pp | [-3.17, +3.67] | 0.885 | 1.000 | 0.0050 |
| Bulletin Nov 2023 OIS MPC (`2016-10` to `2023-02`) | Nifty 50 | 40 | 36 | -0.51 pp | [-2.17, +1.16] | 0.552 | - | 0.0444 |
| Bulletin Nov 2023 OIS MPC (`2016-10` to `2023-02`) | Nifty Bank | 40 | 36 | -1.24 pp | [-2.37, -0.11] | 0.031 | 0.219 | 0.1327 |
| Bulletin Nov 2023 OIS Scheduled Only | Nifty 50 | 37 | 34 | +0.40 pp | [-1.24, +2.03] | 0.634 | - | 0.0139 |
| Bulletin Nov 2023 OIS Scheduled Only | Nifty Bank | 37 | 34 | -0.63 pp | [-3.11, +1.84] | 0.617 | 1.000 | 0.0187 |
| Bulletin Nov 2023 OIS MPC (May 4 -> May 5) | Nifty 50 | 40 | 36 | +0.12 pp | [-0.60, +0.84] | 0.745 | - | 0.0030 |
| Bulletin Nov 2023 OIS MPC (May 4 -> May 5) | Nifty Bank | 40 | 36 | -0.60 pp | [-1.89, +0.70] | 0.369 | 1.000 | 0.0336 |

## 2. Deviations from Initial Methodology (`METHODOLOGY.md`)
1. **Poll majority equivalence**: While `METHODOLOGY.md` emphasized explicit medians over modes, `5` baseline polls report explicit or distribution-derived medians and `35` report strict `>50%` majority or unanimous counts pointing to one exact repo rate (pinning down the sample median without printing the word `median`).
2. **Extended OIS proxy sample**: Added RBI Bulletin Nov 2023 (`n = 40` MPC / `41` total) alongside Box III.2 (`n = 19`), labeled explicitly as retrospective 2-month proxies.
3. **Post-review econometric additions**: Fixed two-sample BCa jackknife weighting (Efron Eq. 15.36) to align with `scipy.stats.bootstrap`, and added Welch's *t*-test, prior 20-day volatility control, and strictly post-Day-0 `[+1,+5]` decomposition.
4. **PDF/Cutoff adaptations**: Verified the final `7` post-Dec-2025 RBI announcements via HTML press release pages due to `rbidocs` anti-bot challenges; excluded `2026-12-04` from multi-day post-event windows (`n = 39`).

## 3. Remaining Limitations
- **Low power**: Only `14` scheduled baseline surprises within `±25 bps`, yielding `±0.4` to `±1.4 pp` confidence intervals; null findings do not prove zero true effects.
- **Uneven temporal coverage & omitted unscheduled shocks**: Coverage is `1/6` in `2020` and omits all `3` unscheduled meetings (`2020-03-27` unverified behind `403`; `2020-05-22` and `2022-05-04` missing surveys) from survey analyses.
- **Daily closes & omitted path/communication shocks**: Daily close-to-close returns bundle non-policy intraday news and do not separate target-rate surprises from forward-guidance/path cues emphasized by Lakdawala & Sengupta (2025) and Gupta et al. (2024).
- **Retrospective OIS contamination**: Two-month MIBOR-OIS excess returns incorporate two months of realized post-announcement overnight rates and macro news.

## 4. Unresolved Issues & Required Author Checks Before External Submission
- **Blocked URLs returning `HTTP 401/403` to automated `urllib` fetches**: `2` excluded MPC rows (`2020-03-27`, `2020-12-04`) and `1` pre-MPC row (`2016-04-05`) remain `unverified` (`HTTP 403` without an accessible pre-meeting mirror). Within the `40` `verified_pre_median` baseline, `4` Moneycontrol/NDTV `verified_source_url` links (`2016-10-04`, `2022-09-30`, `2024-02-08`, `2026-12-04`) return `HTTP 403` (their quoted counts were verified earlier); `2022-06-08` Moneycontrol `8649931` (`403`), `2023-10-06` Investing.com AU `2991313` (`403`), and `2024-10-09` Reuters `2024-10-07` (`401`) are verified via `HTTP 200` syndicated mirrors on ET BFSI, Financial Express, and Times of India.
- **SSL chain errors on `indiatoday.in`**: Three accessible articles (`2019-06-06`, `2019-08-07`, `2024-06-07`) threw local CA certificate verification errors in plain Python `urllib`.
- **Anti-bot challenge on 7 `rbidocs` PDFs**: Automated downloads of the December 2025–December 2026 policy PDFs were blocked by an anti-bot challenge; HTML press release pages confirmed the decisions.
- **Independent human verification required**: Automated tests confirm internal numerical parity, but a line-by-line human review by the author of raw sources, code, and claims remains required before formal submission.
