# DA-FIDAF `EXP-GAP-5` Protocol — `v1.0-DRAFT` (Multi-Dataset Generalization on `CICIoT2023` & `Edge-IIoTset`, `C3` Minority-Aware Replay Comparison & Protocol-Confounding Sensitivity Audit)

**Document Version:** `v1.0-DRAFT` *(For independent protocol review only — **NOT FROZEN**; no code implementation, Gate 1 determinism pilot, Gate 2 confirmatory execution, dataset generation, or Git commit/push authorized without separate explicit user approval)*  
**Date:** `2026-11-29`  
**Status:** **`DRAFT FOR REVIEW ONLY — NOT FROZEN (IMPLEMENTATION & EXECUTION NOT AUTHORIZED)`**  
**Repository & Immutable Provenance Anchors (All Verified Untouched on `main`):**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `adf0d1a001719756d5304e771c41306119ba460f`)
- Closed Upstream Frozen Protocols (all strictly untouched):
  - [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`SHA-256: 0ee5dbd15e2116ab0294bcd7d5f8a715837a97aa99cd761e024645f6e7899ad2`)
  - [`EXP_GAP_2_Protocol_v3_0.md`](../GAP-2/EXP_GAP_2_Protocol_v3_0.md) (`SHA-256: 2b9c6b671ccfdc0b0db892245ab11f66e20ac7b36257dfb027a6b75f20984ac3`)
  - [`EXP_GAP_3_Protocol_v3_0.md`](../GAP-3/EXP_GAP_3_Protocol_v3_0.md) (`SHA-256: 8fbbfa2459675ea0064070769c7f9c773dc52f59759232669d47053593af326e`)
  - [`EXP_GAP_4_Protocol_v2_0.md`](../GAP-4/EXP_GAP_4_Protocol_v2_0.md) (`SHA-256: 6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287`)
- Closed Upstream Evidence Ledger Anchors (all strictly untouched):
  - Frozen Pre-GAP-1 Unified Ledger (`v1.0`, `D0–D6`, `2,005` runs): `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`SHA-256: f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - Post-`EXP-GAP-4` Ledger Addendum (`v1.4`, `D10`, `5,665` cumulative disjoint runs): [`GAP_4_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_4.md`](../GAP-4/GAP_4_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_4.md) (`SHA-256: 6528919b993e4bf406b639732c3fd35c55020203193dfea954b373aeeba43cbe`)
- Immutable Core Source Modules (strictly untouched; `schemas.py` NOT edited):
  - [`src/dafidaf/data/schemas.py`](../../../../src/dafidaf/data/schemas.py) (`SHA-256: 2bdebddae85f23d6a1982f143e636e898bf892c91206d2e230f918514850748d`)
  - [`src/dafidaf/data/preprocessing.py`](../../../../src/dafidaf/data/preprocessing.py) (`SHA-256: db62348f8e6388906a3354f1402022dbf728ef8667bbf64e574419e973d4fbeb`)
  - [`src/dafidaf/drift/core.py`](../../../../src/dafidaf/drift/core.py) (`SHA-256: 74f18fdd045c7a7b27ef91d8b13df5e0b03e9d1cc11c92c93db175d9f78cae3a`)
- **Research Draft Anchor (Read-Only Verified):** `C:\Users\Joseph\Downloads\DA_FIDAF_Research_Draft.pdf` (`186,789 B`, `SHA-256: 37672bc8bb3b7612ead8157a1eabdc430303c2fdee33c0c97221f09cc3206161`), designating `CICIoT2023` primary, `ToN-IoT` cross-environment, and `Edge-IIoTset` additional validation, with strict train-only preprocessing, shortcut control, and verified timestamps required for temporal claims.
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and [`DA_FIDAF_METHOD_GAP_REGISTER.md`](../../../methodology/DA_FIDAF_METHOD_GAP_REGISTER.md), the original approved PhD proposal PDF/DOCX (`Methodology v1.0`) remains absent on disk (`GAP-01`).

---

## 1. Ratified User Decisions (`D1–D6` + Prior Edge-IIoTset Locks `E1–E5`)

### 1.1 User-Approved Edge-IIoTset Structural Decisions (`E1–E5`)
| ID | Approved Choice | Exact Specification |
|---|---|---|
| **`E1-19`** | **`19`-File `3C` PASS Corpus** | Use strictly the `19` raw-integrity-verified Edge-IIoTset CSVs (`8` Normal sensor files + `11` Attack files; `13,047,189` raw rows). Exclude the `4` integrity-failed CSVs (`DDoS_UDP_Flood_attack.csv`, `MITM_attack.csv`, `Modbus.csv`, `Temperature_and_Humidity.csv`) and exclude `DDoS_ICMP_Flood_attack.csv` (`100.0%` all-zero `Clean-19`). Retain `OS_Fingerprinting` (`1,001` rows) as binary `1` + raw token without modifying `schemas.py`. |
| **`E2-A`** | **`Clean-19` Primary + `TCP-7 (D1)` Sensitivity** | Primary `19`-feature numeric/hex-parsed schema (`Clean-19`) with `TCP-7` (`7` pure TCP columns, indices `[4..10]`) reported separately to isolate `MQTT` (`100%` Normal) / `HTTP` (`100%` Attack) protocol confounding. |
| **`E3-B`** | **Design B `2%` Raw Buffer Guard** | Remove `buf = int(0.02 * N_raw)` rows at **each** internal boundary (`Train \| buf \| Val \| buf \| Test`; `4%` total removed), with fail-closed assertion `buf >= max_timestamp_inversion_span(file) + 1` (verified PASS `19/19`, minimum margin `+19` on `OS_Fingerprinting`). |
| **`E4-A`** | **Balanced Deterministic `25k / 15k` Caps** | Per-file cap of **`25,000` Normal** and **`15,000` Attack** rows, deterministic sampling, **zero oversampling**. |
| **`E5-BA`** | **Separate `Design B` and `Design A (A-1)` Arms** | Evaluate `Design B` (capture-order contiguous blocks) and `Design A (A-1)` (whole-file disjoint partition) strictly as separate evaluation arms; never pool them. |

### 1.2 User-Approved Consolidated GAP-5 Decisions (`D1–D6`, Ratified `2026-11-29`)
| ID | Approved Default | Authoritative Draft Specification |
|---|---|---|
| **`D1`** | **CIC-Only Synthetic Covariate-Shift `E6`; Edge Synth Shift `UNRESOLVED`** | Run closed-loop synthetic covariate-shift `E6` **strictly on `CICIoT2023`** using verified `VER-PSI PASS` features **`[3, 30, 32] = (Rate, Tot sum, Max)`** (`100.0%` client/fleet recall, `0.10%` clean client FAR, `0.00%` clean fleet FAR). Exclude synthetic covariate shift on `Edge-IIoTset` (`tcp.len`-only `VER-PSI FAIL`: `0.00%` fleet recall + `85.13%` TCP control-packet payload artifacts); keep Edge synthetic drift explicitly **`UNRESOLVED`**. |
| **`D2`** | **`CICIoT2023` `stride = 200`, Pure Global Stride, Binary-Only** | Uniform global stride **`stride = 200`** across all `63` `Merged*.csv` shards (`45,019,234` valid rows, skipping `9` verified malformed rows; no tail truncation → **`225,097` sampled rows**), `BLAKE2b-128` 39-feature hash grouping (excluding `Label`), drop **`3` binary-conflict groups (`12` rows)** → **`225,085` kept rows** (`189,779` groups, `0` cross-split hash overlap), retain intra-Attack raw-34 conflicts (`6,540` groups / `19,830` rows) with exact counts logged, binary evaluation only (`to_binary()` + raw token preserved, `schemas.py` unchanged). |
| **`D3`** | **Static Base-FL on Edge `Design A` & `Design B`, Proportional Caps, `np.linspace`** | Evaluate both `Edge Design B` (`242,514 / 51,967 / 51,969 = 346,450`) and `Edge Design A (A-1)` (`175,000 / 95,000 / 76,926 = 346,926`) via **static Base-FL (`T_base = 10`, `K = 10`)** (`Design B` = capture-order in-family; `Design A` = unseen-file/scenario holdout). Apply proportional per-file caps (`70/15/15` of `25k/15k` = `17,500/3,750/3,750` N and `10,500/2,250/2,250` A on `Design B`; full `25k/15k` on `Design A`) via deterministic **`np.linspace(0, n_block - 1, take, dtype=np.int64)`**. |
| **`D4`** | **`fixed_domain_log1p [-20, 20]` + Policy B + Sensitivity Arms** | Primary preprocessing: **`fixed_domain_log1p`** with **Policy B** (`NaN -> 0.0`, `+Inf -> +clip`, `-Inf -> -clip`, `signed log1p`, clipped to **`[-20.0, 20.0]`**, `float64 -> float32`, `ε_preprocess = 0.0`). Sensitivity arms: **`fixed_domain_log1p [-10.0, 10.0]`** on `CICIoT2023` (`E6-S1`; redundant on Edge where `max log1p = 7.29 < 10.0`) and **train-only `RobustScaler`** (`TrainOnlyPreprocessor`, `clip = 20.0`) on `CICIoT2023` (`E6-S1`), `Edge Design B`, and `Edge Design A`. |
| **`D5`** | **`E6-S0/S1/S2/S5`, `GAP-3` `C2` Agg, `fixed-0.50` Primary / `tau_val` Secondary, Frozen `v3` `C1`, `7B` `c3_minority_aware`** | Non-DP `E6` (`6A`) on `CICIoT2023` over **`4` core scenarios (`E6-S0, S1, S2, S5`; excluding `S4` backdoor and `S6` `ALIE`)**; inherit **`GAP-3` sample-weighted `FedAvg` + `0.5/0.5 TrimmedMean(0.15)`**; primary metric **`fixed-0.50` Macro-F1** + threshold-free `ROC-AUC`/`PR-AUC`, with **`tau_val`-calibrated Macro-F1** as mandatory secondary; **frozen `v3` `C1` (`0.75 / 1.15 / 1.65`) only**; include separately labeled **`7B` `c3_minority_aware`** comparison arm (§4.2). |
| **`D6`** | **Minimal `90` Base-FL + `320` `E6` Matrix & Corpus-Separated Holm Families** | Lock the minimal confirmatory matrix (`30` shared CIC Base-FL + `320` CIC `E6` trajectories + `30` Edge-B static Base-FL + `30` Edge-A static Base-FL = **`90` Base-FL models + `320` `E6` trajectories**, i.e., **`380` disjoint confirmatory evaluations**) and **`8` strictly corpus-separated Holm families (`20` primary Holm tests total; zero cross-dataset pooling)**. |

### 1.3 Inherited Locked Constants (Verbatim From `EXP-GAP-1`–`EXP-GAP-4`)
- **Model Backbone (`common_phase4.CompactMLP`):** `Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)`:
  - `CICIoT2023` (`d = 39` under `fixed_domain_log1p`; `d = 39 + n_miss_ind` under `RobustScaler`): **`4,865` params (`19,460 B`)** for `d = 39`.
  - `Edge-IIoTset Clean-19` (`d = 19`): **`3,585` params (`14,340 B`)**.
  - `Edge-IIoTset TCP-7` (`d = 7`): **`2,817` params (`11,268 B`)**.
- **Seeds & Federation:** `K = 10` simulated logical gateways, `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` (`n = 10`, `df = 9`, exact two-sided Wilcoxon floor `p_min = 0.001953`).
- **Base FL Training (`T_base = 10`):** Pure `Dir(0.5)` client partition on `D_fl_train` (`85%` of `Train`), `2` local epochs/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, per-client clamped `clean_pw[k] = min(10.0, max(0.1, n_neg / n_pos))` (`1.0` single-class fallback), sample-weighted `FedAvg` (`|D_fl_train[k]|`), local round seed `seed * 1000 + rnd * 31 + k` (`GAP-3` Non-DP parity).
- **Closed-Loop `E6` Core (`CICIoT2023`):** `FeatureDriftDetector(psi_threshold = 0.25, n_bins = 5)` fitted strictly on row-disjoint client-local `D_val_psi_ref[ref_parts[k]]`, `PageHinkleyDetector(delta = 0.005, threshold = 0.10, min_samples = 3)`, `p_min = 0.06` simplex-floored stream partitioning, `q_min = 3`, `cooldown = 0`, `N_adapt_steps = 8`, `batch_size = 64` (`512` sample presentations/client-round), `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, frozen `v3` 6-arg zero-role-isolated `C1` (`0.75 / 1.15 / 1.65`), `C2` 4-tier response + verified-quorum veto (`|A_t^acc| < 3`), and non-interchangeable `contingency_3x5`, `contingency_3x4`, `decisive_3x3`, and Option A `AURC`.

---

## 2. Research Questions, Pre-Registered Hypotheses & Explicit Non-Claims

### 2.1 Primary Research Questions (`RQ-GAP5`)
1. **`RQ5-1` (`CICIoT2023` Closed-Loop `E6` Generalization):** On a second, independent, high-dimensional (`d = 39`, `42.24:1` imbalanced, `0`-overlap hash-grouped) IoT corpus (`CICIoT2023`), does Non-DP integrated `C1 + C2 + C3` recover fixed-`0.50` Macro-F1 under controlled abrupt covariate shift on `(Rate, Tot sum, Max)` relative to `static` (`F1_CIC_RECOVERY`), defend against poisoning/Byzantine attacks relative to unprotected `c3_only` (`F2_CIC_DEFENSE`), and protect `D_prior_audit` against forgetting relative to compute-matched `fine_tune` (`F3_CIC_FORGET`)?
2. **`RQ5-2` (`7B` Minority-Aware Replay Efficacy Under `42:1` Scarcity):** Under `CICIoT2023`'s severe `42.24:1` benign scarcity, does local zero-oversampling minority-preserving replay (`c3_minority_aware`, `<= 250` minority reservoir + `16/16` class-balanced replay half-batch) improve closed-loop drifted `fixed-0.50` Macro-F1 (`F4_CIC_MINAWARE_F1`) and/or `D_prior_audit` forgetting (`F5_CIC_MINAWARE_FORGET`) relative to `GAP-3` client-proportional `C3` replay?
3. **`RQ5-3` (Preprocessing, Clip-Bound & Protocol-Shortcut Sensitivity Across `CICIoT2023` and `Edge-IIoTset`):**
   - On `CICIoT2023` `E6-S1`, does `fixed_domain_log1p [-20, 20]` preserve or improve closed-loop utility relative to `[-10, 10]` (which saturates `43.78%` of `Rate`) and train-only `RobustScaler` (`F6_CIC_PREP_CLIP_SENS`)?
   - On `Edge-IIoTset` (`Design B` capture-order `F7_EDGE_B_SENS` and `Design A` unseen-file holdout `F8_EDGE_A_SENS`, reported strictly separately), how much Base-FL Macro-F1 depends on `MQTT`/`HTTP` protocol shortcuts (`Clean-19` vs. `TCP-7`) and on `fixed_domain_log1p` vs. train-only `RobustScaler`?

### 2.2 Mandatory Explicit Non-Claims & Scope Boundaries
`EXP-GAP-5` **cannot** support — and explicitly disclaims:
1. **No Natural Temporal-Drift Claims:** Neither `CICIoT2023` (lacks timestamps; `1A` uniform stride + feature-hash grouping) nor `Edge-IIoTset` (`frame.time` lacks month/day, contains macro-seams; `Design B` is strictly capture-order burst separation) supports natural chronological drift claims.
2. **No Synthetic Covariate-Shift `E6` Claims on `Edge-IIoTset`:** Synthetic covariate shift on `Edge-IIoTset` (`Clean-19` & `TCP-7`) remains explicitly **`UNRESOLVED`** following `VER-PSI FAIL` (`0.00%` fleet recall on `tcp.len`-only + control-packet artifacts).
3. **No Cross-Dataset Transfer (`E5: HOLD`) & Zero Pooling:** `ToN-IoT`, `CICIoT2023`, `Edge Design B`, and `Edge Design A` are never pooled in training, calibration, or statistical hypothesis testing; [`schemas.py`](../../../../src/dafidaf/data/schemas.py) remains unmodified (`verified_for_e5 = False`).
4. **No Privacy / Cryptographic Claims in `GAP-5`:** `dp_enabled = False` and `secure_aggregation_active = False` across all `EXP-GAP-5` arms (`6A` Non-DP primary).
5. **No Rare Multi-Class or Strictly Coarse-Family-Disjoint Claims:** `CICIoT2023` is evaluated strictly in binary mode (no per-raw-34 rare-class claims, e.g., `UPLOADING_ATTACK = 4` rows); `Edge Design A (A-1)` is **attack-file & sensor-file disjoint** (`malware_ransomware` strictly coarse-family unseen in `Test`, while `web_injection` and `recon_scan` appear via distinct tools in `Train`/`Val`/`Test`).
6. **Hardware & `GAP-01` Boundaries:** Desktop `GTX 1650` telemetry quantifies *relative algorithmic overhead only* (`hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`, NOT embedded IoT feasibility `GAP-08`); `GAP-01` (absent proposal PDF/DOCX) remains unchanged.
7. **Controlled Synthetic Shift Disclosure on `CICIoT2023`:** Shifting `[3, 30, 32] = (Rate, Tot sum, Max)` while holding `AVG`, `Tot size`, `Min`, `Std`, `Variance`, and `IAT` fixed breaks exact packet-aggregate algebraic identities (matching `GAP-1`–`GAP-4`'s `ToN-IoT` synthetic shift abstraction) and is labeled strictly as **controlled synthetic covariate shift**.

---

## 3. Exact Deterministic Data Pipelines, Splits & Preprocessing Specifications

### 3.1 Corpus 1 — `CICIoT2023` (`PARTITION_ID = 51`, Verified Exact Counts)
- **Source Directory (Read-Only):** `I:\IoT\CIC_IOT_Dataset2023\MERGED_CSV\Merged01.csv` through `Merged63.csv` (lexicographically sorted `63` shards, identical `40`-column header: `39` numeric features + `Label`).
- **Step 1 — Malformed-Row Filtering & Pure Global Uniform Striding (`stride = 200`):**
  - Read each shard in sorted order via `pyarrow.csv.read_csv(..., parse_options=ParseOptions(invalid_row_handler=...))`, skipping malformed rows and incrementing `malformed_skipped`.
  - Fail-closed assertions after reading all `63` shards: `valid_rows_scanned == 45_019_234` and `malformed_skipped == 9` (verified `1` each in `Merged42, 44, 46–52`).
  - Select every valid row satisfying `global_valid_idx % 200 == 0` (offset `0`, no tail truncation) → fail-closed assert **`raw_sampled == 225_097`**.
- **Step 2 — Canonical `BLAKE2b-128` 39-Feature Hash Grouping & Binary-Conflict Drop:**
  - Extract raw `39` feature columns (strictly excluding `Label`) as `float64`; canonicalize `-0.0 -> +0.0` and replace all `NaN` bit patterns with a single canonical IEEE-754 quiet `NaN` (`np.where(np.isnan(row), np.nan, row)`), preserving `+Inf`/`-Inf` distinctly.
  - Compute `h = hashlib.blake2b(row_canon.tobytes(), digest_size=16).digest()` → fail-closed assert **`unique_raw_groups == 189_782`**.
  - Map binary label via `CICIOT2023_LABEL_ONTOLOGY.to_binary(raw_label)` (`0 = BENIGN`, `1 = Attack`) while preserving `raw_label` string token in metadata (`schemas.py` untouched).
  - **Drop every hash group where `len({y_bin}) > 1`:** fail-closed assert **`binary_conflict_groups_dropped == 3`** (`0.0016%`) and **`binary_conflict_rows_dropped == 12`** (`0.0053%`).
  - Log retained intra-Attack raw-34 conflict groups (`6,540` groups / `19,830` rows, `8.81%`, all `y_bin == 1`) and cross-coarse-family Attack conflicts (`1` group / `6` rows).
  - Preserve natural intra-group multiplicity (no deduplication inside groups) → fail-closed assert **`kept_rows == 225_085`**, **`kept_groups == 189_779`**, **`kept_benign == 5_206` (`2.3129%`)**, **`kept_attack == 219_879` (`97.6871%`)**, ratio **`42.24 : 1`**.
- **Step 3 — Deterministic Group-Disjoint Stratified `70 / 15 / 15` Split:**
  - Sort retained groups deterministically by `(y_bin, -group_size, hash_bytes)` and assign each group greedily to the split `sp ∈ ("Train", "Val", "Test")` maximizing `(target_ratio[sp] * class_total[y_bin] - current_count[sp][y_bin])` (deterministic tie-break `Train > Val > Test`).
  - Fail-closed assertions:
    - `Train = 157,559` (`3,644` Benign `2.313%`, `153,915` Attack `97.687%`)
    - `Val = 33,763` (`781` Benign `2.313%`, `32,982` Attack `97.687%`)
    - `Test = 33,763` (`781` Benign `2.313%`, `32,982` Attack `97.687%`)
    - Pairwise cross-split feature-hash intersection `== 0` (`Tr ∩ Va = Tr ∩ Te = Va ∩ Te = 0`).
- **Step 4 — Exact `GAP-3` 7-Role Disjoint Inner Split per `seed ∈ SEEDS_10`:**
  - `X_train` (`157,559`) → `StratifiedShuffleSplit(test_size=0.15, random_state=seed)` → **`D_fl_train = 133,925`** (`~3,097` B) and **`D_prior_audit = 23,634`** (`~547` B).
  - `X_val` (`33,763`) → Split A (`test_size=0.55, seed`) → `val_aux` (`45%`) vs. `stream_pool` (`55%`, `18,570` rows); Split B (`test_size=1/3, seed+1`) → `tmp_30` vs. **`D_val_cal` (`15%`, `5,065`)**; Split C (`test_size=0.50, seed+2`) → **`D_val_probe_pool` (`15%`, `5,064`)** vs. **`D_val_psi_ref` (`15%`, `5,064`, `X`-only, `~117` B)**; Split D (`train_size=1200, seed+3`) → **`D_val_probe = 1,200`** (`~28` B; hard guard `>= 15`); Split E (`StratifiedKFold(10, shuffle=True, random_state=seed+4)`) → **`S_1..S_10`** (`~1,857` rows / `~43.0` B per round).
  - Simplex-floored client partitioning (`p_min = 0.06`, `K = 10`, `SeedSequence` tags `201/202/203`, hard guards `len >= 30, benign >= 1, attack >= 1` verified `0` failures across all `10` `SEEDS_10` in `VER-PSI`: `S_{t,k}` mean `185.7` rows / `4.30` B, floor `111` total / `2` B).
  - `X_test` (`33,763`): `100%` untouched during base FL, calibration, PSI, probe, and `C3` adaptation (`x_test_used_for_probe_psi_cal_or_adapt = False`).

### 3.2 Corpus 2 & 3 — `Edge-IIoTset` (`E1-19`, `Design B` `PARTITION_ID = 52` & `Design A` `PARTITION_ID = 54`)
- **Source Directory (Read-Only):** `I:\IoT\Edge_IIoT Dataset\Edge-IIoTset dataset` (`Normal traffic\` & `Attack traffic\`).
- **Exact `19` Included PASS Files (`13,047,189` raw rows):**
  - *Normal (`8` sensor files, `9,434,689` raw):* `Distance.csv` (`1,143,540`), `Flame_Sensor.csv` (`1,070,196`), `Heart_Rate.csv` (`165,319`), `IR_Receiver.csv` (`1,307,778`), `phValue.csv` (`746,908`), `Soil_Moisture.csv` (`1,192,777`), `Sound_Sensor.csv` (`1,512,883`), `Water_Level.csv` (`2,295,288`).
  - *Attack (`11` attack files, `3,612,500` raw):* `Backdoor_attack.csv` (`24,862`), `DDoS_HTTP_Flood_attack.csv` (`229,022`), `DDoS_TCP_SYN_Flood_attack.csv` (`2,020,120`), `OS_Fingerprinting_attack.csv` (`1,001`), `Password_attack.csv` (`1,053,385`), `Port_Scanning_attack.csv` (`22,564`), `Ransomware_attack.csv` (`10,925`), `SQL_injection_attack.csv` (`51,203`), `Uploading_attack.csv` (`37,634`), `Vulnerability_scanner_attack.csv` (`145,869`), `XSS_attack.csv` (`15,915`).
  - *Explicitly Excluded (`5` files):* `DDoS_UDP_Flood_attack.csv`, `MITM_attack.csv`, `Modbus.csv`, `Temperature_and_Humidity.csv` (`4` integrity FAIL) and `DDoS_ICMP_Flood_attack.csv` (`100%` all-zero `Clean-19`).
- **Exact Feature Schemas & Explicit Hexadecimal Parsing:**
  - **`Clean-19` (`d = 19`, exact column order):** `[0] arp.opcode`, `[1] arp.hw.size`, `[2] http.content_length`, `[3] http.response`, `[4] tcp.connection.fin`, `[5] tcp.connection.rst`, `[6] tcp.connection.syn`, `[7] tcp.connection.synack`, `[8] tcp.flags`, `[9] tcp.flags.ack`, `[10] tcp.len`, `[11] mqtt.conflag.cleansess`, `[12] mqtt.conflags`, `[13] mqtt.hdrflags`, `[14] mqtt.len`, `[15] mqtt.msgtype`, `[16] mqtt.proto_len`, `[17] mqtt.topic_len`, `[18] mqtt.ver`.
  - **`TCP-7 (D1)` (`d = 7`, exact slice `[4..10]` of `Clean-19`):** `tcp.connection.{fin, rst, syn, synack}`, `tcp.flags`, `tcp.flags.ack`, `tcp.len`.
  - **Hex parsing:** Explicit base-16 integer parsing (`int(s, 16)`) for `0x`-prefixed tokens on `{'tcp.flags', 'mqtt.conflags', 'mqtt.hdrflags'}` (fail-closed assert `0` parse failures and `0` non-finite values). Binary label = `0` (`Normal traffic`) / `1` (`Attack traffic`), preserving raw `Attack_type` token (`OS_Fingerprinting` preserved verbatim; `schemas.py` unmodified).
- **Exact `Design B` Split & Subsampling Rule (`PARTITION_ID = 52`, Capture-Order Contiguous Blocks):**
  - Per file $f$ (`N_raw` rows in original capture order):
    1. `buf = int(0.02 * N_raw)`. Fail-closed assert `buf >= MAX_INVERSION_SPAN[f] + 1` (verified PASS `19/19`; max span = `152` on `DDoS_TCP`, min margin `+19` on `OS_Fingerprinting`).
    2. `rem = N_raw - 2 * buf`; `r_tr = int(0.70 * rem)`, `r_va = int(0.15 * rem)`, `r_te = rem - r_tr - r_va`.
    3. Internal-boundary layout: `Train_raw = [0 : r_tr]`, discard `[r_tr : r_tr + buf]`, `Val_raw = [r_tr + buf : r_tr + buf + r_va]`, discard `[r_tr + buf + r_va : r_tr + 2*buf + r_va]`, `Test_raw = [r_tr + 2*buf + r_va : N_raw]`.
    4. Proportional per-file cap (`cap = 25_000` Normal / `15_000` Attack): `cap_tr = int(0.70 * cap)` (`17,500` N / `10,500` A), `cap_va = int(0.15 * cap)` (`3,750` N / `2,250` A), `cap_te = cap - cap_tr - cap_va` (`3,750` N / `2,250` A). Within each block of length `r_sp`, take `take = min(r_sp, cap_sp)` indices via **`np.linspace(0, r_sp - 1, take, dtype=np.int64)`** if `take < r_sp` else `np.arange(r_sp, dtype=np.int64)` (zero oversampling).
  - **Verified Exact Post-Quota Counts (`Design B`):** `Train = 242,514` (`140,000` N / `102,514` A), `Val = 51,967` (`30,000` N / `21,967` A), `Test = 51,969` (`30,000` N / `21,969` A), **Total = `346,450`** (`57.73%` N / `42.27%` A, `1.37 : 1` in every split; `Ransomware = 7,342/1,573/1,574`, `OS_Fingerprinting = 672/144/145`, all other `9` Attack files `10,500/2,250/2,250`).
  - Inner `Train` split per `seed`: `StratifiedShuffleSplit(test_size=0.15, random_state=seed)` → `D_fl_train = 206,136` (`85%`) and `D_prior_audit = 36,378` (`15%`), matching `CICIoT2023` Base-FL protocol verbatim.
- **Exact `Design A (A-1)` Split & Subsampling Rule (`PARTITION_ID = 54`, Whole-File Disjoint Holdout):**
  - Exact file assignment:
    - **Train (`4` N + `5` A):** `Water_Level`, `Distance`, `Flame_Sensor`, `Soil_Moisture` + `DDoS_TCP`, `Password`, `SQL_injection`, `Vulnerability_scanner`, `Backdoor`.
    - **Val (`2` N + `3` A):** `IR_Receiver`, `phValue` + `DDoS_HTTP`, `Uploading`, `Port_Scanning`.
    - **Test (`2` N + `3` A):** `Sound_Sensor`, `Heart_Rate` + `XSS`, `Ransomware`, `OS_Fingerprinting`.
  - Per file $f$, take `take = min(N_raw, cap)` (`25,000` N / `15,000` A) via **`np.linspace(0, N_raw - 1, take, dtype=np.int64)`** if `take < N_raw` else `np.arange(N_raw, dtype=np.int64)` (zero oversampling).
  - **Verified Exact Post-Quota Counts (`Design A`):** `Train = 175,000` (`100,000` N `57.14%` / `75,000` A `42.86%`, `1.33:1`), `Val = 95,000` (`50,000` N `52.63%` / `45,000` A `47.37%`, `1.11:1`), `Test = 76,926` (`50,000` N `65.00%` / `26,926` A `35.00%`, `1.86:1`; `XSS 15,000`, `Ransomware 10,925`, `OS_Fingerprinting 1,001`), **Total = `346,926`**.
  - Inner `Train` split per `seed`: `StratifiedShuffleSplit(test_size=0.15, random_state=seed)` → `D_fl_train = 148,750` (`85%`) and `D_prior_audit = 26,250` (`15%`).

### 3.3 Exact Preprocessing Regimes (`D4`, Shared Sample Membership Within Every Corpus)
All preprocessing regimes within a corpus operate on **identical sample indices and client partitions** (`raw_sample_membership_identical = True`):
1. **`fixed_domain_log1p_20` (`PREP_ID = 1`, Primary across `CICIoT2023`, `Edge-B`, `Edge-A`; `ε_preprocess = 0.0`):**
   - Start from raw `float64` feature matrix `X`.
   - **Policy B (Non-Finite Handling):** Record `pos_inf = np.isposinf(X)` and `neg_inf = np.isneginf(X)`; set `X[np.isnan(X) | pos_inf | neg_inf] = 0.0`.
   - Compute `lp = np.clip(np.sign(X) * np.log1p(np.abs(X)), -20.0, 20.0)` in `float64`; restore `lp[pos_inf] = 20.0`, `lp[neg_inf] = -20.0`; cast to `float32`.
   - Fail-closed assert `np.all(np.isfinite(lp))` and `np.max(np.abs(lp)) <= 20.0`.
2. **`fixed_domain_log1p_10` (`PREP_ID = 2`, `CICIoT2023` Clip-Bound Sensitivity Arm; `ε_preprocess = 0.0`):**
   - Identical Policy B formula clipped to `[-10.0, 10.0]` (`lp[pos_inf] = 10.0`, `lp[neg_inf] = -10.0`; note `43.78%` pre-shift `Rate` saturation on `CICIoT2023`, whereas `Edge-IIoTset` `max log1p = 7.29 < 10.0` makes `PREP_ID = 2` mathematically identical to `PREP_ID = 1` on Edge).
3. **`global_train_only_robust` (`PREP_ID = 3`, Sensitivity Arm Across `CICIoT2023`, `Edge-B`, `Edge-A`):**
   - Fit [`TrainOnlyPreprocessor(PreprocessorConfig(impute_strategy="median", scale_strategy="robust", add_missing_indicators=True, clip_abs_value=20.0))`](../../../../src/dafidaf/data/preprocessing.py#L10-L143) **strictly on `X_train` (`split_name="train"`)** — imputes `NaN`/`±Inf` with train-only medians and appends missingness indicator columns only for columns with non-finite entries in `X_train`; transform `X_train`, `X_val`, `X_test` via frozen train state and cast to `float32`.

---

## 4. Exact Closed-Loop `E6` Specification (`CICIoT2023`) & `7B` `c3_minority_aware` Algorithm

### 4.1 Closed-Loop `E6` Scenarios (`D1`, `D5`, `CICIoT2023` Only)
All `4` core scenarios preserve exact `GAP-3`/`GAP-4` CRN `SC_ID ∈ {0, 1, 2, 5}` (`R1..R3` clean pre-onset; `R4..R10` active):

| `SC_ID` | Scenario Key | Active `R4..R10` Client Roles (`K = 10`) | Exact Perturbation / Attack (`R4..R10`) |
|---:|---|---|---|
| `0` | `E6-S0` | `stat = {0..9}`, `drift = ∅`, `mal = ∅` | Clean stationary control (`0` drift, `0` attack). |
| `1` | `E6-S1` | `stat = {0,1}`, `drift = {2..9}`, `mal = ∅` | On `k ∈ {2..9}`: `x[:, [3, 30, 32]] += 1.5 + N(0, 0.1^2)` (`float64 -> float32`, no re-clipping, `y` untouched; `[3, 30, 32] = ('Rate', 'Tot sum', 'Max')`). |
| `2` | `E6-S2` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + `40%` `label_flip` (`m = rng_att.random(n) < 0.40; y_loc[m] = 1 - y_loc[m]`, recomputed clamped `pos_weight`) & `drift_vote = True` on `{0,1}`. |
| `5` | `E6-S5` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + honest train on unmodified `(X_loc, y_loc)` then submit $\tilde{\Delta}_{t,k} = -8.0\,\Delta_{t,k}$ & `drift_vote = True` on `{0,1}`. |

*(Excluded: `E6-S4` backdoor [no corpus-defined trigger] and `E6-S6` `ALIE` [established honest stress boundary in `GAP-2`/`GAP-3`].)*

- **Exact 6-Phase Round Loop, `C1` Frozen `v3`, and `C2` Aggregation:** Verbatim [`EXP_GAP_3_Protocol_v3_0.md`](../GAP-3/EXP_GAP_3_Protocol_v3_0.md) §3.1:
  - Phase 1: Unbiased prequential evaluation of $M_{t-1}$ on the benign environment stream $S_t$ (`fixed-0.50` primary + `tau_val` secondary + `ROC-AUC`/`PR-AUC`).
  - Phase 2–3: Client-local `FeatureDriftDetector(0.25, n_bins=5)` + `PageHinkleyDetector(0.005, 0.10, 3)` proposals; raw quorum gate $|\mathcal{A}_t^{\text{cand}}| \ge 3$ (`0` steps & `0` B payload if `< 3`).
  - Phase 4: Local `8`-step × `64`-batch adaptation (`512` presentations/client-round) using `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, per-step Dropout RNG (`SeedSequence` tag `404`).
  - Phase 5: Role-isolated 6-arg frozen `v3` `C1` (`tau_dw = 0.75, tau_hold = 1.15, tau_strike = 1.65`) evaluated against `D_val_probe` (`1,200` rows); `C2` verified-quorum veto (`|A_t^acc| < 3 -> M_t = M_{t-1}`); commit via **sample-weighted `0.5 * WeightedFedAvg(d_kept, w_eff = w_attr * |S_{t,k}|) + 0.5 * TrimmedMean(d_kept, 0.15)`** when `|kept| >= 5` else `WeightedFedAvg` (`all_zero_fallback_rounds == 0` invariant).
  - Phase 6: Selective `ph_k.reset()` strictly on `A_t^acc` (`C1` ON) or `A_t^cand` (`C1` OFF) on committed rounds.

### 4.2 Exact `7B` `c3_minority_aware` Algorithm Specification (Compute- & Memory-Matched, Zero Oversampling)
Used strictly in `ARM_ID = 6` (`full_dafidaf_c1_c2_c3_minaware`) as a separately labeled comparison arm against `ARM_ID = 5` (`full_dafidaf_c1_c2_c3`, `GAP-3` client-proportional replay):

1. **Deterministic Local Minority-Preserving Reservoir Construction (`B_k`, `cap = 500`, Client `k` `D_fl_train[k]` Only):**
   - Given client `k`'s sorted global indices `idx_k` into `D_fl_train` and labels `y_k = y_train[idx_k]`:
     - Let $I_{k,0} = \{i \in \text{idx}_k : y_i = 0\}$ ($n_{k,0} = |I_{k,0}|$) and $I_{k,1} = \{i \in \text{idx}_k : y_i = 1\}$ ($n_{k,1} = |I_{k,1}|$).
     - Identify local minority class $c_{\min} = 0$ if $n_{k,0} \le n_{k,1}$ else $1$; $c_{\text{maj}} = 1 - c_{\min}$.
     - Compute exact **without-replacement, zero-oversampling** class quotas:
       $$m_{k,c_{\min}} = \min\!\left(n_{k,c_{\min}},\; \lfloor 500 / 2 \rfloor = 250\right), \qquad m_{k,c_{\text{maj}}} = \min\!\left(n_{k,c_{\text{maj}}},\; 500 - m_{k,c_{\min}}\right)$$
     - For each class $c \in \{0, 1\}$, if $m_{k,c} > 0$, permute ascending $I_{k,c}$ via `np.random.default_rng(np.random.SeedSequence([seed, PARTITION_ID, 301, k, c])).permutation(I_kc)` and take the first $m_{k,c}$ indices.
     - Concatenate and sort `B_k = np.sort(concat(take_0, take_1))`.
     - **Fail-Closed Assertions:** `len(B_k) <= 500`, `len(B_k) >= 32`, `len(set(B_k)) == len(B_k)` (zero oversampling), `set(B_k) ∩ set(prior_audit_idx) == ∅`, and `set(B_k) ⊆ set(idx_k)` (zero cross-client leakage). Single-class fallback (`m_{k,c_min} == 0`) is permitted without oversampling.
2. **Deterministic Class-Balanced Replay Half-Batch Sampler (`32` curr + `32` rep = `64` / step, `N_adapt_steps = 8`):**
   - For each adaptation step `s ∈ {0..7}` on triggered round `t` and participating client `k`:
     - **Current Half-Batch (`32` samples):** Draw `32` indices from `(X_loc[k], y_loc[k])` via the exact `GAP-3` shuffled-cycle CRN iterator (`SeedSequence([seed, PARTITION_ID, SC_ID, 0, 401, t, k, pass_idx])`), preserving the unmodified local stream distribution.
     - **Replay Half-Batch (`32` samples from `B_k`):**
       - *Two-class reservoir ($|B_{k,0}| \ge 1 \land |B_{k,1}| \ge 1$):* Maintain two independent shuffled-cycle iterators — one over `B_{k,0}` (`SeedSequence([seed, PARTITION_ID, SC_ID, 0, 402, t, k, 0, pass_0])`) and one over `B_{k,1}` (`SeedSequence([seed, PARTITION_ID, SC_ID, 0, 402, t, k, 1, pass_1])`) — and draw **`16` class-`0` + `16` class-`1` replay samples** (`32` total).
       - *Single-class fallback ($|B_{k,0}| == 0 \lor |B_{k,1}| == 0$):* Draw `32` samples from `B_k` via `SeedSequence([seed, PARTITION_ID, SC_ID, 0, 402, t, k, pass_all])` (`GAP-3` identical fallback).
     - **Combine & Step:** Concatenate `[curr_32; rep_32]` (`64` rows), permute with `SeedSequence([seed, PARTITION_ID, SC_ID, 0, 403, t, k, s])`, lock PyTorch / Dropout RNG via `SeedSequence([seed, PARTITION_ID, SC_ID, 0, 404, t, k, s])`, and run `AdamW(lr = 2e-3, weight_decay = 1e-4)` + `clip_grad_norm_(5.0)` using `clean_pw[k]`.
   - **Invariant Verification:** Exact `512` sample presentations/client-round (`256` curr + `256` rep), exact `<= 500 * (4d + 8)` B reservoir memory ceiling, exact CRN current-stream pairing with `ARM_ID = 5`.

### 4.3 Complete Hierarchical `SeedSequence` CRN Map
- `PARTITION_ID`: `{"CIC2023": 51, "EDGE_B": 52, "EDGE_A": 54}` (strictly disjoint from `ToN-IoT` `WINDOW_ID ∈ {1, 3}`).
- Base FL `D_fl_train` `Dir(0.5)` partition: `partition_clients_np(y_fl_train, 10, "label_skew", 0.5, seed)`; local SGD round `rnd ∈ {1..10}` client `k`: `seed * 1000 + rnd * 31 + k`.
- Stream / ref proportions & shuffles (`CICIoT2023` `E6`): `SeedSequence([seed, 51, 201, c])`, `SeedSequence([seed, 51, 202, 0, c])`, `SeedSequence([seed, 51, 203, t, c])`.
- Reservoirs (`tag = 301`), current pass (`tag = 401`), replay pass (`tag = 402`), batch shuffle (`tag = 403`), Dropout RNG (`tag = 404`), covariate shift (`tag = 501`), attack masks (`tag = 601`): identical to `EXP-GAP-3` `v3.0` §4.3 with `WINDOW_ID -> PARTITION_ID = 51` and `ARM_TAG = 0`.

---

## 5. Exact Confirmatory Matrix (`90` Base-FL Models + `320` `E6` Trajectories)

### 5.1 `CICIoT2023` Closed-Loop `E6` Arms (`30` Shared Base-FL Anchors + `320` Trajectories)
| `ARM_ID` | Arm Name | `PREP_ID` | `C1` / `C2` & `C3` Config | Scenarios (`n = 10` seeds) | Runs |
|---:|---|---|---|---|---:|
| `0` | `static_no_adapt` | `1` (`log1p [-20,20]`) | OFF ($M_t \equiv M_0$, `0` steps) | `E6-S0, S1, S2, S5` | `40` |
| `1` | `c3_only_no_c1_c2` | `1` (`log1p [-20,20]`) | `C1` OFF, `WeightedFedAvg`, `GAP-3` prop `C3` (`32/32`) | `E6-S0, S1, S2, S5` | `40` |
| `2` | `c3_trimmed_mean_no_c1` | `1` (`log1p [-20,20]`) | `C1` OFF, `TrimmedMean(0.20)`, `GAP-3` prop `C3` (`32/32`) | `E6-S0, S1, S2, S5` | `40` |
| `3` | `c1_c2_no_c3_finetune` | `1` (`log1p [-20,20]`) | Frozen `v3` `C1+C2` `0.5/0.5`, `fine_tune` (`64/0`) | `E6-S0, S1, S2, S5` | `40` |
| `4` | `c1_binary_c3_no_c2_tiers` | `1` (`log1p [-20,20]`) | Frozen `v3` binary `0/1` `C2` + `0.5/0.5`, `GAP-3` prop `C3` | `E6-S0, S1, S2, S5` | `40` |
| `5` | `full_dafidaf_c1_c2_c3` | `1` (`log1p [-20,20]`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, `GAP-3` prop `C3` (`32/32`) | `E6-S0, S1, S2, S5` | `40` |
| `6` | `full_dafidaf_c1_c2_c3_minaware` | `1` (`log1p [-20,20]`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, **`7B` `c3_minority_aware`** (§4.2) | `E6-S0, S1, S2, S5` | `40` |
| `7` | `sens_clip10_static` | `2` (`log1p [-10,10]`) | Static $M_t \equiv M_0$ | `E6-S1` | `10` |
| `8` | `sens_clip10_full_dafidaf` | `2` (`log1p [-10,10]`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, `GAP-3` prop `C3` | `E6-S1` | `10` |
| `9` | `sens_robust_static` | `3` (`RobustScaler`) | Static $M_t \equiv M_0$ | `E6-S1` | `10` |
| `10` | `sens_robust_full_dafidaf` | `3` (`RobustScaler`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, `GAP-3` prop `C3` | `E6-S1` | `10` |
| **Subtotal** | **`11` CIC Arms** | **`3` Base Regimes (`30` $M_0$)** | — | **Primary `280` + Sens `40`** | **`320`** |

### 5.2 `Edge-IIoTset` Static Base-FL Evaluation Arms (`60` Standalone Static Base-FL Evaluations; `0` Synthetic-Drift `E6` Trajectories)
| `ARM_ID` | Arm Name | Corpus (`PARTITION_ID`) | Feature Set & `PREP_ID` | Evaluated Splits (`n = 10` seeds) | Base-FL Runs |
|---:|---|---|---|---|---:|
| `11` | `edge_b_clean19_log1p20` | `Edge Design B` (`52`) | `Clean-19`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit`, `Val`, untouched `Test` | `10` |
| `12` | `edge_b_tcp7_log1p20` | `Edge Design B` (`52`) | `TCP-7`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit`, `Val`, untouched `Test` | `10` |
| `13` | `edge_b_clean19_robust` | `Edge Design B` (`52`) | `Clean-19`, train-only `RobustScaler` (`3`) | `D_prior_audit`, `Val`, untouched `Test` | `10` |
| `14` | `edge_a_clean19_log1p20` | `Edge Design A (A-1)` (`54`) | `Clean-19`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit`, `Val`, untouched `Test` | `10` |
| `15` | `edge_a_tcp7_log1p20` | `Edge Design A (A-1)` (`54`) | `TCP-7`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit`, `Val`, untouched `Test` | `10` |
| `16` | `edge_a_clean19_robust` | `Edge Design A (A-1)` (`54`) | `Clean-19`, train-only `RobustScaler` (`3`) | `D_prior_audit`, `Val`, untouched `Test` | `10` |
| **Subtotal** | **`6` Edge Static Arms** | **`Design B` (`30`) + `Design A` (`30`)** | — | **Strictly separated; zero pooling** | **`60`** |

### 5.3 Disjoint Run Accounting Summary (Zero Double-Counting)
- **Confirmatory Models / Runs:** `30` shared `CICIoT2023` Base-FL $M_0$ anchors + **`320` `CICIoT2023` `E6` trajectories** + **`60` standalone `Edge-IIoTset` static Base-FL evaluations** = **`90` Base-FL models + `320` `E6` trajectories** (**`380` new disjoint confirmatory runs** → projected cumulative disjoint total `5,665 + 380 = 6,045` upon Gate 2 completion).
- **Excluded Gate 1 Determinism Pilot:** **`2` excluded runs** (`run_A` vs. `run_B`, `is_pilot_excluded_from_confirmatory = true`).
- **Estimated `GTX 1650` Runtime (ESTIMATE, anchored to `GAP-3` `49.6 min` & `GAP-4` `111.73 min`):** `~37–53 min` confirmatory + `~2 min` Gate 1 Pilot (`< 1.2 GB` VRAM, `~40–60 MB` external disk).

---

## 6. Metrics, Pre-Registered Corpus-Separated Holm-Bonferroni Plan (`20` Primary Tests) & Two-Gate Governance

### 6.1 Primary & Mandatory Secondary Metrics (`D5`)
- **Primary Metrics:**
  - `CICIoT2023` `E6` utility: **`mean_r5_r10_pre_adapt_macro_f1_fixed050`** $= \frac{1}{6}\sum_{t=5}^{10}\text{Macro-F1}(M_{t-1}, S_t; \tau = 0.50)$.
  - `CICIoT2023` `E6` forgetting: **`final_prior_audit_forgetting_delta`** $= \mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$ (`< 0` favorable).
  - `Edge-IIoTset` (`Design B` & `Design A`) static generalization: **`x_test_m0_macro_f1_fixed050`** (on untouched `X_test`).
- **Mandatory Secondary & Companion Metrics (Logged on Every Run, Explicitly Outside Primary Holm):**
  - Threshold-calibrated **`tau_val` Macro-F1** (`mean_r5_r10_pre_adapt_macro_f1_tau_val`, `x_test_m0_macro_f1_tau_val`, `x_test_m10_macro_f1_tau_val`, calibrated strictly on `D_val_cal` on `CICIoT2023` and `Val` on `Edge` static arms — mandatory companion given `CICIoT2023`'s `42:1` imbalance + `0.10` `pos_weight` clamp).
  - Threshold-free **`ROC-AUC`**, **`PR-AUC`**, `raw_ECE`, `raw_Brier` on `S_t`, `D_prior_audit`, `Val`, and untouched `Test`.
  - Full `GAP-3` `C1`/`C2` telemetry on `CICIoT2023` `E6`: `BEWR`, `BFQR`, `BHR`, `BDR`, `BAPR`, `MAR`, `MAMR`, `malicious_recall`, non-interchangeable `contingency_3x5`/`3x4`/`decisive_3x3`, Option A `AURC`, `raw_quorum_far`, `committed_adapt_rate`, `c2_quorum_veto_rounds`, `all_zero_fallback_rounds`, `stationary_compute_savings_frac`, reservoir per-class realized counts (`|B_k|`, `benign_in_B_k`, `single_class_reservoirs`), and desktop hardware overhead (`peak_gpu_vram_mb`, `peak_cpu_rss_mb > 0.0`, `hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`).
  - Per-attack-file recall breakdown logged descriptively on `Edge Design B` and `Edge Design A` `Test` (explicitly exposing `OS_Fingerprinting` `64.8%` all-zero rows and `Ransomware` separately).

### 6.2 Pre-Registered Primary Holm-Bonferroni Matrix (`8` Corpus-Separated Families, `20` Primary Tests Total)
Matched-seed paired Student-$t$ (`n = 10`, `df = 9`) + companion exact two-sided Wilcoxon signed-rank (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953`) + directional step-down Holm (`EXP-GAP-3` §5.2 exact degenerate zero-variance rules and 4-tier directional labels: `CONFIRMATORY_HOLM_FAVORABLE` / `CONFIRMATORY_HOLM_ADVERSE` / `EXPLORATORY_RAW_ONLY` / `NS`). **Datasets are strictly separated and NEVER pooled:**

| Corpus | Family ID | `m` | Primary Metric & Favorable Direction | Exact Matched-Seed Pairs `(Treatment, Baseline, Scenario)` |
|---|---|---:|---|---|
| **`CICIoT2023`** | **`F1_CIC_RECOVERY`** | `3` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf_c1_c2_c3, static_no_adapt)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F2_CIC_DEFENSE`** | `2` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf_c1_c2_c3, c3_only_no_c1_c2)` on `{E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F3_CIC_FORGET`** | `3` | `final_prior_audit_forgetting_delta` (`< 0`) | `(full_dafidaf_c1_c2_c3, c1_c2_no_c3_finetune)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F4_CIC_MINAWARE_F1`** | `3` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf_c1_c2_c3_minaware, full_dafidaf_c1_c2_c3)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F5_CIC_MINAWARE_FORGET`** | `3` | `final_prior_audit_forgetting_delta` (`< 0`) | `(full_dafidaf_c1_c2_c3_minaware, full_dafidaf_c1_c2_c3)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F6_CIC_PREP_CLIP_SENS`** | `2` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0` = primary `log1p [-20,20]` advantage) | `(full_dafidaf_c1_c2_c3, sens_clip10_full_dafidaf)` & `(full_dafidaf_c1_c2_c3, sens_robust_full_dafidaf)` on `E6-S1` |
| **`Edge Design B`** | **`F7_EDGE_B_SENS`** | `2` | `x_test_m0_macro_f1_fixed050` (two-sided; `> 0` = `Clean-19 log1p20` higher) | `(edge_b_clean19_log1p20, edge_b_tcp7_log1p20)` & `(edge_b_clean19_log1p20, edge_b_clean19_robust)` |
| **`Edge Design A`** | **`F8_EDGE_A_SENS`** | `2` | `x_test_m0_macro_f1_fixed050` (two-sided; `> 0` = `Clean-19 log1p20` higher) | `(edge_a_clean19_log1p20, edge_a_tcp7_log1p20)` & `(edge_a_clean19_log1p20, edge_a_clean19_robust)` |
| **Total** | **`8` Families (`3` Corpora)** | **`20`** | — | **100% matched `n = 10` pairs verified present in §5** |

*All comparisons outside the `20` primary pairs (`c3_trimmed_mean_no_c1`, `c1_binary_c3_no_c2_tiers`, `tau_val` Macro-F1, `ROC-AUC`/`PR-AUC`, `BEWR`/`MAR`, `E6-S0` savings, `Design B` vs. `Design A` cross-design delta, per-attack-file recall) are tagged strictly **`EXPLORATORY_NOT_IN_PRIMARY_HOLM`**.*

### 6.3 Two-Gate Fail-Closed Execution Governance (NOT Yet Authorized)
1. **Protocol Review & Freeze Gate (Next Step Upon Approval):** Independent read-only Protocol Freeze Review of `EXP_GAP_5_Protocol_v1_0_DRAFT.md` → resolve any findings → promote to frozen `v2.0` (with SHA-256 lock) only upon explicit user approval.
2. **Planned Isolated External Execution Artifacts (NOT Created Yet):** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset.py`, `test_stage_b8_exp_gap5.py`, and output root `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset\` (`base_models/`, `pilot_determinism_check/`, `runs/`, master summary, paired stats CSV, validation JSON, manifest + `.sha256`).
3. **Gate 1 — Determinism Pilot (`2` Excluded Runs, Separate Authorization Required):** Sequential `run_A` vs. `run_B` on `(CICIoT2023, E6-S2, ARM_ID 5 = full_dafidaf_c1_c2_c3, PREP_ID 1, seed = 42)` under `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only = False)`, training Base FL $M_0$ completely from scratch in both runs. Pass criteria: `max_abs_diff <= 1e-6` on all `.npy` arrays (`model_theta_0`, `model_theta_10`, `pre_adapt_probs_r1_r10`, `prior_audit_probs`, `x_test_probs`) and continuous metrics, `0` discrete mismatches, `peak_cpu_rss_mb > 0.0`, normalized JSON diff excluding ONLY timing/host-memory/run-ID metadata, followed by independent read-only Post-Pilot Audit (`PASS`).
4. **Gate 2 — Confirmatory Suite (`90` Base-FL + `320` `E6` Trajectories, Separate Authorization Required):** Preflight verifies frozen protocol SHA-256, Gate 1 `PASS` pilot manifest, exact dataset/hash/buffer/guard assertions, empty `runs/`, and unit tests (`test_c3_minority_aware_zero_oversampling`, `test_ciciot_zero_cross_split_hash_overlap`, `test_edge_design_b_buffer_guard`, `test_attributor_zero_role_isolation`, `test_x_test_untouched`). Followed by independent read-only Post-Confirmatory Audit (`PASS 7/7`) and append-only Ledger Addendum `v1.5` (`D11`).
