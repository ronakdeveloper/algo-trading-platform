# Algo trading platform — planning baseline

Status: planning only. No implementation or trading changes are part of this documentation update.

## Agreed decisions

- Work on the saved Chartink Narrow CPR and Monthly or Weekly Breakout screener first.
- Preserve the other eight screen definitions separately for future work.
- Start with NSE F&O-eligible underlying stocks, intraday strategy evaluation and historical backtesting. Forward testing comes later; do not place live orders.
- Evaluate a three- or five-year historical period, subject to historical availability and measured storage requirements.
- Use Angel One SmartAPI for historical market-data acquisition, Parquet for local candle storage, DuckDB for querying analytical data, and the existing PostgreSQL database for application metadata and test results.
- The laptop's available project storage budget is approximately 50 GB. Measure actual compressed data size using a small sample before downloading the full universe. Keep bulk market data out of Git.
- Use the existing repository, database configuration and migrations framework; do not replace them unnecessarily.
- The developer has three years of SQL Server experience and knows basic Python. Each phase should explain the concepts, show a small working example, then provide a hands-on exercise and validation before progressing.

## Proposed learning and implementation sequence

1. Documentation baseline: retain the original source rules and observations under [strategies](strategies/README.md).
2. Data access: learn the SmartAPI session and instrument mapping; verify current API limits, historical coverage and terms before collecting data.
3. Storage experiment: download a small sample (proposed: 10 symbols for one month), inspect candle quality and Parquet size, and estimate the full storage requirement before deciding retention.
4. DuckDB: practice SQL against files, then build timestamp-aligned daily, weekly and monthly indicator inputs from intraday candles.
5. PostgreSQL: use it for instruments, data-load tracking, versioned strategy definitions and backtest-run metadata/results where appropriate. Agree schema before migrations.
6. Replication: implement the priority screener in small, testable steps; verify each predicate, indicator and final candidate set before adding trading logic.
7. Backtesting: agree an evaluation schedule, entry/exit logic and realistic execution assumptions; avoid look-ahead and survivorship bias. Evaluate a historical holdout period independently.
8. Forward testing: paper signals and comparison logs first; defer live execution.
9. Repeat for the other eight screen definitions when the priority workflow is validated.

## Open decisions before implementation

- Candle resolution and scan frequency, including whether developing daily/weekly/monthly candles must match Chartink intraday semantics.
- Three versus five years after measuring availability, warm-up requirements and disk use.
- Historical constituent membership, symbol/token changes, trading calendar, adjustments, missing candles and corporate actions.
- Exact Chartink arithmetic precedence, crossover behavior, group-count scope and ETF/index inclusion.
- Long/short setup, fills, position sizing, costs, slippage, stop/target, time exits and evaluation metrics. Chartink screening rules alone do not specify a tradable entry/exit system.
- Data-provider limits and permitted use of historical data.

This is a plan, not a performance claim or investment recommendation.
