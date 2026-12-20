# Buying Bitcoin Downside Protection

Aggregate replication materials for a study of touch contracts, options and perpetual futures. The evidence is historical and exploratory. The prospective design is included for provenance. This release reports no prospective performance.

## What the data show

A holder protecting month-end wealth and one facing a bill soon after a breach need different cash flows. These data describe sampled prices, trade turnover and displayed depth. They cannot establish fills or access to cash by a deadline.

- Among 114 contracts with three option estimates, the sign of the mean price gap varies with the benchmark. Among 11 selected by a historical hedge rule, the three means are negative.
- A separate comparison uses only pre-03:00 UTC trades for the event price and option estimates. Seven selections remain. The twice-digital gap averages −0.67 percentage points and becomes +0.54 without January 2025. All three negative means should therefore be interpreted cautiously.
- Three October downside contracts had the same nominal barrier and different settlement rules. In 2,488 collection cycles all three books showed 10,000 units. The venue with the narrowest spread could still have the highest additional cost above the best ask. Cycles are repeated observations from one contract per venue.

## Reproduction

The entry point is [reproduce.py](reproduce.py), a Python 3.11+ standard-library program. It checks the file manifest and local protocol digest and computes equal-month means, omission sensitivities, block ranges and daily ranking counts. The program also prints tabulated summaries. [Expected output](results.txt) records the release run.

| File | Unit and use |
|---|---|
| monthly.csv | One row per specification and UTC month. Entries are event price minus the model estimate in percentage points of unit payout, averaged within month. The count is descriptive. All months receive equal weight. |
| daily.csv | One row per October 2026 UTC day, time screen and venue. The first three count fields repeat across venues. Sum over days for one venue at a time. |
| turnover.csv | YES prints after the breach minute in 56 contracts, using inclusive price bands. An empty median is undefined. The final three fields count contracts reaching 10,000 in turnover. |
| depth.csv | Median spread in percentage points, median best-ask size and depth counts over 9,229 cycles. Median gross outlay and excess over the best ask use the 2,488 full-depth cycles. Monetary amounts are in the venue's own quote units. |
| sizes.csv | Joint coverage by target size and median excess per unit in percentage points. The medians hold the 2,488 cycles fixed. |

The summary files do not reconstruct individual orders. This package excludes raw market feeds, third-party pilot data, order-level identifiers and the manuscript. Option fitting and book reconstruction require upstream data. The code computes aggregate results from the provided panels. It does not independently reconstruct estimates that enter those panels.

### Sample definitions

The main comparison uses a recorded history observation near 03:00 UTC on the 15th and Deribit trades between 00:00 and 06:00. Selection is at midnight. The three columns use at-the-money volatility, twice a smile digital capped at one, and strike volatility. The common sample has 21 months. Its post hoc block calculation draws seven overlapping three-month blocks with replacement from 15 eligible starts per replicate, 10,000 times with seed 2. Blocks cannot cross missing months. The ranges are descriptive.

The original, shared and short rows use identical contracts within each group. Shared imposes the digital expiry support. Short keeps those expiries but stops the fit before the sampled event timestamp. History and trade compare price sources on the same 62 contracts. The cutoff comparison starts separately with 144 candidates before price availability screens. It uses only option trades from midnight until strictly before 03:00 UTC, reselects shared expiries, and takes the last YES trade second from 02:00 inclusive until 03:00 exclusive, weighting ties by size. Of 126 contracts with usable estimates, 67 also have such trades. The historical selection and observation windows were examined retrospectively.

### Depth and ranking

Window names one, three, five and thirty denote the maximum seconds between the earliest request and latest response on the collection clock. The five_top20 variant caps each recorded ask ladder at 20 levels. Full depth requires all three venues to show the target of 10,000 units. Narrowest requires a strictly smaller bid–ask spread than both other venues. Reversed additionally requires a strictly greater excess cost over the best ask. Ties are excluded from the narrowest count. The equal-day rate omits dates without qualifying observations. The results omit fees, currency conversion and execution risk.

### Provenance

[Original local protocol](PREREG.md) · [Digest record](PREREG.freeze.json) · [Amendment entries and status](protocol-notes.md)

This public release postdates the historical analysis. The protocol is a local research record. Its digest does not certify external registration, live collection or unchanged analysis code.

## December faculty edition v1.1.0

Run `python3 verify.py` from the extracted directory with Python 3.11 or newer. It checks the hashes, executes the analysis and compares the output with results.txt. It writes verification.log and stops on a mismatch. No network or third-party packages are needed.

The [additional checks](additional/check.py) use five aggregate files.

* **paired.csv** gives monthly means in percentage points. Other contracts exclude the selection in each of 11 months. Fixed holds the 62 jointly observed contracts constant. Fixed_selected retains the seven selected contracts within that sample. The trade_only column replaces the event price using six-decimal trades. Refit uses the strict estimate and original trade precision. Both use the twice-digital benchmark. Age measures seconds before cutoff.
* **windows.csv** counts selected contracts with prints in the first minute and first 24 hours in the 11 joint months.
* **breach.csv** counts contracts open at breach and those reaching 10,000 in YES turnover at prices of at least 0.95 within 10, 59 and 60 minutes. The final columns give turnover in the selected contracts with and without the largest qualifying print.
* **prior.csv** groups the same contracts by the last YES print during the preceding hour. Zero delay is a separate overlapping count.
* **timestamps.csv** gives daily nested counts for matched cycles, both observed venue lags in [0, 5] seconds, sufficient depth, strictly tightest Hyperliquid spread and the subsequent reversal in excess cost. The final columns count lags above five seconds separately for each venue.

These summaries allow recalculation of reported comparisons. Reconstructing the summaries from individual trades, fitting options and checking individual venue timestamps require the underlying research extracts.
