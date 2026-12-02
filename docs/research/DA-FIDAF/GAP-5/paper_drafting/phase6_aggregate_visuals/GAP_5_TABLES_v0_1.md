# DA-FIDAF `EXP-GAP-5` — Publication-Ready Aggregate Tables (`v0.1`)

**Document Status:** `v0.1` / `2026-12-03`  
**Target Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_2.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_2.md) *(untouched)*  
**Provenance & Aggregate-Only Guarantee:** Every value in Tables 1–7 is transcribed verbatim from committed repository aggregate sources (`EXP_GAP_5_Protocol_v2_0.md` `4b59bed6...`, `GAP_5_FINAL_EXPERIMENT_REPORT.md` `e3c08e1c...`, `GAP_5_POST_PILOT_AUDIT_REPORT.md` `6a854f9a...`, `GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md` `72692eaf...`, and `GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md` `0be56702...`). Zero Gate 2 raw run outputs were accessed, zero values were inferred or recalculated, and zero per-seed or per-round data are exposed.

---

## Table 1 — Corpus, Feature-Set, and Deterministic Split Configuration

**Source Provenance:** [`EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) §1.3, §3.1, §3.2 (`SHA-256: 4b59bed6...`).

| Corpus (`PARTITION_ID`) | Evaluation Mode & Split Design | Feature Schema (`in_dim` / `CompactMLP` Params) | Train Rows (Benign / Attack) | Val Rows (Benign / Attack) | Test Rows (Benign / Attack) | Total Kept Rows & Class Ratio | Leakage / Integrity Guard |
|---|---|---|---:|---:|---:|---|---|
| **`CICIoT2023`** (`51`) | Closed-loop `E6` (binary only); `stride = 200` (`45,019,234` scanned, `9` malformed skipped); `BLAKE2b-128` 39-feature hash-grouped `70/15/15` | Canonical `39` (`in_dim = 39`, `n_miss_ind = 0`, `4,865` params, `19,460 B`) | `157,559` (`3,644` / `153,915`) | `33,763` (`781` / `32,982`) | `33,763` (`781` / `32,982`) | **`225,085`** (`5,206` B / `219,879` A; `42.24:1`) | `3` binary-conflict groups (`12` rows) dropped; `Tr ∩ Va = Tr ∩ Te = Va ∩ Te = 0` hash overlap; `X_test` `100%` untouched. |
| **`Edge-IIoTset` Design B** (`52`) | Standalone static Base-FL (`T_base = 10`, `K = 10`); `19` integrity-verified CSVs (`8` N + `11` A; `5` files excluded); capture-order `70/15/15` + `2%` raw boundary buffers; proportional `25k/15k` `np.linspace` caps | `Clean-19` (`19` feats, `3,585` params) vs. `TCP-7` (`7` feats, `2,817` params) | `242,514` (`140,000` / `102,514`) | `51,967` (`30,000` / `21,967`) | `51,969` (`30,000` / `21,969`) | **`346,450`** (`57.73%` N / `42.27%` A; `1.37:1`) | Live `buf >= max_timestamp_inversion_span(f) + 1` verified `19/19` (min margin `+19` on `OS_Fingerprinting`); `0` non-finite cells. |
| **`Edge-IIoTset` Design A (A-1)** (`54`) | Standalone static Base-FL (`T_base = 10`, `K = 10`); whole-file disjoint holdout (`Train`: `9` files, `Val`: `5` files incl. `DDoS_HTTP_Flood`, `Test`: `5` files); `25k/15k` `np.linspace` caps | `Clean-19` (`19` feats, `3,585` params) vs. `TCP-7` (`7` feats, `2,817` params) | `175,000` (`100,000` / `75,000`) | `95,000` (`50,000` / `45,000`) | `76,926` (`50,000` / `26,926`) | **`346,926`** (Test `65.00%` N / `35.00%` A; `1.86:1`) | `0` file overlap across splits; **Design A & Design B strictly separated (never pooled)**. |

---

## Table 2 — Experimental Arm Matrix, Preprocessing Regimes & Disjoint Run Accounting

**Source Provenance:** [`EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) §5.1–§5.3 (`4b59bed6...`); [`GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md`](../../GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md) §2 (`0be56702...`).

| `ARM_ID` | Arm Name | Corpus | Preprocessing (`PREP_ID`) | Configuration (`C1` / `C2` / `C3`) | Scenarios (`n = 10` seeds) | Confirmatory Runs | Analysis Role |
|---:|---|---|---|---|---|---:|---|
| `0` | `static_no_adapt` | `CICIoT2023` | `log1p [-20,20]` (`1`) | Static $M_t \equiv M_0$ (`0` steps) | `E6-S0, S1, S2, S5` | `40` | `F1` baseline |
| `1` | `c3_only_no_c1_c2` | `CICIoT2023` | `log1p [-20,20]` (`1`) | `C1` OFF, `WeightedFedAvg`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | `F2` baseline |
| `2` | `c3_trimmed_mean_no_c1` | `CICIoT2023` | `log1p [-20,20]` (`1`) | `C1` OFF, `TrimmedMean(0.20)`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | Exploratory (outside Holm) |
| `3` | `c1_c2_no_c3_finetune` | `CICIoT2023` | `log1p [-20,20]` (`1`) | Frozen `v3` `C1+C2` `0.5/0.5`, `fine_tune` (`64/0`) | `E6-S0, S1, S2, S5` | `40` | `F3` baseline |
| `4` | `c1_binary_c3_no_c2_tiers` | `CICIoT2023` | `log1p [-20,20]` (`1`) | Frozen `v3` binary `0/1` `C2`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | Exploratory (outside Holm) |
| `5` | `full_dafidaf_c1_c2_c3` | `CICIoT2023` | `log1p [-20,20]` (`1`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | Primary treatment (`F1–F3, F6`); `F4–F5` baseline |
| `6` | `full_dafidaf_c1_c2_c3_minaware` | `CICIoT2023` | `log1p [-20,20]` (`1`) | Frozen `v3` 4-tier `C1+C2`, `7B` `16/16` replay | `E6-S0, S1, S2, S5` | `40` | `F4` & `F5` treatment |
| `7` | `sens_clip10_static` | `CICIoT2023` | `log1p [-10,10]` (`2`) | Static $M_t \equiv M_0$ | `E6-S1` | `10` | Exploratory within-regime static |
| `8` | `sens_clip10_full_dafidaf` | `CICIoT2023` | `log1p [-10,10]` (`2`) | Frozen `v3` 4-tier `C1+C2`, prop. `C3` | `E6-S1` | `10` | `F6` clip comparator |
| `9` | `sens_robust_static` | `CICIoT2023` | `RobustScaler` (`3`) | Static $M_t \equiv M_0$ | `E6-S1` | `10` | Exploratory within-regime static |
| `10` | `sens_robust_full_dafidaf` | `CICIoT2023` | `RobustScaler` (`3`) | Frozen `v3` 4-tier `C1+C2`, prop. `C3` | `E6-S1` | `10` | `F6` scaler comparator |
| `11–13` | `edge_b_{clean19_log1p20, tcp7_log1p20, clean19_robust}` | `Edge Design B` | `PREP_ID 1, 1, 3` | Standalone static Base-FL ($M_0$ only) | `static_base_fl` | `30` | `F7` comparisons |
| `14–16` | `edge_a_{clean19_log1p20, tcp7_log1p20, clean19_robust}` | `Edge Design A` | `PREP_ID 1, 1, 3` | Standalone static Base-FL ($M_0$ only) | `static_base_fl` | `30` | `F8` comparisons |
| **Total** | **`17` Arms (`3` Corpora)** | — | — | **Excludes `30` shared `CIC` $M_0$ anchors & `2` Gate 1 pilot runs** | **`410` Gate 2 jobs** | **`380`** | **Cumulative disjoint total: `5,665 + 380 = 6,045`** |

---

## Table 3 — Pre-Registered Corpus-Separated Holm-Bonferroni Plan (`8` Families, `20` Primary Tests)

**Source Provenance:** [`EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) §6.2 (`4b59bed6...`). All tests use `n = 10` matched seeds (`SEEDS_10`), paired Student-$t$ (`df = 9`), companion exact two-sided Wilcoxon (`p_min = 0.001953`), and directional step-down Holm adjustment within each corpus-separated family.

| Corpus | Family ID | `m` | Primary Metric (Favorable Direction) | Pre-Registered Matched-Seed Pairs `(Treatment vs. Baseline, Scenario)` |
|---|---|---:|---|---|
| `CICIoT2023` | `F1_CIC_RECOVERY` | `3` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf, static_no_adapt)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F2_CIC_DEFENSE` | `2` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf, c3_only_no_c1_c2)` on `{E6-S2, E6-S5}` |
| `CICIoT2023` | `F3_CIC_FORGET` | `3` | `final_prior_audit_forgetting_delta` (`< 0`) | `(full_dafidaf, c1_c2_no_c3_finetune)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` | `3` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_minaware, full_dafidaf)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` | `3` | `final_prior_audit_forgetting_delta` (`< 0`) | `(full_minaware, full_dafidaf)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F6_CIC_PREP_CLIP_SENS` | `2` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(log1p20, sens_clip10)` & `(log1p20, sens_robust)` on `E6-S1` |
| `Edge Design B` | `F7_EDGE_B_SENS` | `2` | `x_test_m0_macro_f1_fixed050` (two-sided; `> 0` = `Clean-19` higher) | `(clean19_log1p20, tcp7_log1p20)` & `(clean19_log1p20, clean19_robust)` |
| `Edge Design A` | `F8_EDGE_A_SENS` | `2` | `x_test_m0_macro_f1_fixed050` (two-sided; `> 0` = `Clean-19` higher) | `(clean19_log1p20, tcp7_log1p20)` & `(clean19_log1p20, clean19_robust)` |

---

## Table 4 — Master Primary Confirmatory Holm-Bonferroni Results (`20 / 20` Tests)

**Source Provenance:** [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) §2 (`e3c08e1c...`), independently recomputed to `<= 5.0e-7` with `0` tier mismatches in [`GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md`](../../GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md) §1 (`72692eaf...`). **Outcome tally:** `3` `CONFIRMATORY_HOLM_FAVORABLE` | `7` `CONFIRMATORY_HOLM_ADVERSE` | `1` `EXPLORATORY_RAW_ONLY` *(adverse)* | `9` `NS`.

| Corpus | Family (`m`) | Scenario | Treatment vs. Baseline | Metric (Fav.) | Treat Mean ± SD | Base Mean ± SD | Mean Diff (`95% CI`) | $d_z$ | Raw $p$ ($p_{\text{Wilc}}$) | $p_{\text{Holm}}$ | Tier |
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

## Table 5 — `CICIoT2023` Closed-Loop `E6` Aggregate Descriptive Telemetry (Primary & Sensitivity Arms)

**Source Provenance:** [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) §3.1 (`e3c08e1c...`; `n = 10` seeds per row).  
*Notes:* Columns `F1@tau_val`, `X_test F1@0.50`, `X_test ECE`, `BEWR`, `BFQR`, `MAR`, `mal_recall`, and `E6-S0` savings are **Secondary / Exploratory** (outside primary Holm). Exploratory ablations `ARM 2` (`c3_trimmed_mean_no_c1`: `E6-S5 F1@0.50 = 0.7996 ± 0.0401`) and `ARM 4` (`c1_binary_c3_no_c2_tiers`: `E6-S5 F1@0.50 = 0.8040 ± 0.0331`) are disclosed per `Q5` (`T2`) and reserved in full for Supplementary Material. High `F1@tau_val` SD (`0.1872–0.2557`) reflects threshold-calibration instability (`T4`).

| Scenario | Arm (`ID`) & Prep | `F1@0.50` (`R5–R10`, Primary) | `F1@tau_val` (Sec.) | Forgetting $\Delta$ (Primary) | `X_test F1@0.50` (Sec.) | `X_test ECE` (Sec.) | Attribution / Safety / Savings Telemetry |
|---|---|---:|---:|---:|---:|---:|---|
| `E6-S0` | Primary arms `0–6` (`log1p20`) | `0.7855 ± 0.1033` | `0.7491 ± 0.2553` | `+0.0000` | `0.7892` | `0.0132` | Stationary savings = **`1.0000 ± 0.0000`** (`0` false alarms) |
| `E6-S1` | `ARM 0` `static_no_adapt` (`log1p20`) | `0.7673 ± 0.1035` | `0.7358 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S1` | `ARM 3` `c1_c2_no_c3_finetune` (`log1p20`) | `0.8089 ± 0.0370` | `0.7437 ± 0.2536` | `-0.0191 ± 0.0916` | `0.8167` | `0.0192` | `BEWR=0.9618`, `BFQR=0.0000`, `0` vetoes |
| `E6-S1` | `ARM 5` `full_dafidaf_c1_c2_c3` (`log1p20`) | `0.8032 ± 0.0386` | `0.7400 ± 0.2523` | `-0.0162 ± 0.0941` | `0.8127` | `0.0204` | **`PASS`** (`BEWR=0.9774`, `BFQR=0.0017`, `0` vetoes) |
| `E6-S1` | `ARM 6` `full_dafidaf_minaware` (`log1p20`) | `0.7844 ± 0.0329` | `0.7194 ± 0.2450` | `+0.0283 ± 0.0980` | `0.7917` | `0.0310` | **`PASS`** (`BEWR=0.9905`, `BFQR=0.0000`, `pools<16∈{0..3}`) |
| `E6-S1` | `ARM 8` `sens_clip10_full_dafidaf` (`log1p10`) | `0.8000 ± 0.0412` | `0.7394 ± 0.2520` | `-0.0166 ± 0.0935` | `0.8111` | `0.0205` | **`PASS`** (`BEWR=0.9725`, `BFQR=0.0035`, `0` vetoes) |
| `E6-S1` | `ARM 10` `sens_robust_full_dafidaf` (`robust`) | `0.8135 ± 0.0266` | `0.7497 ± 0.2557` | `-0.0180 ± 0.0933` | `0.8178` | `0.0188` | **`PASS`** (`BEWR=0.9896`, `BFQR=0.0000`, `0` vetoes) |
| `E6-S2` | `ARM 0` `static_no_adapt` (`log1p20`) | `0.7667 ± 0.1042` | `0.7358 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S2` | `ARM 1` `c3_only_no_c1_c2` (`log1p20`) | `0.7970 ± 0.0248` | `0.7331 ± 0.2500` | `-0.0135 ± 0.0891` | `0.7970` | `0.0258` | `MAR=1.0000` (unprotected; did not collapse) |
| `E6-S2` | `ARM 3` `c1_c2_no_c3_finetune` (`log1p20`) | `0.7995 ± 0.0254` | `0.7367 ± 0.2513` | `-0.0173 ± 0.0868` | `0.7987` | `0.0243` | `MAR=0.9593`, `mal_recall=0.0000`, `BEWR=0.9785` |
| `E6-S2` | `ARM 5` `full_dafidaf_c1_c2_c3` (`log1p20`) | `0.7969 ± 0.0260` | `0.7342 ± 0.2503` | `-0.0143 ± 0.0910` | `0.8007` | `0.0243` | `MAR=0.7671`, `mal_recall=0.0357`, `BEWR=0.9847` |
| `E6-S2` | `ARM 6` `full_dafidaf_minaware` (`log1p20`) | `0.7741 ± 0.0340` | `0.7112 ± 0.2422` | `+0.0316 ± 0.0919` | `0.7793` | `0.0373` | `MAR=0.8704`, `mal_recall=0.0000`, `BEWR=0.9956` |
| `E6-S5` | `ARM 0` `static_no_adapt` (`log1p20`) | `0.7672 ± 0.1042` | `0.7357 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S5` | `ARM 1` `c3_only_no_c1_c2` (`log1p20`) | `0.5911 ± 0.1073` | `0.5080 ± 0.1872` | `+0.2187 ± 0.2261` | `0.5131` | `0.0649` | `MAR=1.0000` (collapses under `sign_flip`) |
| `E6-S5` | `ARM 3` `c1_c2_no_c3_finetune` (`log1p20`) | `0.8095 ± 0.0346` | `0.7440 ± 0.2537` | `-0.0196 ± 0.0926` | `0.8165` | `0.0186` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9830` |
| `E6-S5` | `ARM 5` `full_dafidaf_c1_c2_c3` (`log1p20`) | `0.8040 ± 0.0346` | `0.7409 ± 0.2526` | `-0.0142 ± 0.0915` | `0.8084` | `0.0223` | **`MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9860`, `BFQR=0.0036`** |
| `E6-S5` | `ARM 6` `full_dafidaf_minaware` (`log1p20`) | `0.7849 ± 0.0316` | `0.7192 ± 0.2449` | `+0.0272 ± 0.0981` | `0.7916` | `0.0306` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9863` |

---

## Table 6 — `Edge-IIoTset` Static Base-FL Aggregate Results & Committed Per-File Recall Highlights

**Source Provenance:** [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) §3.2 (`e3c08e1c...`; `n = 10` seeds per arm; `60` standalone static runs total).  
*Notes:* Per `T3`, `DDoS_HTTP_Flood_attack.csv` is assigned to `Design A` **Val** (not Test), so `Design A` non-significance (`F8`) does not prove protocol-shortcut non-transfer. Per `T5`, `SD = 0.0000` on `Design B` `Clean-19` `F1@tau_val` and `ROC-AUC` reflects 4-decimal rounding of committed aggregates.

| Corpus | Arm (`ID`) & Prep | `X_test F1@0.50` (Primary) | `X_test F1@tau_val` (Sec.) | `X_test ROC-AUC` (Sec.) | `X_test ECE` (Sec.) | Committed Per-File Recall Highlights (`fixed050`) |
|---|---|---:|---:|---:|---:|---|
| `Edge Design B` | `ARM 11` `edge_b_clean19_log1p20` | `0.7741 ± 0.0016` | `0.7771 ± 0.0000` | `0.8619 ± 0.0000` | `0.0314 ± 0.0146` | `DDoS_HTTP_Flood = 0.5836`; Normal TNR `0.923–0.931` |
| `Edge Design B` | `ARM 12` `edge_b_tcp7_log1p20` | `0.7634 ± 0.0020` | `0.7661 ± 0.0020` | `0.8449 ± 0.0043` | `0.0355 ± 0.0190` | **`DDoS_HTTP_Flood = 0.3900` (`-0.1936`)**; Normal TNR `0.916–0.924` |
| `Edge Design B` | `ARM 13` `edge_b_clean19_robust` | `0.7744 ± 0.0018` | `0.7771 ± 0.0000` | `0.8619 ± 0.0000` | `0.0320 ± 0.0162` | `DDoS_HTTP_Flood = 0.5918`; Normal TNR `0.916–0.926` |
| `Edge Design A` | `ARM 14` `edge_a_clean19_log1p20` | `0.7056 ± 0.0059` | `0.7074 ± 0.0052` | `0.8111 ± 0.0021` | `0.0380 ± 0.0229` | `OS_Fing = 0.8651`; `Ransom = 0.5597`; `XSS = 0.2814`; Normal `0.968` |
| `Edge Design A` | `ARM 15` `edge_a_tcp7_log1p20` | `0.7065 ± 0.0058` | `0.6919 ± 0.0392` | `0.8111 ± 0.0019` | `0.0460 ± 0.0264` | `OS_Fing = 0.8651`; `Ransom = 0.5597`; `XSS = 0.2955`; Normal `0.962` |
| `Edge Design A` | `ARM 16` `edge_a_clean19_robust` | `0.7067 ± 0.0058` | `0.7085 ± 0.0045` | `0.8119 ± 0.0014` | `0.0408 ± 0.0250` | `OS_Fing = 0.8651`; `Ransom = 0.5597`; `XSS = 0.2961`; Normal `0.962` |

---

## Table 7 — Two-Gate Reproducibility, Audit Governance & Scope Limitations Summary

**Source Provenance:** [`GAP_5_POST_PILOT_AUDIT_REPORT.md`](../../GAP_5_POST_PILOT_AUDIT_REPORT.md) §2–§3 (`6a854f9a...`); [`GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md`](../../GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md) §1 (`72692eaf...`); [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) §3.3, §4 (`e3c08e1c...`).

| Governance / Validity Dimension | Verified Evidence | Mandatory Disclosure / Scope Boundary |
|---|---|---|
| **Pre-Execution Unit Tests & Remediation** | `13 / 13` unit tests `PASS` (`12` §7.2 protocol tests + `test_ece_10bin_gap3_binary_parity` regression test after fixing `B-PA-1` ECE formula prior to Gate 2). | `B-PA-1` affected secondary ECE only; primary metrics were unaffected per Post-Pilot Re-Audit (`PASS`). |
| **Gate 1 Determinism Pilot (`2` Excluded Runs)** | `CICIoT2023 / E6-S2 / ARM 6 / PREP 1 / seed 42` from scratch on `GTX 1650` CUDA: **`0.000e+00` bit-exact diff** across `5/5` `.npy` pairs & normalized JSON; `13/13` sidecars. | `is_pilot_excluded_from_confirmatory = true`; excluded from `380`-run ledger total. |
| **Gate 2 Independent Post-Confirmatory Audit** | **`PASS (7 / 7)`**: `457/457` `.sha256` sidecars verified; `20/20` primary Holm tests independently recomputed (`<= 5.0e-7`, `0` tier mismatches); `21/21` immutable anchors intact; `0` guard violations across `380/380` runs (`2,353.344 s` / `39.22 min`; RSS `2,001.02–4,082.39 MiB`; VRAM `67.15–84.00 MiB`). | Desktop `GTX 1650` telemetry measures relative algorithmic overhead only (`GAP-08`: NOT embedded IoT feasibility). |
| **Hard Scope Guardrails (Non-Claims)** | Strictly Non-DP (`dp_enabled = False`), `secure_aggregation_active = False`, binary `CICIoT2023`, static `Edge-IIoTset`, `K = 10`, `n = 10`. | No `E5` cross-dataset transfer (`HOLD`); `Edge` synthetic covariate shift `UNRESOLVED` (`VER-PSI FAIL`); no natural chronological/concept drift; no `7B` benefit; `GAP-01` proposal PDF absent. |
