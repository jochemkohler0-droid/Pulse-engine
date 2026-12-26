# Afternoon observation audit, 21 December 2026 UTC

The 13 December date identifies the original pilot. See OBSERVATIONS.md
for the morning extension and diagnosis of intermittent sampling.
Cohort attempt 19 added nine books from 14:46:46.853 to 14:48:48.416
and six public trade responses containing 328 distinct market/trade IDs
in the preceding minute windows. No interim outcome analysis.

## Synchronized stream

A separate 145-second public subscription on ETH, SOL and XRP received
4261 distinct market/nonce updates and 137 executed trade IDs from
14:47:38.886 to 14:50:03.774. Three initial REST books anchored replay.
No observed sequence gaps. Median receipt lag around 68 ms includes clock
error. Simulated entry used the latest available book 250 ms after a
fixed decision. Entry state ages were 89–123 ms. Actual submission latency
and subsequent quote survival are unknown.

| Market | Trades in signal minute | Executed buy EUR | Executed sell EUR | Same-price ask additions EUR |
|---|---:|---:|---:|---:|
| ETH |46|25101.82|9748.72|24240.48|
| SOL |15|1350.34|8126.54|8363.19|
| XRP |14|2496.17|13642.60|1613.19|

The last column counts displayed size increases near the touch within
one second of a buy at that price. It can count repeated updates and
unrelated additions. The feed cannot establish hidden liquidity, causality
or whether cancellations explain size declines. Sell-dominated SOL and XRP
both outperformed ETH at 30 seconds in this one interval.

| Duration | Mean gross bp | Mean net bp | Mean sampled net MAE bp |
|---|---:|---:|---:|
| 10 seconds |−5.23|−55.08|−56.45|
| 30 seconds |+2.44|−47.45|−59.14|
| 60 seconds |−5.92|−55.76|−59.45|

No net wins at any horizon. Mean net MFE including zero was zero.
EUR 250 per alternative. Swept displayed prices include spread and book
impact. Category A initial taker fee assumption 25 bp per side. No other
fill guarantee. These observations overlap in time with the separate REST
panel. Do not pool them as independent. See stream-audit.json and
registry/df5e51b94b44b498050c2f16f376d69665286b6933aa930c7de888bece355920.

## Capacity and follow-up

About 7.5 GB free before collection. The stream took 2426528 bytes.
The public WebSocket is viable in bounded sessions. No persistent process
is available between research runs, no external host was provisioned and
free Actions balance remains unknown. Gaps cannot be backfilled with
snapshots. No spending, new schedule, orders or holdout access.

The two December 21 panels remain too young for the 24-hour comparison.
Apply the delayed rule in STREAM.md once each matures. Limit each to six
public candle pages. Keep original captures immutable. Price-only results
will not establish realizable exits.

## Afternoon REST replication

21 separate time-stamped books between 14:46:58.885 and 14:52:40.098.
Three trade responses yielded 394 distinct trades in five-minute windows,
including 44 in the final minute. These counts must not be added to the
stream counts because the feeds can overlap. All three assets met primary
coverage. Entry delays were 4.27–6.54 seconds. The panel used 519648 bytes.

| Horizon | Mean gross bp | Mean net bp | Stressed net bp |
|---|---:|---:|---:|
| 10 s |5.21|−44.69|−64.69|
| 30 s |3.20|−46.69|−66.69|
| 1 min |7.42|−42.49|−62.49|
| 5 min |26.63|−23.38|−43.38|

Three assets per horizon, zero wins after fees. Sampled net MFE 0 and
mean sampled net MAE −50.03 bp. Five-minute net returns for ETH, SOL and
XRP were −25.32, −25.16 and −19.66 bp. Both lookbacks selected all three
on depth, turnover and spread. Only the five-minute lookback selected
all three on signed-flow acceleration and divergence. Other flags including
joint order book and trade pressure selected none. Same-count randomized
controls equal unconditional returns when all are selected. No signal
discriminated among these three assets. Reject short-horizon promotion.
No inference about the untriggered joint hypothesis. One shared afternoon
cluster in a low realized volatility screen gives no reliable confidence
interval. All contrasts appear in registry/c37956c70c9a060a02241a2ff06cda3afe0c94809629e7e7b8dde838a3dd2341.

59 offline tests passed. These check implementation only.
