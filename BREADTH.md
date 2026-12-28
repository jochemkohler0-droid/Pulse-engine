# Independent development direction, frozen December 28 UTC

Hypothesis: liquid EUR names with prior 24h strength continue over the next
roughly eleven hours. This checks slower continuation outside the sparse
one-minute setting. No selection by subsequent performance. No locked data.
One feasibility pair only. Public GET markets, ticker/24h and ticker/book
at baseline. Repeat only ticker/book on the first following research run
between 6 and 16 hours later. Report actual elapsed time. Outside that
window retain as missing. No continuous collection or automatic scheduling.

Require trading EUR spot fee category A, positive open and last, positive
reported EUR quote turnover, noncrossed positive bid/ask and top ask EUR
capacity >=250. Exclude ICNT from this screen. Require ticker timestamp
within 120 seconds of receipt, if absent report the limitation and stop.
Record response time, missing symbols and selection. Rank by turnover,
use top 30 (minimum 20), form two equal liquidity bands (odd extra to
lower band). Within each select top three by last/open minus one, market
ascending for ties. Compare to full band and seed 7 equal-count random
draws in sorted market order. Equal weights per band. No optimization.

Use baseline ask after ticker receipt and next bid with sufficient top
quantity for EUR 250 simulated units. Report missing exits explicitly,
no imputation or exclusion from denominators. Price benchmark only.
25 bp fees each side, stress 20 bp additional round trip. No intraperiod
excursions or fill claims. Shared time cluster, no formal inference.
