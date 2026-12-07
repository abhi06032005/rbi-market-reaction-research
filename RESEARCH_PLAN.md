# Research plan

## Questions
- Do unexpected repo-rate decisions correspond to larger absolute announcement-day equity returns than expected decisions?
- How does the signed policy surprise relate to Nifty 50 and sector returns?
- Do observed responses persist through the next one and five trading sessions?

## Phases
1. Audit event dates, actual and previous rates, forecast definitions and sources. Resolve alternative forecasts using predetermined criteria, not market outcomes. Produce audited_events.csv, event_source_audit.csv and exclusions.csv.
2. Download and validate index data from legitimate sources; create data manifest with units, dates, retrieval timestamps, source links and SHA256 hashes.
3. Implement event alignment and return calculations; write unit tests for bps sign, holiday/after-close mapping, missing observations, window boundaries and overlapping windows.
4. Run descriptive analysis, simple inference and robustness checks defined in METHODOLOGY.md. Report counts, magnitudes, uncertainty and exclusions.
5. Produce figures: event timeline, surprise distribution, sector return heatmap, surprise/return scatter, and cumulative return profiles. Show individual events where feasible.
6. Review literature and write plain-English preprint only after results exist. Frame novelty as a verified dataset and reproducible sector-wise replication/extension, if supported.

## Suggested layout
- data/ : supplied immutable inputs, audited data and manifests
- src/ : download, audit validation, event study, plotting
- tests/ : unit and data integrity tests
- results/ : CSV summaries, figures, audit report
- paper/ : manuscript, verified bibliography, final PDF if available
- requirements.txt or lockfile, run instructions

## Acceptance
A fresh clone can regenerate all permitted outputs from documented inputs. All included rates have evidence; exclusions are explicit. Every number in the paper matches generated tables. No unsupported novelty or causal claims.
