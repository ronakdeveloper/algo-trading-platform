# Daily Volume increase in %

- **Stock passes all of the below filters in futures segment:** (enabled)
  - **Enabled:** `Daily Volume Greater than Number 10000`

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `Daily Volume - 1 day ago Sma ( Daily Volume ,20) / 1 day ago Sma ( Daily Volume ,20) * Number 100 AS COLUMN1` | Enabled |

Grouping: Symbol; sort Column1 descending; cap 50; data per symbol/group 1; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:29pm @ 3:30pm. Result rows: chart output; no table rows exported.

Audit observations:
- The daily volume increase references the prior session 20-day volume SMA, not merely yesterday’s volume.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
