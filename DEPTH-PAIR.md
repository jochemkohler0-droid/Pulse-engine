# New development feasibility pair, December 29

Keep all 30 symbols from registry 14a831c0 and the two original turnover
bands. No substitution. The previous one-shot top-of-book study is closed.
Now rank within those fixed bands by fresh 24h last/open minus one
(descending, market ascending for ties). Freeze three leaders per band.
Require a valid positive ticker aged 0–120 seconds for all 30, report last
trade age separately. Compare with full band and seed 29 random samples of
three from each alphabetically sorted band using one generator. Equal band
weights. One new shared period. No parameter search or promotion.

Capture fresh public market rules then tickers, followed by 100 levels
per symbol in sorted order. Collect one corresponding exit on the first
run 6–16 hours after the final entry receipt. Check each actual elapsed
time and reject out-of-window pairs. No replacements. Use pulse.depth.book
and estimate at EUR 250. Check status, fee class A and precision at both
ends. Gross includes quoted spread and walking depth. Net charges 25 bp per
side, stress subtracts another 20 bp round trip. Report top-only capacity
and actual displayed sweep coverage. Mark incomplete arms unresolved,
keep counts. No fills, portfolio claims or extrapolation between quotes.
No further jobs. At most 32 public calls per leg before bounded retries.
