# Chartink dashboard source audit

**Dashboard:** Copy downtowon ronak (as titled by Chartink)  
**Source:** https://chartink.com/dashboard/513105  
**Audit date:** 15 December 2026  
**Scope:** all 18 cards (9 named pairs). Both copies of each named screen were opened individually; the pairs match in filter trees, columns, group/sort, and ETF/index settings. No dashboard modifications were saved.

## 1. Inventory

| Screen | Copies | Universe | Screen type | Result rows observed | Ranking / limit |
|---|---:|---|---|---:|---|
| Intraday - Narrow CPR and Monthly or Weekly Breakout -KS | 2 | futures | table | 20 | % Change descending, 50 |
| Open interest Options Stocks--check test | 2 | futures | table | 31 | % Change descending, 50 |
| Cash Stocks near 52 week high | 2 | futures | table | 4 | Volume descending, 50 |
| Top loosers % | 2 | futures | table | 6 | % chg ascending, 6 |
| Daily Volume increase in % | 2 | futures | chart | Chart | Column1 descending, 50 |
| F&O Gainers | 2 | futures | chart | Chart | changeinpercentage descending, 10 |
| Futures Advancing V Declining | 2 | futures | chart | Chart | Advancing descending, 50 |
| Avg sector change | 2 | broad indices | table | 10 | % Change descending, 10 |
| Avg sector change minus | 2 | broad indices | table | 10 | % Change ascending, 10 |

Dashboard-wide: chart previews ON; auto-refresh OFF. Every inspected copy showed ETFs enabled and Indices = All, in addition to its selected filter segment. The effect of these options on actual historical membership must be validated against Chartink rather than assumed.

## 2. Priority strategy: Intraday - Narrow CPR and Monthly or Weekly Breakout -KS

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

## 3. Remaining eight screen definitions

Each expression below is transcribed as the Chartink editor displays it. Because Chartink arithmetic precedence and data feed conventions require empirical validation, formula text is preserved rather than silently rewriting ambiguous operator order. Detailed nested structures and all table result rows are in the JSON specification.

### 3.1. Open interest Options Stocks--check test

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

### 3.2. Cash Stocks near 52 week high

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

### 3.3. Top loosers %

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

### 3.4. Daily Volume increase in %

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

### 3.5. F&O Gainers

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

### 3.6. Futures Advancing V Declining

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

### 3.7. Avg sector change

- **Stock passes all of the below filters in broad indices segment:** (enabled)
  - **Enabled:** `Daily Close Greater than Number 0`

Calculated columns:

| Expression as displayed | Status |
|---|---|
| `Daily Close - 1 day ago Close / 1 day ago Close * Number 100 AS % CHANGE` | Enabled |
| `Daily Close AS LTP` | Enabled |

Grouping: Symbol; sort % Change descending; cap 10; data per symbol/group 1; automatic additional Y-axis ON (multiplier 50); transpose OFF; save to watchlist OFF. ETFs ON; Indices = All.
Reference candle: 15 Dec, 3:29pm @ 3:30pm. Result rows: 10.

Audit observations:
- Ranks broad indices, not an explicit average over stocks in each sector. No positive % change filter.

### 3.8. Avg sector change minus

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

## 4. Requirements for the next phase (not yet implemented)

Before writing or adapting the production Python strategy and running historical / forward tests:

- Verify whether the future Python scan must reproduce Chartink intraday updates (developing daily/weekly/monthly candles) or end-of-day scans; the title alone does not define frequency.
- Obtain timestamped historical NSE OHLCV, including sufficient prior periods for SMA(200), RSI(14), weekly Max(20), 250/252-day high and volume moving averages. Five-minute candles are needed for F&O gainers and breadth; historical index data are needed for the sector screens.
- Confirm the historical futures and broad-index universe, ETF/index settings, adjusted price convention and missing-candle handling. Clarify Chartink GroupCount scope for its nested `{ cash }` segment.
- Compare every primary CPR condition and intermediate indicator with Chartink on the same symbol, candle timestamp and data feed; compare final pass/fail set with the 20 captured reference symbols and investigate mismatches.
- Keep the screener independent of backtest entry/exit decisions. The dashboard does not specify side, position size, risk limits, stop-loss, target, holding period, slippage, fees or portfolio allocation. Those need agreed experimental assumptions before reporting returns.
- Forward testing should initially be read-only/paper signals and logs: timestamp, symbol, rule branches, price, source comparison. No live order routing is configured or requested at this stage.

## 5. Audit boundary

Only this specific dashboard was audited. Eighteen cards were reviewed, nine pairs matched. Table snapshots were recorded; chart point/time-series values were not exported. No real market backtest or forward test has been run, no trading signals were acted on, and the GitHub repository was not modified.

Companion files: `chartink_dashboard_spec.json` (exact ordered tree of all saved filter occurrences, display columns, settings, and table snapshots) and `chartink_reference_snapshot.csv` (all 81 visible table results).
