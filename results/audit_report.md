# RBI Monetary Policy Event Study: Data Audit and Reproducibility Report

Generated programmatically from verified repository artifacts (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/rbi_bulletin_2023_ois.csv`, `data/index_manifest.csv`, and `results/tables/`).

## 1. RBI Policy Calendar and Expectation Audit
- **Total audited announcements**: 67 (63 MPC era from 2016-10-04 to 2026-12-04; 4 pre-MPC supplementary events in 2016).
- **MPC calendar completeness**: All 123 calendar months from 2016-10 to 2026-12 were checked against RBI Press Release archives; zero omitted MPC repo-rate resolutions exist.
- **MPC audit status breakdown (economist survey expectations)**:
  - `verified_pre_median`: **40** events (**14** nonzero surprises)
  - `verified_pre_other`: **10** events (**0** nonzero surprises)
  - `retrospective_only`: **9** events (**0** nonzero surprises)
  - `unverified`: **2** events (**1** nonzero surprises)
  - `missing`: **2** events (**0** nonzero surprises)
- **Strict primary sample (`strict_pre_median_mpc`)**: **40** events (**14** surprises: **8** tightening, **6** easing; **26** expected decisions consisting of **19** holds and **7** expected rate changes). Multi-day `[0,+1]` (two sessions) and `[0,+5]` (six sessions) windows use **39** events (**13** surprises) because `2026-12-04` post-meeting sessions are cut off at the price-data end date (`2026-12-04`).
- **Broader verified pre-announcement sample (`all_verified_pre_mpc`)**: **50** events (**14** surprises).
- **Broad documented MPC sample (`broad_documented_mpc`)**: **61** events (**15** surprises, adding unverified emergency cut 2020-03-27).
- **Alternative economist forecast audit (`data/rbi_alternative_expectations.csv`)**: **3** entries checked against the rule of using the latest credible pre-announcement poll median (`2022-06-08` keeps the June 6 Moneycontrol poll `4.80%` over the May 16 Reuters poll `4.75%`; `2022-08-05` keeps the Reuters poll median `5.25%` over its `5.40%` mode; `2024-12-06` keeps the November 28 Reuters poll `6.50%` over the October 30 Reuters poll `6.25%`).
- **Separate market-implied OIS datasets (ex-post 2-month MIBOR-OIS excess return = pre-meeting fixed rate minus realized compounded overnight MIBOR; `surprise = -excess_return`, never pooled with economist surveys)**: RBI Annual Report 2022–23 Box III.2 covers **19** MPC announcements (`2020-03-27` to `2023-02-08`, `16` nonzero values); RBI Bulletin Nov 2023 (`Id=22190`) covers **41** announcements (`2016-08-09` to `2023-02-08`), comprising **40** MPC announcements (**37** scheduled, **36** nonzero excess-return entries including **11** tightening and **25** easing values) and matching all **19** overlapping Box III.2 rows identically. Whereas 31 MPC announcements have minor excess returns (`1–12 bps`), the RBI Bulletin identifies only **5 major market surprises** (`|excess return| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, and `2022-09-30`).
- **Exclusions / sensitivity rows logged in `data/exclusions.csv`**: **28** entries.
- **Day 0 alignment & overlaps**: `n_shifted_day0_events = 0`, `overlapping_window_events = 0`, `est_window_short_events = 0`.

## 2. Index Data Integrity and Cross-Source Verification
- Official NSE EOD series downloaded from `niftyindices.com` (`18` series: 9 indices x PRI and TRI, spanning `2015-07-01` to `2026-12-04`, exact `2832` trading days each, `0` missing dates relative to Nifty 50; verified against preserved original SHA-256 checksums in `data/index_manifest.json` and `data/index_manifest.csv`).
- Cross-check against Yahoo Finance (`yfinance`) confirms `corr = 1.0` on overlapping dates while documenting `14-30` missing trading sessions per index in Yahoo Finance:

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

## 3. Primary Strict MPC Findings (`n = 40` at Day 0; `SEED = 20261207`, `10,000` draws)
### 3A. Announcement-Day Absolute Return Magnitudes (`|ret_0|`, Economist Survey Sample)
| Index | Unexpected Mean (n=14) | Expected Mean (n=26) | Non-Event Mean (n=1975) | Diff (U-E) (pp) | BCa 95% CI (pp) | Perm p | Holm p (7 Core Sectors) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nifty 50 | 0.59% | 0.78% | 0.66% | -0.19 pp | [-0.61, +0.33] | 0.494 | - |
| Nifty Bank | 0.71% | 0.95% | 0.87% | -0.24 pp | [-0.92, +0.18] | 0.518 | 1.000 |
| Nifty IT | 0.81% | 1.05% | 0.93% | -0.24 pp | [-0.65, +0.16] | 0.327 | 1.000 |
| Nifty Auto | 1.08% | 1.07% | 0.94% | +0.02 pp | [-0.76, +0.61] | 0.971 | 1.000 |
| Nifty Pharma | 0.81% | 0.83% | 0.85% | -0.02 pp | [-0.38, +0.40] | 0.935 | 1.000 |
| Nifty Realty | 1.37% | 1.40% | 1.33% | -0.03 pp | [-0.85, +0.83] | 0.951 | 1.000 |
| Nifty FMCG | 0.74% | 0.79% | 0.70% | -0.04 pp | [-0.39, +0.45] | 0.845 | 1.000 |
| Nifty Metal | 1.22% | 1.32% | 1.25% | -0.10 pp | [-0.71, +0.58] | 0.763 | 1.000 |
| Nifty PSU Bank | 1.46% | 1.51% | 1.42% | -0.04 pp | [-0.85, +0.78] | 0.923 | - |

### 3B. Signed Surprise Regressions (`ret_0` on Economist Survey `surprise_bps`, HC3 SEs)
| Index | Slope / +25 bps (pp) | HC3 SE (pp) | 95% HC3 CI (pp) | HC3 p | Holm p (7 Core Sectors) | R² |
|---|---:|---:|---:|---:|---:|---:|
| Nifty 50 | +0.19 pp | 0.32 pp | [-0.44, +0.82] | 0.555 | - | 0.0097 |
| Nifty Bank | -0.00 pp | 0.30 pp | [-0.59, +0.59] | 0.999 | 1.000 | 0.0000 |
| Nifty IT | +0.31 pp | 0.27 pp | [-0.23, +0.84] | 0.259 | 1.000 | 0.0204 |
| Nifty Auto | -0.03 pp | 0.47 pp | [-0.95, +0.89] | 0.950 | 1.000 | 0.0001 |
| Nifty Pharma | -0.30 pp | 0.34 pp | [-0.96, +0.35] | 0.363 | 1.000 | 0.0270 |
| Nifty Realty | -0.19 pp | 0.62 pp | [-1.40, +1.03] | 0.763 | 1.000 | 0.0031 |
| Nifty FMCG | +0.35 pp | 0.32 pp | [-0.29, +0.98] | 0.286 | 1.000 | 0.0350 |
| Nifty Metal | +0.17 pp | 0.54 pp | [-0.89, +1.23] | 0.754 | 1.000 | 0.0034 |
| Nifty PSU Bank | +0.31 pp | 0.63 pp | [-0.93, +1.55] | 0.628 | - | 0.0071 |

### 3C. Market-Implied RBI OIS Sensitivity (Box III.2 vs. Extended Bulletin Nov 2023)
_Note: `Nonzero OIS` counts all announcements with non-zero 2-month excess returns (including `1–12 bps` money-market drift), whereas the original RBI Bulletin identifies **5 major surprises** (`|ER| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, `2022-09-30`)._
| OIS Specification | Index | n | Nonzero OIS | Slope / +25 bps (pp) | 95% HC3 CI (pp) | HC3 p | Holm p (7 Core) | R² |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Box III.2 OIS All (`2020-03` to `2023-02`) | Nifty 50 | 19 | 16 | -0.72 pp | [-3.19, +1.74] | 0.564 | - | 0.1720 |
| Box III.2 OIS All (`2020-03` to `2023-02`) | Nifty Bank | 19 | 16 | -1.26 pp | [-3.07, +0.54] | 0.170 | 1.000 | 0.2056 |
| Box III.2 OIS Scheduled Only | Nifty 50 | 16 | 14 | +0.69 pp | [-0.74, +2.12] | 0.347 | - | 0.0994 |
| Box III.2 OIS Scheduled Only | Nifty Bank | 16 | 14 | +0.25 pp | [-3.17, +3.67] | 0.885 | 1.000 | 0.0050 |
| Bulletin Nov 2023 OIS MPC (`2016-10` to `2023-02`) | Nifty 50 | 40 | 36 | -0.51 pp | [-2.17, +1.16] | 0.552 | - | 0.0444 |
| Bulletin Nov 2023 OIS MPC (`2016-10` to `2023-02`) | Nifty Bank | 40 | 36 | -1.24 pp | [-2.37, -0.11] | 0.031 | 0.219 | 0.1327 |
| Bulletin Nov 2023 OIS Scheduled Only | Nifty 50 | 37 | 34 | +0.40 pp | [-1.24, +2.03] | 0.634 | - | 0.0139 |
| Bulletin Nov 2023 OIS Scheduled Only | Nifty Bank | 37 | 34 | -0.63 pp | [-3.11, +1.84] | 0.617 | 1.000 | 0.0187 |
| Bulletin Nov 2023 OIS MPC (May 4, 2022 -> May 5) | Nifty 50 | 40 | 36 | +0.12 pp | [-0.60, +0.84] | 0.745 | - | 0.0030 |
| Bulletin Nov 2023 OIS MPC (May 4, 2022 -> May 5) | Nifty Bank | 40 | 36 | -0.60 pp | [-1.89, +0.70] | 0.369 | 1.000 | 0.0336 |
