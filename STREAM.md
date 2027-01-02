# Synchronized transport check

Repeat EXTENSION.md once in the next UTC band with the same thresholds.
Keep the December 21 morning and afternoon panels separate. Do not inspect
the extended candle paths before 24 hours. No tuning or independent tests.

Separately subscribe to ETH, SOL and XRP trades and book updates. Anchor
each market with a public 100-level REST book after subscription. Reject
nonce gaps or loss of known best levels. Bound by 145 seconds and 6 MB.
Use the 60 seconds preceding a fixed decision 75 seconds after subscription
acknowledgement. Count distinct executed buys and sells and displayed
increases and decreases in ask quantity within 10 bp of each prior best ask.
Report added EUR at the same price following a buy print within one second
as a replenishment proxy only. The data cannot identify order owners.
Compare net and gross EUR 250 book sweeps with 250 ms decision delay at
10, 30 and 60 seconds. Use last received state, reject marks older than
two seconds, and include all available intermediate marks for excursions.
This transport diagnostic overlaps the afternoon REST panel and adds no
independent time cluster. Preserve failures. No additional scheduled job.

## Delayed follow-up rule

Only after each entire panel has aged 24 hours plus two minutes, request
the 1440 complete minutes starting at the first whole UTC minute following
each entry. For each of 15, 30, 60, 240, 1440 minutes use the last observed
trade close of the specified endpoint minute only. No interpolation. Show
time displacement and missing paths. Compare with actual entry ask sweep
VWAP. Apply 25 bp per side plus a proxy 15 bp exit haircut and separately
40 bp. Flag whether 1% of exit bar volume covers the units. This is price
sensitivity only. No claim of executable historical sale or exact timing.
Keep the two panels and all horizons, include matched-count random controls
from the same eligible panel. No selection. Do not use any cohort inputs.
