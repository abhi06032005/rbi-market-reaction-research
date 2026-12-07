# How Do Unexpected RBI Interest Rate Decisions Affect Indian Sector Stocks? (2016–2026)

This repository studies how Indian stock indices react around Reserve Bank of India (RBI) Monetary Policy Committee (MPC) repo-rate decisions from October 2016 through December 2026 (with February–August 2016 pre-MPC meetings kept separately as context).

Start with `AGENTS.md`, `RESEARCH_PLAN.md`, `METHODOLOGY.md`, and `SOURCES.md`. The two original CSVs (`data/rbi_rate_expectations_2016_2026.csv` and `data/rbi_alternative_expectations.csv`) are preserved unmodified.

## Summary of Findings & Files

- **Verified Events & Polls (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/exclusions.csv`):** All 67 announcements were checked against official RBI press releases and PDFs, and expectation entries were checked against pre-announcement Reuters/Moneycontrol polls and RBI Box III.2 swap data. Our main sample includes `n = 40` MPC announcements with verified pre-meeting poll medians (`14` unexpected decisions and `26` expected decisions—19 holds and 7 expected rate changes). Broader sensitivity samples cover `n = 50` and `n = 61` meetings, alongside a separate `n = 19` RBI Overnight Indexed Swap (OIS) dataset.
- **NSE Stock Data (`src/download_indices.py`, `data/index_manifest.csv`):** Daily closing Price Return (`PRI`) and Total Return (`TRI`) data were fetched from `niftyindices.com` (`2015-07-01` to `2026-12-04`, `2,832` sessions each) for Nifty 50 and eight NSE sector indices (`Bank`, `IT`, `Auto`, `Pharma`, `Realty`, `FMCG`, `Metal`, `PSU Bank`). Because `niftyindices.com` prohibits redistributing raw CSVs without permission, `data/raw_indices/` is ignored by Git; `src/download_indices.py` fetches those files and checks SHA-256 digests against `data/index_manifest.json`. `data/yfinance_crosscheck.csv` documents `14`–`30` omitted trading days per index in Yahoo Finance.
- **Main Result:** In the main 40-meeting sample, Nifty 50 moved by `0.59%` on average on unexpected decision days (`n = 14`) versus `0.78%` on expected decision days (`n = 26`, permutation `p = 0.494`). Linear slopes against surprise size are small and statistically imprecise across all indices (`Nifty 50` = `+0.19%` per `+25 bps`, HC3 `p = 0.555`; all 7-sector Holm-adjusted `p = 1.000`). Only unscheduled decisions in the separate RBI OIS sample—notably the May 4, 2022 off-cycle hike—showed sharper market losses. Because we only have 14 unexpected scheduled decisions and daily close data, small or moderate true market effects cannot be ruled out.

## Folder Layout

```text
data/
  rbi_rate_expectations_2016_2026.csv   # Supplied immutable inputs
  rbi_alternative_expectations.csv      # Supplied immutable alternative polls
  audited_events.csv                    # Verified event data & inclusion flags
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

Run the pipeline (downloads official NSE CSVs to `data/raw_indices/` if missing, checks SHA-256 hashes, runs all statistical analyses with seed `20261207`, generates figures and `results/audit_report.md`, and builds `paper/manuscript.pdf`; upstream NSE portal availability permitting):

```powershell
.\.venv\Scripts\python.exe -m src.run_all
```

Run `--download` to re-fetch fresh data from `niftyindices.com`:

```powershell
.\.venv\Scripts\python.exe -m src.run_all --download
```

Run the test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```
