# December 29 depth result

**Do not promote.** Six prior leaders averaged +4.14% after costs versus
-0.86% for the frozen random control. Removing BANANA changes the simple
mean of the remaining five to -0.64%. One asset explains more than the
entire gain. The two bands moved in opposite directions. This one period
cannot establish a predictive advantage or meaningful statistical confidence.

## Measurement

Entry 09:47:34–09:48:14 UTC, exit 20:46:17–20:46:57 UTC. All 30 new
100-level snapshots were 39,522–39,524 seconds after their individual
entry books. Last-trade ages at ranking ranged from 14.59 to 1,748.50
seconds even though ticker timestamps passed the 120-second check.

|Alternatives|Priced|Net wins|Gross %|Net %|Stress %|
|---|---:|---:|---:|---:|---:|
|Leaders|6/6|3|4.66|4.14|3.94|
|Seed 29|6/6|1|-0.36|-0.86|-1.06|
|Full higher turnover band|15/15|2|-1.12|-1.61|-1.81|
|Full lower turnover band|14/15|3 observed|NA|NA|NA|

Equal-weight hypothetical EUR 250 alternatives. Displayed VWAP includes
spread and depth. Fee assumption 25 bp each side. Stress adds 20 bp round
trip. No actual fills, portfolio return or continuous drawdown estimate.
The higher turnover selections averaged -1.97% net versus -2.71% random.
Lower turnover selections averaged +10.25% versus +1.00% random.

Thirteen markets supported both sides at the best quotes. Another 13
needed multiple ask levels and three more needed multiple bid levels.
With depth, 29 of 30 passed and all six selections passed (two at top
only). QNT had prices off the reported 0.01 tick, including ask level 70
and exit bid level 79. The full-universe mean stays unresolved. A post hoc
check passing just the first ten levels of both books to depth_result.compare
gave QNT -4.27% net. This does not change the registered result.

## Selected paths

Secondary audit 52b2f97e, 2,367 newly fetched complete minute candles.
Observed extrema relative to simulated entry VWAP. All paths have gaps.
These extrema are neither exact MFE/MAE nor executable stop prices.

|Asset|Net %|Observed high %|Observed low %|Missing minutes|
|---|---:|---:|---:|---:|
|NEAR|1.04|4.15|-0.95|178|
|USELESS|-4.50|0.16|-4.49|426|
|SUI|-2.45|0.10|-2.22|274|
|BANANA|28.03|30.77|-1.23|106|
|TRUMP|-0.06|2.04|-1.40|517|
|ALGO|2.80|6.56|-0.43|77|

BANANA first observed open 2.7763 and last close 3.5979 support the
direction of the simulated 2.79938 to 3.60199 move. The rise alone does
not validate continuation. Source registries f94ee5f0 and 4a4fcf37.
Replaying the full comparison reproduced 48395d91 exactly.

## Next pair

REPLICATION.md froze one nonoverlapping repeat. Fresh validated 30-book
entry finished 20:48:31.796 UTC, bbe1f56c. NEAR, PEPE, ONDO, BANANA,
STRK and ALGO selected before outcomes. No exit yet. 77 software tests
passed. No holdout access. Default proxy failed, approved bounded public
calls succeeded. Exit folder 416 KiB, new entry 580 KiB. No verified
continuous hosting or scheduled quota. December 13 was the pilot.
OBSERVATIONS.md links subsequent measurements.
