# December 26 UTC recovery and delayed evidence

December 13 was a static pilot. Later sessions are indexed in OBSERVATIONS.md. The executor became available again. The default proxy failed before reaching Bitvavo. Approved public network access returned exchange time before sampling. No persistent host, scheduled jobs or verified Actions allowance. Free bounded sessions work when the executor is available. Retrospective trades and candles cannot reconstruct unseen books. Raw captures remain local. About 7.4 GB free before sampling.

## Final December 22 panel, 1797983188473088770

Registry 7adc57f7. Six pages for December 22 23:48 through December 23 23:48 exclusive. 4,087 observed candles, 1,910 new market-minute keys after earlier overlap (ETH 639, SOL 641, XRP 630), no conflicting duplicates. New coverage begins December 23 12:48. Missing counts 72, 52 and 109 respectively. No full-day excursions inferred over gaps.

EUR 250 entry book sweep to endpoint close displaced 49–52 seconds. Fees 25 bp each side plus exit haircut of 15 or 40 bp. Equal asset means in bp. Each row has three alternatives, no positive outcomes.

|Horizon|Gross|Net|Stress|Candle capacity passes|
|---|---:|---:|---:|---:|
|15m|-25.37|-90.01|-114.82|2|
|30m|-61.23|-125.63|-150.35|0|
|1h|-130.01|-193.96|-218.52|0|
|4h|-240.67|-303.91|-328.19|0|
|24h|-131.85|-195.79|-220.34|0|

One-minute aggressive buying selected ETH and SOL. Seed 7 selected the same pair. Their average 24h net was -246.02 bp versus -195.79 unconditional. No distinct randomized contrast. The book and flow conjunction had no entries. Only ETH and XRP passed the candle screen at 15m. ETH gross MFE/MAE +5.26/-34.87 bp. XRP lacked one minute.

Registry c60f7997 checked 15 subsequent 60s windows with 98 trades including 40 sales. Four windows had no observed sales. None supported the position at 1% participation. Replaying pulse.volume_time.audit on this panel and its exit folder also gave zero complete quantities (a688a734). No inference of fills from quoted prices.

Adding this panel to the four in registry/dec24-delayed-check gives 14 observed day closes, one missing. Mean gross +75.56 bp, net +10.27 bp, stress -14.80 bp. Six positive, zero day candle capacity passes. The previous +66.47 bp net mean was unstable. Reject interpreting the positive average as a robust executable advantage. Overlapping days and shared assets preclude a credible independent confidence interval. No threshold changes or holdout use.

## New December 26 observations

Attempt 24/30 recorded, nine BTC/LINK/ICNT books 04:46:16.163–04:48:17.319 UTC, 27 distinct trade IDs across six one-minute receipt windows. No interim cohort analysis. ICNT exploratory only.

Separate stream 94412738, 04:46:16.250–04:48:41.213 UTC. Three anchors and 3,894 distinct book updates with no nonce gaps, 34 executed trade IDs, 1,447,169 bytes. Median receipt lag about 58 ms includes clock differences. Entry delay 250 ms and state ages 65–139 ms. Signal minute aggressive buys/sells EUR and displayed ask additions linked to buys within one second were ETH 496/499 and 3601, SOL 893/0 and 1570, XRP 9986/0 and 935. Only 3, 3 and 5 prints. Displayed additions cannot establish absorption or sale capacity.

|Seconds|Mean gross bp|Mean net bp|Mean net MAE bp|
|---|---:|---:|---:|
|10|-1.79|-51.66|-52.26|
|30|-0.59|-50.46|-54.28|
|60|-9.04|-58.87|-64.95|

Displayed EUR 250 sweeps include spread and book walk, then 25 bp each side. No net wins out of three at each horizon. Sampled net MFE including zero was zero. One thin shared window, no reliable randomized comparison or regime inference. No claim of fills or longer quote paths. Continue sealed sampling. 66 local software tests passed and the four-panel Node replay reproduced its registry output exactly.
