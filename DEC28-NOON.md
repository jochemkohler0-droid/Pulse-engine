# December 28 midday UTC

## Final delayed sale check

The December 27 morning session (bdff8b7e) added 36 executed trades including nine aggressive sales in 18 one-minute windows from December 27 02:52 through December 28 02:49 UTC. Only two 30m and one 4h exit windows had sales. Mean gross/net bp were +9.84/-55.03 and +32.55/-32.46 respectively. No asset met the original signal trade-count minimum, so no matched contrast.

Registry 5dc176fd verifies fingerprints and recomputes the sale checks for all four DEC27-PLAN.md sessions. Across 72 ETH, SOL and XRP windows, 212 distinct trades included 75 aggressive sales. No trade IDs overlapped across windows. At 1% participation even the best window (XRP 30m, December 23) covered only 21.30% of the required units. None supported the full EUR 250 entry size.

|Minutes|Prices / 12|Positive|Mean gross bp|Mean net bp|Stress bp|
|---|---:|---:|---:|---:|---:|
|5|1|0|3.27|-61.55|-86.43|
|15|6|0|17.26|-47.66|-72.57|
|30|7|3|47.11|-17.99|-42.99|
|60|5|0|30.12|-34.88|-59.83|
|240|6|2|49.10|-16.02|-41.02|
|1440|3|3|230.59|164.30|138.85|

Observed sale VWAP versus entry ask sweep with 25 bp fees each side and 15 or 40 bp extra exit haircut. Across the 28 windows with prices, eight positive, average gross +56.20 bp and net -8.97 bp. The 44 absent prices remain unresolved. This conditional mean cannot estimate realizable expectancy. Reject treating the three positive day proxies as evidence of viability. A low sale count does not establish that displayed bids were absent. Four sessions cannot establish independent significance.

## Collection

December 13 was the pilot. OBSERVATIONS.md links later samples. Default proxy unavailable. Approved public time preflight succeeded. Free space before collection 7.4 GB. Raw data local. Continuous hosting and free scheduled capacity remain unverified. No holdout or trading access.

## New session

Attempt 29/30 recorded. Nine BTC, LINK and exploratory ICNT books from 11:46:13.425 through 11:48:14.864 UTC with 23 distinct executed IDs in six receipt-minute windows. No interim performance inspection. ENDPOINT-NOTES.md records supplemental reporting choices before the last attempt.

Separate stream ff9edfe7 from 11:46:13.456 through 11:48:38.428 UTC. Three public anchors, 3,996 updates without nonce gaps and 71 trades, 1,395,454 bytes. Median receipt lag about 57 ms includes clock error. EUR 250 simulated sweeps delayed 250 ms used entry states aged 62–147 ms. Gross includes spread and displayed depth, net adds 25 bp per side.

|Seconds|Mean gross bp|Mean net bp|Mean net MAE bp|
|---|---:|---:|---:|
|10|-1.36|-51.23|-52.81|
|30|-3.19|-53.05|-53.30|
|60|-6.60|-56.44|-56.93|

Zero net wins among three alternatives at each horizon. Net MFE including zero was zero. Signal minute buy/sell EUR were ETH 12262/7682, SOL 208/1904 and XRP 380/59135. ETH showed EUR 698 of linked ask additions, insufficient to establish absorption. SOL had only four prints. No strong executed buying or displayed bid imbalance under 07e8cace, hence no matched contrast or statistical rejection. One shared session. 72 local tests passed.
