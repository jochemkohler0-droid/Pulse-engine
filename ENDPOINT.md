# Fixed 30-attempt development endpoint, December 28 2026

**Reject promotion of the one-minute strong-buy rule.** The 35 strong EUR 250 observations averaged -1.63 bp gross, -51.50 bp net and -71.50 bp stressed. Two were positive (5.7%), both exploratory ICNT. Equal-size gross profits divided by absolute losses after costs gave 0.038 versus the 1.5 target. BTC had 21 strong rows, LINK six and ICNT eight. These overlapping simulations do not constitute a portfolio or 35 independent trials.

## Frozen comparison

December 13 09:00 through December 28 22:48 UTC. The 29 earlier local records matched GitHub before opening results, checked after the last collector started. All raw fingerprints matched and all 29 accepted attempts replayed exactly. Attempt 23 failed before the markets response and remains counted. See ENDPOINT.txt and registry 90d1cbfb for primary output, manifest, independent contrast reconstruction and all cell counts. Keep this series closed.

Only three of 12 market by six-hour UTC cells had both strong and neutral rows (BTC 00 and 12 UTC, LINK 12 UTC). The equal-cell difference was **-0.87 bp** across 13 contributing attempts on ten dates. Leaving out one entry date at a time gave -1.72 to +1.06 bp. The simultaneous comparison gave +26.81 bp with only two matched rounds from two attempts on two dates. Omitting a date gave -4.30 to +57.92 bp. Neither comparison vanished entirely in any of 13 omissions. Sign reversals and sparse matches preclude reliable inference. No ICNT stratum matched.

Unmatched and sparse observations remain included. Across 174 positions there were 35 strong, four neutral (mean -51.74 bp), 41 other and 94 insufficient. Mean net across all positions was -58.19 bp against cash at zero. This difference from the strong subset is confounded by asset mix and coverage. No new cutoff search.

## Execution and dependence

Mean bp, same 174 opportunities at every size. All displayed book sweeps complete. Gross includes spread and depth, net applies assumed 25 bp each side, stress adds 20 bp round trip. Static is immediate round trip at entry. No actual fills, queue guarantees or continuous excursion data.

|EUR|Gross|Net|Static net|Stress|Net wins|
|---|---:|---:|---:|---:|---:|
|50|-7.67|-57.51|-59.51|-77.51|3|
|250|-8.36|-58.19|-60.04|-78.19|3|
|500|-8.98|-58.82|-60.49|-78.82|2|
|1000|-10.59|-60.41|-61.79|-80.41|2|

Mean spread 8.97 bp. BTC, LINK and ICNT averaged 0.26, 3.41 and 23.23 bp respectively. Paired adjacent EUR 250 net correlations across 29 sessions were -0.203, -0.069 and +0.048. Adjacent rounds share quotes and assets share time. There are at most 29 accepted session clusters, far below 500 independent trades. Reception lag min/median/max 51/61/203 ms combines transport and clock offsets. Holding intervals 55.49/58.98/60.97 s. No defensible compounded return, drawdown or causal claim.

## New measurements

Attempt 30 added nine BTC/LINK/ICNT books 22:46:09.643–22:48:10.774 UTC and 45 distinct trades in six receipt-minute windows. Separate session 9de7ee19 added three anchors, 3,798 consecutive updates and 22 trades across ETH/SOL/XRP 22:46:09.099–22:48:34.024, 1,263,262 bytes. Median receipt delay about 66 ms, simulated entry delay 250 ms and state ages 82–460 ms. Only XRP qualified on executed activity (EUR 4018 bought, 117 sold). EUR 2343 of linked displayed additions cannot establish absorption. No strong displayed imbalance or matched control (0e6708f2).

At 10/30/60 seconds mean gross bp -2.29/-3.43/-0.06, net -52.15/-53.29/-49.93, sampled net MAE -52.54/-54.53/-54.71. Net MFE including zero and wins were zero at each horizon. One session, no inference.

## Next development experiment

BREADTH.md fixed a slower cross-sectional comparison before sampling. Three public requests, 427 markets, 426 tickers (AF-EUR missing), 427 books, about 412 KiB local storage. 162 eligible. Frozen 30 names and six selections in 14a831c0, capture 14b32ab1. The lower band's random draw equals the selected set. Preserve this limitation. Book responses lack exchange timestamps, so use receipt times and treat prices as indicative. No forward outcome yet.

December 13 was the pilot report. OBSERVATIONS.md indexes subsequent work. Default proxy failed, approved public preflight succeeded. Bounded public sessions work without continuous infrastructure. No verified free Actions allowance. No holdout, promotion, paid services or real orders.
