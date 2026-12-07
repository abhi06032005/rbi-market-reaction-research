# How Do Unexpected RBI Interest Rate Decisions Affect Indian Sector Stocks? (2016–2026)

**Author:** Abhijeet Nayak  
**Data Cutoff:** December 4, 2026 (NSE index prices); December 7, 2026 (RBI, poll, and OIS audit)  
**Repository:** https://github.com/abhi06032005/rbi-market-reaction-research  

This repository studies how Indian stock indices react around Reserve Bank of India (RBI) Monetary Policy Committee (MPC) repo-rate decisions from October 2016 through December 2026 (with February–August 2016 pre-MPC meetings kept separately as context).

Start with `AGENTS.md`, `RESEARCH_PLAN.md`, `METHODOLOGY.md`, and `SOURCES.md`. The two original CSVs (`data/rbi_rate_expectations_2016_2026.csv` and `data/rbi_alternative_expectations.csv`) are preserved unmodified.

## Summary of Findings & Files

- **Verified Events, Polls & Market OIS Data (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/rbi_bulletin_2023_ois.csv`, `data/exclusions.csv`):** All 67 announcements were checked against official RBI press releases and PDFs (with the final seven 2025–2026 releases verified directly on `www.rbi.org.in` press release pages when `rbidocs.rbi.org.in` served an anti-bot challenge). Economist expectations were checked against pre-announcement Reuters/Moneycontrol polls, keeping `data/rbi_alternative_expectations.csv` entries documented under the latest-credible-pre-announcement-poll rule. Our main sample includes `n = 40` MPC announcements with verified pre-meeting poll medians (`14` unexpected decisions—**8 tightening** and **6 easing**—and `26` expected decisions: `19` holds and `7` expected rate changes). Broader sensitivity samples cover `n = 50` and `n = 61` meetings, alongside two compatible market-implied 2-month Overnight Indexed Swap (OIS) datasets kept strictly separate from polls: RBI Box III.2 (`n = 19`, 2020–2023) and the extended RBI Bulletin Nov 2023 Table 1 (`n = 40` MPC announcements, 2016–2023, plus 1 pre-MPC). In Bulletin Table 1, excess return equals the pre-meeting 2-month fixed swap rate minus realized compounded overnight MIBOR (`surprise = -excess return`): `36` MPC meetings have nonzero OIS values (reflecting normal overnight-rate drift in `31` minor `1–12 bps` cases), while the original Bulletin identifies **5 major market surprises** (`|excess return| >= 15 bps`: `2018-10-05`, `2020-03-27`, `2022-02-10`, `2022-05-04`, and `2022-09-30`).
- **NSE Stock Data (`src/download_indices.py`, `data/index_manifest.csv`):** Daily closing Price Return (`PRI`) and Total Return (`TRI`) data were fetched from `niftyindices.com` (`2015-07-01` to `2026-12-04`, `2,832` sessions each) for Nifty 50 and eight NSE sector indices (`Bank`, `IT`, `Auto`, `Pharma`, `Realty`, `FMCG`, `Metal`, `PSU Bank`). Because `niftyindices.com` prohibits redistributing raw CSVs without permission, `data/raw_indices/` is ignored by Git; during replication, `src/download_indices.py` fetches the frozen `2015-07-01..2026-12-04` series and verifies SHA-256 digests against the **preserved original** checksums in `data/index_manifest.json` and `data/index_manifest.csv` without overwriting them (unless `--update-manifest` is explicitly passed). `data/yfinance_crosscheck.csv` documents `14`–`30` omitted trading days per index in Yahoo Finance.
- **Main Result:** In the main 40-meeting economist-poll sample, Nifty 50 moved by `0.59%` on average on unexpected decision days (`n = 14`) versus `0.78%` on expected decision days (`n = 26`, `-0.19 pp`, permutation `p = 0.494`). Unexpected moves were smaller on 8 of 9 indices, with **Nifty Auto** showing a slightly larger average move (`1.08%` vs. `1.07%`, `+0.02 pp`, `p = 0.971`). Linear slopes against surprise size are small and statistically imprecise across all indices (`Nifty 50` = `+0.19 pp` per `+25 bps`, HC3 `p = 0.555`; all 7-sector Holm-adjusted `p = 1.000`) and across two-session `[0,+1]` and six-session `[0,+5]` windows (`n = 39`, excluding `2026-12-04`). Broad losses coincided with both some scheduled surprises (`2018-10-05`, `2019-08-07`, `2016-12-07`) and the unscheduled May 4, 2022 hike (`OIS +40 bps`); market-implied OIS links depend heavily on off-cycle meetings and do not pass multiple-sector adjustment (`Bulletin n=40` Bank raw `p = 0.031`, Holm `p = 0.219`; scheduled-only `n=37` Bank `p = 0.617`). Because we only have 14 unexpected scheduled decisions and daily close data, small or moderate true market effects cannot be ruled out.

## Folder Layout

```text
data/
  rbi_rate_expectations_2016_2026.csv   # Supplied immutable inputs
  rbi_alternative_expectations.csv      # Supplied immutable alternative polls
  rbi_bulletin_2023_ois.csv             # Compatible RBI Bulletin Nov 2023 Table 1 OIS data
  audited_events.csv                    # Verified event data, inclusion flags & OIS columns
  event_source_audit.csv                # Source links, timestamps, counts & quotes
  exclusions.csv                        # Reasons for excluding events from main sample
  index_manifest.csv / .json            # NSE metadata & SHA-256 hashes
  yfinance_crosscheck.csv               # Official NSE vs. Yahoo Finance comparison
src/
  download_indices.py                   # NSE PRI/TRI downloader + manifest builder
  audit_integrity.py                    # Data & SHA-256 verification script
  event_study.py                        # Day 0 trading calendar alignment & return math
  analysis.py                           # Bootstrap CIs, permutation tests & regressions
  make_figures.py                       # Generates 6 PNG figures (300 dpi)
  make_report.py                        # Writes results/audit_report.md
  build_pdf.py                          # Builds paper/manuscript.pdf
  run_all.py                            # Single-command runner for analysis & paper
tests/
  test_audit_integrity.py               # Verifies data audit, expected changes & quotes
  test_event_study.py                   # Unit tests for return math, dates & overlaps
  test_manuscript_consistency.py        # Verifies tables match paper & PDF build
results/
  tables/                               # CSV summary & robustness outputs
  figures/                              # Six PNG charts
  audit_report.md                       # Programmatic data & test report
  summary_metrics.json                  # Machine-readable run summary
paper/
  manuscript.md                         # Plain-English manuscript + technical appendix
  references.bib                        # Verified bibliography
  manuscript.pdf                        # Compiled PDF
```

## How to Run

Create a virtual environment and install pinned packages from `requirements.txt` (tested on Python 3.13):

```powershell
uv venv .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
```

Run the pipeline (downloads frozen `2015-07-01..2026-12-04` NSE CSVs to `data/raw_indices/` if missing, verifies against preserved SHA-256 checksums in `data/index_manifest.json`, runs all statistical analyses with seed `20261207`, generates figures and `results/audit_report.md`, and builds `paper/manuscript.pdf`; upstream NSE portal availability permitting):

```powershell
.\.venv\Scripts\python.exe -m src.run_all
```

Run `--download` to re-fetch `2015-07-01..2026-12-04` data from `niftyindices.com` and verify against the preserved SHA-256 manifest without overwriting committed checksums:

```powershell
.\.venv\Scripts\python.exe -m src.run_all --download
```

Run the test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## AI Assistance & Verification Note

AI coding and research assistants helped check official RBI and news URLs, write and refine analysis, figure, report, PDF, and test scripts, and draft plain-English prose under `METHODOLOGY.md` rules and `pytest` checks. The human author (Abhijeet Nayak) directed the research scope, attribution, and audit corrections, and remains responsible for independent final human verification of all sources, tables, and conclusions prior to any external submission.
