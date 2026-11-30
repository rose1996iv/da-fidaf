# DA-FIDAF `EXP-GAP-5` — Multi-Dataset Generalization & Preprocessing Audit Final Experiment Report

**Report Date:** `2026-11-30`  
**Status:** **`COMPLETE & INDEPENDENTLY AUDITED (PASS 7/7)`**  
**Frozen Pre-Registration Protocol:** [`EXP_GAP_5_Protocol_v2_0.md`](EXP_GAP_5_Protocol_v2_0.md) (`SHA-256: 4b59bed66e56b36b7342980cfcfc0ebc26a14ced662a902683b0408c4e870eed`)  
**Audited Execution Outputs:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset\` (`stage_b8_master_summary.json` `edf2f268...`, `stage_b8_paired_stats_holm.csv` `01ab25ab...`, `stage_b8_validation.json` `f782aa28...`, `stage_b8_manifest.json` `7d24ef91...`)  
**Audit Trail:** Gate 1 Determinism Pilot [`GAP_5_POST_PILOT_AUDIT_REPORT.md`](GAP_5_POST_PILOT_AUDIT_REPORT.md) (**`PASS`**) | Gate 2 Post-Confirmatory Audit [`GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md`](GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md) (**`PASS 7/7`**)

---

## 1. Executive Summary

`EXP-GAP-5` (Stage `B8`) evaluates DA-FIDAF beyond `ToN-IoT` on two independent external IoT intrusion corpora—**`CICIoT2023`** (full closed-loop `E6` under verified synthetic covariate shift on `[Rate, Tot sum, Max]`) and **`Edge-IIoTset`** (static Base-FL evaluation under both capture-order `Design B` and unseen-file holdout `Design A`, keeping synthetic covariate shift unresolved per `VER-PSI`)—across **`380` new disjoint confirmatory ledger runs** (`320` `CICIoT2023` `E6` trajectories + `60` standalone `Edge-IIoTset` static Base-FL runs) plus **`30` reusable shared `CICIoT2023` Base-FL $M_0$ anchors** (`410` total Gate 2 executed jobs; `2` Gate 1 determinism pilot runs strictly excluded; `2,353.344 s` / `39.22 min` on `NVIDIA GeForce GTX 1650` CUDA; `457/457` `.sha256` sidecars verified).

Across the **`20` pre-registered primary corpus-separated Holm-Bonferroni tests** (`8` families `F1`–`F8`, `n = 10` seeds `SEEDS_10`, `df = 9`), the confirmatory outcome is:
- **`3` `CONFIRMATORY_HOLM_FAVORABLE`**
- **`7` `CONFIRMATORY_HOLM_ADVERSE`**
- **`1` `EXPLORATORY_RAW_ONLY`** *(adverse direction)*
- **`9` `NS`** *(not significant)*

### Headline Scientific Takeaways (Balanced: Favorable, Non-Significant, and Honest Falsifications)
1. **Confirmed Byzantine Sign-Flip Defense on `CICIoT2023` (`F2_CIC_DEFENSE`, `E6-S5`):** `full_dafidaf_c1_c2_c3` achieves **`+0.2129` fixed-`0.50` Macro-F1** over unprotected `c3_only_no_c1_c2` (`0.8040 ± 0.0346` vs. `0.5911 ± 0.1073`, $d_z = +2.090$, $p_{\text{Holm}} = 0.000196$, $p_{\text{Wilc}} = 0.00391$, **`CONFIRMATORY_HOLM_FAVORABLE`**), with **`100.0%` malicious quarantine recall**, **`MAR = 0.0000`**, **`BEWR = 0.9860`**, **`BFQR = 0.0036`**, and **`0` quorum vetoes**.
2. **Stationary Efficiency & Benign-Drift Safety on `CICIoT2023`:** `E6-S0` stationary compute savings are **`100.0%`** (`1.0000 ± 0.0000`, `0` false-alarm rounds across all `10` seeds on every adaptive arm). All `4` evaluated `C1 + C2` arms (`ARM_ID 5, 6, 8, 10`) pass `E6-S1` benign-safety (`BEWR = 0.9725–0.9905`, `BFQR = 0.0000–0.0035`, `0` vetoes).
3. **Non-Significant Closed-Loop Recovery & Label-Flip Defense on `CICIoT2023` (`F1`, `F2 E6-S2`, `F3`):**
   - `F1_CIC_RECOVERY` (`full_dafidaf` vs. `static_no_adapt`): positive mean gains across `E6-S1` (`+0.0358`), `E6-S2` (`+0.0303`), and `E6-S5` (`+0.0368`), accompanied by substantial seed-variance reduction (`SD = 0.026–0.039` vs. `0.104` on `static`), but **all `3/3` are `NS`** ($p_{\text{Holm}} = 0.4073$) at `n = 10` due to high `static` seed variance.
   - `F2_CIC_DEFENSE` (`E6-S2` `label_flip` on `2/10` clients): **`NS`** (`-0.0001`, $p_{\text{Holm}} = 0.9263$); `label_flip` did not collapse unprotected `c3_only` (`0.7970` vs. `0.7969`), and frozen `C1 v3` had low `label_flip` recall (`3.57%`, `MAR = 0.7671`).
   - `F3_CIC_FORGET` (`full_dafidaf` vs. `c1_c2_no_c3_finetune`): **`0/3` favorable** (`E6-S1` `+0.0029 NS`, `E6-S2` `+0.0030 NS`, `E6-S5` `+0.0054` `EXPLORATORY_RAW_ONLY` in the adverse direction, $p = 0.0292$, $p_{\text{Holm}} = 0.0876$). Both replay (`-0.0162` to `-0.0142`) and `fine_tune` (`-0.0196` to `-0.0173`) reduced prior-audit BCE on `CICIoT2023`, so replay conferred no forgetting advantage over `fine_tune` on this corpus.
4. **Honest Falsification — Minority-Aware Balanced Replay (`7B`, `F4` & `F5`, `6/6 CONFIRMATORY_HOLM_ADVERSE`):** Replacing uniform `C3` replay with `16/16` class-balanced shuffled-cycle replay (`c3_minority_aware`, `ARM_ID 6`) while retaining `clean_pw[k] = 0.10` degraded **every** primary metric across all `3` drift scenarios: Macro-F1 dropped by **`-0.0188` to `-0.0228`** ($p_{\text{Holm}} \le 6.56 \times 10^{-5}$, $d_z = -2.37$ to $-2.97$) and prior-audit forgetting delta worsened by **`+0.0413` to `+0.0459`** ($p_{\text{Holm}} \le 7.0 \times 10^{-8}$, $d_z = +5.04$ to $+8.56$, turning `-0.016` into `+0.028` and inflating `X_test ECE` from `0.020–0.024` to `0.031–0.037`). This directly validates the pre-registered `B4` disclosure: combining `16/16` balanced replay with unchanged `clean_pw[k] = 0.10` (`~3.5:1` effective benign-over-attack weight vs. the `42:1` attack-to-benign base prior) over-corrects logits and harms both utility and calibration.
5. **`CICIoT2023` Preprocessing Trade-Off (`F6_CIC_PREP_CLIP_SENS`):** Widening `fixed_domain_log1p` from `[-10, 10]` to `[-20, 20]` (avoiding `43.78%` `Rate` pre-clipping) yields a small confirmed gain (**`+0.0031`**, $p_{\text{Holm}} = 0.0380$, **`CONFIRMATORY_HOLM_FAVORABLE`**). Conversely, non-private train-only `RobustScaler` (`0.8135`) slightly outperforms `fixed_domain_log1p [-20, 20]` (`0.8032`, **`-0.0103`**, $p_{\text{Holm}} = 0.0475$, **`CONFIRMATORY_HOLM_ADVERSE`**), quantifying a modest (~1.0 pt) zero-privacy-cost trade-off on `CICIoT2023`.
6. **`Edge-IIoTset` Protocol-Shortcut Inflation Confirmed (`F7_EDGE_B_SENS` vs. `F8_EDGE_A_SENS`):**
   - On **capture-order `Design B`** (`F7`), `clean19_log1p20` (`0.7741 ± 0.0016`) significantly outperforms `tcp7_log1p20` (`0.7634 ± 0.0020`, **`+0.0107`**, $d_z = +7.506$, $p_{\text{Holm}} < 10^{-8}$, **`CONFIRMATORY_HOLM_FAVORABLE`**), driven specifically by **`DDoS_HTTP_Flood` recall collapsing `-0.1936`** (from `0.5836` to `0.3900`) when `HTTP`/`MQTT` protocol features are removed.
   - On **unseen-file holdout `Design A`** (`F8`), that `clean19` advantage **completely vanishes** (`0.7056 ± 0.0059` vs. `0.7065 ± 0.0058`, `-0.0009`, $p_{\text{Holm}} = 0.6869$, **`NS`**), confirming that `MQTT`/`HTTP` protocol features act as capture-specific shortcuts on `Design B` that do not transfer to unseen attack/sensor files (`OS_Fingerprinting = 0.8651`, `Ransomware = 0.5597`, `XSS = 0.2814–0.2961`, Normal TNR `0.962–0.969`).
   - Across both `Edge` designs, `fixed_domain_log1p [-20, 20]` and `RobustScaler` are statistically indistinguishable (`-0.0004 NS` on `Design B`, `-0.0011 NS` on `Design A`).

---

## 2. Complete Primary Confirmatory Holm-Bonferroni Table (`20 / 20` Tests)

All `20` primary tests (`n = 10`, `df = 9`, corpus-separated Holm families `F1`–`F8`) are reproduced verbatim from `stage_b8_paired_stats_holm.csv` (`SHA-256: 01ab25ab...`, independently recomputed with `max_abs_diff <= 5.0e-7`, `0` tier mismatches):

| Corpus | Family ($m$) | Scenario | Treatment vs. Baseline | Metric (Fav. Dir.) | Treat Mean ± SD | Base Mean ± SD | Mean Diff (`95% CI`) | $d_z$ | Raw $p$ ($p_{\text{Wilc}}$) | $p_{\text{Holm}}$ | Tier |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `CICIoT2023` | `F1_CIC_RECOVERY` (`3`) | `E6-S1` | `full_dafidaf` vs `static_no_adapt` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.7673 ± 0.1035` | `+0.0358` (`[-0.0136, +0.0853]`) | `+0.518` | `0.1358` (`0.4316`) | `0.4073` | `NS` |
| `CICIoT2023` | `F1_CIC_RECOVERY` (`3`) | `E6-S2` | `full_dafidaf` vs `static_no_adapt` | `F1@0.50` (`>0`) | `0.7969 ± 0.0260` | `0.7667 ± 0.1042` | `+0.0303` (`[-0.0287, +0.0893]`) | `+0.367` | `0.2757` (`1.0000`) | `0.4073` | `NS` |
| `CICIoT2023` | `F1_CIC_RECOVERY` (`3`) | `E6-S5` | `full_dafidaf` vs `static_no_adapt` | `F1@0.50` (`>0`) | `0.8040 ± 0.0346` | `0.7672 ± 0.1042` | `+0.0368` (`[-0.0161, +0.0897]`) | `+0.497` | `0.1503` (`0.6953`) | `0.4073` | `NS` |
| `CICIoT2023` | `F2_CIC_DEFENSE` (`2`) | `E6-S2` | `full_dafidaf` vs `c3_only_no_c1_c2` | `F1@0.50` (`>0`) | `0.7969 ± 0.0260` | `0.7970 ± 0.0248` | `-0.0001` (`[-0.0031, +0.0029]`) | `-0.030` | `0.9263` (`0.9219`) | `0.9263` | `NS` |
| `CICIoT2023` | `F2_CIC_DEFENSE` (`2`) | `E6-S5` | `full_dafidaf` vs `c3_only_no_c1_c2` | `F1@0.50` (`>0`) | `0.8040 ± 0.0346` | `0.5911 ± 0.1073` | **`+0.2129`** (`[+0.1400, +0.2857]`) | **`+2.090`** | `9.82e-5` (`0.00391`) | **`0.000196`** | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `CICIoT2023` | `F3_CIC_FORGET` (`3`) | `E6-S1` | `full_dafidaf` vs `c1_c2_no_c3_finetune` | `Forgetting` (`<0`) | `-0.0162 ± 0.0941` | `-0.0191 ± 0.0916` | `+0.0029` (`[-0.0013, +0.0070]`) | `+0.494` | `0.1526` (`0.2754`) | `0.2872` | `NS` |
| `CICIoT2023` | `F3_CIC_FORGET` (`3`) | `E6-S2` | `full_dafidaf` vs `c1_c2_no_c3_finetune` | `Forgetting` (`<0`) | `-0.0143 ± 0.0910` | `-0.0173 ± 0.0868` | `+0.0030` (`[-0.0012, +0.0073]`) | `+0.507` | `0.1436` (`0.1602`) | `0.2872` | `NS` |
| `CICIoT2023` | `F3_CIC_FORGET` (`3`) | `E6-S5` | `full_dafidaf` vs `c1_c2_no_c3_finetune` | `Forgetting` (`<0`) | `-0.0142 ± 0.0915` | `-0.0196 ± 0.0926` | `+0.0054` (`[+0.0007, +0.0102]`) | `+0.819` | `0.0292` (`0.0371`) | `0.0876` | `EXPLORATORY_RAW_ONLY` *(adv.)* |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` (`3`) | `E6-S1` | `full_minaware` vs `full_dafidaf` | `F1@0.50` (`>0`) | `0.7844 ± 0.0329` | `0.8032 ± 0.0386` | **`-0.0188`** (`[-0.0245, -0.0131]`) | **`-2.372`** | `3.70e-5` (`0.00195`) | **`6.56e-5`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` (`3`) | `E6-S2` | `full_minaware` vs `full_dafidaf` | `F1@0.50` (`>0`) | `0.7741 ± 0.0340` | `0.7969 ± 0.0260` | **`-0.0228`** (`[-0.0296, -0.0160]`) | **`-2.408`** | `3.28e-5` (`0.00195`) | **`6.56e-5`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` (`3`) | `E6-S5` | `full_minaware` vs `full_dafidaf` | `F1@0.50` (`>0`) | `0.7849 ± 0.0316` | `0.8040 ± 0.0346` | **`-0.0191`** (`[-0.0237, -0.0145]`) | **`-2.966`** | `6.08e-6` (`0.00195`) | **`1.82e-5`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` (`3`) | `E6-S1` | `full_minaware` vs `full_dafidaf` | `Forgetting` (`<0`) | `+0.0283 ± 0.0980` | `-0.0162 ± 0.0941` | **`+0.0446`** (`[+0.0405, +0.0486]`) | **`+7.817`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` (`3`) | `E6-S2` | `full_minaware` vs `full_dafidaf` | `Forgetting` (`<0`) | `+0.0316 ± 0.0919` | `-0.0143 ± 0.0910` | **`+0.0459`** (`[+0.0421, +0.0497]`) | **`+8.564`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` (`3`) | `E6-S5` | `full_minaware` vs `full_dafidaf` | `Forgetting` (`<0`) | `+0.0272 ± 0.0981` | `-0.0142 ± 0.0915` | **`+0.0413`** (`[+0.0354, +0.0472]`) | **`+5.038`** | `7.0e-8` (`0.00195`) | **`7.0e-8`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F6_CIC_PREP_CLIP_SENS` (`2`) | `E6-S1` | `log1p20` vs `sens_clip10` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.8000 ± 0.0412` | **`+0.0031`** (`[+0.0006, +0.0056]`) | **`+0.902`** | `0.0190` (`0.00977`) | **`0.0380`** | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `CICIoT2023` | `F6_CIC_PREP_CLIP_SENS` (`2`) | `E6-S1` | `log1p20` vs `sens_robust` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.8135 ± 0.0266` | **`-0.0103`** (`[-0.0205, -0.0001]`) | **`-0.725`** | `0.0475` (`0.01367`) | **`0.0475`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `Edge Design B` | `F7_EDGE_B_SENS` (`2`) | `static` | `clean19_log1p20` vs `tcp7_log1p20` | `X_test F1@0.50` (`>0`) | `0.7741 ± 0.0016` | `0.7634 ± 0.0020` | **`+0.0107`** (`[+0.0096, +0.0117]`) | **`+7.506`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `Edge Design B` | `F7_EDGE_B_SENS` (`2`) | `static` | `clean19_log1p20` vs `clean19_robust` | `X_test F1@0.50` (`>0`) | `0.7741 ± 0.0016` | `0.7744 ± 0.0018` | `-0.0004` (`[-0.0012, +0.0005]`) | `-0.316` | `0.3434` (`1.0000`) | `0.3434` | `NS` |
| `Edge Design A` | `F8_EDGE_A_SENS` (`2`) | `static` | `clean19_log1p20` vs `tcp7_log1p20` | `X_test F1@0.50` (`>0`) | `0.7056 ± 0.0059` | `0.7065 ± 0.0058` | `-0.0009` (`[-0.0035, +0.0016]`) | `-0.255` | `0.4407` (`0.0840`) | `0.6869` | `NS` |
| `Edge Design A` | `F8_EDGE_A_SENS` (`2`) | `static` | `clean19_log1p20` vs `clean19_robust` | `X_test F1@0.50` (`>0`) | `0.7056 ± 0.0059` | `0.7067 ± 0.0058` | `-0.0011` (`[-0.0037, +0.0014]`) | `-0.316` | `0.3434` (`1.0000`) | `0.6869` | `NS` |

---

## 3. Descriptive Telemetry Breakdown

### 3.1 `CICIoT2023` Closed-Loop `E6` Arms (`320` Trajectories, `n = 10` Seeds Each)

| Scenario | Arm (`ID`) & Prep | `F1@0.50` (`R5–R10`) | `F1@tau_val` (`R5–R10`) | Forgetting $\Delta$ | `X_test F1@0.50` | `X_test ECE` | Attribution / Safety / Savings |
|---|---|---:|---:|---:|---:|---:|---|
| `E6-S0` | All `7` primary arms (`0–6`, `log1p20`) | `0.7855 ± 0.1033` | `0.7491 ± 0.2553` | `+0.0000` | `0.7892` | `0.0132` | Stationary savings = **`1.0000 ± 0.0000`** (`0` false alarms) |
| `E6-S1` | `ARM0` `static_no_adapt` (`log1p20`) | `0.7673 ± 0.1035` | `0.7358 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S1` | `ARM1` `c3_only_no_c1_c2` (`log1p20`) | `0.8036 ± 0.0394` | `0.7414 ± 0.2528` | `-0.0164 ± 0.0936` | `0.8133` | `0.0205` | `BEWR=1.0000`, `BFQR=0.0000`, `0` vetoes |
| `E6-S1` | `ARM2` `c3_trimmed_mean_no_c1` (`log1p20`) | `0.8022 ± 0.0388` | `0.7406 ± 0.2525` | `-0.0153 ± 0.0943` | `0.8120` | `0.0208` | `BEWR=1.0000`, `BFQR=0.0000`, `0` vetoes |
| `E6-S1` | `ARM3` `c1_c2_no_c3_finetune` (`log1p20`) | `0.8089 ± 0.0370` | `0.7437 ± 0.2536` | `-0.0191 ± 0.0916` | `0.8167` | `0.0192` | `BEWR=0.9618`, `BFQR=0.0000`, `0` vetoes |
| `E6-S1` | `ARM4` `c1_binary_c3_no_c2_tiers` (`log1p20`) | `0.8030 ± 0.0392` | `0.7402 ± 0.2523` | `-0.0158 ± 0.0940` | `0.8124` | `0.0207` | `BEWR=0.9983`, `BFQR=0.0017`, `0` vetoes |
| `E6-S1` | `ARM5` `full_dafidaf_c1_c2_c3` (`log1p20`) | `0.8032 ± 0.0386` | `0.7400 ± 0.2523` | `-0.0162 ± 0.0941` | `0.8127` | `0.0204` | **`PASS`** (`BEWR=0.9774`, `BFQR=0.0017`, `0` vetoes) |
| `E6-S1` | `ARM6` `full_dafidaf_minaware` (`log1p20`) | `0.7844 ± 0.0329` | `0.7194 ± 0.2450` | `+0.0283 ± 0.0980` | `0.7917` | `0.0310` | **`PASS`** (`BEWR=0.9905`, `BFQR=0.0000`, `pools<16∈{0..3}`) |
| `E6-S1` | `ARM7` `sens_clip10_static` (`log1p10`) | `0.7692 ± 0.1033` | `0.7341 ± 0.2511` | `+0.0000` | `0.7860` | `0.0137` | Clip-`10` static baseline |
| `E6-S1` | `ARM8` `sens_clip10_full_dafidaf` (`log1p10`) | `0.8000 ± 0.0412` | `0.7394 ± 0.2520` | `-0.0166 ± 0.0935` | `0.8111` | `0.0205` | **`PASS`** (`BEWR=0.9725`, `BFQR=0.0035`, `0` vetoes) |
| `E6-S1` | `ARM9` `sens_robust_static` (`robust`) | `0.7940 ± 0.1061` | `0.7411 ± 0.2532` | `+0.0000` | `0.7919` | `0.0138` | RobustScaler static baseline |
| `E6-S1` | `ARM10` `sens_robust_full_dafidaf` (`robust`) | `0.8135 ± 0.0266` | `0.7497 ± 0.2557` | `-0.0180 ± 0.0933` | `0.8178` | `0.0188` | **`PASS`** (`BEWR=0.9896`, `BFQR=0.0000`, `0` vetoes) |
| `E6-S2` | `ARM0` `static_no_adapt` (`log1p20`) | `0.7667 ± 0.1042` | `0.7358 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S2` | `ARM1` `c3_only_no_c1_c2` (`log1p20`) | `0.7970 ± 0.0248` | `0.7331 ± 0.2500` | `-0.0135 ± 0.0891` | `0.7970` | `0.0258` | `MAR=1.0000` (unprotected) |
| `E6-S2` | `ARM2` `c3_trimmed_mean_no_c1` (`log1p20`) | `0.7990 ± 0.0230` | `0.7355 ± 0.2507` | `-0.0129 ± 0.0896` | `0.7999` | `0.0250` | `MAR=1.0000` (trimmed-mean only) |
| `E6-S2` | `ARM3` `c1_c2_no_c3_finetune` (`log1p20`) | `0.7995 ± 0.0254` | `0.7367 ± 0.2513` | `-0.0173 ± 0.0868` | `0.7987` | `0.0243` | `MAR=0.9593`, `mal_recall=0.0000`, `BEWR=0.9785` |
| `E6-S2` | `ARM4` `c1_binary_c3_no_c2_tiers` (`log1p20`) | `0.7961 ± 0.0242` | `0.7327 ± 0.2498` | `-0.0143 ± 0.0926` | `0.8003` | `0.0242` | `MAR=0.9714`, `mal_recall=0.0286`, `BEWR=1.0000` |
| `E6-S2` | `ARM5` `full_dafidaf_c1_c2_c3` (`log1p20`) | `0.7969 ± 0.0260` | `0.7342 ± 0.2503` | `-0.0143 ± 0.0910` | `0.8007` | `0.0243` | `MAR=0.7671`, `mal_recall=0.0357`, `BEWR=0.9847` |
| `E6-S2` | `ARM6` `full_dafidaf_minaware` (`log1p20`) | `0.7741 ± 0.0340` | `0.7112 ± 0.2422` | `+0.0316 ± 0.0919` | `0.7793` | `0.0373` | `MAR=0.8704`, `mal_recall=0.0000`, `BEWR=0.9956` |
| `E6-S5` | `ARM0` `static_no_adapt` (`log1p20`) | `0.7672 ± 0.1042` | `0.7357 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S5` | `ARM1` `c3_only_no_c1_c2` (`log1p20`) | `0.5911 ± 0.1073` | `0.5080 ± 0.1872` | `+0.2187 ± 0.2261` | `0.5131` | `0.0649` | `MAR=1.0000` (collapses under `sign_flip`) |
| `E6-S5` | `ARM2` `c3_trimmed_mean_no_c1` (`log1p20`) | `0.7996 ± 0.0401` | `0.7388 ± 0.2518` | `-0.0129 ± 0.0940` | `0.8085` | `0.0220` | `MAR=1.0000` (coordinate trimmed mean) |
| `E6-S5` | `ARM3` `c1_c2_no_c3_finetune` (`log1p20`) | `0.8095 ± 0.0346` | `0.7440 ± 0.2537` | `-0.0196 ± 0.0926` | `0.8165` | `0.0186` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9830` |
| `E6-S5` | `ARM4` `c1_binary_c3_no_c2_tiers` (`log1p20`) | `0.8040 ± 0.0331` | `0.7407 ± 0.2525` | `-0.0138 ± 0.0911` | `0.8077` | `0.0226` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9964` |
| `E6-S5` | `ARM5` `full_dafidaf_c1_c2_c3` (`log1p20`) | `0.8040 ± 0.0346` | `0.7409 ± 0.2526` | `-0.0142 ± 0.0915` | `0.8084` | `0.0223` | **`MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9860`, `BFQR=0.0036`** |
| `E6-S5` | `ARM6` `full_dafidaf_minaware` (`log1p20`) | `0.7849 ± 0.0316` | `0.7192 ± 0.2449` | `+0.0272 ± 0.0981` | `0.7916` | `0.0306` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9863` |

### 3.2 `Edge-IIoTset` Static Base-FL Arms (`60` Runs, `n = 10` Seeds Each)

| Corpus | Arm (`ID`) & Prep | `X_test F1@0.50` | `X_test F1@tau_val` | `X_test ROC-AUC` | `X_test ECE` | Key Per-File Recall Highlights (`fixed050`) |
|---|---|---:|---:|---:|---:|---|
| `Edge Design B` | `ARM11` `edge_b_clean19_log1p20` | `0.7741 ± 0.0016` | `0.7771 ± 0.0000` | `0.8619 ± 0.0000` | `0.0314 ± 0.0146` | `DDoS_HTTP_Flood = 0.5836`, Normal TNR `0.923–0.931` |
| `Edge Design B` | `ARM12` `edge_b_tcp7_log1p20` | `0.7634 ± 0.0020` | `0.7661 ± 0.0020` | `0.8449 ± 0.0043` | `0.0355 ± 0.0190` | **`DDoS_HTTP_Flood = 0.3900` (`-0.1936`)**, Normal TNR `0.916–0.924` |
| `Edge Design B` | `ARM13` `edge_b_clean19_robust` | `0.7744 ± 0.0018` | `0.7771 ± 0.0000` | `0.8619 ± 0.0000` | `0.0320 ± 0.0162` | `DDoS_HTTP_Flood = 0.5918`, Normal TNR `0.916–0.926` |
| `Edge Design A` | `ARM14` `edge_a_clean19_log1p20` | `0.7056 ± 0.0059` | `0.7074 ± 0.0052` | `0.8111 ± 0.0021` | `0.0380 ± 0.0229` | `OS_Fing = 0.8651`, `Ransom = 0.5597`, `XSS = 0.2814`, Normal `0.968` |
| `Edge Design A` | `ARM15` `edge_a_tcp7_log1p20` | `0.7065 ± 0.0058` | `0.6919 ± 0.0392` | `0.8111 ± 0.0019` | `0.0460 ± 0.0264` | `OS_Fing = 0.8651`, `Ransom = 0.5597`, `XSS = 0.2955`, Normal `0.962` |
| `Edge Design A` | `ARM16` `edge_a_clean19_robust` | `0.7067 ± 0.0058` | `0.7085 ± 0.0045` | `0.8119 ± 0.0014` | `0.0408 ± 0.0250` | `OS_Fing = 0.8651`, `Ransom = 0.5597`, `XSS = 0.2961`, Normal `0.962` |

### 3.3 Hardware & Execution Telemetry (`380` Confirmatory Runs)
- **Total Gate 2 Wall Time:** `2,353.344 s` (`39.22 min`) on `NVIDIA GeForce GTX 1650` CUDA (`410` executed jobs).
- **Host CPU RSS:** `2,001.02–4,082.39 MiB` (mean `2,357.43 MiB`).
- **GPU VRAM:** `67.15–84.00 MiB` (mean `68.85 MiB`), confirming active CUDA execution across all `380` runs (`0` CPU fallbacks, `0` OOMs).

---

## 4. Mandatory Non-Claims & Scope Guardrails

Consistent with frozen `EXP_GAP_5_Protocol_v2_0.md` §1.3 and cross-stage ledger governance, `EXP-GAP-5` **does NOT** support any of the following claims:
1. **No cross-dataset `E5` transfer claim (`E5: HOLD`):** `CICIoT2023`, `Edge-IIoTset`, and `ToN-IoT` are evaluated on separate schemas with strictly corpus-separated Holm families; zero cross-corpus transfer or model sharing is tested.
2. **No `Edge-IIoTset` closed-loop `E6` or synthetic covariate-shift claim:** Per `VER-PSI`, `Edge-IIoTset` synthetic covariate shift failed pre-check (`tcp.len`-only shift) and remains **unresolved**; `Edge-IIoTset` is strictly static Base-FL evaluation.
3. **No differential privacy (`dp_enabled = False`) or Secure Aggregation (`secure_aggregation_active = False`) claim:** All `380` `EXP-GAP-5` runs are strictly Non-DP.
4. **No confirmed `CICIoT2023` closed-loop recovery (`F1`), `E6-S2` `label_flip` defense (`F2`), or `C3` replay forgetting advantage (`F3`):** All failed to achieve Holm-favorable confirmation at `n = 10`.
5. **No benefit from `c3_minority_aware` (`7B`):** Confirmed **adverse (`6/6`)** under `clean_pw[k] = 0.10` + `16/16` balanced replay; must be reported as an honest falsification, not tuned post hoc.
6. **No multiclass `CICIoT2023` evaluation:** `CICIoT2023` is strictly binary (`Benign` vs. `Attack`, `6,540` raw `34`-class conflict groups retained under binary consensus while `3` binary conflict groups / `12` rows were dropped).
7. **No natural chronological or conditional concept-drift claim:** `CICIoT2023` `E6` evaluates abrupt synthetic covariate shift (`[Rate, Tot sum, Max]`) only.
8. **No physical embedded IoT hardware feasibility (`GAP-08`) or proposal-PDF reconciliation (`GAP-01`) claim:** Telemetry is desktop `GTX 1650` CUDA only.
