# Sources and data audit

## Supplied inputs
- data/rbi_rate_expectations_2016_2026.csv: 67 preliminary decision rows, including pre-MPC events. Earlier collection reported 65 expectations and two missing; these are not independently source-audited counts.
- data/rbi_alternative_expectations.csv: three alternate forecast entries. Preserve competing forecasts rather than selecting based on returns.

Each main row contains source URLs, source type, notes, rates, and where available OIS fields. Dates labeled publication_or_update_date need verification against original publication timing. Generic RBI archive links must be replaced or supplemented with event-specific releases in audited data.

## Preferred sources
- RBI: https://www.rbi.org.in/scripts/annualpolicy.aspx (official decisions and monetary policy research)
- Nifty Indices: https://www.niftyindices.com/reports/historical-data
- NSE: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- Reuters polls, including syndicated originals at Moneycontrol and Business Standard; Moneycontrol original polls; Economic Times; other established financial news.
- Calendar cross-check: https://www.investing.com/economic-calendar/indian-interest-rate-decision-597
- Zerodha materials may provide context, but are not a substitute for dated poll evidence.

## Audit requirements
Record actual announcement date/time IST, exact RBI release URL, previous/actual rates, expectation publication date/time, poll field dates, statistic type, sample size, quoted evidence (short), URL, access date and status: verified_pre_median, verified_pre_other, retrospective_only, unverified, or missing. Check original text, not just search snippets. If timestamp is unavailable on announcement day, exclude from strict sample. Keep latest valid forecast by field/publication timing; preserve conflicting values separately. If no exact median can be derived, do not invent one. Check source redistribution terms before publishing any raw market data or copied text.

Missing preliminary survey dates: 2020-05-22 and 2022-05-04; do not impute. OIS data may support a separate robustness analysis only after source verification. All figures and dates, including recent 2026 rows, require independent audit.
