# Intraday - Narrow CPR and Monthly or Weekly Breakout -KS

### Recorded source description

> First Filters stocks with Narrow CPR Then check for Monthly or weekly breakouts or checks for 52 weeks high with volume.

### Actual saved filter tree (authoritative)

The root uses `ALL` in the futures segment. The scan passes when the CPR condition AND at least one of the three branches is satisfied.

```text
PASS = CPR_CONDITION AND (MONTHLY_BREAKOUT OR WEEKLY_BREAKOUT OR MOMENTUM_BRANCH)
```

#### Required CPR condition

```text
BC = (daily high + daily low) / 2
P  = (daily high + daily low + daily close) / 3
BC < P - (P * 0.003)
```

This is the exact one-sided inequality, **not** an absolute-width CPR definition; do not substitute a textbook narrow-CPR calculation. The candle offsets displayed are Daily (current session).

#### Branch A — Monthly (ALL)

- ENABLED: Current monthly close >= high of 1 month ago.
- DISABLED: Daily SMA(volume,20) × daily open >= 100000000. Do not activate during replication.

#### Branch B — Weekly (ALL)

- Current weekly close > 1 week ago Max(20, Weekly Close).
- Daily close > Daily SMA(close,200).

#### Branch C — Momentum (ALL)

All eight direct children below are required; the list groups three separate price predicates into one numbered item:

1. Daily SMA(volume,7) > 100000.
2. Daily close >= 100.
3. Daily close crossed above ANY daily SMA(close,N), where N is 11–35 inclusive. The saved order is 11–19, 30–34, 20–29, 30–35; periods 30–34 appear twice (30 conditions, 25 unique).
4. Daily low > 1 day ago low; daily close > daily low; daily close > daily open. These are three separate AND conditions.
5. Daily RSI(14) crossed above ANY integer threshold 11–55 inclusive (45 conditions).
6. Daily volume >= ANY Daily SMA(volume,N) for N = 5–20 inclusive (16 conditions).

Counting the source occurrences: 100 enabled filters, one disabled filter. The five base momentum predicates and the three nested ANY groups are retained in the machine-readable spec; duplicate SMA terms are also retained to preserve exact source structure.

**Critical discrepancy:** the widget description says it checks for a 52-week high. The actual enabled query has no explicit 52-week-high predicate. The separate Cash Stocks near 52 week high widget does. Do not silently introduce that filter into this strategy.

### CPR calculated columns and ranking

| Column | Formula as shown | Status |
|---|---|---|
| % CHANGE | `Daily Close - 1 day ago Close / 1 day ago Close * Number 100` | Enabled |
| PRICE | `Daily Close` | Enabled |
| VOLUME | `Daily Volume` | Enabled |

Group by Symbol; % Change descending; maximum 50 symbols; data per symbol 5; automatic additional Y-axis ON, multiplier 50; transpose OFF; save to watchlist OFF. ETFs ON; Indices = All. Dashboard reference candle: 15 Dec 3:29pm @ 3:30pm.

### Captured CPR reference output (20 matches)

These rows came from the dashboard, not Python. Retain for later matching against the same historical market data and evaluation time.

| Symbol | % change | Price | Volume |
|---|---:|---:|---:|
| SWIGGY | 5.78 | 216.02 | 138502846 |
| JUBLFOOD | 4.82 | 429.3 | 6494098 |
| PGEL | 4.4 | 570 | 2544833 |
| GLENMARK | 4.37 | 3083.1 | 1234435 |
| MPHASIS | 4.33 | 2524.8 | 3340424 |
| BHARATFORG | 3.14 | 1975 | 2212231 |
| COROMANDEL | 2.93 | 2109.5 | 629092 |
| SUNPHARMA | 2.59 | 2042.6 | 3651079 |
| KALYANKJIL | 2.54 | 706.5 | 6649044 |
| NAUKRI | 2.52 | 1300 | 1118467 |
| UNOMINDA | 2.41 | 1451.6 | 910092 |
| LT | 2.05 | 4261 | 3160167 |
| NYKAA | 1.87 | 376.8 | 2300297 |
| LAURUSLABS | 1.86 | 2826.5 | 1858579 |
| CUMMINSIND | 1.7 | 4313 | 413595 |
| COLPAL | 1.54 | 1716.1 | 765015 |
| ATHERENERG | 1.53 | 2061 | 991626 |
| DLF | 1.31 | 810.25 | 1448788 |
| BEL | 0.59 | 426.9 | 6653859 |
| HAL | 0.35 | 5509.5 | 732075 |

## Implementation status

First implementation priority. Source specification only; this is a screener, not yet a complete executable trading strategy. See [exact saved filter tree and settings](spec.json) and the [source audit](../source/chartink_dashboard_audit.md).
