# December 30 UTC momentum replication

**Continue development only.** Five of six leaders gained after costs.
BANANA contributed 67.7% of the sum of net returns. Without it the
other five averaged +4.13%, compared with -0.64% on the previous pair.
This sample covers one broad rally. The two periods share assets and
overlapping 24-hour signals. Neither is an independent holdout.

## Public depth observations

Verified frozen entry bbe1f56c and all source hashes. Thirty new public
100-level exit snapshots and current rules (fa24963d, 416 KiB) from
07:46:05 to 07:46:45 on December 30. Entries December 29 20:47:53 to
20:48:32. Individual exchange intervals 39,492–39,494 seconds. Results
07e60014 reproduced exactly. Best quotes alone supported 17 markets.
Nine required additional ask levels and three more needed extra bid
levels. QNT failed the tick check. All six leaders were priced, three
at top only. Missing QNT leaves the lower band and full mean unresolved.

|Group|Priced|Net wins|Gross %|Net %|Stress %|
|---|---:|---:|---:|---:|---:|
|Leaders|6/6|5|11.22|10.67|10.47|
|Seed 29|6/6|5|3.02|2.51|2.31|
|Higher turnover universe|15/15|12|0.96|0.46|0.26|
|Lower turnover universe|14/15|11 observed|NA|NA|NA|

Leaders versus control net by band were +2.15% versus +1.51% and
+19.19% versus +3.50%. PEPE and STRK were also controls. BTC +0.97%,
cash zero. EUR 250 alternatives with displayed VWAP, 25 bp fees per
side and 20 bp additional stress. Six simultaneous positions would
require EUR 1,500. This is not a EUR 1,000 portfolio return. No actual
execution or latency guarantee. Quotes were collected sequentially.

## Concentration and conditional comparisons

|Leader|Net %|Trade age at ranking (s)|Observed high %|Observed low %|Missing min|
|---|---:|---:|---:|---:|---:|
|NEAR|4.50|80.5|5.18|-1.57|203|
|PEPE|2.45|302.5|2.94|-0.24|389|
|ONDO|-0.50|36.7|2.46|-1.75|179|
|BANANA|43.34|5.2|90.62|-15.20|133|
|STRK|9.62|91.1|12.43|-2.31|328|
|ALGO|4.59|39.7|6.84|-1.23|276|

Secondary audit aebf8f4a retrieved 2,436 completed minute candles. The
interior high and low relative to entry VWAP are incomplete observations.
Neither exact MFE/MAE nor drawdown or realizable exits can be inferred.

Post hoc diagnostic e6f92f5c enumerated matched-size subsets among the
29 priced assets. 381 of 165,620 allocations met or exceeded the leader
mean. Removing BANANA from both pools gave 381 of 35,490 and an allocation
mean of +1.04%. These fractions describe relative rank within this rally.
They are not corrected significance estimates. Missing QNT, selection
effects and multiple prior screens preclude a population inference.
No promotion, threshold changes or locked access.

## Next bounded study

FOUR-SLOT.md freezes three new periods under shared EUR 1,000 cash.
First entry 131d7615 completed December 30 07:48:10.816 UTC. All 30
additional books validated (580 KiB). NEAR, PEPE, BANANA and STRK frozen.
No forward outcome yet. Default proxy unavailable, approved bounded
public calls succeeded. 7.4 GB free. No verified free continuous service.
December 13 was a static pilot. OBSERVATIONS.md indexes later captures.
Raw pages stay local. 79 software tests passed.
