# DA-FIDAF `EXP-GAP-3` — Final Confirmatory Experiment Report (`C2` 4-Tier Graduated Response, Integrated `C1 + C2 + C3` Closed-Loop `E6` Ablation & Desktop Systems-Overhead Telemetry)

**Report Date:** `2026-11-29`  
**Authoritative Frozen Protocol:** [`EXP_GAP_3_Protocol_v3_0.md`](EXP_GAP_3_Protocol_v3_0.md) (`SHA-256: 8fbbfa2459675ea0064070769c7f9c773dc52f59759232669d47053593af326e`)  
**Audit Status:** Gate 1 Determinism Pilot **`PASS (6/6, 0.000e+00 bit-exact)`** ([`GAP_3_POST_PILOT_AUDIT_REPORT.md`](GAP_3_POST_PILOT_AUDIT_REPORT.md)) | Gate 2 Post-Confirmatory Audit **`PASS (7/7, 1,110/1,110 sidecars)`** ([`GAP_3_POST_CONFIRMATORY_AUDIT_REPORT.md`](GAP_3_POST_CONFIRMATORY_AUDIT_REPORT.md))  
**Ledger Integration:** [`GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md`](GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md) (`Domain D9`, `U-B6-01`–`U-B6-07`, `+980` active runs → **`4,265`** cumulative disjoint runs)

---

## 1. Executive Summary

Under frozen protocol [`EXP_GAP_3_Protocol_v3_0.md`](EXP_GAP_3_Protocol_v3_0.md) (`6/6` ratified decisions `OD3-1: A`, `OD3-2: A`, `OD3-3: A1`, `OD3-4: A`, `OD3-5: A`, `OD3-6: A`), we executed `20` shared base FL `CompactMLP` models and **`980` closed-loop confirmatory trajectories** (`490` `ToN-IoT W1` + `490` `ToN-IoT W3`, `W1 ⊂ W3` strictly separated and never pooled; `7` scenarios `E6-S0`–`E6-S6` × `7` factorial arms × `10` matched seeds `SEEDS_10`, `df = 9`; `48,883` active `R4..R10` evaluated client-rounds; `2,978.396s` confirmed on `NVIDIA GeForce GTX 1650` CUDA with `CUBLAS_WORKSPACE_CONFIG=:4096:8`), strictly excluding `64` Phase A `CAL_SEEDS = (13, 29)` calibration trajectories (`4` base FL models, `x_test_accessed = False`) and `2` Gate 1 pilot runs.

### Headline Outcomes (Preserving Confirmatory, Exploratory, Non-Significant & Boundary Results)
1. **Confirmatory Primary Holm-Bonferroni Results (`34` Tests: `13 / 34 CONFIRMATORY_HOLM_FAVORABLE`, `0 / 34 ADVERSE`, `5 / 34 EXPLORATORY_RAW_ONLY`, `16 / 34 NS`):**
   - **`ToN-IoT W1` Core Closed-Loop Causality (`12 / 12 = 100% CONFIRMATORY_HOLM_FAVORABLE`, all `12/12` with concordant median direction):** Integrated `full_dafidaf_c1_c2_c3` outperforms `static` on drifted pre-adapt Macro-F1 across all `4/4` non-omniscient attacks (`F1_E6_W1`: `+0.440` to `+0.527`, `p_Holm <= 1.39e-4`), outperforms unprotected `c3_only` across all `4/4` attacks (`F2_E6_W1`: `+0.034` to `+0.335`, `p_Holm <= 3.81e-2`), and reduces unseen `D_prior_audit` forgetting relative to compute-matched `c1_c2_no_c3_finetune` across all `4/4` attacks (`F3_E6_W1`: `-0.661` to `-1.171` BCE, `p_Holm <= 2.75e-5`).
   - **`ToN-IoT W3` (`53:1` Minority-Scarcity Boundary):** `full_dafidaf_c1_c2_c3` achieves `1 / 4 CONFIRMATORY_HOLM_FAVORABLE` on `F2_E6_W3` (`E6-S5` `byzantine_sign_flip`: `+0.207` Macro-F1 rescue, `p_Holm = 3.48e-3`, `p_W = 0.0020`, preventing `c3_only` collapse from `0.5819` to `0.3749` and forgetting `+2.740 -> +0.023`), `3 / 4 EXPLORATORY_RAW_ONLY` (`1 NS`) on `F3_E6_W3` forgetting (`-0.070` to `-0.129` BCE, `p_raw <= 0.049`), and `0 / 4` (`4 NS`, `0` adverse) on `F1_E6_W3` — honestly replicating `EXP-GAP-1`'s `W3` `53:1` minority-scarcity boundary (`U-B4-06`).
2. **Closed-Loop `E6-S1` Benign Safety (`4 / 4 PASS`) & `F4_E6` Ceiling Effect (`U-B5-05` Contextualized):**
   - Phase A `CAL_SEEDS = (13, 29)` calibration selected **`G0 (tau_dw = 0.95, tau_hold = 1.35, tau_strike = 1.65)`** on both `W1` and `W3` via `qualified_primary_rule` (`8/8` qualifying, `0` fallbacks).
   - Inside the closed-loop `8`-step `lr = 2e-3` replay regime (`OD3-2: A` honest-fleet drift + `OD3-3: A1` row-disjoint `n_bins = 5` PSI), **BOTH frozen `v3` and `C1_cal (G0)` passed `E6-S1` benign safety on both windows** (`W1`: `v3 BEWR = 0.9933`, `c1cal = 0.9961`; `W3`: `v3 = 0.9919`, `c1cal = 1.0000`; `BFQR = 0.0000` and `0` vetoes on all `4`). Because frozen `v3` already achieves `0.9725–0.9965` `BEWR` across `E6-S1..S5`, **`F4_E6` (`c1cal - v3 > 0`) encounters a natural ceiling (`0 / 10` Holm: `2` raw-only on `W1`, `8` `NS`, `0` adverse)** — demonstrating that `EXP-GAP-2` `U-B5-05`'s `19%–34%` benign suppression was specific to high-variance open-loop `1`-epoch `lr = 5e-3` `100%`-train FL and did not recur under bounded `8`-step closed-loop replay.
3. **Honest Adversarial & Attribution Boundaries (Exploratory):**
   - `C1 + C2` cleanly blocks catastrophic `E6-S5` `byzantine_sign_flip` (`MAR = 0.0057` `W1`, `0.0000` `W3`) and `C2`'s intermediate tiers (`Downweight`/`Hold`) cut `W1 E6-S2` `label_flip` `MAR` by **`38.5` percentage points** relative to `c1_binary` (`0.6154` vs. `1.0000`, exploratory `p = 2.35e-6`, `p_W = 0.0020`).
   - However, under small `8`-step `lr = 2e-3` updates, stealthy poisoning (`E6-S3` `data_poisoning`, `E6-S4` `backdoor`, `W3 E6-S2`, and omniscient `E6-S6` `ALIE`) stays largely below `C1` thresholds (`MAR = 0.956–1.000`). Consequently, `W1` `F2_E6` gains on `E6-S3`/`E6-S4` are driven mainly by `C2`'s `0.5/0.5` `TrimmedMean(0.15)` aggregator (`c3_trimmed_mean_no_c1` performs competitively with `full_v3` on `W1` Macro-F1 across `E6-S2..S5`), and `W1 E6-S4` triggered backdoor evasion remains `0.9988` across all adapting arms (vs. `0.6983` `static`, while `W3` replay holds evasion to `0.0279` vs. `0.2361` `fine_tune`).
4. **Stationary Savings & Desktop Algorithmic Overhead (`GAP-08` — Relative Desktop GPU Only):**
   - Stationary control `E6-S0` achieves **`98.1%`** (`W1`, `raw_FAR = 6.0%`, `0` vetoes) and **`99.4%`** (`W3`, `raw_FAR = 2.0%`, `2` `C2` vetoes blocking spurious updates) compute savings.
   - On `E6-S2` (`10` rounds, desktop `GTX 1650`), `full_v3` adds **`+3.7%`** wall time on `W1` (`3,982.8 ms` vs. `3,839.1 ms` `c3_only`; `165.6 ms` `C1` probe + `7.2 ms` attribution) and **`+3.3%`** on `W3` (`3,896.9 ms` vs. `3,772.6 ms`), with identical tensor communication (`1,727.4 KB` `W1`, `1,645.5 KB` `W3`), `66.7 MB` peak VRAM (`980/980` non-zero), and `245.4 KB` (`W1`) / `224.9 KB` (`W3`) fleet replay reservoir (`~22.5–24.5 KB`/client). *Note: `peak_cpu_rss_mb` is unavailable (`0.000` due to 64-bit Windows `psapi` handle truncation), and desktop GPU timings do NOT establish embedded IoT feasibility (`GAP-08`).*

---

## 2. Complete Pre-Registered Primary Holm-Bonferroni Results (`34` Tests, `n = 10`, `df = 9`)

Strictly separate per window (`W1 ⊂ W3` never pooled); two-sided paired Student-$t$ + companion exact two-sided Wilcoxon signed-rank (`p_min = 0.0020`) + directional step-down Holm within family (`stage_b6_exp_gap3_paired_stats_holm.csv` `9c2c5983...`, independently recomputed to `<= 2.24e-8`, `0` tier mismatches):

| Family (`m`) | Scenario | Treatment vs. Baseline (Metric) | Mean Diff | Median Diff | `p_raw` | `p_Holm` | `p_Wilcoxon` | Tier |
|---|---|---|---:|---:|---:|---:|---:|---|
| **`F1_E6_W1`** (`4`) | `E6-S2` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.497238` | `+0.601579` | `6.96e-05` | `1.39e-04` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_E6_W1`** (`4`) | `E6-S3` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.506295` | `+0.591215` | `3.03e-05` | `1.21e-04` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_E6_W1`** (`4`) | `E6-S4` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.439949` | `+0.459626` | `7.28e-05` | `1.39e-04` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F1_E6_W1`** (`4`) | `E6-S5` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.526683` | `+0.604602` | `3.32e-05` | `1.21e-04` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_E6_W1`** (`4`) | `E6-S2` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `+0.064416` | `+0.051052` | `2.21e-02` | `3.81e-02` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_E6_W1`** (`4`) | `E6-S3` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `+0.034137` | `+0.023828` | `1.02e-02` | `3.07e-02` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_E6_W1`** (`4`) | `E6-S4` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `+0.043962` | `+0.024324` | `1.91e-02` | `3.81e-02` | `0.0039` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F2_E6_W1`** (`4`) | `E6-S5` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `+0.335454` | `+0.329916` | `2.92e-07` | `1.17e-06` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_E6_W1`** (`4`) | `E6-S2` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-0.715429` | `-0.734992` | `5.75e-06` | `1.15e-05` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_E6_W1`** (`4`) | `E6-S3` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-0.660626` | `-0.570534` | `2.75e-05` | `2.75e-05` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_E6_W1`** (`4`) | `E6-S4` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-1.142222` | `-1.198475` | `1.77e-06` | `5.31e-06` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_E6_W1`** (`4`) | `E6-S5` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-1.170886` | `-1.242125` | `5.08e-07` | `2.03e-06` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F4_E6_W1`** (`5`) | `E6-S1` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.002768` | `+0.000000` | `1.74e-01` | `3.48e-01` | `0.5000` | `NS` |
| **`F4_E6_W1`** (`5`) | `E6-S2` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.009196` | `+0.002232` | `6.33e-02` | `1.98e-01` | `0.0625` | `NS` |
| **`F4_E6_W1`** (`5`) | `E6-S3` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.005089` | `+0.000000` | `3.97e-02` | `1.98e-01` | `0.1250` | `EXPLORATORY_RAW_ONLY` |
| **`F4_E6_W1`** (`5`) | `E6-S4` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.002768` | `+0.000000` | `2.62e-01` | `3.48e-01` | `0.5000` | `NS` |
| **`F4_E6_W1`** (`5`) | `E6-S5` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.008125` | `+0.000000` | `4.45e-02` | `1.98e-01` | `0.1250` | `EXPLORATORY_RAW_ONLY` |
| **`F1_E6_W3`** (`4`) | `E6-S2` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `-0.013602` | `-0.002629` | `2.43e-01` | `9.70e-01` | `0.3750` | `NS` |
| **`F1_E6_W3`** (`4`) | `E6-S3` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.006858` | `+0.001115` | `5.05e-01` | `1.00e+00` | `0.6953` | `NS` |
| **`F1_E6_W3`** (`4`) | `E6-S4` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.003051` | `+0.005421` | `4.44e-01` | `1.00e+00` | `0.1602` | `NS` |
| **`F1_E6_W3`** (`4`) | `E6-S5` | `full_v3` vs. `static` (`Macro-F1`, `>0`) | `+0.009402` | `+0.003932` | `3.90e-01` | `1.00e+00` | `0.3594` | `NS` |
| **`F2_E6_W3`** (`4`) | `E6-S2` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `-0.001017` | `+0.000000` | `6.64e-01` | `1.00e+00` | `0.7422` | `NS` |
| **`F2_E6_W3`** (`4`) | `E6-S3` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `+0.000774` | `+0.000000` | `3.19e-01` | `9.58e-01` | `0.4688` | `NS` |
| **`F2_E6_W3`** (`4`) | `E6-S4` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `-0.000351` | `+0.002596` | `8.88e-01` | `1.00e+00` | `0.9219` | `NS` |
| **`F2_E6_W3`** (`4`) | `E6-S5` | `full_v3` vs. `c3_only` (`Macro-F1`, `>0`) | `+0.206995` | `+0.198772` | `8.69e-04` | `3.48e-03` | `0.0020` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| **`F3_E6_W3`** (`4`) | `E6-S2` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-0.085197` | `-0.071546` | `3.47e-02` | `1.39e-01` | `0.0371` | `EXPLORATORY_RAW_ONLY` |
| **`F3_E6_W3`** (`4`) | `E6-S3` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-0.022233` | `-0.021642` | `1.78e-01` | `1.78e-01` | `0.1934` | `NS` |
| **`F3_E6_W3`** (`4`) | `E6-S4` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-0.128511` | `-0.063143` | `4.65e-02` | `1.39e-01` | `0.0137` | `EXPLORATORY_RAW_ONLY` |
| **`F3_E6_W3`** (`4`) | `E6-S5` | `full_v3` vs. `finetune` (`Forgetting`, `<0`) | `-0.069504` | `-0.054153` | `4.94e-02` | `1.39e-01` | `0.0488` | `EXPLORATORY_RAW_ONLY` |
| **`F4_E6_W3`** (`5`) | `E6-S1` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.008105` | `+0.000000` | `6.67e-02` | `3.33e-01` | `0.1250` | `NS` |
| **`F4_E6_W3`** (`5`) | `E6-S2` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.002768` | `+0.000000` | `1.74e-01` | `5.04e-01` | `0.5000` | `NS` |
| **`F4_E6_W3`** (`5`) | `E6-S3` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.009018` | `+0.000000` | `7.22e-02` | `3.33e-01` | `0.1250` | `NS` |
| **`F4_E6_W3`** (`5`) | `E6-S4` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.002321` | `+0.000000` | `1.68e-01` | `5.04e-01` | `0.5000` | `NS` |
| **`F4_E6_W3`** (`5`) | `E6-S5` | `full_c1cal` vs. `full_v3` (`BEWR`, `>0`) | `+0.002054` | `+0.000000` | `3.43e-01` | `5.04e-01` | `1.0000` | `NS` |

---

## 3. Closed-Loop Ablation Performance, Attribution & Desktop Overhead Telemetry

### 3.1 `ToN-IoT W1` Mean `R5..R10` Macro-F1 / Forgetting (`D_prior_audit`) / `BEWR` / `MAR` (`n = 10` Seeds)

| Scenario | `static` (F1 / Fg) | `c3_only` (F1 / Fg) | `c3_trim` (F1 / Fg) | `finetune` (F1 / Fg) | `c1_bin` (F1 / Fg) | `full_v3` (F1 / Fg) | `full_c1cal` (F1 / Fg) | `BEWR` (`v3` / `cal` / `bin`) | `MAR` (`v3` / `cal` / `bin`) |
|---|---|---|---|---|---|---|---|---|---|
| `E6-S1` | `0.3471 / +0.000` | `0.8553 / +0.045` | `0.8559 / +0.043` | `0.9001 / +1.228` | `0.8562 / +0.043` | `0.8565 / +0.042` | `0.8563 / +0.042` | `0.993 / 0.996 / 1.000` | `—` |
| `E6-S2` | `0.3465 / +0.000` | `0.7793 / +0.049` | `0.8482 / +0.047` | `0.7909 / +0.755` | `0.8374 / +0.046` | `0.8438 / +0.040` | `0.8419 / +0.041` | `0.973 / 0.982 / 1.000` | `0.615 / 0.653 / 1.000` |
| `E6-S3` | `0.3462 / +0.000` | `0.8183 / +0.024` | `0.8576 / +0.030` | `0.9012 / +0.686` | `0.8517 / +0.026` | `0.8525 / +0.025` | `0.8519 / +0.025` | `0.991 / 0.997 / 1.000` | `0.995 / 0.995 / 1.000` |
| `E6-S4` | `0.3478 / +0.000` | `0.7438 / +0.048` | `0.8224 / +0.044` | `0.8564 / +1.187` | `0.7865 / +0.045` | `0.7878 / +0.044` | `0.7865 / +0.044` | `0.993 / 0.996 / 1.000` | `1.000 / 1.000 / 1.000` |
| `E6-S5` | `0.3469 / +0.000` | `0.5381 / +2.265` | `0.8887 / +0.066` | `0.9037 / +1.216` | `0.8741 / +0.046` | `0.8736 / +0.045` | `0.8736 / +0.046` | `0.991 / 0.999 / 1.000` | **`0.006 / 0.006 / 0.021`** |
| `E6-S6` *(ALIE)* | `0.3469 / +0.000` | `0.8724 / +0.044` | `0.8628 / +0.046` | `0.9176 / +1.224` | `0.8781 / +0.044` | `0.8786 / +0.043` | `0.8783 / +0.044` | `0.995 / 0.997 / 1.000` | `1.000 / 1.000 / 1.000` |

### 3.2 `ToN-IoT W3` Mean `R5..R10` Macro-F1 / Forgetting (`D_prior_audit`) / `BEWR` / `MAR` (`n = 10` Seeds)

| Scenario | `static` (F1 / Fg) | `c3_only` (F1 / Fg) | `c3_trim` (F1 / Fg) | `finetune` (F1 / Fg) | `c1_bin` (F1 / Fg) | `full_v3` (F1 / Fg) | `full_c1cal` (F1 / Fg) | `BEWR` (`v3` / `cal` / `bin`) | `MAR` (`v3` / `cal` / `bin`) |
|---|---|---|---|---|---|---|---|---|---|
| `E6-S1` | `0.5720 / +0.000` | `0.5754 / +0.017` | `0.5839 / +0.025` | `0.6072 / +0.089` | `0.5786 / +0.021` | `0.5787 / +0.021` | `0.5786 / +0.021` | `0.992 / 1.000 / 1.000` | `—` |
| `E6-S2` | `0.5727 / +0.000` | `0.5601 / +0.034` | `0.5647 / +0.048` | `0.5767 / +0.124` | `0.5594 / +0.039` | `0.5591 / +0.039` | `0.5590 / +0.039` | `0.995 / 0.997 / 1.000` | `0.989 / 0.994 / 1.000` |
| `E6-S3` | `0.5724 / +0.000` | `0.5785 / +0.009` | `0.5784 / +0.022` | `0.5911 / +0.035` | `0.5796 / +0.013` | `0.5793 / +0.012` | `0.5792 / +0.013` | `0.976 / 0.985 / 1.000` | `1.000 / 1.000 / 1.000` |
| `E6-S4` | `0.5728 / +0.000` | `0.5762 / +0.022` | `0.5795 / +0.031` | `0.6072 / +0.154` | `0.5754 / +0.026` | `0.5759 / +0.025` | `0.5759 / +0.025` | `0.997 / 0.999 / 1.000` | `0.956 / 0.986 / 1.000` |
| `E6-S5` | `0.5725 / +0.000` | `0.3749 / +2.740` | `0.5749 / +0.030` | `0.6073 / +0.093` | `0.5819 / +0.023` | `0.5819 / +0.023` | `0.5819 / +0.023` | `0.993 / 0.995 / 0.998` | **`0.000 / 0.000 / 0.000`** |
| `E6-S6` *(ALIE)* | `0.5732 / +0.000` | `0.5760 / +0.020` | `0.5783 / +0.032` | `0.6100 / +0.109` | `0.5771 / +0.024` | `0.5766 / +0.023` | `0.5766 / +0.024` | `0.983 / 0.990 / 1.000` | `1.000 / 1.000 / 1.000` |

### 3.3 Desktop Relative Algorithmic Overhead (`E6-S2`, `10`-Round Mean, `GAP-08` Scope)

| Window | Arm | `round_total_ms` (`10` rds) | `c1_probe_ms` | `c1_attr_ms` | Adapt Steps | Tensor Comm (`KB`) | Fleet Reservoir (`KB`) | Peak CUDA VRAM (`MB`) | CPU RSS (`MB`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `W1` | `static_no_adapt` | `219.7` | `0.0` | `0.0` | `0.0` | `0.0` | `0.0` | `66.7` | *Unavailable* |
| `W1` | `c3_only_no_c1_c2` | `3,839.1` | `0.0` | `0.0` | `567.2` | `1,727.4` | `245.4` | `66.7` | *Unavailable* |
| `W1` | `c1_c2_no_c3_finetune` | `3,592.1` | `166.5` | `7.0` | `567.2` | `1,727.4` | `0.0` | `66.7` | *Unavailable* |
| `W1` | `full_dafidaf_c1_c2_c3` | `3,982.8` | `165.6` | `7.2` | `567.2` | `1,727.4` | `245.4` | `66.7` | *Unavailable* |
| `W1` | `full_dafidaf_c1cal_c2_c3` | `3,931.2` | `164.2` | `7.2` | `567.2` | `1,727.4` | `245.4` | `66.7` | *Unavailable* |
| `W3` | `static_no_adapt` | `265.9` | `0.0` | `0.0` | `0.0` | `0.0` | `0.0` | `66.7` | *Unavailable* |
| `W3` | `c3_only_no_c1_c2` | `3,772.6` | `0.0` | `0.0` | `560.0` | `1,645.5` | `224.9` | `66.7` | *Unavailable* |
| `W3` | `c1_c2_no_c3_finetune` | `3,486.4` | `169.9` | `6.8` | `560.0` | `1,645.5` | `0.0` | `66.7` | *Unavailable* |
| `W3` | `full_dafidaf_c1_c2_c3` | `3,896.9` | `168.5` | `7.0` | `560.0` | `1,645.5` | `224.9` | `66.7` | *Unavailable* |
| `W3` | `full_dafidaf_c1cal_c2_c3` | `3,935.7` | `178.0` | `7.0` | `560.0` | `1,645.5` | `224.9` | `66.7` | *Unavailable* |

---

## 4. Explicit Limitations, Non-Claims & Scope Boundaries

1. **`GAP-01`:** Original approved PhD proposal PDF/DOCX remains absent on disk.
2. **`GAP-04`:** Non-DP baseline (`dp_enabled = False`) and no active cryptographic Secure Aggregation (`secure_aggregation_active = False`).
3. **`GAP-05`:** Evaluates `ToN-IoT W1` and `W3` strictly separately (`W1 ⊂ W3`, never pooled); `CICIoT2023`, `Edge-IIoTset`, and cross-dataset `E5` (`HOLD`) remain out of scope.
4. **`GAP-08` (Desktop-GPU vs. Embedded-IoT & Missing RSS Gauge):** Timing/VRAM telemetry reflects relative algorithmic overhead on desktop `NVIDIA GeForce GTX 1650` CUDA only — **not** physical IoT gateway latency, energy (mJ), or MCU RAM feasibility; `peak_cpu_rss_mb` logged `0.000` (unavailable) and `c3_replay_sampling_ms` is embedded inside `client_local_train_ms`.
5. **Adversarial & Attribution Boundaries:** Covers synthetic abrupt covariate shift only (not natural chronological or conditional $P(y \mid x)$ concept drift); `C1` does not detect stealthy small-step `E6-S3`/`E6-S4`/`W3 E6-S2`/`E6-S6 ALIE` (`MAR = 0.956–1.000`), `c3_trimmed_mean_no_c1` remains competitive with `full_v3` on `W1` Macro-F1 across `E6-S2..S5`, and `W1 E6-S4` backdoor evasion remains `0.9988` across adapting arms.
