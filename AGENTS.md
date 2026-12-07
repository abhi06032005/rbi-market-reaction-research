# Instructions for the research agent

Execute the research in phases, starting with source audit. Read RESEARCH_PLAN.md, METHODOLOGY.md and SOURCES.md before writing analysis code.

1. Preserve both supplied CSVs unchanged. Verify each actual decision against its specific official RBI release, and every expected rate against a dated pre-announcement poll. Record evidence, poll sample, median/mode, timestamp, URL, access date and verification status. Unknowns stay missing. Never infer expectations from realized decisions or returns. Treat current preliminary counts as provisional.
2. Obtain legitimate daily historical index closes for Nifty 50, Bank, IT, Auto, Pharma, Realty, FMCG and Metal; PSU Bank optional. Verify index identity, price versus total return, dates, timezone, missing rows, licensing and source coverage. Do not bypass access controls. If raw redistribution is prohibited, store retrieval scripts, manifests and hashes instead.
3. Freeze audited data and analysis specification before examining results. Implement the methodology with Python, pandas, numpy, scipy, statsmodels and matplotlib. Use a pinned environment and fixed seed. No unnecessary ML or complex mathematics.
4. Run tests and real analysis; report exact sample sizes and exclusions by sector/window. Produce figures and tables directly from computed outputs. Include null and contradictory findings, sensitivity analyses, and limitations. Never invent p-values, returns, citations or claims of novelty.
5. Search related peer-reviewed papers and RBI publications, inspect actual texts, verify titles/authors/year/DOI or official URL. Explain replication and extension honestly.
6. Draft a readable paper in paper/manuscript.md and PDF if tooling permits, with abstract, introduction, related work, data, methods, results, limitations, conclusion, references and reproducibility statement. Use simple English. Do not claim causal effects or profitable trading strategy from daily observational data.
7. Deliver a reproducibility command, dependency lock, tests, data provenance and hashes, generated results, and an audit report. The author must verify evidence and findings before external submission. Disclose AI assistance as required.

If data are unavailable, report the blocker and continue with a valid smaller sample; never fabricate rows. Do not silently change hypotheses after seeing results.
