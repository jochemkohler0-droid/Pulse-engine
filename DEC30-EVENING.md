# Four-slot development period 1 of 3

December 30 UTC. The exit leg added 30 exchange-timestamped public depth
snapshots and a market rules response between 18:46:18 and 18:46:59
(book timestamps). Entries were at 07:47:31–07:48:11, with individual
holds of 39,527–39,528 seconds. No other pair was started this run.

The entry result 131d7615 was verified before collection. Exit 03ae6271,
reference evaluation cc2e675f and four-slot ledger f5f14c4e are registered.
The six-name reference groups are not the funded simulation. The ledger
uses only the first two frozen selections in each band. No parameter
changes. The fixed endpoint remains after period three.

## Coverage and accounting

Best quotes covered 13 of 30 alternatives. Thirteen required more ask
depth and three more needed additional bid depth. The retained tick
check rejected QNT, leaving the lower full-band mean unresolved.
All eight allocations across the two separate simulations had displayed
coverage. PEPE and STRK occur in both. Snapshots cannot guarantee fills.
All 29 complete position cash changes reconciled to direct order book
walks within EUR 1e-18. Unspent cash after quantity rounding was about
EUR 0.000001 for leaders and EUR 0.000175 for controls.

|EUR on 1000 starting cash|Gross change|Net change|Stress change|Net wins|
|---|---:|---:|---:|---:|
|Leaders|4.51|-0.49|-2.49|2/4|
|Seed 29|27.26|22.20|20.20|1/4|
|Cash|0|0|0|NA|

Gross includes walking displayed depth. Simulated fees of 25 bp each
side consumed EUR 5.00 for leaders. Stress subtracts 20 bp on deployed
cash. Net returns were -0.049% versus +2.220% for the control. Net EUR
contributions were NEAR +7.81, PEPE -2.29, BANANA -39.45 and STRK +33.44.
BTC lost EUR 1.86 on its EUR 250 slot. The higher band averaged -4.30
EUR per slot. No reinvestment, imputation, intraperiod excursion or
drawdown inference. This is a single shared period with overlapping
controls. No meaningful confidence interval, hypothesis rejection or
promotion. Leave-out comparisons remain for the planned endpoint.

81 software tests passed. The default network proxy was unavailable.
Approved public preflight and bounded retrieval succeeded. Exit pages
used 420 KiB locally. Raw books remain local. The December 13 pilot is
static, with later observations linked in OBSERVATIONS.md. Continuous
hosting and free Actions quota remain unverified. No locked test access.
