# 22 December 2026 late UTC development observations

The December 13 pilot is a static report. Subsequent evidence is in the branch registry, cohort and OBSERVATIONS.md. Bounded public WebSocket and REST sessions work for free. There is no verified continuous host or Actions allowance. Gaps between sessions remain unknown. No service scheduled. Raw captures stay local. Registry hashes identify inputs but cannot reconstruct missing tapes.

## New observation units

Attempt 22/30 sealed, nine books 23:46:25.278–23:48:26.615 UTC, 116 distinct prints across six preceding windows. No interim performance review. Separate ETH, SOL and XRP replication under DEC22-LATE-PLAN.md includes three stream anchors and 21 REST snapshots. Feeds, nested windows and assets overlap. Treat the late period as one cluster.

Stream 86f5df4a, 23:46:34.712–23:48:59.671 UTC, 2,009,232 bytes. 4,116 book updates without nonce gaps and 92 trade IDs. Approximate median delay 56 ms includes clock offset. Simulated entry after 250 ms used states aged 119–139 ms. Displayed additions within one second at the same price after purchases are a replenishment proxy. Cancellations and actual absorption cannot be identified.

|Asset|Signal prints|Buy EUR|Sell EUR|Linked ask additions EUR|60s net bp|
|---|---:|---:|---:|---:|---:|
|ETH|5|3980|919|968|-59.02|
|SOL|23|64581|1066|30545|-66.42|
|XRP|16|2882|18558|0|-60.93|

Alternative EUR 250 book sweeps include displayed spread and depth, then 25 bp per side. No actual fills. At 10/30/60 seconds mean gross bp were -3.70/-2.98/-12.31, mean net -53.56/-52.84/-62.12 and sampled mean net MAE -55.79/-55.79/-63.54. Net MFE including zero was zero and wins 0/3 throughout.

## December 21 afternoon delayed follow-up

ba08d7ca, six pages from 14:48 UTC to December 22 14:48 exclusive. 4,047 candles including 1,867 new market-minute keys after morning overlap, no conflicting duplicates. Entry ask sweep to close proxy with 20–24 s endpoint displacement, 25 bp each side and 15 or 40 bp exit haircut. SOL 24h missing.

|Horizon|n|Gross bp|Net bp|Stress bp|
|---|---:|---:|---:|---:|
|15m|3|59.41|-5.77|-30.80|
|30m|3|68.34|3.10|-21.95|
|1h|3|44.48|-20.61|-45.59|
|4h|3|25.66|-39.30|-64.24|
|24h|2|-27.70|-92.32|-117.12|

4/14 positive before capacity screening. Only XRP 15m and ETH 30m passed candle capacity, net -23.35 and +23.30 bp, observed gross MFE/MAE +59.98/-0.44 and +88.67/-9.39 respectively. No interpolation. Flags selected all or none, preventing informative within-panel controls.

1f45c63f checked 15 subsequent 60s windows with 254 prints including 158 aggressive sales across 14 windows. Only ETH 30m met 1% sell capacity (79 sales, +10.37 bp net proxy). Post hoc replay 14b25292 reached full coverage only there after 43.879s, gross +75.80, net +10.51, stress -14.55 bp. Reject immediate full liquidity as an assumption. Tiny fractions of other traders' sales cannot establish executable fills.

## REST replication dbc79204 and exploratory decomposition 1c8335c1

23:46:31.304–23:52:10.860 UTC, 176 prints including 49 in the final lookback minute. Entry delays 4.16–6.56 s. At 10/30/60/300 seconds mean gross bp -1.30/-7.31/-10.18/-25.83, net -51.17/-57.15/-60.01/-75.58, stress another 20 bp lower. Zero net wins among three alternatives at each horizon. ETH and SOL met one-minute flow, persistence, acceleration and refill screens together. Depth and spread selected everyone. No qualifying book imbalance, volatility, divergence or full joint signal.

BUY-PRESSURE.md reused five panels. Ten of 15 asset windows qualified. Five-minute net bp in informative batches only, equal batch weights.

|Rule|Selected|Batches|Mean|Eligible|Seed 7|
|---|---:|---:|---:|---:|---:|
|Rising buys|3|2|-49.31|-49.48|-52.06|
|Positive second difference|6|3|-50.83|-50.84|-52.67|
|Persistent buying|4|3|-50.00|-51.02|-54.28|
|Joint|0|0|NA|NA|NA|
|Declining sales without buy growth|1|1|-68.83|-75.58|-88.73|

All horizons and random allocation ranges are in the registry. No support for promoting standalone buy pressure. Joint effect untested. Too few distinct periods for reliable confidence bounds or regime inference. No formal rejections across multiple comparisons. Continue sealed sampling and delayed checks without changing criteria. 66 local unit tests passed, covering software only.
