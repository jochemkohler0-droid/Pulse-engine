# H-MOM-0: initial hourly data feasibility probe (frozen 2026-12-31)

Development data only. PROTOCOL.md addendum applies. PHASE2.md explicitly assigns September 2–8, 2026 UTC to development, and pulse/sample.py restricts its loader to that week. No broader historical range or reserved holdout will be queried before verifying boundaries. This probe measures coverage, not profitability, and reuses a known development period.

- Markets: BTC-EUR, ETH-EUR, LINK-EUR, all pre-existing Phase 2 sample names.
- Days: 2026-09-02, 2026-09-04, 2026-09-08 UTC, half-open full days.
- Public Bitvavo candles interval=1h, limit=24 (use limit 25 to allow inclusive boundary); one page per market-day, 9 planned calls, no replacement of errors, 1s between calls, timeout 10s per call, overall 10 minutes maximum. Public time preflight already returned HTTP 200; no credentials or spending.
- Validate row shape, integer hourly boundary, finite positive OHLC and nonnegative volume, duplicate consistency, exact in-range timestamps, exclude any out-of-window rows. Count missing vs 24 expected; do not impute. Hash JSON raw bytes and report byte count, HTTP status, receipt time and coverage. Raw pages local to current workspace only. No ranking or returns computed.
- Current listings are not historical eligibility. No dated listing/delisting/rule archive has yet been established. A tiny known-symbol probe cannot support population or execution inference. Before expansion verify reserved ranges and point-in-time universe, page limits, retention, free API capacity and storage. Estimate workload without accessing new dates.
- Source: existing PHASE2.md and pulse/sample.py; no new paper or live engine.
