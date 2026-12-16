# Cash Stocks near 52 week high

- **Stock passes all of the below filters in futures segment:** (enabled)
  - **Enabled:** `Daily Close Greater than Number 100`
  - **Enabled:** `Daily Volume Greater than Number 1300000`
  - **Enabled:** `Daily % Change Less than Number 17`
  - **Enabled:** `Daily % Change Greater than Number 2`
  - **Enabled:** `Daily Close Greater than equal to Daily Max (250, Daily High ) * Number 0.90`

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `Daily Close - Daily Max (252, Daily High ) / Daily Max (252, Daily High ) AS % HIGH` | Enabled |
| `Daily Close AS LTP` | Enabled |
| `Daily Volume AS VOLUME` | Enabled |
| `Daily Close - 1 day ago Close / 1 day ago Close * Number 100 AS % CHANGE` | Enabled |

Grouping: Symbol; sort Volume descending; cap 50; data per symbol/group 1; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:29pm @ 3:30pm. Result rows: 4.

Audit observations:
- Title says cash but the actual universe is futures.
- Signal uses 250 daily bars while display % HIGH uses 252.
- % HIGH column raw expression has no multiplication by 100; visible values are small negative ratios.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
