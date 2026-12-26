# December 22 noon observations and delayed checks

All times UTC. December 13 identifies the original pilot page. The subsequent
captures are stored on the development branch in cohort and registry.
Attempt 21 added nine books between 12:46:35.335 and 12:48:36.425 with
237 distinct executed trades in six preceding minute windows. No interim
comparison of cohort outcomes. ICNT remains exploratory.

## Completed 24-hour panel

The December 21 morning ETH, SOL and XRP entries are now mature. Six
pages returned 4064 of 4320 minute candles over December 21 03:48 through
December 22 03:48 exclusive (1357 ETH, 1389 SOL, 1318 XRP). All 15 exit
minute closes were observed. Displacement from target to end of the
endpoint minute ranged from 32.24 to 34.84 seconds. Bars are price
benchmarks. No historical bid quotes were imputed.

Mean basis points from the recorded EUR 250 entry ask sweep to the
endpoint close, including two 25 bp fees and 15 or 40 bp proxy exit
friction for the two net columns. Three alternative assets per row.

| Horizon | Gross | Net proxy | Stressed | Positive proxy |
|---|---:|---:|---:|---:|
| 15 minutes |6.59|−58.26|−83.15|0/3|
| 30 minutes |7.21|−57.63|−82.53|0/3|
| 1 hour |38.08|−26.97|−51.94|0/3|
| 4 hours |56.01|−9.15|−34.17|1/3|
| 24 hours |−100.85|−164.99|−189.62|0/3|

None passed the 1% endpoint volume check. No capacity-supported expectancy
or win rate can be calculated. Only SOL and XRP had complete 15-minute
paths. Their gross MFE/MAE in bp were +16.85/−1.99 and +4.30/−11.99.
All longer paths had gaps. The missing minutes cannot be presumed inactive.

The primary one-minute flow screen had zero eligible entries in that
panel. Five-minute acceleration selected ETH. Its four-hour net proxy
was +53.69 bp versus −62.10 for the seeded SOL control. At 24 hours ETH
was −57.46 bp. Strong buying, persistence and divergence selected XRP,
at −19.05 and −204.18 bp respectively. No joint book/flow selection.
These exploratory comparisons share one timestamp. No recalibration.
See registry/43ccf5db11e380975aea7f994e8dd42cdc85a5680c3988a273e5f2f67a894955.

Separately, 15 exact one-minute public tape queries after targets yielded
75 executions including 27 aggressive sells. Six windows had observed
sells and all six sell VWAP proxies were negative after costs. None of
the 15 windows passed the 1% sell volume check. The ETH four-hour window
had no observed aggressive sale. Absence of such prints cannot establish
that bids were unavailable. Reject interpreting the ETH gain as an
executable result. The tape overlaps the candle observations.
See registry/144206eff20b827d6f439a8fef43dc9d1a320c06fb6c99311ab131870f21a3e9.

## New synchronized stream

Three reference books anchored 4114 distinct order book updates and 58
trade IDs from 12:46:49.482 through 12:49:14.445. No detected sequence
gaps. Median receipt lag 78–79 ms includes clock error. The latest known
book was 126–149 ms old after a simulated 250 ms decision delay.

| Asset | Signal trades | Buy EUR | Sell EUR | Linked ask additions EUR | 60 s net bp |
|---|---:|---:|---:|---:|---:|
| ETH |5|186.99|4845.66|6624.52|−49.00|
| SOL |12|10027.28|199.62|216.27|−51.62|
| XRP |5|19.95|2958.59|270.29|−52.57|

Ask additions within one second at a buy price measure displayed updates,
which can include repeated quotes. They cannot identify executed absorption.
SOL's strong buying did not beat ETH's sell-dominated window at 60 seconds.

| Exit | Mean gross bp | Mean net bp | Mean sampled net MAE bp |
|---|---:|---:|---:|
| 10 seconds |3.73|−46.17|−52.86|
| 30 seconds |−0.27|−50.15|−52.86|
| 60 seconds |−1.19|−51.06|−54.51|

Net MFE including zero was zero and 0/3 net outcomes were positive at
each horizon. Displayed sweeps include crossing and walking the book.
Cancellations and own impact can worsen outcomes. See stream-dec22-noon.json
and registry/9d3f5489fbcd5f2500b9ea15edeb355af668a4c8820806e419aa201310c0c1c8.

## Separate public REST replication

21 snapshot books from 12:46:43.763 to 12:52:25.433, with 197 observed
trades across five-minute windows including 29 in the last minute. These
can overlap stream observations. Entry delay 4.06–7.75 seconds. Low
trade-return volatility and narrow spreads across the three markets.

| Exit | Mean gross bp | Mean net bp | Stressed net bp | Mean MAE bp |
|---|---:|---:|---:|---:|
| 10 seconds |−0.73|−50.60|−70.60|−50.97|
| 30 seconds |0.09|−49.78|−69.78|−52.21|
| 1 minute |4.45|−45.45|−65.45|−52.21|
| 5 minutes |1.06|−48.82|−68.82|−52.95|

Zero positive net outcomes per three at each horizon. Sampled MFE including
zero was zero. Net includes two 25 bp fees with stressed results subtracting
another 10 bp per side. SOL alone met both bid pressure and strong
one-minute executed buy pressure. Its −53.22 bp at five minutes also
matched the seeded random selection. ETH reached −39.33 and XRP −53.89 bp.
The acceleration plus strong flow and rising price screen selected none.
See registry/e41829a4a0837291c255707b5a57173b455e156e3330a5a35b6f805ba1d3d6e8.

## Four-batch comparison

The four unsealed development batches generated at most two informative
time clusters per common screen at five minutes. For one-minute turnover,
the selected mean was −35.89 bp versus −38.20 unconditional within those
clusters and −39.80 for the seeded control. Equal-count random subsets
spanned −43.17 to −31.62 bp. Persistent buying averaged −38.57 bp.
Five-minute signed-flow acceleration returned −37.24 bp against −35.51
seeded. The five-minute displayed refill proxy averaged −44.36 bp against
−49.80 seeded. All remain negative. Depth, spread and volatility screens
gave no within-batch contrast. Only one informative joint case. No
well-supported significance test, confidence interval, profit factor or
regime extrapolation. Reject promotion and avoid picking the best screen.
This is descriptive development work with no holdout evaluation.
See registry/3e1bb92cc907038988f6ecdb5d580b62ef892785e65888c30ef2a74fd6653858.

## Next checks

Local space was 7.4 GB free before capture. The short stream used 1859158
bytes and the extension 519555 bytes. Public bounded sessions and offline
replay work. Continuous observation still requires an available host.
No scheduled collector, paid service or trading adapter added. The 64
offline tests verify software only. Follow the remaining panels after
maturity and preserve every failed exit. Do not adjust rules or unlock
validation on this evidence.
