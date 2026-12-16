# F&O Gainers

- **Stock passes all of the below filters in futures segment:** (enabled)
  - No explicit predicates.

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `[ 0 ] 5 minute Close - 1 day ago Close / 1 day ago Close * Number 100 AS CHANGEINPERCENTAGE` | Enabled |

Grouping: Symbol; sort changeinpercentage descending; cap 10; data per symbol/group 90; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:25pm @ 3:30pm. Result rows: chart output; no table rows exported.

Audit observations:
- No explicit positive-return filter; the name reflects ranking, not a sign restriction.
- Uses developing intraday return relative to the previous daily close.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
