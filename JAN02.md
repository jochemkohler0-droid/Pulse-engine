# FOUR-SLOT development endpoint — 2027-01-02 UTC

Retire the frozen 24h leader ranking from promotion. It lost money
before fees and failed stress in every period. This does not establish
that momentum at other horizons or executed flow has no edge.

## Measurement and replay

30 new displayed books 01:46:10.270–01:46:45.040 and one rules snapshot
(420 KiB local). Public clock checked after sandbox proxy failure.
January 1 entry to exit elapsed 39,570–39,571.4 seconds. Recorded
entry delays 3.56–34.04 seconds for funded arms (JAN01-PM.md).
Registry exit 8fa703b8, evaluation cdf87c74, ledger ee4705cd,
fixed endpoint 782e2470. Replay with pulse.slot_endpoint.endpoint()
using retained local pages. Rechecked all 87 valid paired sweeps against
cash accounting. 82 unit tests passed separately.

Three nonoverlapping windows of about 11 hours. Each starts with EUR
1,000 per arm including entry fees. Gross walks displayed asks and bids,
net deducts 25 bp each side, stress another 20 bp round trip. No assumed
reinvestment between windows. Figures are EUR changes, sums across
separate simulations. Differences use unrounded numbers.

|Period|Rank gross|Net|Stress|Seed 29 gross|Net|Stress|Net difference|BTC per 250|Band one mean per 250|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|4.51|-0.49|-2.49|27.26|22.20|20.20|-22.69|-1.86|-4.30|
|2|5.94|0.94|-1.06|6.63|1.62|-0.38|-0.68|0.01|-0.45|
|3|-15.84|-20.79|-22.79|-51.76|-56.62|-58.62|35.83|-10.04|-12.90|
|Sum|-5.39|-20.34|-26.34|-17.88|-32.79|-38.79|12.45|||

Cash zero. QNT tick check failed each time, leaving second band mean
unresolved. All funded slots resolved. Only 41/87 covered both sides
at the best quotes. Period three had 16 such pairs, 10 entry and 3 exit
shortfalls at top only. No guarantee of fills or additional latency costs.
No intervening paths for drawdown, MFE/MAE, exact horizon returns,
trade aggression or replenishment inference.

## Concentration

Net wins 6/12 vs 4/12, mean EUR -1.69 vs -2.73 per slot, descriptive
profit factor 0.76 vs 0.53. Both lose their best individual slot if
period one STRK is omitted, leaving -53.78 vs -66.23. Repeated leaders
BANANA, STRK and HYPE appeared twice each. Control repeats all four
assets every period. Leave one asset in cash across all periods below.
A dash means absent. No replacement or post-hoc exclusion.

|Asset|Ranking net|Control net|
|---|---:|---:|
|BANANA|1.22|—|
|BTC|—|-20.90|
|FRAX|-21.74|—|
|HYPE|-10.23|—|
|MON|-10.42|—|
|NEAR|-28.15|—|
|PEPE|-18.05|-11.74|
|STRK|-57.10|-50.99|
|WLFI|-2.51|—|
|XLM|—|-14.75|
|ZRO|-15.72|—|

The apparent advantage depends on period three. Without it the difference
is -23.38. Three shared time clusters with repeated names cannot support
reliable corrected inference, regime comparisons or the 500 independent
trade target. No validation or paper promotion.

## H-MOM

Zero historical bars acquired. No PR discussion comments or new branch
instructions establishing legacy exclusion dates and storage. Keep
fcdd4717 blocked pending that manifest or confirmation none existed.
Dated membership and rules remain unverified. Only survivor feasibility
would be permitted after clearance. No locked access or jobs added.
