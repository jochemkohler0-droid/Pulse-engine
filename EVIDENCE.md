# Foundation evidence, 2026-12-13 UTC

Inspected [original run](https://github.com/jochemkohler0-droid/Pulse-engine/actions/runs/49082708027)
and job 150981122141. Success, 421 trading EUR pairs. BTC 1440 rows and
10 discontinuities, ETH 1267 and 177, ICNT 1440 and 681. The ICNT window
started Dec 10 14:06 and ended Dec 13 07:36. Counts are not fixed-day
coverage. The final minute was still open at log time.

Local Python 3.12.14, 19 offline unittest cases passed. Public probe succeeded
with network access. The restricted sandbox blocks fresh HTTP requests.
All six checkpoints replayed offline. No performance experiments or test
partition reads. No remote Actions dispatch.

| Window UTC [05:00,06:00) | BTC | ETH | ICNT |
|---|---:|---:|---:|
| 2026-09-14 | 60 | 57 | 11 |
| 2026-12-12 | 57 | 46 | 20 |

421 active EUR markets. 251 observed of 360 possible minutes, 109 unknown.
This establishes sample availability only. Six JSON pages totaled 18,961
bytes. Current public BTC book depth=1 returned bid, ask, nonce and timestamp.
One BTC trade returned id, millisecond time, amount, price and sell side.
Historical trade retention, historical depth, delisted coverage and archived
news have not been established.

## Official sources checked

- [Candles](https://docs.bitvavo.com/docs/rest-api/get-candlestick-data/)
  newest first, weight 1, limit 1440, aligned boundaries, no candle without trades.
- [Trades](https://docs.bitvavo.com/docs/rest-api/get-trades/) side identifies taker.
- [Markets](https://api.bitvavo.com/v2/markets) includes tickSize, quantityDecimals,
  minima and feeCategory. All three samples were category A.
- [Fees](https://bitvavo.com/en/fees) rolling 30-day category A EUR zero-volume
  tier maker 0.15%, taker 0.25%. Recheck before runs. No historical tier claim.
- [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
  lists 500 MB artifact storage for Free. Remaining account allowance unknown.
  Use only confirmed free usage. One manual Linux job capped at five minutes,
  no artifact or cache uploads.

## Planning estimates

421 x 90 x 1440 = 54,561,600 minute slots. At two pages/day per market,
75,780 requests need at least 21.05 hours at one per second before latency,
errors or retries. Dense JSON could approach 4 GB at sampled bytes per row.
Do not run the in-memory grid at that scale. Stream partitions, benchmark
compression, checkpoint duration and memory before scaling. No mass download.

Next development-only pilot, subject to available local disk and free compute,
three symbols over one fixed earlier UTC day, six page requests, at most 4320
rows. Audit coverage, eligible contiguous windows and market metadata before
strategy selection. For later realtime observation an existing always-on host
with disk, clock sync, watchdog and rotated logs could have zero incremental
hosting fees excluding power. Measure feed bytes and uptime before pricing
storage or hosting. Nothing deployed.

Pending work includes archived rules and universe, verified trade ingestion,
book replay, news timestamps, matched controls, parameter stability and regime
reports, calibrated execution, staged profit taking, volatility and momentum
exits, independent cluster counting and statistical review. The experiment
registry is local until committed. No paper or live engine.
