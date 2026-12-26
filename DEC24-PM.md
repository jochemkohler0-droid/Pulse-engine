# December 24, 19:45 UTC

Zero new observations. The selected executor remained unavailable even when cloud status reported running. Public clock preflight could not launch. No request reached Bitvavo. Keep 23/30 attempts. December 13 was a pilot. OBSERVATIONS.md indexes later captures. GitHub allows offline checks. Historical REST trades can help recover delayed windows once execution resumes, but cannot recreate missing books. No verified free scheduled capacity.

## Could better selection alone cover costs?

Five unsealed December 21–22 ETH, SOL and XRP panels. Each uses the same three EUR 250 delayed book entries across four exits. Delay 3.99–7.75 s. Prices include displayed spread and book walk. Net assumes 25 bp each side. Stress subtracts 20 bp more per round trip. Returns and sampled net excursions in bp.

|Seconds|Gross wins / 15|Mean gross|Mean net|Mean stress|Mean MAE|Best net|
|---|---:|---:|---:|---:|---:|---:|
|10|8|0.62|-49.26|-69.26|-50.97|-43.56|
|30|8|0.65|-49.23|-69.23|-52.41|-39.03|
|60|10|2.25|-47.64|-67.64|-53.17|-37.66|
|300|9|5.27|-44.63|-64.63|-56.41|-17.83|

Zero net wins. Sampled net MFE including zero was zero throughout. Even choosing the best asset and time after seeing outcomes in each panel averaged +15.74 gross and -34.21 net. This hindsight bound is diagnostic only. Cash beat every observed choice, including any random selection or subset based on flow, imbalance or their combination. Reject further threshold tuning on these fixed entries. Other entry times, unobserved exits and fee tiers remain outside the bound. Five shared periods cannot support reliable population inference or a general no-edge conclusion.

Run `node pulse/exit_bound.cjs`. V8 replay matched the saved result. Cross-checking all 60 outcomes via the five-minute feature view confirmed the same maximum and zero wins. No Python or live connectivity tests completed. Holdout sealed. Recover panel 1797983188473088770 first, then preflight before attempt 24. Continue independent collection without selecting periods by returns.
