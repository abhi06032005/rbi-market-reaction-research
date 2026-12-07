# RBI Monetary Policy Event Study: Data Audit and Reproducibility Report

Generated programmatically from verified repository artifacts (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/index_manifest.csv`, and `results/tables/`).

## 1. RBI Policy Calendar and Expectation Audit
- **Total audited announcements**: 67 (63 MPC era from 2016-10-04 to 2026-12-04; 4 pre-MPC supplementary events in 2016).
- **MPC calendar completeness**: All 123 calendar months from 2016-10 to 2026-12 were checked against RBI Press Release archives; zero omitted MPC repo-rate resolutions exist.
- **MPC audit status breakdown**:
  - `verified_pre_median`: **40** events (**14** nonzero surprises)
  - `verified_pre_other`: **10** events (**0** nonzero surprises)
  - `retrospective_only`: **9** events (**0** nonzero surprises)
  - `unverified`: **2** events (**1** nonzero surprises)
  - `missing`: **2** events (**0** nonzero surprises)
- **Strict primary sample (`strict_pre_median_mpc`)**: **40** events (**14** surprises: 7 tightening, 7 easing; 26 expected decisions consisting of 19 holds and 7 expected rate changes). Cumulative `[0,+1]` and `[0,+5]` windows use **39** events (13 surprises) because `2026-12-04` is right-censored at data end (`2026-12-04`).
- **Broader verified pre-announcement sample (`all_verified_pre_mpc`)**: **50** events (14 surprises).
- **Broad documented MPC sample (`broad_documented_mpc`)**: **61** events (15 surprises, adding unverified emergency cut `2020-03-27`).
- **Exclusions / sensitivity rows logged in `data/exclusions.csv`**: **28** entries.
- **Day 0 alignment & overlaps**: `n_shifted_day0_events = 0`, `overlapping_window_events = 0`, `est_window_short_events = 0`.

## 2. Index Data Integrity and Cross-Source Verification
- Official NSE EOD series downloaded from `niftyindices.com` (`18` series: 9 indices x PRI and TRI, spanning `2015-07-01` to `2026-12-04`, exact `2832` trading days each, `0` missing dates relative to Nifty 50).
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
### 3A. Announcement-Day Absolute Return Magnitudes (`|ret_0|`)
| Index | Unexpected Mean (n=14) | Expected Mean (n=26) | Non-Event Mean (n=1975) | Diff (U-E) | BCa 95% CI | Perm p | Holm p (7 Core Sectors) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nifty 50 | 0.59% | 0.78% | 0.66% | -0.19% | [-0.61, +0.33] | 0.494 | - |
| Nifty Bank | 0.71% | 0.95% | 0.87% | -0.24% | [-0.92, +0.18] | 0.518 | 1.000 |
| Nifty IT | 0.81% | 1.05% | 0.93% | -0.24% | [-0.65, +0.16] | 0.327 | 1.000 |
| Nifty Auto | 1.08% | 1.07% | 0.94% | +0.02% | [-0.76, +0.61] | 0.971 | 1.000 |
| Nifty Pharma | 0.81% | 0.83% | 0.85% | -0.02% | [-0.38, +0.40] | 0.935 | 1.000 |
| Nifty Realty | 1.37% | 1.40% | 1.33% | -0.03% | [-0.85, +0.83] | 0.951 | 1.000 |
| Nifty FMCG | 0.74% | 0.79% | 0.70% | -0.04% | [-0.39, +0.45] | 0.845 | 1.000 |
| Nifty Metal | 1.22% | 1.32% | 1.25% | -0.10% | [-0.71, +0.58] | 0.763 | 1.000 |
| Nifty PSU Bank | 1.46% | 1.51% | 1.42% | -0.04% | [-0.85, +0.78] | 0.923 | - |

### 3B. Signed Surprise Regressions (`ret_0` on `surprise_bps`, HC3 SEs)
| Index | Beta / +25 bps | HC3 SE | 95% HC3 CI | HC3 p | Holm p (7 Core Sectors) | R² |
|---|---:|---:|---:|---:|---:|---:|
| Nifty 50 | +0.19% | 0.32% | [-0.44, +0.82] | 0.555 | - | 0.0097 |
| Nifty Bank | -0.00% | 0.30% | [-0.59, +0.59] | 0.999 | 1.000 | 0.0000 |
| Nifty IT | +0.31% | 0.27% | [-0.23, +0.84] | 0.259 | 1.000 | 0.0204 |
| Nifty Auto | -0.03% | 0.47% | [-0.95, +0.89] | 0.950 | 1.000 | 0.0001 |
| Nifty Pharma | -0.30% | 0.34% | [-0.96, +0.35] | 0.363 | 1.000 | 0.0270 |
| Nifty Realty | -0.19% | 0.62% | [-1.40, +1.03] | 0.763 | 1.000 | 0.0031 |
| Nifty FMCG | +0.35% | 0.32% | [-0.29, +0.98] | 0.286 | 1.000 | 0.0350 |
| Nifty Metal | +0.17% | 0.54% | [-0.89, +1.23] | 0.754 | 1.000 | 0.0034 |
| Nifty PSU Bank | +0.31% | 0.63% | [-0.93, +1.55] | 0.628 | - | 0.0071 |
