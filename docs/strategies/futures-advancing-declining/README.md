# Futures Advancing V Declining

- **Stock passes all of the below filters in futures segment:** (enabled)
  - No explicit predicates.

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `GroupCount ({ cash } [ 0 ] 5 minute Close Greater than 1 day ago Close ) AS ADVANCING` | Enabled |
| `GroupCount ({ cash } [ 0 ] 5 minute Close Less than 1 day ago Close ) AS DECLINING` | Enabled |

Grouping: no group column; sort Advancing descending; cap 50; data per symbol/group 1; automatic additional Y-axis OFF (multiplier 50); transpose OFF; save to watchlist not shown. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:25pm @ 3:30pm. Result rows: chart output; no table rows exported.

Audit observations:
- Outer universe is futures, but both GroupCount expressions specify { cash }. The exact intersection/scope needs a parity test.
- Equal prices satisfy neither count. No standalone buy/sell trigger.
- No group column configured, and the UI did not present a save-to-watchlist setting for this aggregate configuration.

## Implementation status

Deferred until the priority screener has been validated. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
