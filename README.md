# Beyond Rate Cuts: How Monetary Policy Surprises Affect Indian Equity Markets (2016–2026)

A reproducible event study examining how unexpected Reserve Bank of India (RBI) policy repo-rate decisions affect Nifty 50 and eight official NSE sector indices across India's first Monetary Policy Committee (MPC) decade (October 2016 – December 2026, with February–August 2016 pre-MPC statements documented separately as supplementary context).

Start with `AGENTS.md`, `RESEARCH_PLAN.md`, `METHODOLOGY.md`, and `SOURCES.md`. The two original CSVs in `data/` (`rbi_rate_expectations_2016_2026.csv` and `rbi_alternative_expectations.csv`) are preserved unmodified as supplied inputs.

## Key Summary

- **Audited Events (`data/audited_events.csv`, `data/event_source_audit.csv`, `data/exclusions.csv`):** All 67 policy announcements verified against official RBI Press Releases (`BS_PressReleaseDisplay.aspx`) and PDF documents, plus pre-announcement Reuters/Moneycontrol economist polls and RBI Annual Report 2022–23 Box III.2 OIS figures. Strict pre-poll median MPC sample: `n = 40` (`14` nonzero surprises, `26` expected decisions); broader verified pre-announcement MPC sample: `n = 50`; broad documented MPC sample: `n = 61`; separate RBI OIS sample: `n = 19`.
- **Official NSE Market Data (`src/download_indices.py`, `data/index_manifest.csv`):** Daily Price Return (`PRI`) and Total Return (`TRI`) histories retrieved directly from `niftyindices.com` for Nifty 50, seven core sector indices (Bank, IT, Auto, Pharma, Realty, FMCG, Metal), and supplementary PSU Bank (`2015-07-01` to `2026-12-04`, exact `2,832` trading sessions each). Per `niftyindices.com` Terms of Use prohibiting redistribution of raw index data without permission, `data/raw_indices/` is excluded via `.gitignore`; `src/download_indices.py` regenerates all 18 CSVs locally and checks their exact SHA-256 checksums against `data/index_manifest.json`.
- **Headline Finding (Verified Null):** In the strict pre-poll median MPC sample (`n = 40`), scheduled repo-rate surprises do not trigger larger announcement-day absolute moves (`Nifty 50` mean `|ret_0|` = `0.59%` on surprises vs. `0.78%` on expected decisions, permutation `p = 0.494`) or systematic directional slopes (`Nifty 50` = `+0.19%` per `+25 bps`, HC3 `p = 0.555`; all Holm-Bonferroni adjusted sector `p = 1.000`). Only unscheduled shocks in the separate OIS series—most notably the May 4, 2022 off-cycle hike—align with sharper equity selloffs.

## Repository Structure

```text
data/
  rbi_rate_expectations_2016_2026.csv   # Supplied immutable baseline inputs
  rbi_alternative_expectations.csv      # Supplied immutable alternative forecasts
  audited_events.csv                    # Verified event dataset and sample flags
  event_source_audit.csv                # Full RBI URL, timestamp, sample size & quote audit
  exclusions.csv                        # Explicit exclusion and censoring audit log
  index_manifest.csv / .json            # Official NSE metadata & SHA-256 verification hashes
  yfinance_crosscheck.csv               # Official NSE vs. Yahoo Finance parity check
src/
  download_indices.py                   # Official NSE PRI & TRI downloader + manifest generator
  audit_integrity.py                    # Data invariant & SHA-256 integrity verifier
  event_study.py                        # Day 0 IST alignment, returns, market model & overlaps
  analysis.py                           # Bootstrap BCa/pct CIs, permutation, HC3 OLS & robustness
  make_figures.py                       # Generates 6 publication figures (300 dpi)
  make_report.py                        # Generates results/audit_report.md
  build_pdf.py                          # Compiles paper/manuscript.md -> paper/manuscript.pdf
  run_all.py                            # Single-command end-to-end replication runner
tests/
  test_audit_integrity.py               # Audit schema, dates, missing-survey exclusions & SHA checks
  test_event_study.py                   # Unit tests: bps math, alignment, missing values, overlaps
  test_manuscript_consistency.py        # Verifies tables match paper/manuscript.md & PDF build
results/
  tables/                               # CSV outputs across all specs & individual events
  figures/                              # Six high-resolution PNG figures
  audit_report.md                       # Programmatic technical audit summary
  summary_metrics.json                  # Exact machine-readable run metadata
paper/
  manuscript.md                         # Plain-English reproducible research preprint
  references.bib                        # Verified BibTeX bibliography
  manuscript.pdf                        # Compiled 15-page preprint PDF
```

## Reproducibility Instructions

Create a virtual environment using Python 3.13 (or compatible 3.11+) and install pinned dependencies from `requirements.txt`:

```powershell
uv venv .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
```

Run the complete pipeline (automatically fetches official NSE data into `data/raw_indices/` if absent, verifies SHA-256 hashes, runs all statistical analyses with fixed seed `20261207`, regenerates all 6 figures, updates `results/audit_report.md`, and builds `paper/manuscript.pdf`):

```powershell
.\.venv\Scripts\python.exe -m src.run_all
```

To force a fresh re-download of NSE index CSVs from `niftyindices.com` (note: end date or upstream historical revisions may update SHA-256 digests on future dates):

```powershell
.\.venv\Scripts\python.exe -m src.run_all --download
```

Run the test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```
