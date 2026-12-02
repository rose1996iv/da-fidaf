# DA-FIDAF `EXP-GAP-5` — Paper-Drafting Preparation Package

**Package Version / Date:** `v0.2-PREP` / `2026-12-01`  
**Status:** **PREPARATION ONLY. This is not a manuscript.** It is not staged or committed, and it does not change any frozen artifact.  
**Provisional Paper Scope:** **Standalone GAP-5 paper.** The provisional title and scope are researcher-approved drafting decisions, not new experimental claims.  
**Venue / Page Limit:** **Pending researcher decision.** This package remains venue-neutral.  
**Evidence Basis:** Only the GAP-5 artifacts committed in `15dd0359ea74c6d4bb37fab0dca0a74fc9563867`:

| Source | SHA-256 |
|---|---|
| [`EXP_GAP_5_Protocol_v2_0.md`](../EXP_GAP_5_Protocol_v2_0.md) (frozen) | `4b59bed66e56b36b7342980cfcfc0ebc26a14ced662a902683b0408c4e870eed` |
| [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../GAP_5_FINAL_EXPERIMENT_REPORT.md) | `e3c08e1cd31499787cc893054fc3cf238a0d09a76a28b5fea8195f17501baad6` |
| [`GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md) | `72692eaf94b4c2dcea9d2e82720bd7ec3ff57e9a16e86553de5cd766e1af9910` |
| [`GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md`](../GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md) | `0be567020ccf49e23d1de778144b03dbeae035de4d6b54dd512ce4706429ddb5` |
| [`GAP_5_POST_PILOT_AUDIT_REPORT.md`](../GAP_5_POST_PILOT_AUDIT_REPORT.md) | `6a854f9a77dfc9678fe76eb490f7a129a1e35884322356d69907155ff19e129c` |

**Labeling convention used throughout:**

- **`[EVIDENCE: <source §>]`** — stated verbatim or numerically in a committed source.
- **`[INFERENCE]`** — an interpretation by the package author that the sources do not state; the researcher must accept or reject it.
- **`[MISSING]`** — information that is not available in the committed GAP-5 sources.
- **`[CITATION NEEDED]`** — a claim that needs a literature reference. The only citation keys used are the `7` entries already in [`bibliography.bib`](../../../../references/bibliography.bib); no other reference is supplied.

**Researcher-approved drafting constraints:** Use only the committed aggregate evidence in this package; do not access datasets or experiment outputs. Retain verified citations only; any additional reference requires researcher verification before inclusion. Code/data release and any append-only erratum remain pending separate authorization.

---

## 1. Proposed Titles & Supported Contribution Claims

### 1.1 Provisional Standalone-Paper Title (Researcher Decision — `Q1`)
*Multi-Dataset Generalization of a Drift-Aware Federated Intrusion Detection and Attribution Framework: A Pre-Registered Evaluation on CICIoT2023 and Edge-IIoTset*

**Status:** **Provisional, researcher-approved.** GAP-5 is framed here as a standalone paper, not as a program-level GAP-1–GAP-5 synthesis. This framing does not authorize a transfer claim: `E5` remains `HOLD` and the corpora remain separate.

### 1.2 Contribution Claims (Each Mapped to a Ledger Claim ID)

| # | Contribution Claim (Manuscript-Safe Scope) | Ledger Status | Evidence |
|---|---|---|---|
| `C1` | A pre-registered, two-gate (determinism pilot + confirmatory suite), independently audited evaluation protocol for closed-loop federated IDS on two external IoT corpora. It uses `380` disjoint confirmatory runs, `20` corpus-separated Holm tests, bit-exact CUDA reproducibility, and `457/457` integrity sidecars. | `U-B8-01` **supported** | `[EVIDENCE: Audit §1; Post-Pilot §3; Protocol §7]` |
| `C2` | On `CICIoT2023`, `C1 v3 + C2` attribution gives a Holm-confirmed improvement against a magnitude-amplified sign-flip attack relative to unprotected `C3` (`+0.2129` fixed-`0.50` Macro-F1). It also keeps `100.0%` stationary compute savings and passes the pre-registered benign-drift safety criterion. | `U-B8-02` **supported** | `[EVIDENCE: Final §2 row F2/E6-S5; §3.1]` |
| `C3` | Honest falsification: `16/16` minority-aware balanced replay combined with unchanged inverse-prior `pos_weight` degrades both Macro-F1 and forgetting in all `6/6` primary tests. | `U-B8-04` (supported *as falsification*) | `[EVIDENCE: Final §2 rows F4/F5; Protocol §4.2 B4 disclosure]` |
| `C4` | Preprocessing sensitivity on `CICIoT2023`: widening the zero-data-dependent clip from `[-10,10]` to `[-20,20]` gives a confirmed small gain (`+0.0031`), while non-private train-only `RobustScaler` stays ahead by `0.0103`. | `U-B8-05` **supported** | `[EVIDENCE: Final §2 rows F6]` |
| `C5` | On `Edge-IIoTset`, `MQTT`/`HTTP` protocol features inflate capture-order (`Design B`) Macro-F1 by `+0.0107`; the gap does not appear on the unseen-file holdout (`Design A`). | `U-B8-06` **supported** (see caveat `T3` in §5.2) | `[EVIDENCE: Final §2 rows F7/F8; §3.2]` |
| `C6` | Bounded negative results: on `CICIoT2023`, closed-loop recovery over `static` (`F1`), `E6-S2` label-flip defense (`F2`), and replay-over-`fine_tune` forgetting protection (`F3`) are **not** confirmed at `n = 10`. | `U-B8-03` **unsupported** (reported as a negative result) | `[EVIDENCE: Final §2 rows F1–F3]` |

---

## 2. Section-by-Section Paper Outline

| § | Section | Content (Preparation Notes) | Primary Sources |
|---|---|---|---|
| — | **Abstract** | Problem; two external corpora; pre-registered design; the balanced outcome tally of `3` favorable / `7` adverse / `1` exploratory / `9` NS; the headline `C2`/`C3`/`C5` results; and the Non-DP scope. Do not lead with favorable results alone. | Final §1 |
| 1 | **Introduction** | Motivation: drift, Byzantine clients, and Non-IID data in federated IoT IDS `[CITATION NEEDED]`. The generalization gap left by the single-corpus (`ToN-IoT`) evidence from GAP-1 to GAP-4 (`E5: HOLD`). Contributions `C1`–`C6`. | Protocol §2.1; Ledger §3 |
| 2 | **Related Work** | FedAvg `mcmahan2017fedavg`; heterogeneity `li2020fedprox`; Byzantine-robust aggregation `blanchard2017krum`, `yin2018byzantine`; dataset papers `neto2023ciciot2023`, `ferrag2022edgeiiotset`. Drift detection (PSI, Page-Hinkley), continual replay, and protocol-shortcut / dataset-artifact literature are all `[CITATION NEEDED]`. | `bibliography.bib` |
| 3 | **DA-FIDAF Framework (Brief)** | `C1` attribution (frozen `v3`, `0.75/1.15/1.65`), the `C2` 4-tier response with verified-quorum veto, and `C3` replay (`32/32` proportional vs. `7B` `16/16` minority-aware). Summarize the framework, citing GAP-1–GAP-4 for the full derivation. | Protocol §1.3, §4.1–§4.2 |
| 4 | **Datasets & Deterministic Pipelines** | `CICIoT2023` (stride `200`, BLAKE2b hash grouping, binary-only, `42.24:1`); `Edge-IIoTset` (`19` files, `Clean-19` vs. `TCP-7`, `Design B` vs. `Design A`). | Protocol §3.1–§3.2 |
| 5 | **Experimental Design** | `E6` scenarios `S0/S1/S2/S5`; the arm matrix (`11` CIC arms, `6` Edge arms); preprocessing regimes; the CRN seed map; run accounting. | Protocol §4.1, §4.3, §5 |
| 6 | **Statistical Analysis Plan** | Paired Student-`t` + exact Wilcoxon; `8` corpus-separated directional Holm families; the 4-tier labels; the `n = 10` Wilcoxon floor (`0.001953`). | Protocol §6.2 |
| 7 | **Results** | (a) `CICIoT2023` defense and safety; (b) recovery and forgetting (NS); (c) the minority-aware falsification; (d) preprocessing sensitivity; (e) the Edge protocol shortcut. Use §4 of this package as the master table. Briefly disclose that ARM 2 and ARM 4 are exploratory and outside the primary Holm analysis; place their numerical details in supplementary material. | Final §2–§3; Protocol §6.2 |
| 8 | **Reproducibility & Integrity** | Gate 1 bit-exact pilot (including the `B-PA-1` ECE fix disclosure), the `7/7` audit, sidecars, provenance anchors. | Post-Pilot; Audit |
| 9 | **Discussion** | Why minority-aware replay over-corrects (`~3.5:1` effective weighting, `[EVIDENCE: Protocol §4.2]`); the trimmed-mean vs. attribution question (§5.2 `T2`); what the shortcut finding means for benchmark validity. | Final §1; this package §5 |
| 10 | **Limitations & Threats to Validity** | All of §5 of this package. | Protocol §2.2; Final §4 |
| 11 | **Conclusion** | Restate the scope-bounded claims only. | Ledger §3 |
| — | **Data/Code Availability** | **Pending institutional and IP approval.** Do not publish or release the external runner, tests, datasets, or run outputs under this package. | Citation policy; §8 `Q6` |

---

## 3. Methods & Evaluation Details (Grounded in Frozen Protocol `v2.0`)

### 3.1 Datasets `[EVIDENCE: Protocol §3]`
- **`CICIoT2023`** `neto2023ciciot2023`: `63` merged shards with `45,019,234` valid rows (`9` malformed rows skipped). A global stride of `200` yields `225,097` sampled rows. BLAKE2b-128 hashing on the `39` canonical `<f8` features drops `3` binary-conflict groups (`12` rows), leaving `225,085` rows in `189,779` groups (`5,206` benign / `219,879` attack, `42.24:1`). The group-disjoint stratified `70/15/15` split gives Train `157,559` / Val `33,763` / Test `33,763`, with `0` cross-split hash overlap. Labels are binary only; `6,540` intra-Attack raw-34 conflict groups are retained.
- **`Edge-IIoTset`** `ferrag2022edgeiiotset`: `19` integrity-verified files (`8` Normal + `11` Attack). `5` files are excluded (`4` integrity failures + `DDoS_ICMP_Flood` all-zero).
  - **`Design B`** (capture order): per-file contiguous `70/15/15` blocks with a `2%` buffer at each boundary, verified against `MAX_INVERSION_SPAN` (minimum margin `+19`). Proportional `25k/15k` caps via `np.linspace` give Train `242,514` / Val `51,967` / Test `51,969`.
  - **`Design A`** (whole-file holdout): Train files `{1,2,6,8,9,11,13,16,18}`, Val `{4,5,10,14,17}`, Test `{3,7,12,15,19}` → Train `175,000` / Val `95,000` / Test `76,926`.
- **Feature sets:** `CICIoT2023` `d = 39`. Edge `Clean-19` (`d = 19`, includes `HTTP`/`MQTT` fields) vs. `TCP-7` (`d = 7`, pure TCP slice `[4..10]`).

### 3.2 Preprocessing `[EVIDENCE: Protocol §3.3]`
- **Primary:** `fixed_domain_log1p` with Policy B non-finite handling (`NaN→0`, `±Inf→±clip`), signed `log1p`, clipped to `[-20,20]`; no data-dependent fitting ($\epsilon_{\text{preprocess}} = 0.0$).
- **Sensitivity arms:** `[-10,10]` (`CICIoT2023` only; this clip saturates `43.78%` of `Rate` pre-shift), and train-only `RobustScaler` (`TrainOnlyPreprocessor`, median/IQR, clip `20`) on all three corpora.
- Within a corpus, every regime uses identical sample membership and client partitions.

### 3.3 Federated Training & Closed-Loop `E6` `[EVIDENCE: Protocol §1.3, §4.1]`
- **Model:** `CompactMLP` (`64→32→1`, LayerNorm, GELU, Dropout `0.10`) with `4,865` / `3,585` / `2,817` parameters (CIC / Clean-19 / TCP-7).
- **Base-FL setup:** `K = 10` simulated logical gateways, `Dir(0.5)` label skew, `T_base = 10`, `2` local epochs, `AdamW(5e-3)`, clamped per-client `pos_weight`, sample-weighted FedAvg.
- **`E6` (CIC only):** rounds `R1–R3` are clean and `R4–R10` are active.
  - `S0`: stationary.
  - `S1`: shift of `+1.5 + N(0, 0.1²)` on `[Rate, Tot sum, Max]` for `k ∈ {2..9}`.
  - `S2`: `S1` plus a `40%` label flip on `k ∈ {0,1}`.
  - `S5`: `S1` plus a `−8.0×` scaled sign-flipped update on `k ∈ {0,1}`.
- **Per-round mechanics:** drift is proposed via PSI (`0.25`, `5` bins) OR Page-Hinkley; quorum `q_min = 3`; `8` local adaptation steps × `64` samples; `C2` aggregation is `0.5·WeightedFedAvg + 0.5·TrimmedMean(0.15)`.
- **Arms:** `11` CIC arms (`0–10`) and `6` Edge static arms (`11–16`). Arms `3` (`fine_tune`), `1` (no `C1`/`C2`), `2` (`TrimmedMean(0.20)`, no `C1`), and `4` (binary `C2`) serve as ablations.
- **Excluded scenarios:** `S4` (backdoor) and `S6` (ALIE) `[EVIDENCE: Protocol §4.1]`.

### 3.4 Metrics & Statistics `[EVIDENCE: Protocol §6]`
- **Primary metrics:**
  - CIC utility: mean pre-adaptation fixed-`0.50` Macro-F1 over `R5–R10`.
  - CIC forgetting: $\mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$ (`< 0` favorable).
  - Edge: untouched-`X_test` fixed-`0.50` Macro-F1 of static `M_0`.
- **Secondary metrics (outside Holm):** `tau_val` Macro-F1, ROC-AUC, PR-AUC, ECE, Brier, `BEWR`/`BFQR`/`MAR`, and per-file recall.
- **Tests:** `n = 10` matched seeds, paired Student-`t` (`df = 9`) + exact two-sided Wilcoxon, and directional step-down Holm within `8` corpus-separated families (`m = 2–3`, `20` tests total). Holm `[CITATION NEEDED]`; Wilcoxon `[CITATION NEEDED]`.
- **`E6-S1` benign-safety criterion:** `PASS` if `BEWR ≥ 0.90`, `BFQR ≤ 0.05`, and `0` vetoes.

### 3.5 Integrity Procedure `[EVIDENCE: Protocol §7; Post-Pilot; Audit]`
- **Gate 1:** `2` excluded pilot runs (`CIC / E6-S2 / ARM 6 / seed 42`) with a `0.000e+00` difference across `5/5` arrays.
- **Remediation disclosure:** blocking defect `B-PA-1` (ECE formula) was fixed before the confirmatory runs and is covered by a regression test (`13/13` tests pass).
- **Gate 2:** `410` jobs completed in `39.22 min` on a GTX 1650.
- **Independent audit:** `7/7` dimensions pass, and Holm results were recomputed to `≤ 5.0e-7`.

---

## 4. Master Results Table (`20` Primary Holm Tests) `[EVIDENCE: Final §2 / stage_b8_paired_stats_holm.csv]`

### 4.1 Holm-Confirmatory Favorable (`3`)
| Family | Scenario / Corpus | Comparison | Mean Diff (`95% CI`) | $d_z$ | $p_{\text{Holm}}$ |
|---|---|---|---:|---:|---:|
| `F2_CIC_DEFENSE` | `E6-S5` / CIC | `full_dafidaf` vs `c3_only` | `+0.2129` (`[+0.1400, +0.2857]`) | `+2.090` | `0.000196` |
| `F6_CIC_PREP_CLIP_SENS` | `E6-S1` / CIC | `log1p20` vs `clip10` | `+0.0031` (`[+0.0006, +0.0056]`) | `+0.902` | `0.0380` |
| `F7_EDGE_B_SENS` | static / Edge B | `Clean-19` vs `TCP-7` | `+0.0107` (`[+0.0096, +0.0117]`) | `+7.506` | `<1e-8` |

### 4.2 Holm-Confirmatory Adverse (`7`)
| Family | Scenario / Corpus | Comparison | Mean Diff (`95% CI`) | $d_z$ | $p_{\text{Holm}}$ |
|---|---|---|---:|---:|---:|
| `F4_CIC_MINAWARE_F1` | `E6-S1` / CIC | `minaware` vs `full_dafidaf` (F1) | `-0.0188` (`[-0.0245, -0.0131]`) | `-2.372` | `6.56e-5` |
| `F4_CIC_MINAWARE_F1` | `E6-S2` / CIC | `minaware` vs `full_dafidaf` (F1) | `-0.0228` (`[-0.0296, -0.0160]`) | `-2.408` | `6.56e-5` |
| `F4_CIC_MINAWARE_F1` | `E6-S5` / CIC | `minaware` vs `full_dafidaf` (F1) | `-0.0191` (`[-0.0237, -0.0145]`) | `-2.966` | `1.82e-5` |
| `F5_CIC_MINAWARE_FORGET` | `E6-S1` / CIC | `minaware` vs `full_dafidaf` (forget.) | `+0.0446` (`[+0.0405, +0.0486]`) | `+7.817` | `<1e-8` |
| `F5_CIC_MINAWARE_FORGET` | `E6-S2` / CIC | `minaware` vs `full_dafidaf` (forget.) | `+0.0459` (`[+0.0421, +0.0497]`) | `+8.564` | `<1e-8` |
| `F5_CIC_MINAWARE_FORGET` | `E6-S5` / CIC | `minaware` vs `full_dafidaf` (forget.) | `+0.0413` (`[+0.0354, +0.0472]`) | `+5.038` | `7.0e-8` |
| `F6_CIC_PREP_CLIP_SENS` | `E6-S1` / CIC | `log1p20` vs `RobustScaler` | `-0.0103` (`[-0.0205, -0.0001]`) | `-0.725` | `0.0475` |

### 4.3 Exploratory Raw-Only (`1`)
| Family | Scenario / Corpus | Comparison | Mean Diff (`95% CI`) | Raw $p$ | $p_{\text{Holm}}$ | Direction |
|---|---|---|---:|---:|---:|---|
| `F3_CIC_FORGET` | `E6-S5` / CIC | `full_dafidaf` vs `fine_tune` | `+0.0054` (`[+0.0007, +0.0102]`) | `0.0292` | `0.0876` | **adverse** (replay forgets slightly more than `fine_tune`) |

### 4.4 Non-Significant (`9`)
| Family | Scenario / Corpus | Comparison | Mean Diff | $p_{\text{Holm}}$ |
|---|---|---|---:|---:|
| `F1_CIC_RECOVERY` | `E6-S1` / CIC | `full_dafidaf` vs `static` | `+0.0358` | `0.4073` |
| `F1_CIC_RECOVERY` | `E6-S2` / CIC | `full_dafidaf` vs `static` | `+0.0303` | `0.4073` |
| `F1_CIC_RECOVERY` | `E6-S5` / CIC | `full_dafidaf` vs `static` | `+0.0368` | `0.4073` |
| `F2_CIC_DEFENSE` | `E6-S2` / CIC | `full_dafidaf` vs `c3_only` | `-0.0001` | `0.9263` |
| `F3_CIC_FORGET` | `E6-S1` / CIC | `full_dafidaf` vs `fine_tune` | `+0.0029` | `0.2872` |
| `F3_CIC_FORGET` | `E6-S2` / CIC | `full_dafidaf` vs `fine_tune` | `+0.0030` | `0.2872` |
| `F7_EDGE_B_SENS` | static / Edge B | `log1p20` vs `RobustScaler` | `-0.0004` | `0.3434` |
| `F8_EDGE_A_SENS` | static / Edge A | `Clean-19` vs `TCP-7` | `-0.0009` | `0.6869` |
| `F8_EDGE_A_SENS` | static / Edge A | `log1p20` vs `RobustScaler` | `-0.0011` | `0.6869` |

**Tally check:** `3 + 7 + 1 + 9 = 20` ✔ `[EVIDENCE: Final §1]`.

---

## 5. Limitations, Threats to Validity & Prohibited Claims

### 5.1 Pre-Registered Limitations `[EVIDENCE: Protocol §2.2; Final §4]`
1. **Synthetic drift only.** No natural chronological drift: CIC has no timestamps, and Edge's capture order is not calendar time. The CIC shift is a controlled synthetic covariate shift that breaks packet-aggregate identities.
2. **No Edge `E6`.** Edge synthetic covariate shift is **UNRESOLVED** (`VER-PSI` FAIL), so Edge evidence is static Base-FL only.
3. **No cross-dataset transfer (`E5: HOLD`).** Corpora are never pooled.
4. **Non-DP throughout.** `dp_enabled = False` and `secure_aggregation_active = False` in all runs.
5. **Binary labels only.** CIC is evaluated in binary mode, so there are no rare-class claims. Edge `Design A` is file-disjoint, not strictly coarse-family-disjoint.
6. **Desktop hardware only.** `GTX 1650` telemetry measures relative overhead and says nothing about embedded feasibility (`GAP-08`). The proposal PDF is absent (`GAP-01`).
7. **Simulated federation.** `K = 10` logical gateways, `n = 10` seeds.

### 5.2 Additional Threats to Validity (Identified During Preparation)
| ID | Threat | Basis | Label |
|---|---|---|---|
| `T1` | **The `F1` non-significance is driven by `static` seed variance.** `static` SD is `0.103–0.104` vs. `0.026–0.039` for adaptive arms. Which seeds produce the weak `M_0` is not reported. | Final §3.1 | `[EVIDENCE]` + `[MISSING]` per-seed breakdown |
| `T2` | **The `F2` E6-S5 gain is relative to *unprotected* `C3` only.** Attribution-free `TrimmedMean` (ARM 2) reaches `0.7996`, and binary `C2` (ARM 4) reaches `0.8040`, vs. ARM 5 at `0.8040`. These contrasts are exploratory and not Holm-tested, so the manuscript cannot claim `C1` attribution beats robust aggregation or that `C2` intermediate tiers add value under `S5`. **Approved presentation:** disclose that status briefly in the main text; place numerical ARM 2/ARM 4 details in supplementary material. | Final §3.1; Protocol §6.2 exploratory list | `[EVIDENCE]` + `[INFERENCE]` |
| `T3` | **Approved limitation framing — `F8` test-composition confound.** In `Design A`, `DDoS_HTTP_Flood_attack.csv` (the file driving the `F7` gap, `-0.1936` recall) is assigned to **Val**, not Test. Design A Test contains only `Heart_Rate`, `Sound_Sensor`, `OS_Fingerprinting`, `Ransomware`, and `XSS`. The vanishing `Clean-19` advantage may therefore reflect Test composition as well as genuine non-transfer of the shortcut. **Do not claim that non-transfer has been proven.** | Protocol §3.2 table (Ord `10` → `Val`); Final §3.2 | `[EVIDENCE]` + `[INFERENCE]` |
| `T4` | **CIC `tau_val` Macro-F1 has very high seed variance** (SD `0.1872–0.2557` across all `33` CIC scenario × arm cells) compared with fixed-`0.50` (SD `0.0230–0.1073`). This suggests threshold calibration is unstable on some seeds. Per-seed thresholds are not in the committed docs, so `tau_val` results should not be interpreted until checked. | Final §3.1 | `[EVIDENCE]` + `[MISSING]` |
| `T5` | **Edge `Design B` `Clean-19` reports SD `0.0000`** for `tau_val` F1 and ROC-AUC across `10` seeds (4-dp rounding). This may be genuine near-invariance or a rounding artifact; verify before the manuscript claims variance-related properties. | Final §3.2 | `[EVIDENCE]` + `[MISSING]` |
| `T6` | **`E6-S2` label-flip did not degrade unprotected `C3`** (`0.7970` vs `0.7969`), so `F2`/`S2` tests a non-damaging attack, and `C1 v3` recall on label-flip is low (`3.57%`). | Final §1 item 3 | `[EVIDENCE]` |
| `T7` | **The `7B` falsification covers one configuration**: `16/16` replay combined with unchanged `clean_pw`. A minority-aware variant with recoupled `pos_weight` was not tested. It may be described only as a possible future hypothesis; do not imply it is effective or an established solution. | Protocol §4.2 (`N-m2`); Ledger `U-B8-04` | `[EVIDENCE]` + `[INFERENCE]` |
| `T8` | **Statistical power.** `n = 10` with Holm families of `m = 2–3`. No pre-registered power analysis appears in the GAP-5 sources. | Protocol §1.3 | `[MISSING]` |
| `T9` | **The confirmatory runs depend on a defect fix** (`B-PA-1` ECE formula). ECE is a secondary metric, and primary metrics were unaffected according to the pilot re-audit. Disclose this anyway. | Post-Pilot §2 | `[EVIDENCE]` |

### 5.3 Claims That Must NOT Be Made
1. That DA-FIDAF "generalizes" across datasets in a transfer sense (`E5: HOLD`), or any pooled multi-dataset result.
2. That closed-loop adaptation significantly recovers utility on `CICIoT2023` (`F1`: `3/3 NS`).
3. That DA-FIDAF defends against label-flip poisoning on `CICIoT2023` (`F2 S2`: NS).
4. That `C3` replay protects against forgetting better than fine-tuning on `CICIoT2023` (`F3`: `0/3`; directionally adverse).
5. That minority-aware replay helps under class imbalance (`F4`/`F5`: `6/6` adverse).
6. That `C1` attribution outperforms attribution-free robust aggregation (not tested; §5.2 `T2`).
7. That `fixed_domain_log1p` is "privacy-preserving DP" or is free of utility cost on CIC (it trails `RobustScaler` by `0.0103`). It removes **only** preprocessing-fit leakage.
8. That `Clean-19` is algorithmically superior (`F7` quantifies protocol inflation), or that the shortcut is *proven* not to transfer (§5.2 `T3`).
9. Any Edge-IIoTset drift, attribution, or `E6` claim.
10. Any DP, Secure Aggregation, embedded-hardware, natural-drift, or multiclass claim.

---

## 6. Figures & Tables Needed for the Manuscript

Nothing here is produced yet. All entries are proposals. **Approved `Q3` boundary:** use only committed aggregate evidence; do not access datasets or experiment outputs. Omit figures requiring unavailable per-run detail, and limit any per-file presentation to the aggregate details already reported in the committed final report.

| ID | Type | Content | Data Source |
|---|---|---|---|
| `Tab-1` | Table | Dataset and split summary (CIC; Edge B/A counts, class ratios, feature sets) | Protocol §3.1–§3.2 |
| `Tab-2` | Table | Arm matrix (`17` arms: components, prep, scenarios, role) | Protocol §5.1–§5.2 |
| `Tab-3` | Table | Holm family definitions (`8` families, `20` tests) | Protocol §6.2 |
| `Tab-4` | Table | Master results by 4-tier label (§4 of this package) | Final §2 |
| `Tab-5` | Table | CIC `E6` descriptive results per scenario × arm (F1, `tau_val` F1, forgetting, ECE, attribution) | Final §3.1 |
| `Tab-6` | Table | Limited Edge per-file recall summary, Design B vs. A (highlighting `DDoS_HTTP_Flood`) | Final §3.2 committed subset only; omit a full per-file table |
| `Tab-7` | Table | Reproducibility and integrity summary (Gate 1, Gate 2, audit `7/7`) | Post-Pilot; Audit |
| `Fig-1` | Diagram | Closed-loop `E6` round (6 phases) and `C1`/`C2`/`C3` | Protocol §4.1 `[MISSING: diagram asset]` |
| `Fig-2` | Diagram | Edge `Design B` buffer layout vs. `Design A` file assignment | Protocol §3.2 |
| `Fig-3` | Forest plot | `20` mean differences with `95%` CIs, colored by tier | Final §2 |
| `Fig-4` | Paired-seed plot | **Omit:** requires unavailable per-seed values. | Not available in committed documentation |
| `Fig-5` | Aggregate bar plot | `F4`/`F5` minority-aware falsification across `S1/S2/S5`, using reported aggregate means and intervals only. | Final §2–§3.1 |
| `Fig-6` | Per-round line plot | **Omit:** requires unavailable `round_logs`. | Not available in committed documentation |
| `Fig-7` | Limited grouped bars | Edge `Clean-19` vs. `TCP-7` only for aggregate per-file highlights reported in the final report; otherwise omit. | Final §3.2 committed subset only |

---

## 7. Documentation Errata Observed in Committed GAP-5 Records (Not Corrected — Append-Only Policy)
| ID | Observation | Impact | Suggested Handling |
|---|---|---|---|
| `E-1` | The Ledger `v1.5` §1 says protocol `v2.0` was "frozen `2026-11-29`", but the protocol header gives `Date: 2026-11-30`. | Cosmetic date inconsistency (the pilot ran at `2026-11-29T19:26Z` = `2026-11-30` IST). | **No action now.** Preserve frozen artifacts. An append-only clarification may be considered later only with separate authorization. |
| `E-2` | Protocol §7.1 names the anchor directory `base_models/`; the GAP-5 README and audit refer to `shared_m0/`. | Naming only. The audit verified `60/60` sidecars under the actual directory. | Note in the manuscript's artifact description. |

---

## 8. Researcher Decisions & Remaining Pending Items
| ID | Approved Decision / Pending Item | Scope Consequence |
|---|---|---|
| `Q1` | **Provisional title selected:** *Multi-Dataset Generalization of a Drift-Aware Federated Intrusion Detection and Attribution Framework: A Pre-Registered Evaluation on CICIoT2023 and Edge-IIoTset*. **Scope:** standalone GAP-5 paper. | Keep claims within the corpus-separated, non-transfer GAP-5 evidence boundary. |
| `Q2` | **Pending:** venue and page limit remain undecided. | Keep the package venue-neutral; do not compress or expand the outline for an assumed venue. |
| `Q3` | **No output or dataset access authorized.** Use committed aggregate evidence only. | Omit per-seed/per-round figures; restrict per-file material to committed aggregate highlights. |
| `Q4` | **Approved:** state `T3` explicitly as a Design-A test-composition limitation. | Do not claim that the Design-B protocol shortcut's non-transfer has been proven. |
| `Q5` | **Approved:** disclose ARM 2 and ARM 4 as exploratory and outside primary Holm in the main text; place numerical detail in supplementary material. | Do not use those contrasts to make confirmatory claims about attribution or intermediate C2 tiers. |
| `Q6` | **Pending institutional and IP approval:** no code, data, runner, tests, or outputs are released. | Use a pending/controlled-access statement only; do not publish or release anything. |
| `Q7` | **Approved:** retain verified citations; additional references require researcher verification. | Do not invent, silently add, or rely on unverified citations. |
| `Q8` | **Approved:** do not alter frozen artifacts or create an erratum now. | An append-only clarification may be considered later only with separate authorization. |
| `Q9` | **Approved boundary:** a recoupled replay variant is a possible future hypothesis only. | Do not imply effectiveness or present it as an established solution. |
