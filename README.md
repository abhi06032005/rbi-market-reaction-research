# Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026

**Author:** Abhijeet Nayak  
**Data Cutoff:** December 4, 2026 (NSE index prices); December 7, 2026 (RBI, poll, and OIS audit)  
**Repository:** https://github.com/abhi06032005/rbi-market-reaction-research  

This repository examines the announcement-day and short-window association between unexpected Reserve Bank of India (RBI) Monetary Policy Committee (MPC) repo-rate decisions and Indian equity returns from October 2016 through December 2026 (with February–August 2016 pre-MPC decisions kept separately as context).

Start with `AGENTS.md`, `RESEARCH_PLAN.md`, `METHODOLOGY.md`, and `SOURCES.md`. The two original CSV inputs (`data/rbi_rate_expectations_2016_2026.csv` and `data/rbi_alternative_expectations.csv`) are preserved unmodified.

## Summary of Findings & Files

- **Audited Events, Poll Verification & Retrospective OIS Proxies (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/rbi_bulletin_2023_ois.csv`, `data/exclusions.csv`):** All 67 announcements (63 MPC) were checked against official RBI press releases and PDFs (`rbidocs` anti-bot gate on the final 7 2025–2026 PDFs handled via `www.rbi.org.in` press release pages). Across 63 MPC announcements, `40` form the verified pre-decision baseline (`verified_pre_median`: `5` explicit/derived medians and `35` strict `>50%` majority/unanimous counts; `14` unexpected—**8 tightening** and **6 easing**—and `26` expected: `19` holds, `7` expected rate changes), while `23` are excluded (`10` `verified_pre_other` qualitative/early previews or single-bank notes, `9` `retrospective_only` recaps, `2` `unverified` blocked links, `2` `missing` unscheduled meetings without polls). In the final source-verification pass, `2022-06-08` (Bloomberg median `4.80%` across `37` economists), `2023-10-06` (Reuters `70 of 71` at `6.50%`), and `2024-10-09` (Reuters `>80%` of `76` at `6.50%`) were verified with pre-announcement timestamps and open syndicated mirrors. Two RBI two-month MIBOR-OIS excess-return datasets—Box III.2 (`n = 19`) and RBI Bulletin Nov 2023 Table 1 (`n = 40` MPC; `36` nonzero entries including `31` small `1–12 bps` deviations alongside `5` Bulletin major surprises `|ER| >= 15 bps`)—are analyzed strictly separately as **retrospective market proxies** because realized overnight MIBOR reflects two months of post-announcement rates.
- **Selection-Bias Check (`results/tables/annual_mpc_coverage.csv`, `selection_bias_comparison.csv`):** Coverage spans `1/6` (`16.7%`) in 2020 to `17/18` in 2024–2026. Average Day 0 Nifty 50 `|R_0|` was **`0.715%`** for the `40` included meetings versus **`0.649%`** for the `23` excluded meetings (`0.585%` across `20` scheduled exclusions vs. `1.082%` across `3` unscheduled exclusions; Welch `p = 0.696`), showing exclusions are uneven rather than uniformly calmer on Day 0.
- **NSE Stock Data (`src/download_indices.py`, `data/index_manifest.csv`):** Official `niftyindices.com` daily closing PRI/TRI series (`2015-07-01` to `2026-12-04`, `2,832` rows each) for Nifty 50 and eight sector indices (`Bank`, `IT`, `Auto`, `Pharma`, `Realty`, `FMCG`, `Metal`, `PSU Bank`). Replication verifies SHA-256 digests against preserved original checksums without overwriting them (unless `--update-manifest` is passed). `data/yfinance_crosscheck.csv` documents `14`–`30` omitted sessions per index in Yahoo Finance.
- **Main Results:** On Day 0, Nifty 50 averaged `0.59%` on unexpected days vs. `0.78%` on expected days (`-0.19 pp`, `95% Efron BCa CI [-0.61, +0.33]`, permutation `p = 0.494`, Welch `p = 0.452`). Unexpected moves were smaller on 8 of 9 indices (`Nifty Auto` was `+0.02 pp`, `p = 0.971`). Signed return slopes are imprecise on Day 0 (`Nifty 50` = `+0.19 pp / +25 bps`, `p = 0.555`), after controlling for prior 20-day volatility (`+0.18 pp`, `p = 0.589`), and across both cumulative `[0,+5]` and strictly post-Day-0 `[+1,+5]` windows (`n = 39`, excluding `2026-12-04`). Retrospective OIS links depend on off-cycle May 4, 2022 and do not pass Holm correction (`Bulletin n=40` Bank raw `p = 0.031`, Holm `p = 0.219`; scheduled-only `n=37` Bank `p = 0.617`). Sparse surprises and daily closes mean null results do not prove zero true effect.

## Folder Layout

```text
data/
  rbi_rate_expectations_2016_2026.csv   # Supplied immutable inputs
  rbi_alternative_expectations.csv      # Supplied immutable alternative polls
  rbi_bulletin_2023_ois.csv             # Compatible RBI Bulletin Nov 2023 Table 1 OIS data
  audited_events.csv                    # Verified event data, inclusion flags & OIS columns
  event_source_audit.csv                # Source links, timestamps, counts & quotes
  exclusions.csv                        # Reasons for excluding events from main sample
  index_manifest.csv / .json            # NSE metadata & preserved SHA-256 hashes
  yfinance_crosscheck.csv               # Official NSE vs. Yahoo Finance comparison
src/
  download_indices.py                   # NSE PRI/TRI downloader + checksum verifier
  audit_integrity.py                    # Data & SHA-256 verification script
  event_study.py                        # Day 0 calendar alignment, [0,+5], [+1,+5] & prior vol math
  analysis.py                           # Efron/SciPy-matched BCa CIs, Welch t, permutation & HC3 OLS
  make_figures.py                       # Generates 6 PNG figures (300 dpi)
  make_report.py                        # Writes results/audit_report.md
  build_pdf.py                          # Builds paper/manuscript.pdf
  run_all.py                            # Single-command runner for analysis & paper
tests/
  test_audit_integrity.py               # Verifies data audit, expected changes, quotes & DOIs
  test_event_study.py                   # Unit tests for return math, SciPy BCa parity & vol control
  test_manuscript_consistency.py        # Cell-by-cell manuscript, audit report & PDF tests
results/
  tables/                               # CSV summary, coverage, selection bias & sensitivity outputs
  figures/                              # Six PNG charts
  audit_report.md                       # Publication-readiness audit & replication report
  summary_metrics.json                  # Machine-readable run summary
paper/
  manuscript.md                         # Plain-English manuscript + technical appendix
  references.bib                        # Verified bibliography (incl. Lakdawala & Sengupta 2025)
  manuscript.pdf                        # Compiled PDF
```

## How to Run

Create a virtual environment and install pinned packages from `requirements.txt` (tested on Python 3.13):

```powershell
uv venv .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
```

Run the pipeline and test suite:

```powershell
.\.venv\Scripts\python.exe -m src.run_all
.\.venv\Scripts\python.exe -m pytest -v
```

Use `--download` to re-fetch `2015-07-01..2026-12-04` data from `niftyindices.com` and verify against the preserved SHA-256 manifest without overwriting committed checksums:

```powershell
.\.venv\Scripts\python.exe -m src.run_all --download
```

## AI Assistance & Verification Note

AI coding and research assistants helped check accessible RBI and news URLs, write and update data-audit, statistical, figure, report, PDF, and test scripts, and draft plain-English prose under `METHODOLOGY.md` rules and `pytest` checks. The human author (Abhijeet Nayak) directed the research scope, author attribution, and peer-review revisions, and remains responsible for independent final human verification of all raw sources, scripts, tables, and conclusions prior to any external submission.
