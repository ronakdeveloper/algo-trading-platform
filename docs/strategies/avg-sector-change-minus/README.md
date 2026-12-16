# Avg sector change minus

- **Stock passes all of the below filters in broad indices segment:** (enabled)
  - **Enabled:** `Daily Close Greater than Number 0`

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `Daily Close - 1 day ago Close / 1 day ago Close * Number 100 AS % CHANGE` | Enabled |
| `Daily Close AS LTP` | Enabled |

Grouping: Symbol; sort % Change ascending; cap 10; data per symbol/group 1; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:29pm @ 3:30pm. Result rows: 10.

Audit observations:
- Ranks broad indices, not an explicit average over stocks in each sector. No negative % change filter; differs from the positive counterpart only by sorting direction.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
