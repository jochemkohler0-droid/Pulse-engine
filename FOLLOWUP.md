# Prospective development protocol

Exclude the first Phase 3 pilot. Freeze 30 separated captures of the same
BTC, LINK and ICNT panel before examining aggregate results. Keep rejected
samples and all market outcomes. At least six hours between capture starts.
Each capture has two adjacent observations per market. Use EUR 250 only,
the other sizes are sensitivity checks. Strong buy flow means observed
imbalance >= 0.70, neutral means absolute imbalance <= 0.20. Require at least
five observed trades, coverage of the start, and a valid book for both.
Compare mean delayed net bp for strong versus neutral within market and UTC
six-hour band. Aggregate within capture first and weight matched strata
equally. Also report same-round cross-market contrasts as descriptive
diagnostics. Retain unmatched cells. Report failures separately and withhold
inference for unavailable exits, sparse controls or dependent observations.
Do not optimize cutoffs or count budgets as replicates. No promotion.

In parallel screen the fixed September 2–8 development panel for compression
then breakout, reversal after a five-minute decline, relative volume and
BTC lead/lag. Freeze EUR 1000 proxy turnover, clock coverage as in Phase 2,
one entry per symbol per hour, two slots, 15-minute fixed policy and all
four cost scenarios. Use the first 60 minutes for warmup. Compression means
last five observed returns RMS below half the previous 20, breakout above
prior observed high. Reversal means momentum <= -2%. Volume means last
volume at least three times preceding observed mean with positive momentum.
Lag means BTC five-minute gain >= 0.5% and positive local momentum below half
that gain. Skip unavailable features. Development only, no selection.
