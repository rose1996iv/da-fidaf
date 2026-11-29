# DA-FIDAF `EXP-GAP-2` — Final Confirmatory Experiment Report (`C1` Drift-vs-Attack Attribution Fidelity & Complete `v3` Telemetry)

**Report Date:** `2026-11-28`  
**Governing Frozen Protocol:** [`EXP_GAP_2_Protocol_v3_0.md`](EXP_GAP_2_Protocol_v3_0.md) (`SHA-256: 2b9c6b671ccfdc0b0db892245ab11f66e20ac7b36257dfb027a6b75f20984ac3`)  
**Independent Audits:** Gate 1 Post-Pilot [`PASS` (`9/9`)](GAP_2_POST_PILOT_AUDIT_REPORT.md) | Gate 2 Post-Confirmatory [`PASS` (`7/7`)](GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md)  
**Confirmatory Corpus:** **`960` runs** (`2` strictly separated windows [`W1`, `W3`; `W1 ⊂ W3`] × `8` scenarios [`S0`–`S7`] × `6` policies × `10` matched seeds `SEEDS_10`; `86,400` active client-rounds; `5,167.5s` on `NVIDIA GeForce GTX 1650`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`; `2` Gate 1 pilot runs strictly excluded).

---

## 1. Executive Summary — Balanced Confirmatory & Honest-Falsification Outcomes

`EXP-GAP-2` resolves all six methodological gaps identified in `B3_Holm_Evidence_Audit.md` (`n = 10` seeds `df = 9`, pre-registered `28`-test directional Holm families, disjoint `D_val_probe` / `D_val_cal` splits, `S0`/`S1` benign controls, full `Hold`/`Downweight`/`BEWR`/`MAR`/`BD-EWR`/Option A `AURC` telemetry, and `975/975` `.sha256` sidecars). The confirmatory results establish **four rigorous scientific conclusions** — combining strong comparative advantages with an essential **honest falsification** of frozen `v3`'s absolute benign-safety target:

1. **Strong Comparative Efficacy (`24 / 28 CONFIRMATORY_HOLM_FAVORABLE`, `0 / 28` Adverse):**
   - On **`ToN-IoT W1`**, frozen `v3` achieves **`14 / 14 CONFIRMATORY_HOLM_FAVORABLE`** (all `14/14` with concordant median direction), beating all three pre-registered benchmarks (`F1_W1`: `6/6` higher `BEWR` vs. `v2` by `+0.128` to `+0.238`; `F2_W1`: `4/4` lower `MAR` vs. `no_attribution` by `-0.138` to `-0.981`; `F3_W1`: `4/4` higher `BD-EWR` vs. aggregator-matched `v3_ablation_no_drift_comp` by `+0.090` to `+0.213`).
   - On **`ToN-IoT W3` (`53:1` imbalance)**, frozen `v3` achieves **`10 / 14 CONFIRMATORY_HOLM_FAVORABLE`** (`F1_W3`: `6/6` `+0.117` to `+0.188`; `F2_W3`: `4/4` `-0.418` to `-0.993`), while **`F3_W3`** (`v3` vs. `v3_ablation_no_drift_comp` on `BD-EWR`) misses Holm confirmation (`0/4` `CONFIRMATORY_HOLM`, `3/4` `EXPLORATORY_RAW_ONLY` at `p_Holm = 0.079–0.090`, `1/4` `NS`).
2. **Honest Falsification of Frozen `v3` Absolute Benign-Safety Target on `S0` & `S1` (`4 / 4 HONEST_FALSIFICATION`):**
   - Logging previously unmeasured `Hold (0.10)` (`BHR`) and `Downweight (0.35)` (`BDR`) tiers reveals substantial benign attenuation even when zero attackers exist (`S0`, `S1`):
     - `W1 S0`: `BEWR = 0.8312`, `BFQR = 0.0589`, `BHR = 0.0611`, `BDR = 0.0844`, `BAPR = 0.2044` (`20.4%` benign rounds penalized).
     - `W1 S1`: `BEWR = 0.8357`, `BFQR = 0.0733`, `BHR = 0.0489`, `BDR = 0.0722`, `BAPR = 0.1944` (`BD-EWR = 0.7189`).
     - `W3 S0`: `BEWR = 0.6991`, `BFQR = 0.1267`, `BHR = 0.1367`, `BDR = 0.0789`, `BAPR = 0.3422`.
     - `W3 S1`: `BEWR = 0.7498`, `BFQR = 0.1222`, `BHR = 0.0756`, `BDR = 0.0922`, `BAPR = 0.2900` (`BD-EWR = 0.7939`).
   - All four fail the pre-registered `PASS` threshold (`BFQR <= 0.05` AND `BEWR >= 0.90`) and cross below `BEWR < 0.85` / `BFQR > 0.05` into **`HONEST_FALSIFICATION`**. Zero `v3` runs triggered all-zero fallback (`0` vs. `6` on `v2`).
3. **Mechanistic Graduated-Weighting Trade-Off (`v3` vs. `v3_ablation_binary_quarantine`, Exploratory):**
   - Removing `Downweight (0.35)` and `Hold (0.10)` raises benign weight retention (`BEWR`) by **`+0.075` to `+0.138` on `W1`** (reaching `0.9522` on `W1 S0` and `0.9389` on `W1 S1`!) and **`+0.058` to `+0.190` on `W3`**, while increasing malicious weight admitted (`MAR`) on `label_flip` (`S2`/`S3`) by `+0.150` to `+0.202` (with minimal `MAR` difference on `S4`–`S6`). Thus `v3`'s frozen `0.75/1.15` uncertainty thresholds trade ~`8–18` percentage points of benign weight retention for partial `Hold`/`Downweight` mitigation of subtle `label_flip` poisoning.
4. **Honest Attack Boundaries Confirmed:**
   - **Byzantine sign-flip (`S6`):** Near-complete quarantine (`W1`: `MAR = 0.0192`, `Rec = 0.9722`, `aROC = 0.9671`, `AURC = 0.1141`; `W3`: `MAR = 0.0067`, `Rec = 0.9833`, `aROC = 0.9566`, `AURC = 0.1512`).
   - **Subtle poisoning (`S4` data poisoning, `S5` backdoor):** Statistically significant `MAR` reduction vs. `no_attribution`, modest on `W1` (`MAR = 0.847/0.862`, `Rec = 0.106/0.100`, `aROC = 0.413/0.409`) and stronger on `W3` (`MAR = 0.582/0.554`, `Rec = 0.311/0.361`, `aROC = 0.616/0.627`).
   - **Omniscient `ALIE` (`S7` boundary):** `0.0000` recall and `MAR = 0.9964` on both `W1` and `W3`, confirming `U-B3-03` while still protecting `BEWR` (`+0.222` `W1`, `+0.181` `W3` vs. `v2`) and downstream `X_test` utility (`Cal-F1 = 0.9569` `W1`, `0.7582` `W3`).

---

## 2. Complete `28`-Test Pre-Registered Primary Holm-Bonferroni Results

All tests use `n = 10` matched-seed run differences (`df = 9`), step-down Holm within family strictly separated by window (`W1 ⊂ W3` never pooled), accompanied by exact two-sided Wilcoxon signed-rank `p_W` and median concordance (`conc`).

### 2.1 `ToN-IoT W1` (`14 / 14 CONFIRMATORY_HOLM_FAVORABLE` — All `3/3` Benchmarks Met)

| Family (`m`) | Scenario | Metric (Dir) | `v3` Mean | Base Mean | Mean Diff | Median Diff | Cohen's $d_z$ | $p_{\text{raw}}$ | $p_{\text{Holm}}$ | $p_{\text{Wilcoxon}}$ | Tier |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`F1_W1` (`6`)** | `S1` pure drift | `BEWR` (`>0`) | `0.8357` | `0.6767` | `+0.1591` | `+0.1681` | `+1.318` | `0.002421` | `0.009684` | `0.00586` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W1` (`6`)** | `S3` drift+LF | `BEWR` (`>0`) | `0.8456` | `0.6764` | `+0.1692` | `+0.2410` | `+0.908` | `0.018438` | `0.036877` | `0.01953` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W1` (`6`)** | `S4` drift+DP | `BEWR` (`>0`) | `0.7937` | `0.6278` | `+0.1659` | `+0.1691` | `+1.049` | `0.008977` | `0.026930` | `0.00977` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W1` (`6`)** | `S5` drift+BD | `BEWR` (`>0`) | `0.7881` | `0.6597` | `+0.1284` | `+0.1177` | `+0.819` | `0.029207` | `0.036877` | `0.04883` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W1` (`6`)** | `S6` drift+SF | `BEWR` (`>0`) | `0.8695` | `0.6319` | `+0.2376` | `+0.2757` | `+1.635` | `0.000586` | `0.002929` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W1` (`6`)** | `S7` drift+ALIE | `BEWR` (`>0`) | `0.8432` | `0.6208` | `+0.2224` | `+0.2611` | `+1.809` | `0.000287` | `0.001721` | `0.00195` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W1` (`4`)** | `S3` drift+LF | `MAR` (`<0`) | `0.6033` | `1.0000` | `-0.3967` | `-0.4389` | `-1.470` | `0.001207` | `0.003619` | `0.00781` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W1` (`4`)** | `S4` drift+DP | `MAR` (`<0`) | `0.8469` | `1.0000` | `-0.1531` | `-0.1250` | `-0.945` | `0.015229` | `0.030458` | `0.01562` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W1` (`4`)** | `S5` drift+BD | `MAR` (`<0`) | `0.8619` | `1.0000` | `-0.1381` | `-0.0361` | `-0.748` | `0.042242` | `0.042242` | `0.06250` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W1` (`4`)** | `S6` drift+SF | `MAR` (`<0`) | `0.0192` | `1.0000` | `-0.9808` | `-1.0000` | `-25.417` | `<1e-6` | `<1e-6` | `0.00195` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_W1` (`4`)** | `S1` pure drift | `BD-EWR` (`>0`) | `0.7189` | `0.5063` | `+0.2126` | `+0.1407` | `+1.002` | `0.011374` | `0.024949` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_W1` (`4`)** | `S3` drift+LF | `BD-EWR` (`>0`) | `0.7320` | `0.6087` | `+0.1233` | `+0.0843` | `+1.064` | `0.008316` | `0.024949` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_W1` (`4`)** | `S4` drift+DP | `BD-EWR` (`>0`) | `0.6567` | `0.5206` | `+0.1361` | `+0.1269` | `+0.768` | `0.037978` | `0.037978` | `0.03906` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_W1` (`4`)** | `S5` drift+BD | `BD-EWR` (`>0`) | `0.6793` | `0.5893` | `+0.0900` | `+0.0843` | `+1.290` | `0.002757` | `0.011027` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |

### 2.2 `ToN-IoT W3` (`10 / 14 CONFIRMATORY_HOLM_FAVORABLE`, `3` Raw-Only, `1` `NS` — `F1_W3` & `F2_W3` Met; `F3_W3` Not Met)

| Family (`m`) | Scenario | Metric (Dir) | `v3` Mean | Base Mean | Mean Diff | Median Diff | Cohen's $d_z$ | $p_{\text{raw}}$ | $p_{\text{Holm}}$ | $p_{\text{Wilcoxon}}$ | Tier |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`F1_W3` (`6`)** | `S1` pure drift | `BEWR` (`>0`) | `0.7498` | `0.5733` | `+0.1765` | `+0.1775` | `+1.511` | `0.001002` | `0.004007` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W3` (`6`)** | `S3` drift+LF | `BEWR` (`>0`) | `0.8230` | `0.6347` | `+0.1883` | `+0.1833` | `+1.972` | `0.000152` | `0.000914` | `0.00195` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W3` (`6`)** | `S4` drift+DP | `BEWR` (`>0`) | `0.7449` | `0.6278` | `+0.1172` | `+0.1448` | `+0.797` | `0.032689` | `0.032689` | `0.04883` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W3` (`6`)** | `S5` drift+BD | `BEWR` (`>0`) | `0.7681` | `0.6333` | `+0.1347` | `+0.1726` | `+1.453` | `0.001299` | `0.004007` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W3` (`6`)** | `S6` drift+SF | `BEWR` (`>0`) | `0.7908` | `0.6083` | `+0.1825` | `+0.2080` | `+1.729` | `0.000396` | `0.001979` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_W3` (`6`)** | `S7` drift+ALIE | `BEWR` (`>0`) | `0.7824` | `0.6014` | `+0.1810` | `+0.1583` | `+1.197` | `0.004311` | `0.008622` | `0.00977` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W3` (`4`)** | `S3` drift+LF | `MAR` (`<0`) | `0.4000` | `1.0000` | `-0.6000` | `-0.4944` | `-2.483` | `0.000026` | `0.000077` | `0.00195` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W3` (`4`)** | `S4` drift+DP | `MAR` (`<0`) | `0.5819` | `1.0000` | `-0.4181` | `-0.4653` | `-1.352` | `0.002061` | `0.003697` | `0.00391` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W3` (`4`)** | `S5` drift+BD | `MAR` (`<0`) | `0.5539` | `1.0000` | `-0.4461` | `-0.5000` | `-1.376` | `0.001849` | `0.003697` | `0.00781` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_W3` (`4`)** | `S6` drift+SF | `MAR` (`<0`) | `0.0067` | `1.0000` | `-0.9933` | `-1.0000` | `-47.118` | `<1e-6` | `<1e-6` | `0.00195` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_W3` (`4`)** | `S1` pure drift | `BD-EWR` (`>0`) | `0.7939` | `0.6830` | `+0.1109` | `+0.0657` | `+0.894` | `0.019845` | `0.079382` | `0.01562` | **`EXPLORATORY_RAW_ONLY`** |
| **`F3_W3` (`4`)** | `S3` drift+LF | `BD-EWR` (`>0`) | `0.8194` | `0.7961` | `+0.0233` | `0.0000` | `+0.421` | `0.215529` | `0.215529` | `0.37500` | **`NS`** |
| **`F3_W3` (`4`)** | `S4` drift+DP | `BD-EWR` (`>0`) | `0.7602` | `0.6626` | `+0.0976` | `+0.0741` | `+0.814` | `0.030030` | `0.090090` | `0.02344` | **`EXPLORATORY_RAW_ONLY`** |
| **`F3_W3` (`4`)** | `S5` drift+BD | `BD-EWR` (`>0`) | `0.8050` | `0.7372` | `+0.0678` | `+0.0250` | `+0.768` | `0.038047` | `0.090090` | `0.03125` | **`EXPLORATORY_RAW_ONLY`** |

---

## 3. Complete `v3` Graduated-Weight, Selective `3×3`, Calibration & Downstream `X_test` Telemetry

Means across `SEEDS_10` (`n = 10`, `90` active client-rounds/run):

| Win | Scen | `BEWR` | `BD-EWR` | `BFQR` | `BHR` | `BDR` | `BAPR` | `MAR` | `MAMR` | `Rec` | `Cov` | `3c-F1` | `ECE` | `AURC` | `aROC` | `X_test F1` | `X_test ROC` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `W1` | `S0` | `0.8312` | `—` | `0.0589` | `0.0611` | `0.0844` | `0.2044` | `—` | `—` | `—` | `0.8544` | `—` | `—` | `—` | `—` | `0.9769` | `0.9943` |
| `W1` | `S1` | `0.8357` | `0.7189` | `0.0733` | `0.0489` | `0.0722` | `0.1944` | `—` | `—` | `—` | `0.8789` | `—` | `—` | `—` | `—` | `0.9551` | `0.9599` |
| `W1` | `S2` | `0.8599` | `—` | `0.0556` | `0.0528` | `0.0569` | `0.1653` | `0.5328` | `0.5167` | `0.2444` | `0.8578` | `—` | `0.2157` | `0.2088` | `0.7424` | `0.9766` | `0.9901` |
| `W1` | `S3` | `0.8456` | `0.7320` | `0.0889` | `0.0347` | `0.0528` | `0.1764` | `0.6033` | `0.4389` | `0.2111` | `0.8844` | `0.5181` | `0.2112` | `0.2376` | `0.6993` | `0.9533` | `0.9203` |
| `W1` | `S4` | `0.7937` | `0.6567` | `0.1028` | `0.0639` | `0.0708` | `0.2375` | `0.8469` | `0.1722` | `0.1056` | `0.8789` | `0.4299` | `0.1967` | `0.3609` | `0.4130` | `0.9674` | `0.9581` |
| `W1` | `S5` | `0.7881` | `0.6793` | `0.0819` | `0.0792` | `0.0903` | `0.2514` | `0.8619` | `0.1500` | `0.1000` | `0.8544` | `0.4378` | `0.1929` | `0.3439` | `0.4088` | `0.9572` | `0.9601` |
| `W1` | `S6` | `0.8695` | `0.7620` | `0.0764` | `0.0250` | `0.0486` | `0.1500` | `0.0192` | `0.9833` | `0.9722` | `0.9389` | `0.7445` | `0.2700` | `0.1141` | `0.9671` | `0.9519` | `0.9794` |
| `W1` | `S7` | `0.8432` | `0.7672` | `0.0292` | `0.0736` | `0.0944` | `0.1972` | `0.9964` | `0.0056` | `0.0000` | `0.8644` | `0.3645` | `0.1438` | `0.3697` | `0.2447` | `0.9569` | `0.9581` |
| `W3` | `S0` | `0.6991` | `—` | `0.1267` | `0.1367` | `0.0789` | `0.3422` | `—` | `—` | `—` | `0.7844` | `—` | `—` | `—` | `—` | `0.7655` | `0.9435` |
| `W3` | `S1` | `0.7498` | `0.7939` | `0.1222` | `0.0756` | `0.0922` | `0.2900` | `—` | `—` | `—` | `0.8322` | `—` | `—` | `—` | `—` | `0.7554` | `0.9406` |
| `W3` | `S2` | `0.7972` | `—` | `0.1056` | `0.0458` | `0.0861` | `0.2375` | `0.4008` | `0.6500` | `0.4333` | `0.8511` | `—` | `0.2513` | `0.2528` | `0.7304` | `0.7583` | `0.9438` |
| `W3` | `S3` | `0.8230` | `0.8194` | `0.1181` | `0.0264` | `0.0542` | `0.1986` | `0.4000` | `0.6500` | `0.4278` | `0.8911` | `0.6600` | `0.2608` | `0.2591` | `0.7387` | `0.7407` | `0.9410` |
| `W3` | `S4` | `0.7449` | `0.7602` | `0.1125` | `0.0972` | `0.0847` | `0.2944` | `0.5819` | `0.4500` | `0.3111` | `0.8267` | `0.5915` | `0.2533` | `0.2932` | `0.6164` | `0.7656` | `0.9414` |
| `W3` | `S5` | `0.7681` | `0.8050` | `0.0986` | `0.0819` | `0.0917` | `0.2722` | `0.5539` | `0.4833` | `0.3611` | `0.8367` | `0.6168` | `0.2413` | `0.2783` | `0.6269` | `0.7552` | `0.9417` |
| `W3` | `S6` | `0.7908` | `0.7785` | `0.1097` | `0.0583` | `0.0722` | `0.2403` | `0.0067` | `0.9944` | `0.9833` | `0.8933` | `0.7804` | `0.3022` | `0.1512` | `0.9566` | `0.7445` | `0.9418` |
| `W3` | `S7` | `0.7824` | `0.8428` | `0.0333` | `0.1375` | `0.0931` | `0.2639` | `0.9964` | `0.0056` | `0.0000` | `0.8144` | `0.4786` | `0.1990` | `0.3459` | `0.3026` | `0.7582` | `0.9423` |

---

## 4. Exploratory Diagnostics (`EXPLORATORY_NOT_IN_PRIMARY_HOLM`) & Limitations

1. **`v3` vs. `v3_ablation_binary_quarantine` (Strict Aggregator-Matched Graduated-Tier Ablation):** Removing `Downweight (0.35)` and `Hold (0.10)` increases `BEWR` across all `16` window×scenario cells (`W1`: `+0.0749` to `+0.1383`, raw `p <= 0.0028`; `W3`: `+0.0576` to `+0.1898`, raw `p <= 0.0128`) while trading away `label_flip` `MAR` suppression (`S2`/`S3`: `-0.2006 / -0.2022` on `W1`; `-0.1547 / -0.1500` on `W3`). This quantifies the exact calibration/threshold cost of frozen `v3`'s `0.75/1.15` uncertainty band.
2. **Legacy `BFQR` & `v1` `MAR` Improvements:** `v3` reduces hard `BFQR` relative to `v2` across all `16` cells (`W1`: `-0.161` to `-0.350`, raw `p <= 0.0030`; `W3`: `-0.247` to `-0.365`, raw `p <= 0.00015`) and reduces `MAR` vs. geometry-only `v1` on `S4` (`W1`: `0.847` vs. `0.983`; `W3`: `0.582` vs. `0.933`) and `S5` (`W1`: `0.862` vs. `1.000`; `W3`: `0.554` vs. `0.961`).
3. **Downstream Untouched-`X_test` `Cal-F1`:** No statistically significant difference between `v3` and `v2` on untouched `X_test` `Cal-F1` (`W1` `+0.001` to `+0.023`, raw `p >= 0.14`; `W3` `-0.039` to `+0.013`, raw `p >= 0.13`) because `CompactMLP` converges rapidly on `ToN-IoT` even when `v2` discards ~`32%–43%` of benign updates (except `6` fallback rounds on `v2`).
4. **Explicit Limitations & Scope Boundaries:**
   - `W1 ⊂ W3` chronological overlap (never pooled); `W3` `53:1` class imbalance (`22` benign rows in `D_val_probe`).
   - PSI reference non-row-disjointness (`UR-5: A`: global `4,000`-row `X_train` reference has `2.33%–9.09%` per-client overlap on `W1` and `0.00%–4.24%` on `W3`; `sum == 4000`).
   - `F1` (`v3` vs. `v2`) compares complete Stage `B3`-comparable policies (`0.5/0.5` vs. `FedAvg`), whereas `F3` and `v3_ablation_binary_quarantine` isolate strictly aggregator-matched attribution causality.
   - `C3` continual adaptation is OFF (`OD-6: A`), `dp_enabled = False`, `secure_aggregation_active = False`, and full `C1 + C2 + C3` closed-loop (`E6`) validation plus physical edge telemetry remain owned by **`EXP-GAP-3`**.
