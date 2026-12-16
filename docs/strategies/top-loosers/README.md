# Top loosers %

Saved description: Bar chart showing top gainers in terms of % change

- **Stock passes all of the below filters in futures segment:** (enabled)
  - **Enabled:** `Daily Close Greater than Number 100`
  - **Enabled:** `Daily Close Less than 1 day ago Close`
  - **Enabled:** `Daily Volume Greater than Number 1500000`
  - **Enabled:** `Daily % Change Less than Number -2`

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `Daily Close - 1 day ago Close / 1 day ago Close * Number 100 AS % CHG` | Enabled |
| `Daily Close AS LTP` | Enabled |
| `Daily Volume / 1 day ago Sma ( Daily Volume ,20) AS V FAC` | Enabled |
| `Sector AS SECTOR` | Disabled |
| `Daily Volume AS VOLUME` | Enabled |

Grouping: Symbol; sort % chg ascending; cap 6; data per symbol/group 1; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:29pm @ 3:30pm. Result rows: 6.

Audit observations:
- Description says bar chart showing gainers but the actual widget is a table of decliners.
- SECTOR display column disabled.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
