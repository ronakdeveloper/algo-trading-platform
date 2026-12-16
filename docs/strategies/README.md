# Chartink strategy library

Read-only strategy specifications captured on 15 December 2026. All 18 dashboard cards were inspected; the two copies of each of the nine screens matched. This library is the baseline for future Python implementations. It intentionally contains no executable trading code.

## Inventory

| Screen | Status | Source files |
|---|---|---|
| Intraday - Narrow CPR and Monthly or Weekly Breakout -KS | Priority 1 | [Notes](narrow-cpr-monthly-weekly-breakout/README.md) · [Exact spec](narrow-cpr-monthly-weekly-breakout/spec.json) |
| Open interest Options Stocks--check test | Deferred | [Notes](open-interest-options-stocks/README.md) · [Exact spec](open-interest-options-stocks/spec.json) |
| Cash Stocks near 52 week high | Deferred | [Notes](cash-stocks-near-52-week-high/README.md) · [Exact spec](cash-stocks-near-52-week-high/spec.json) |
| Top loosers % | Deferred | [Notes](top-loosers/README.md) · [Exact spec](top-loosers/spec.json) |
| Daily Volume increase in % | Deferred | [Notes](daily-volume-increase/README.md) · [Exact spec](daily-volume-increase/spec.json) |
| F&O Gainers | Deferred | [Notes](fo-gainers/README.md) · [Exact spec](fo-gainers/spec.json) |
| Futures Advancing V Declining | Deferred | [Notes](futures-advancing-declining/README.md) · [Exact spec](futures-advancing-declining/spec.json) |
| Avg sector change | Deferred | [Notes](avg-sector-change/README.md) · [Exact spec](avg-sector-change/spec.json) |
| Avg sector change minus | Deferred | [Notes](avg-sector-change-minus/README.md) · [Exact spec](avg-sector-change-minus/spec.json) |

## Source archive

- [Original dashboard audit](source/chartink_dashboard_audit.md)
- [All nine original specifications, unchanged](source/chartink_dashboard_spec.json)
- [Captured reference output (81 table rows)](source/chartink_reference_snapshot.csv)

The reference snapshot is one dashboard observation, not backtest data or historical performance. Charts were audited as configurations; chart point series were not exported.

## Change control

1. Preserve the source archive unchanged.
2. Record any interpretation or deliberate rule change separately; do not silently alter original rules.
3. Validate the implemented screen against the captured Chartink output when comparable timestamped data is available.
4. Agree trade execution rules before evaluating historical returns.

See [project decisions and learning plan](../project-plan.md).
