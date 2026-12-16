# Open interest Options Stocks--check test

- **Stock passes all of the below filters in futures segment:** (enabled)
  - **Enabled:** `Daily Volume Greater than Daily Ema (close,10) * Number 5`
  - **Stock passes any 1 of the below filters in futures segment:** (enabled)
    - **Enabled:** `Daily Close Greater than 1 day ago Close * Number 1.02`
    - **Stock passes any 1 of the below filters in futures segment:** (enabled)
      - **Enabled:** `Daily Close Less than 1 day ago Close * Number 0.98`

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `Daily Close - 1 day ago Close / 1 day ago Close * Number 100 AS % CHANGE` | Enabled |
| `Daily Close AS PRICE` | Enabled |
| `Daily Volume AS VOLUME` | Enabled |

Grouping: Symbol; sort % Change descending; cap 50; data per symbol/group 5; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:29pm @ 3:30pm. Result rows: 31.

Audit observations:
- Despite title, no open-interest or options-data filter appears.
- Volume is compared with EMA of close, not EMA of volume; preserve this unusual dimensional comparison.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
