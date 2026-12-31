# H-MOM-0: initial hourly data feasibility probe (frozen 2026-12-31)

Development data only. PROTOCOL.md addendum applies. PHASE2.md explicitly assigns September 2–8, 2026 UTC to development, and pulse/sample.py restricts its loader to that week. No broader historical range or reserved holdout will be queried before verifying boundaries. This probe measures coverage, not profitability, and reuses a known development period.

- Markets: BTC-EUR, ETH-EUR, LINK-EUR, all pre-existing Phase 2 sample names.
- Days: 2026-09-02, 2026-09-04, 2026-09-08 UTC, half-open full days.
- Public Bitvavo candles interval=1h, limit=24 (use limit 25 to allow inclusive boundary); one page per market-day, 9 planned calls, no replacement of errors, 1s between calls, timeout 10s per call, overall 10 minutes maximum. Public time preflight already returned HTTP 200; no credentials or spending.
- Validate row shape, integer hourly boundary, finite positive OHLC and nonnegative volume, duplicate consistency, exact in-range timestamps, exclude any out-of-window rows. Count missing vs 24 expected; do not impute. Hash JSON raw bytes and report byte count, HTTP status, receipt time and coverage. Raw pages local to current workspace only. No ranking or returns computed.
- Current listings are not historical eligibility. No dated listing/delisting/rule archive has yet been established. A tiny known-symbol probe cannot support population or execution inference. Before expansion verify reserved ranges and point-in-time universe, page limits, retention, free API capacity and storage. Estimate workload without accessing new dates.
- Source: existing PHASE2.md and pulse/sample.py; no new paper or live engine.

## Observed results — 31 December 2026

All nine fixed requests returned HTTP 200; 216 of 216 expected completed hourly bars validated, zero missing or out-of-range. 14,541 raw response bytes total. Receipt interval 07:48:44–07:49:07 UTC. SHA-256 hashes of raw bytes below; actual raw responses were retained only in the current scratch workspace and may not be visible to the automation's executor. Reacquire only if needed for a later registered study, not as fresh independent evidence. No returns computed, no fees or live execution tested.

|UTC date|Market|Observed / expected|HTTP|Bytes|Raw SHA-256|
|---|---|---|---:|---:|---|
|2026-09-02|BTC-EUR|24/24|200|1478|4a0e47680428c1be027ade23b99589460c3619bb95b2c2e063f975e6c267a1ad|
|2026-09-02|ETH-EUR|24/24|200|1689|4f6ef57557ef9c35ae15b37618b30fc597306638a5755d5fa91461962c3785c9|
|2026-09-02|LINK-EUR|24/24|200|1627|50dd191dbd03fbbe45afe3a0f2bf7d0d32c56ca02e33ffbfda8760241a31b6b5|
|2026-09-04|BTC-EUR|24/24|200|1484|6cf7252853f13ccc458df176ce1657df8b9f1095e45383d1c3141b980b4f3268|
|2026-09-04|ETH-EUR|24/24|200|1667|0e1d52ae8ebdd5f03c29f292dd48b6bf5b6750c875ddb5add63790cbf54fd62c|
|2026-09-04|LINK-EUR|24/24|200|1712|a2989b5ae46d2fbeb98a036baa24794c7d0c42332d0a94448a76ed6ac7325f3f|
|2026-09-08|BTC-EUR|24/24|200|1481|58fea47b4134f3242f05031fb4f0437ef71a183a2027ce90de5072b10cb1c89d|
|2026-09-08|ETH-EUR|24/24|200|1678|d1877538e09294ea19c8a0fba8792fa93e27b1baa073c49ae0e40e18bae363cd|
|2026-09-08|LINK-EUR|24/24|200|1725|ec97d5b5f0c86f75699cfd0b11fd8b323a7864630483c72c662f9b8d8151859e|

Feasibility estimate (not a measured large-page API limit): 90 days x 24 hours = 2,160 bars per market, 365 days = 8,760. Using a provisional 720-hour page would take 3 or 13 pages per market plus warmup. At an illustrative 400-market universe this is 1,200 or 5,200 requests, unlike minute ingestion, subject to verified pagination, rate limits, listing coverage and free runtime. At observed mean ~67 raw bytes/bar, dense payloads alone would be roughly 58 MB or 236 MB (not counting metadata, wrapper, disk or missingness); do not launch bulk downloads on these estimates. The scratch workspace had ~19 GB available but that is not proof of capacity in the scheduled executor.

Next: verify official large hourly page bounds and actual dated listings/delistings/status/rules; identify and physically exclude any locked dates, then pre-register full universe, sampling, date boundaries and 90-day development/validation/locked split before permitted acquisition. If listing metadata unavailable, use only a separately labeled survivor-only feasibility panel and no promotion. Preserve existing FOUR-SLOT legs. No actual historical strategy return yet.
