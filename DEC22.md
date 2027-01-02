# December 22 early UTC replication and exit audit

## Collection

The December 13 page is a pilot snapshot. Later data are on the unmerged
research branch under cohort and registry. See also OBSERVATIONS.md and
DEC21-PM.md. The original cohort remains blinded. Attempt 20 added nine
books from 01:46:38.487 to 01:48:39.804 UTC on December 22 and 38 distinct
executions inside the six prior-minute windows. ICNT is exploratory only.

## Public stream, 01:46:54–01:49:19 UTC

Three fresh REST snapshots anchored a 145-second WebSocket diagnostic.
4155 distinct updates and 70 trade IDs arrived. No observed sequence gaps.
Median receipt lag was approximately 80 ms, including clock effects. Entry
states were 115–215 ms old after a simulated 250 ms decision delay. A
EUR 250 alternative was swept through displayed depth in each market.
Reported gross includes bid/ask crossing and walking the visible book.
Net applies the assumed initial category A 25 bp taker fee on each side.
No private orders or firm fills. The 60 seconds before the decision showed
divergent executed pressure across the three assets.

| Asset | Executions | Taker buy EUR | Taker sell EUR | Linked ask additions EUR | 60 s net bp |
|---|---:|---:|---:|---:|---:|
| ETH |4|291.21|0|1137.06|−23.830|
| SOL |26|21.33|57417.93|380.27|−39.543|
| XRP |15|17065.71|112.31|2447.95|−40.068|

Linked additions are displayed increases near the touch within one second
of a same-price buy. Quotes can be canceled or reposted. The proxy does
not establish absorption, executable size or trader identity. XRP had
strong buying but a slightly worse outcome than sell-dominated SOL.

| Exit | Gross bp | Net expectancy bp | Mean sampled MAE bp |
|---|---:|---:|---:|
| 10 s |−0.67|−50.54|−52.33|
| 30 s |3.34|−46.55|−52.86|
| 60 s |15.47|−34.48|−52.86|

Zero net wins among three assets per horizon. Sampled MFE including zero
was zero. This shares time with the REST comparison. No independent
replication count from multiple holding times. See stream-dec22.json and
registry/003b4f009ea309626fe52a35ae5a80204c82f53c36ceba6d760bc2ab6bfc2af1.

## Longer paths on the original pilot

The December 21 panels were approximately 22 and 11 hours old at launch.
They remain deferred under the 24-hour rule. Instead, six new public
pages yielded 3308 observed minute candles out of 4320 from December 13
08:22 to December 14 08:22 UTC (exclusive). BTC 1437, LINK 890, ICNT 981.
Only the first pilot round was used. All price proxies use its displayed
entry VWAP and the specified subsequent minute close, two taker fees and
15 bp assumed exit friction. Minute boundaries displace targets by less
than one minute. No inferred executable historical quotes.

| Holding | BTC gross / net bp | LINK gross / net bp | ICNT gross / net bp |
|---|---:|---:|---:|
| 15 min |−0.89 / −65.68|missing|15.71 / −49.19|
| 30 min |−11.12 / −75.85|missing|−14.57 / −79.28|
| 1 h |−36.49 / −101.05|−17.04 / −81.73|50.22 / −14.90|
| 4 h |−159.96 / −223.73|−83.38 / −147.64|879.17 / 808.67|
| 24 h |−236.27 / −299.54|missing|missing|

Only BTC at four hours passed the 1% exit candle capacity screen. Its
40 bp exit stress was −248.20 bp, with observed gross MFE +5.34 bp and
MAE −190.44 bp on the complete path. The tempting ICNT four-hour price
move had 14 missing path minutes and failed capacity. The strong flow
screen picked only ICNT. Seed 7 also drew ICNT, so no informative control
contrast. LINK lacked sufficient prior trades. See
registry/a159a895ec7add9252ede3c0a26def6c1bc57fd7afba6c76de7ec299fe45d1de.

### Post hoc tape check

Fifteen additional historical 60-second windows starting just after each
target yielded 122 executions. No window passed the stricter 1% sell-side
volume screen. BTC at four hours contained 20 trades but no observed taker
sell. ICNT at four hours showed five trades, including just one aggressive
sale of 346.18883 units at EUR 0.30871, about EUR 107. The sell VWAP
proxy of +800.63 bp cannot be treated as an attainable gain. This test
cannot exclude resting liquidity or prove exit impossibility. Reject using
the observed gain as trading evidence. Do not count missing outcomes as
zero returns or optimize on this example. See EXIT-AUDIT.md and
registry/753c4a9657924f0843a824645c45ad095d1e56d5c49dfd87ed987233daee24f3.

## Separate REST panel

21 books from 01:46:47.925 to 01:52:27.888 and 121 distinct trades in
the five-minute lookbacks including 49 in the last minute. Do not sum
stream and REST counts as independent evidence. Entry delay 4.02–6.56 s.
Low measured volatility, tight spread and strong one-minute taker buying
across all three assets. Mean per EUR 250 alternative in basis points.

| Duration | Gross | Net | Extra 10 bp per side |
|---|---:|---:|---:|
| 10 s |1.52|−48.36|−68.36|
| 30 s |9.61|−40.31|−60.31|
| 1 min |11.25|−38.68|−58.68|
| 5 min |22.41|−27.58|−47.58|

At each horizon 0/3 net wins, sampled mean MFE zero and MAE −50.36 bp.
The five-minute net outcome for persistent buying was −23.91 bp on two
assets versus −26.37 bp randomized and −27.58 bp unconditional. High
turnover selected two at −32.45 bp. Depth, spread and aggressive buying
selected all in the primary window. Five-minute acceleration equaled its
randomized control at −26.37 bp. Neither joint rule triggered. No high
bid imbalance, high volatility, divergence or refill selection. Reject
promotion of short-duration buying alone. The two-asset difference has
no reliable uncertainty bound. One shared time cluster cannot support
significance tests, walk-forward selection or inference across regimes.
See registry/04abd5146b11b021782d4e2b1554bc59ba5bd02c335469f76e807812c6b77dc0.

## Operations

7.4 GB free before collection. About 3.54 MB total raw capture and follow-up
storage. Public WebSocket and REST access worked with bounded requests.
No persistent host between runs. No paid service or new schedule. The
61 passing offline tests concern software only. Keep the holdout sealed.
Next follow the original delayed windows once mature, retaining unavailable
exits and matched controls. No paper or live promotion.
