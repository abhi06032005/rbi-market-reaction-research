# Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026

**Author:** Abhijeet Nayak  
**Data cutoff:** December 4, 2026 for index closes

**Publication decision:** MAJOR REVISION REQUIRED

This study examines how the gap between the Reserve Bank of India's policy repo rate and the economist poll median relates to daily Indian equity returns. The published RBI resolution record covers 63 decisions. The independent review supports 38 of the 40 poll rows used in the original analysis. In the source-qualified sample, the mean absolute Nifty 50 Day 0 gap was −0.38 pp, unexpected minus expected. All 38 verified meetings enter that main estimate. A separate sensitivity omits April 8, 2026 and gives −0.26 pp. The concurrent US–Iran ceasefire is a potential confounder. This is an audit draft.

The original analysis contains 14 surprises (8 tightening and 6 easing) and 26 expected decisions. Original Nifty 50 mean absolute returns across included and excluded meetings were 0.715% and 0.649%. These figures refer to the original 40/23 split. The audit reports its separate coverage, Welch results, and small-sample HC3 reference tests. The RBI Box and Bulletin OIS series are retrospective and remain separate from polls.

## December 12 preliminary news-overlap update

The baseline is unchanged. The seven-date exploratory exclusion yields −0.081 pp; an expanded nine-date exclusion including an unexpected decision yields −0.137 pp. Both confidence intervals cross zero. [News audit](NEWS_OVERLAP_AUDIT.md) · [Source ledger](data/news_overlap_audit.csv) · [Aggregate results](results/tables/nifty50_news_overlap_sensitivity.csv). The Markdown manuscript is revised; the existing PDF predates this update and must be rebuilt before submission. This partial post-hoc screen is not publication clearance.

## Evidence and results

- [Publication audit and ratings](PUBLICATION_AUDIT.md)
- [Source verification ledger](SOURCE_VERIFICATION.csv)
- [Reproducibility report and statistical checks](REPRODUCIBILITY_REPORT.md)
- [Manuscript source](paper/manuscript.md) and [audit PDF](paper/manuscript.pdf)
- [Main analysis and April 8 side by side](results/tables/nifty50_baseline_and_april8.csv) · [Summary of all 38 single-meeting omissions](results/tables/nifty50_leave_one_out_summary.csv)
- [Independent sensitivity table](results/tables/independent_sensitivity.csv) and [return reconciliation](results/tables/independent_return_reconciliation.csv)

## Reproduce with permitted local histories

The two supplied expectation CSVs and both SHA-256 manifests contain the original input and checksum records. Use Python 3.13 (the audit used 3.13.7). From the repository root in PowerShell:

```powershell
uv venv --python 3.13 .venv
uv pip sync --python .venv\Scripts\python.exe requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
```

To reproduce the main analysis and its April 8 sensitivity, place the permitted normalized histories under `data/raw_indices` using the filenames in `data/index_manifest.csv`. Each available file must match the preserved SHA-256. Include the Nifty 50 history of each return type being checked. This command accepts a partial set and reports missing files. Its output includes event-level influence results for local review.

```powershell
.\.venv\Scripts\python.exe -m src.independent_audit --output .\audit-local
```

To fully regenerate the original analysis tables and figures, supply all 18 permitted histories. The default pipeline reads local files and verifies hashes before analysis. It compiles the working Markdown draft. The independently generated figure used in the draft is tracked.

```powershell
.\.venv\Scripts\python.exe -m src.run_all
.\.venv\Scripts\python.exe -m pytest -q
```

To refresh the independent audit tables and figure from local histories:

```powershell
Copy-Item .\audit-local\nifty50_baseline_and_april8.csv .\results\tables\nifty50_baseline_and_april8.csv
Copy-Item .\audit-local\nifty50_leave_one_out_summary.csv .\results\tables\nifty50_leave_one_out_summary.csv
Copy-Item .\audit-local\sensitivity.csv .\results\tables\independent_sensitivity.csv
Copy-Item .\audit-local\return_reconciliation.csv .\results\tables\independent_return_reconciliation.csv
Copy-Item .\audit-local\nifty50_day0_sensitivity.png .\results\figures\nifty50_day0_sensitivity.png
.\.venv\Scripts\python.exe -m src.build_pdf
```

If you have written permission from Nifty Indices for automated data collection, the explicit `--download` option retrieves the documented histories and checks them against the preserved manifests. The independently rerun histories matched for 11 of 18 series. If a hash differs, investigate provider revisions and CSV normalization before replacing any existing manifest.

## Data permissions and AI assistance

Nifty Indices requires written permission for automated collection and redistribution of site materials. NSE Data has separate terms for covered redistribution of derived data. Keep raw histories and newly generated event-level diagnostics local pending clearance. The treatment of the existing event panels and exhibits is a publication blocker. [Nifty Indices terms](https://www.niftyindices.com/terms-of-use) · [NSE Data non-display policy](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Non_Display_Policy.pdf)

AI tools assisted with research, coding, source checks, analysis and drafting. The audit logs describe what was done and what remains open. The manuscript has not undergone external peer review.
