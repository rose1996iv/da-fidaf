# DA-FIDAF `EXP-GAP-5` Protocol — `v2.0` (Multi-Dataset Generalization on `CICIoT2023` & `Edge-IIoTset`, `C3` Minority-Aware Replay Comparison & Protocol-Confounding Sensitivity Audit)

**Document Version:** `v2.0` *(Frozen pre-registered protocol promoted from independent-review-passed [`EXP_GAP_5_Protocol_v1_1_CANDIDATE.md`](EXP_GAP_5_Protocol_v1_1_CANDIDATE.md) with `3` verified non-blocking minor corrections [`N-m1`–`N-m3`]; both prior snapshots [`v1.0-DRAFT`](EXP_GAP_5_Protocol_v1_0_DRAFT.md) and [`v1.1-CANDIDATE`](EXP_GAP_5_Protocol_v1_1_CANDIDATE.md) preserved byte-identical)*  
**Date:** `2026-11-30`  
**Status:** **`FROZEN PRE-REGISTERED PROTOCOL (v2.0) — IMPLEMENTATION, GATE 1 PILOT, GATE 2 EXECUTION & GIT OPERATIONS REQUIRE SEPARATE EXPLICIT AUTHORIZATION`** *(Protocol text locked and immutable; no code implementation, data processing, Gate 1 determinism pilot, Gate 2 confirmatory execution, or Git commit/push authorized without separate explicit user approval)*  
**Repository Provenance:** `I:\Projects\da-fidaf` (`main`, `HEAD = adf0d1a001719756d5304e771c41306119ba460f`; `0` tracked modifications; pre-existing untracked non-`GAP-5` files `docs/repository/PUBLICATION_COMPLETION_REPORT.md` and `docs/repository/proposed_staged_updates/` sit outside `GAP-5/` and are untouched, *`m5`*).  
**Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and [`DA_FIDAF_METHOD_GAP_REGISTER.md`](../../../methodology/DA_FIDAF_METHOD_GAP_REGISTER.md), the original approved PhD proposal PDF/DOCX (`Methodology v1.0`) remains absent on disk (`GAP-01`). All `20` immutable provenance anchors verified intact are enumerated with full SHA-256 digests in §7.3.

---

## 1. Ratified Decision Log (`E1–E5`, `D1–D6`, Review Resolutions & Inherited Locks)

### 1.1 User-Approved Edge-IIoTset Structural Decisions (`E1–E5`)
| ID | Approved Choice | Exact Specification |
|---|---|---|
| **`E1-19`** | **`19`-File `3C` PASS Corpus** | Use strictly the `19` raw-integrity-verified Edge-IIoTset CSVs (`8` Normal sensor files + `11` Attack files; `13,047,189` raw rows). Exclude the `4` integrity-failed CSVs (`DDoS_UDP_Flood_attack.csv`, `MITM_attack.csv`, `Modbus.csv`, `Temperature_and_Humidity.csv`) and exclude `DDoS_ICMP_Flood_attack.csv` (`100.0%` all-zero `Clean-19`). Retain `OS_Fingerprinting` (`1,001` rows) as binary `1` + preserved raw token without editing `schemas.py`. |
| **`E2-A`** | **`Clean-19` Primary + `TCP-7 (D1)` Sensitivity** | Primary `19`-feature numeric/hex-parsed schema (`Clean-19`) with `TCP-7` (`7` pure TCP columns, indices `[4..10]`) reported separately to isolate `MQTT` (`100%` Normal) / `HTTP` (`100%` Attack) protocol confounding. |
| **`E3-B`** | **Design B `2%` Raw Buffer Guard** | Remove `buf = int(0.02 * N_raw)` rows at **each** internal split boundary (`Train \| buf \| Val \| buf \| Test`; `4%` total removed), with live fail-closed assertion `buf >= max_timestamp_inversion_span(file) + 1` (verified PASS `19/19`, minimum margin `+19` on `OS_Fingerprinting`; full `19`-row table and exact formula locked in §3.2, *`B2`*). |
| **`E4-A`** | **Balanced Deterministic `25k / 15k` Caps** | Per-file total cap of **`25,000` Normal** and **`15,000` Attack** rows, deterministic sampling, **zero oversampling**. |
| **`E5-BA`** | **Separate `Design B` and `Design A (A-1)` Arms** | Evaluate `Design B` (capture-order contiguous blocks) and `Design A (A-1)` (whole-file disjoint partition) strictly as separate evaluation arms; never pool them. |

### 1.2 User-Approved Consolidated GAP-5 Decisions (`D1–D6` + `B1/B4/M3` Resolutions)
| ID | Approved Choice | Authoritative Specification |
|---|---|---|
| **`D1`** | **CIC-Only Synthetic Covariate-Shift `E6`; Edge Synth Shift `UNRESOLVED`** | Run closed-loop synthetic covariate-shift `E6` **strictly on `CICIoT2023`** using verified `VER-PSI PASS` features **`[3, 30, 32] = ('Rate', 'Tot sum', 'Max')`** (`100.0%` client/fleet recall, `0.10%` clean client FAR, `0.00%` clean fleet FAR). Exclude synthetic covariate shift on `Edge-IIoTset` (`tcp.len`-only `VER-PSI FAIL`: `0.00%` fleet recall + `85.13%` TCP control-packet payload artifacts); keep Edge synthetic drift explicitly **`UNRESOLVED`**. |
| **`D2`** | **`CICIoT2023` `stride = 200`, Pure Global Stride, Binary-Only** | Uniform global stride **`stride = 200`** across all `63` `Merged*.csv` shards (`45,019,234` valid rows, skipping `9` verified malformed rows; no tail truncation → **`225,097` sampled rows**), `BLAKE2b-128` 39-feature hash grouping (excluding `Label`, little-endian `<f8`), drop **`3` binary-conflict groups (`12` rows)** → **`225,085` kept rows** (`189,779` groups, `0` cross-split hash overlap), retain intra-Attack raw-34 conflicts (`6,540` groups / `19,830` rows) with exact counts logged, binary evaluation only (`to_binary()` + raw token preserved, `schemas.py` unchanged). |
| **`D3`** | **Static Base-FL on Edge `Design A` & `Design B`, Proportional Caps, `np.linspace`** | Evaluate both `Edge Design B` (`242,514 / 51,967 / 51,969 = 346,450`) and `Edge Design A (A-1)` (`175,000 / 95,000 / 76,926 = 346,926`) via **standalone static Base-FL (`T_base = 10`, `K = 10`)** (`Design B` = capture-order in-family; `Design A` = unseen-file/scenario holdout). Apply proportional per-file caps (`70/15/15` of `25k/15k` = `17,500/3,750/3,750` N and `10,500/2,250/2,250` A on `Design B`; full `25k/15k` on `Design A`) via deterministic **`np.linspace(0, n_block - 1, take, dtype=np.int64)`** with uniqueness assertion `len(np.unique(idx)) == take` (*`m2`*). |
| **`D4`** | **`fixed_domain_log1p [-20, 20]` + Policy B + Sensitivity Arms** | Primary preprocessing: **`fixed_domain_log1p`** with **Policy B** (`NaN -> 0.0`, `+Inf -> +clip`, `-Inf -> -clip`, `signed log1p`, clipped to **`[-20.0, 20.0]`**, `float64 -> float32`, $\epsilon_{\text{preprocess}} = 0.0$). Sensitivity arms: **`fixed_domain_log1p [-10.0, 10.0]`** on `CICIoT2023` (`E6-S1`; omitted on Edge where verified `Design B` `max log1p = 7.51 < 10.0` [`0` rows clipped] and `Design A` `max log1p = 11.33` clips only `1 / 175,000 = 0.00057%` Train row, empirically negligible, *`B5`*) and **train-only `RobustScaler`** (`TrainOnlyPreprocessor`, `clip = 20.0`) across `CICIoT2023` (`E6-S1`), `Edge Design B`, and `Edge Design A`. |
| **`D5`** | **`E6-S0/S1/S2/S5`, `GAP-3` `C2` Agg, `fixed-0.50` Primary / `tau_val` Secondary, Frozen `v3` `C1`, `7B` `c3_minority_aware`** | Non-DP `E6` (`6A`) on `CICIoT2023` over **`4` core scenarios (`E6-S0, S1, S2, S5`; excluding `S4` backdoor and `S6` `ALIE`)**; inherit **`GAP-3` sample-weighted `FedAvg` + `0.5/0.5 TrimmedMean(0.15)`**; primary metric **`fixed-0.50` Macro-F1** + threshold-free `ROC-AUC`/`PR-AUC`, with **`tau_val`-calibrated Macro-F1** as mandatory secondary; **frozen `v3` `C1` (`0.75 / 1.15 / 1.65`) only**; include separately labeled **`7B` `c3_minority_aware`** arm with unique without-replacement reservoir storage (`<= 250` minority) and fixed `16/16` shuffled-cycle replay allowing within-step wrap-around when `1 <= |B_{k,c}| < 16` + `n_small_class_pools_lt16` telemetry (*`B4`*). |
| **`D6`** | **Minimal Disjoint Matrix (`30` Shared CIC Anchors + `320` CIC `E6` + `60` Edge Static = `380` Ledger Runs / `410` Executed Jobs) & Corpus-Separated Holm Families** | Lock the minimal Gate 2 matrix (`30` reusable shared `CICIoT2023` Base-FL $M_0$ anchors [excluded from additive ledger run total per `GAP-3`/`GAP-4` convention] + **`320` confirmatory `CICIoT2023` `E6` trajectories** + **`60` confirmatory standalone `Edge-IIoTset` static Base-FL runs** = **`380` new disjoint confirmatory ledger runs** → `6,045` cumulative disjoint total; **`410` total Gate 2 executed jobs** = `90` Base-FL models trained + `320` `E6` trajectories; plus `2` excluded Gate 1 pilot runs on `ARM_ID = 6`, *`B1`, `M3`*) and **`8` strictly corpus-separated Holm families (`20` primary Holm tests total; zero pooling)**. |

### 1.3 Inherited Locked Constants (Verbatim From `EXP-GAP-1`–`EXP-GAP-4`)
- **Model Backbone (`common_phase4.CompactMLP`):** `Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)`:
  - `CICIoT2023` (verified exact **`in_dim = 39`, `n_miss_ind = 0`** under all `3` `PREP_ID` regimes because `X_train` has `0` non-finite cells, *`B5`*): **`4,865` params (`19,460 B`)**.
  - `Edge-IIoTset Clean-19` (`in_dim = 19`, `0` non-finite cells): **`3,585` params (`14,340 B`)**.
  - `Edge-IIoTset TCP-7` (`in_dim = 7`, `0` non-finite cells): **`2,817` params (`11,268 B`)**.
- **Seeds & Federation:** `K = 10` simulated logical gateways, `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` (`n = 10`, `df = 9`, exact two-sided Wilcoxon floor `p_min = 0.001953`).
- **Base FL Training (`T_base = 10`):** Pure `Dir(0.5)` client partition on `D_fl_train` (`85%` of `Train`), `set_all_seeds(seed)` immediately prior to `CompactMLP(in_dim, 2)` initialization, `2` local epochs/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, per-client clamped `clean_pw[k] = min(10.0, max(0.1, n_neg / n_pos))` (`1.0` single-class fallback), sample-weighted `FedAvg` (`|D_fl_train[k]|`), local round seed `seed * 1000 + rnd * 31 + k` (`GAP-3` Non-DP parity).
- **Closed-Loop `E6` Core (`CICIoT2023`):** `FeatureDriftDetector(psi_threshold = 0.25, n_bins = 5)` fitted strictly on row-disjoint client-local `D_val_psi_ref[ref_parts[k]]`, `PageHinkleyDetector(delta = 0.005, threshold = 0.10, min_samples = 3)`, `p_min = 0.06` simplex-floored stream partitioning, `q_min = 3`, `cooldown = 0`, `N_adapt_steps = 8`, `batch_size = 64` (`512` sample presentations/client-round), `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, frozen `v3` 6-arg zero-role-isolated `C1` (`0.75 / 1.15 / 1.65`), `C2` 4-tier response + verified-quorum veto (`|A_t^acc| < 3`), and non-interchangeable `contingency_3x5`, `contingency_3x4`, `decisive_3x3`, and Option A `AURC`.

---

## 2. Research Questions, Pre-Registered Hypotheses & Explicit Non-Claims

### 2.1 Primary Research Questions (`RQ-GAP5`)
1. **`RQ5-1` (`CICIoT2023` Closed-Loop `E6` Generalization):** On a second, independent, high-dimensional (`d = 39`, `42.24:1` imbalanced, `0`-overlap hash-grouped) IoT corpus (`CICIoT2023`), does Non-DP integrated `C1 + C2 + C3` recover fixed-`0.50` Macro-F1 under controlled abrupt covariate shift on `(Rate, Tot sum, Max)` relative to `static` (`F1_CIC_RECOVERY`), defend against poisoning/Byzantine attacks relative to unprotected `c3_only` (`F2_CIC_DEFENSE`), and protect `D_prior_audit` against forgetting relative to compute-matched `fine_tune` (`F3_CIC_FORGET`)?
2. **`RQ5-2` (`7B` Minority-Aware Replay Efficacy Under `42:1` Scarcity):** Under `CICIoT2023`'s severe `42.24:1` benign scarcity, does local minority-preserving without-replacement reservoir storage (`<= 250` minority) paired with fixed `16/16` class-balanced shuffled-cycle replay (`c3_minority_aware`, *`B4`*) improve closed-loop drifted `fixed-0.50` Macro-F1 (`F4_CIC_MINAWARE_F1`) and/or `D_prior_audit` forgetting (`F5_CIC_MINAWARE_FORGET`) relative to `GAP-3` client-proportional `C3` replay?
3. **`RQ5-3` (Preprocessing, Clip-Bound & Protocol-Shortcut Sensitivity Across `CICIoT2023` and `Edge-IIoTset`):**
   - On `CICIoT2023` `E6-S1`, does `fixed_domain_log1p [-20, 20]` preserve or improve closed-loop utility relative to `[-10, 10]` (which saturates `43.78%` of `Rate` pre-shift) and train-only `RobustScaler` (`F6_CIC_PREP_CLIP_SENS`)?
   - On `Edge-IIoTset` (`Design B` capture-order `F7_EDGE_B_SENS` and `Design A` unseen-file holdout `F8_EDGE_A_SENS`, strictly separated), how much Base-FL Macro-F1 reflects `MQTT`/`HTTP` protocol-feature inflation (`Clean-19` vs. `TCP-7`) and `fixed_domain_log1p` vs. train-only `RobustScaler`?

### 2.2 Mandatory Explicit Non-Claims & Scope Boundaries
`EXP-GAP-5` **cannot** support — and explicitly disclaims:
1. **No Natural Temporal-Drift Claims:** Neither `CICIoT2023` (lacks timestamps; `1A` uniform stride + feature-hash grouping) nor `Edge-IIoTset` (`frame.time` lacks month/day, contains macro-seams; `Design B` is strictly capture-order burst separation) supports natural chronological drift claims.
2. **No Synthetic Covariate-Shift `E6` Claims on `Edge-IIoTset`:** Synthetic covariate shift on `Edge-IIoTset` (`Clean-19` & `TCP-7`) remains explicitly **`UNRESOLVED`** following `VER-PSI FAIL` (`0.00%` fleet recall on `tcp.len`-only + control-packet payload artifacts).
3. **No Cross-Dataset Transfer (`E5: HOLD`) & Zero Pooling:** `ToN-IoT`, `CICIoT2023`, `Edge Design B`, and `Edge Design A` are never pooled in training, calibration, or hypothesis testing; [`schemas.py`](../../../../src/dafidaf/data/schemas.py) remains unmodified (`verified_for_e5 = False`).
4. **No Privacy / Cryptographic Claims in `GAP-5`:** `dp_enabled = False` and `secure_aggregation_active = False` across all `EXP-GAP-5` arms (`6A` Non-DP primary).
5. **No Rare Multi-Class or Strictly Coarse-Family-Disjoint Claims:** `CICIoT2023` is evaluated strictly in binary mode (no per-raw-34 rare-class claims, e.g., `UPLOADING_ATTACK = 4` rows); `Edge Design A (A-1)` is **attack-file & sensor-file disjoint** (`malware_ransomware` strictly coarse-family unseen in `Test`, while `web_injection` and `recon_scan` appear via distinct tools in `Train`/`Val`/`Test`).
6. **Hardware & `GAP-01` Boundaries:** Desktop `GTX 1650` telemetry quantifies *relative algorithmic overhead only* (`hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`, NOT embedded IoT feasibility `GAP-08`); `GAP-01` (absent proposal PDF/DOCX) remains unchanged.
7. **Controlled Synthetic Shift Disclosure on `CICIoT2023`:** Shifting `[3, 30, 32] = ('Rate', 'Tot sum', 'Max')` in transformed space while holding `AVG`, `Tot size`, `Min`, `Std`, `Variance`, and `IAT` fixed breaks exact packet-aggregate algebraic identities (matching `GAP-1`–`GAP-4`'s `ToN-IoT` synthetic shift abstraction) and is labeled strictly as **controlled synthetic covariate shift**.
8. **Replay Oversampling Disclosure (`B4`):** In `ARM_ID = 6` (`c3_minority_aware`), reservoir storage `B_k` is constructed strictly without replacement (every stored index is unique), whereas mini-batch `16/16` shuffled-cycle replay sampling repeats stored minority examples across and (when `1 <= |B_{k,c}| < 16`) within steps relative to the `42:1` base prior.

---

## 3. Exact Deterministic Data Pipelines, Verified Tables & Preprocessing Specifications

### 3.1 Corpus 1 — `CICIoT2023` (`PARTITION_ID = 51`, Verified Exact Counts & Canonical Schema, *`B3`*)
- **Source Directory (Read-Only):** `I:\IoT\CIC_IOT_Dataset2023\MERGED_CSV\Merged01.csv` through `Merged63.csv` (lexicographically sorted `63` shards, identical `40`-column header).
- **Exact Canonical `39`-Feature Schema (`0..38`, Column `39` = `Label`, *`B3`*):**
  `[0] Header_Length`, `[1] Protocol Type`, `[2] Time_To_Live`, **`[3] Rate`**, `[4] fin_flag_number`, `[5] syn_flag_number`, `[6] rst_flag_number`, `[7] psh_flag_number`, `[8] ack_flag_number`, `[9] ece_flag_number`, `[10] cwr_flag_number`, `[11] ack_count`, `[12] syn_count`, `[13] fin_count`, `[14] rst_count`, `[15] HTTP`, `[16] HTTPS`, `[17] DNS`, `[18] Telnet`, `[19] SMTP`, `[20] SSH`, `[21] IRC`, `[22] TCP`, `[23] UDP`, `[24] DHCP`, `[25] ARP`, `[26] ICMP`, `[27] IGMP`, `[28] IPv`, `[29] LLC`, **`[30] Tot sum`**, `[31] Min`, **`[32] Max`**, `[33] AVG`, `[34] Std`, `[35] Tot size`, `[36] IAT`, `[37] Number`, `[38] Variance`. *(Bold indices `[3, 30, 32]` are the `E6` synthetic covariate-shift targets.)*
- **Step 1 — Header Verification, Typed PyArrow Load & Pure Global Uniform Striding (`stride = 200`):**
  - Assert stripped column names of every shard `Merged01.csv..Merged63.csv` match the exact `40`-element list above (`[0..38] + ['Label']`).
  - Read via `pyarrow.csv.read_csv(..., parse_options=ParseOptions(invalid_row_handler=skip_and_count), convert_options=ConvertOptions(column_types={c: pa.float64() for c in CIC_39} | {'Label': pa.string()}))`.
  - Fail-closed assertions across all `63` shards: `valid_rows_scanned == 45_019_234` and `malformed_skipped == 9` (`1` each in `Merged42, 44, 46–52`).
  - Select every valid row with `global_valid_idx % 200 == 0` (offset `0`, no tail truncation), recording its `global_valid_idx` → fail-closed assert **`raw_sampled == 225_097`**.
- **Step 2 — Canonical Little-Endian `<f8` `BLAKE2b-128` 39-Feature Hash Grouping & Binary-Conflict Drop (*`B3`*):**
  - Cast raw `39` feature columns (strictly excluding `Label`) to `np.dtype('<f8')` (explicit IEEE-754 little-endian `float64`); canonicalize `-0.0 -> +0.0` (`arr[arr == 0.0] = 0.0`) and canonicalize all `NaN` bit patterns to a single quiet `NaN` (`np.where(np.isnan(row), np.nan, row).astype('<f8')`), preserving `+Inf`/`-Inf` bit patterns distinctly.
  - Compute `h = hashlib.blake2b(row_canon.tobytes(), digest_size=16).digest()` → fail-closed assert **`unique_raw_groups == 189_782`**.
  - Map binary label via `CICIOT2023_LABEL_ONTOLOGY.to_binary(raw_label.strip())` (`0 = BENIGN`, `1 = Attack`), preserving `raw_label` string token (`schemas.py` untouched).
  - **Drop every hash group where `len({y_bin}) > 1`:** fail-closed assert **`binary_conflict_groups_dropped == 3`** (`0.0016%`) and **`binary_conflict_rows_dropped == 12`** (`0.0053%`).
  - Log retained intra-Attack raw-34 conflict groups (`6,540` groups / `19,830` rows, `8.81%`, all `y_bin == 1`) and cross-coarse-family Attack conflicts (`1` group / `6` rows).
  - Preserve natural intra-group multiplicity → fail-closed assert **`kept_rows == 225_085`**, **`kept_groups == 189_779`**, **`kept_benign == 5_206` (`2.3129%`)**, **`kept_attack == 219_879` (`97.6871%`)**, ratio **`42.24 : 1`**.
- **Step 3 — Deterministic Group-Disjoint Stratified `70 / 15 / 15` Split & Canonical Post-Split Row Ordering (*`B3`*):**
  - Sort retained groups deterministically by `(y_bin, -group_size, hash_bytes)` and assign each group greedily to `sp ∈ ("Train", "Val", "Test")` maximizing `(target_ratio[sp] * class_total[y_bin] - current_count[sp][y_bin])` (deterministic tie-break `Train > Val > Test`).
  - **Canonical Post-Split Row Ordering Lock (*`B3`*):** Immediately after all groups are assigned, **sort the assigned row indices inside `Train`, `Val`, and `Test` strictly ascending by original `global_valid_idx` (`np.sort`)** before Step 4 and before preprocessing! This guarantees bit-identical `StratifiedShuffleSplit` and `Dir(0.5)` behavior across all implementations.
  - Fail-closed assertions:
    - `Train = 157,559` (`3,644` B `2.313%`, `153,915` A `97.687%`, `0` non-finite cells)
    - `Val = 33,763` (`781` B `2.313%`, `32,982` A `97.687%`, `3` non-finite cells: `col 3 Rate: 1 +Inf`, `col 34 Std: 1 NaN`, `col 38 Variance: 1 NaN`, *`B5`*)
    - `Test = 33,763` (`781` B `2.313%`, `32,982` A `97.687%`, `0` non-finite cells)
    - Cross-split feature-hash intersections: `Tr ∩ Va == Tr ∩ Te == Va ∩ Te == 0`.
- **Step 4 — Exact `GAP-3` 7-Role Disjoint Inner Split per `seed ∈ SEEDS_10`:**
  - `X_train` (`157,559`) → `StratifiedShuffleSplit(test_size=0.15, random_state=seed)` → **`D_fl_train = 133,925`** (`~3,097` B) and **`D_prior_audit = 23,634`** (`ceil(0.15 * 157559)`, `~547` B, *`m2`*).
  - `X_val` (`33,763`) → Split A (`test_size=0.55, seed`) → `val_aux` (`45%`, `15,193`) vs. `stream_pool` (`55%`, `18,570`); Split B (`test_size=1/3, seed+1`) → `tmp_30` (`10,128`) vs. **`D_val_cal` (`15%`, `5,065`)**; Split C (`test_size=0.50, seed+2`) → **`D_val_probe_pool` (`5,064`)** vs. **`D_val_psi_ref` (`5,064`, `X`-only, `~117` B)**; Split D (`train_size=1200, seed+3`) → **`D_val_probe = 1,200`** (`~28` B; hard guard `>= 15`); Split E (`StratifiedKFold(10, shuffle=True, random_state=seed+4)`) → **`S_1..S_10`** (`~1,857` rows / `~43.0` B per round).
  - Simplex-floored client partitioning (`p_min = 0.06`, `K = 10`, `SeedSequence` tags `201/202/203`, hard guards `len >= 30, benign >= 1, attack >= 1` verified `0` failures across all `10` `SEEDS_10` in `VER-PSI`: `S_{t,k}` mean `185.7` rows / `4.30` B, realized minimum `110` total / `2` B [`2` benign + `108` attack; `seed = 101, client k = 1`, *`N-m1`*]).
  - `X_test` (`33,763`): `100%` untouched during base FL, calibration, PSI, probe, and `C3` adaptation (`x_test_used_for_probe_psi_cal_or_adapt = False`).

### 3.2 Corpus 2 & 3 — `Edge-IIoTset` (`E1-19`, `Design B` `PARTITION_ID = 52` & `Design A` `PARTITION_ID = 54`, *`B2`, `B3`, `m1`, `m2`*)
- **Source Directory (Read-Only):** `I:\IoT\Edge_IIoT Dataset\Edge-IIoTset dataset`.
- **Canonical File Paths, Concatenation Order & Verified `MAX_INVERSION_SPAN[f]` Table (`19` PASS Files, *`B2`, `B3`*):**
  All `Train`, `Val`, and `Test` matrices in **both `Design B` and `Design A`** MUST be assembled in exact **canonical order `1..19` below (Normal files sorted by `filename.lower()` ascending, then Attack files sorted by `filename.lower()` ascending; intra-file capture order strictly preserved within each file)**:

| Ord | Relative Path Under `Edge-IIoTset dataset\` | Class | `Design A` Split | `N_raw` | `buf = int(0.02*N_raw)` | Verified `MAX_INVERSION_SPAN[f]` | Margin `buf - (span + 1)` |
|---:|---|---|---|---:|---:|---:|---:|
| `1` | `Normal traffic\Distance\Distance.csv` | `0` | `Train` | `1,143,540` | `22,870` | `8` | `+22,861` |
| `2` | `Normal traffic\Flame_Sensor\Flame_Sensor.csv` | `0` | `Train` | `1,070,196` | `21,403` | `12` | `+21,390` |
| `3` | `Normal traffic\Heart_Rate\Heart_Rate.csv` | `0` | `Test` | `165,319` | `3,306` | `3` | `+3,302` |
| `4` | `Normal traffic\IR_Receiver\IR_Receiver.csv` | `0` | `Val` | `1,307,778` | `26,155` | `8` | `+26,146` |
| `5` | `Normal traffic\phValue\phValue.csv` | `0` | `Val` | `746,908` | `14,938` | `5` | `+14,932` |
| `6` | `Normal traffic\Soil_Moisture\Soil_Moisture.csv` | `0` | `Train` | `1,192,777` | `23,855` | `5` | `+23,849` |
| `7` | `Normal traffic\Sound_Sensor\Sound_Sensor.csv` | `0` | `Test` | `1,512,883` | `30,257` | `7` | `+30,249` |
| `8` | `Normal traffic\Water_Level\Water_Level.csv` | `0` | `Train` | `2,295,288` | `45,905` | `7` | `+45,897` |
| `9` | `Attack traffic\Backdoor_attack.csv` | `1` | `Train` | `24,862` | `497` | `0` | `+496` |
| `10` | `Attack traffic\DDoS_HTTP_Flood_attack.csv` | `1` | `Val` | `229,022` | `4,580` | `25` | `+4,554` |
| `11` | `Attack traffic\DDoS_TCP_SYN_Flood_attack.csv` | `1` | `Train` | `2,020,120` | `40,402` | `152` | `+40,249` |
| `12` | `Attack traffic\OS_Fingerprinting_attack.csv` | `1` | `Test` | `1,001` | `20` | `0` | `+19` |
| `13` | `Attack traffic\Password_attack.csv` | `1` | `Train` | `1,053,385` | `21,067` | `83` | `+20,983` |
| `14` | `Attack traffic\Port_Scanning_attack.csv` | `1` | `Val` | `22,564` | `451` | `3` | `+447` |
| `15` | `Attack traffic\Ransomware_attack.csv` | `1` | `Test` | `10,925` | `218` | `0` | `+217` |
| `16` | `Attack traffic\SQL_injection_attack.csv` | `1` | `Train` | `51,203` | `1,024` | `1` | `+1,022` |
| `17` | `Attack traffic\Uploading_attack.csv` | `1` | `Val` | `37,634` | `752` | `1` | `+750` |
| `18` | `Attack traffic\Vulnerability_scanner_attack.csv` | `1` | `Train` | `145,869` | `2,917` | `1` | `+2,915` |
| `19` | `Attack traffic\XSS_attack.csv` | `1` | `Test` | `15,915` | `318` | `0` | `+317` |

  *Explicitly Excluded (`5` files):* `DDoS_UDP_Flood_attack.csv`, `MITM_attack.csv`, `Modbus.csv`, `Temperature_and_Humidity.csv` (`4` integrity FAIL) and `DDoS_ICMP_Flood_attack.csv` (`100%` all-zero `Clean-19`).

- **Exact Live `max_timestamp_inversion_span(file)` Definition (*`B2`*):**
  1. Strip leading/trailing whitespace from `frame.time` and parse every row strictly via regex `^(?P<yr>\d{4})\s+(?P<hh>\d{2}):(?P<mm>\d{2}):(?P<ss>\d{2})\.(?P<ns>\d{9})$` (fail-closed assert `0` parse failures). Compute `yr = int(yr)` and `tod_ns = ((int(hh) * 3600 + int(mm) * 60 + int(ss)) * 1_000_000_000 + int(ns))` (`int64`).
  2. Partition row indices into continuous same-year/same-day segments at verified macro-seams where `yr[j] != yr[j - 1]` (`Water_Level` `2021→2022`) or `tod_ns[j] < tod_ns[j - 1] - 43_200_000_000_000` (midnight rollover `> 12 h` backward jump on `Distance` and `Ransomware`).
  3. Within each segment $S$ of length $m \ge 2$, compute exact inversion span:
     $$\text{max\_inversion\_span}(S) = \max\!\bigl(\{0\} \cup \{j - i : 0 \le i < j < m,\; \text{tod\_ns}[j] < \text{tod\_ns}[i]\}\bigr)$$
     in $O(m \log m)$ via `pmax = np.maximum.accumulate(tod_ns)`, `inv_js = np.where(tod_ns[1:] < pmax[:-1])[0] + 1`, `i_stars = np.searchsorted(pmax, tod_ns[inv_js], side='right')`, and `max(inv_js - i_stars)` (else `0`). Take the maximum across all segments of file $f$; assert live computed `span == MAX_INVERSION_SPAN[f]` and `buf >= span + 1` on all `19/19` files.
- **Exact Feature Schemas, Hex Parsing & `schemas.py` Note (*`m1`*):**
  - **`Clean-19` (`d = 19`, exact column order):** `[0] arp.opcode`, `[1] arp.hw.size`, `[2] http.content_length`, `[3] http.response`, `[4] tcp.connection.fin`, `[5] tcp.connection.rst`, `[6] tcp.connection.syn`, `[7] tcp.connection.synack`, `[8] tcp.flags`, `[9] tcp.flags.ack`, `[10] tcp.len`, `[11] mqtt.conflag.cleansess`, `[12] mqtt.conflags`, `[13] mqtt.hdrflags`, `[14] mqtt.len`, `[15] mqtt.msgtype`, `[16] mqtt.proto_len`, `[17] mqtt.topic_len`, `[18] mqtt.ver`.
  - **`TCP-7 (D1)` (`d = 7`, exact slice `[4..10]` of `Clean-19`):** `tcp.connection.{fin, rst, syn, synack}`, `tcp.flags`, `tcp.flags.ack`, `tcp.len`.
  - **Hex parsing:** Trim whitespace; empty string → `0.0`; explicit `int(s, 16)` for `0x`/`0X`-prefixed tokens on `{'tcp.flags', 'mqtt.conflags', 'mqtt.hdrflags'}`; `float(s)` otherwise. Fail-closed assert `0` parse failures and `0` non-finite values across all `19` files.
  - **Label & `OS_Fingerprinting` disclosure (*`m1`*):** Binary label = `0` (`Normal traffic`) / `1` (`Attack traffic`), preserving raw `Attack_type` token. Note that untouched `EDGE_IIOT_LABEL_ONTOLOGY` (`schemas.py` L114) maps `"fingerprinting"` (not `"os_fingerprinting"`) to `"recon_scan"`, so `to_coarse("OS_Fingerprinting")` returns `"unknown_attack"` while `to_binary("OS_Fingerprinting")` returns `1` — cleanly motivating binary evaluation + preserved raw token without editing `schemas.py`.
- **Exact `Design B` Split & Subsampling (`PARTITION_ID = 52`, Capture-Order Contiguous Blocks):**
  - For each file $f$ in canonical order `1..19`: `buf = int(0.02 * N_raw)`, `rem = N_raw - 2 * buf`, `r_tr = int(0.70 * rem)`, `r_va = int(0.15 * rem)`, `r_te = rem - r_tr - r_va`; `Train_raw = [0 : r_tr]`, discard `[r_tr : r_tr + buf]`, `Val_raw = [r_tr + buf : r_tr + buf + r_va]`, discard `[r_tr + buf + r_va : r_tr + 2*buf + r_va]`, `Test_raw = [r_tr + 2*buf + r_va : N_raw]`.
  - Proportional per-file cap (`cap = 25_000` Normal / `15_000` Attack): `cap_tr = int(0.70 * cap)` (`17,500` N / `10,500` A), `cap_va = int(0.15 * cap)` (`3,750` N / `2,250` A), `cap_te = cap - cap_tr - cap_va` (`3,750` N / `2,250` A). Within each block of length `r_sp`, take `take = min(r_sp, cap_sp)` via `idx = np.linspace(0, r_sp - 1, take, dtype=np.int64)` if `take < r_sp` else `np.arange(r_sp, dtype=np.int64)`; fail-closed assert **`len(np.unique(idx)) == take`** (*`m2`*).
  - **Verified Exact Counts (`Design B`):** `Train = 242,514` (`140,000` N / `102,514` A), `Val = 51,967` (`30,000` N / `21,967` A), `Test = 51,969` (`30,000` N / `21,969` A), **Total = `346,450`** (`57.73%` N / `42.27%` A, `1.37 : 1` in every split; `Ransomware = 7,342/1,573/1,574`, `OS_Fingerprinting = 672/144/145`, all other `9` Attack files `10,500/2,250/2,250`).
  - Inner `Train` split per `seed`: `StratifiedShuffleSplit(test_size=0.15, random_state=seed)` → `D_fl_train = 206,136` (`85%`) and `D_prior_audit = 36,378` (`ceil(0.15 * 242514)`, `15%`, *`m2`*).
- **Exact `Design A (A-1)` Split & Subsampling (`PARTITION_ID = 54`, Whole-File Disjoint Holdout):**
  - Assign each file $f$ to its `Design A` split per the table above (`Train`: `1, 2, 6, 8, 9, 11, 13, 16, 18`; `Val`: `4, 5, 10, 14, 17`; `Test`: `3, 7, 12, 15, 19`), concatenating strictly in ascending `Ord` order. Per file, take `take = min(N_raw, cap)` (`25,000` N / `15,000` A) via `idx = np.linspace(0, N_raw - 1, take, dtype=np.int64)` if `take < N_raw` else `np.arange(N_raw, dtype=np.int64)`; fail-closed assert **`len(np.unique(idx)) == take`** (*`m2`*).
  - **Verified Exact Counts (`Design A`):** `Train = 175,000` (`100,000` N `57.14%` / `75,000` A `42.86%`, `1.33:1`), `Val = 95,000` (`50,000` N `52.63%` / `45,000` A `47.37%`, `1.11:1`), `Test = 76,926` (`50,000` N `65.00%` / `26,926` A `35.00%`, `1.86:1`; `XSS 15,000`, `Ransomware 10,925`, `OS_Fingerprinting 1,001`), **Total = `346,926`**.
  - Inner `Train` split per `seed`: `StratifiedShuffleSplit(test_size=0.15, random_state=seed)` → `D_fl_train = 148,750` (`85%`) and `D_prior_audit = 26,250` (`ceil(0.15 * 175000)`, `15%`, *`m2`*).

### 3.3 Exact Preprocessing Regimes (`D4`, `B5`, Identical Sample Membership Within Every Corpus)
All preprocessing regimes within a corpus operate on **identical sample indices and client partitions** (`raw_sample_membership_identical = True`):
1. **`fixed_domain_log1p_20` (`PREP_ID = 1`, Primary across `CICIoT2023`, `Edge-B`, `Edge-A`; $\epsilon_{\text{preprocess}} = 0.0$):**
   - Start from raw `float64` matrix `X`.
   - **Policy B (Non-Finite Handling):** Record `pos_inf = np.isposinf(X)` and `neg_inf = np.isneginf(X)`; set `X[np.isnan(X) | pos_inf | neg_inf] = 0.0`.
   - Compute `lp = np.clip(np.sign(X) * np.log1p(np.abs(X)), -20.0, 20.0)` in `float64`; restore `lp[pos_inf] = 20.0`, `lp[neg_inf] = -20.0`; cast to `float32`.
   - Fail-closed assert `np.all(np.isfinite(lp))` and `np.max(np.abs(lp)) <= 20.0`.
2. **`fixed_domain_log1p_10` (`PREP_ID = 2`, `CICIoT2023` Clip-Bound Sensitivity Arm; $\epsilon_{\text{preprocess}} = 0.0$):**
   - Identical Policy B formula clipped to `[-10.0, 10.0]` (`lp[pos_inf] = 10.0`, `lp[neg_inf] = -10.0`; note `43.78%` pre-shift `Rate` saturation on `CICIoT2023`).
   - *Verified Edge-IIoTset exclusion justification (`B5`):* On `Edge Design B`, verified `max log1p = 7.5093 < 10.0` (`0` rows clipped → mathematically identical to `[-20, 20]`). On `Edge Design A`, `http.content_length` reaches `83,655.0` (`log1p = 11.3345 > 10.0`) on `1` row in `Vulnerability_scanner_attack.csv` `Train` (`1 / 175,000 = 0.00057%`, `0` rows in `Val`/`Test` → empirically negligible), justifying excluding a separate `[-10, 10]` Edge arm.
3. **`global_train_only_robust` (`PREP_ID = 3`, Sensitivity Arm Across `CICIoT2023`, `Edge-B`, `Edge-A`, *`B5`*):**
   - Exact [`TrainOnlyPreprocessor(PreprocessorConfig(impute_strategy="median", scale_strategy="robust", add_missing_indicators=True, clip_abs_value=20.0))`](../../../../src/dafidaf/data/preprocessing.py#L10-L143) semantics fitted **strictly on `X_train` (`split_name="train"`)**:
     - Non-finite values (`NaN`, `±Inf`) treated as missing (`is_miss = not math.isfinite(raw)`), imputed with train-only median (`sv[m // 2]` odd, `0.5 * (sv[m//2 - 1] + sv[m//2])` even).
     - Exact integer-indexed quartiles `q25 = sv[int(0.25 * (m - 1))]`, `q75 = sv[int(0.75 * (m - 1))]`, `iqr = q75 - q25`, `scale = iqr if iqr > 1e-9 else (sample_std(ddof=1) or 1.0)`, clipped to `[-20.0, 20.0]`, cast to `float32`. (Do **not** call `common_phase4._fit_train_only_robust_scaler`, which uses `np.nanpercentile`/`ddof=0`/`clip=10.0`; if vectorized in NumPy for runtime speed, unit test `test_train_only_robust_parity_and_no_val_leakage` MUST verify `max_abs_diff <= 1e-6` against `TrainOnlyPreprocessor`.)
     - Because `X_train` has `0` non-finite cells on all three corpora (`CICIoT2023`'s `3` non-finite cells land strictly in `X_val` and are median-imputed from `X_train`), verified `indicator_indices == ()` (`n_miss_ind == 0`), guaranteeing exact `in_dim = 39` (`CICIoT2023`) and `in_dim = 19` (`Edge Clean-19`) across all preprocessing arms.

---

## 4. Exact Closed-Loop `E6` Specification (`CICIoT2023`), `7B` `c3_minority_aware` Algorithm & CRN RNG Map

### 4.1 Self-Contained Closed-Loop `E6` Rules (`D1`, `D5`, `M1`, `CICIoT2023` Only)
All `4` core scenarios preserve exact `GAP-3`/`GAP-4` CRN `SC_ID ∈ {0, 1, 2, 5}` (`R1..R3` clean pre-onset; `R4..R10` active):

| `SC_ID` | Scenario Key | Active `R4..R10` Client Roles (`K = 10`) | Exact Perturbation / Attack (`R4..R10`) |
|---:|---|---|---|
| `0` | `E6-S0` | `stat = {0..9}`, `drift = ∅`, `mal = ∅` | Clean stationary control (`0` drift, `0` attack). |
| `1` | `E6-S1` | `stat = {0,1}`, `drift = {2..9}`, `mal = ∅` | On `k ∈ {2..9}`: `x[:, [3, 30, 32]] += 1.5 + N(0, 0.1^2)` in transformed space (`float64 -> float32`, no re-clipping, `y` untouched; `[3, 30, 32] = ('Rate', 'Tot sum', 'Max')`). |
| `2` | `E6-S2` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + `40%` `label_flip` (`m = rng_att.random(n) < 0.40; y_loc[m] = 1 - y_loc[m]`, recomputed clamped `pos_weight`) & `drift_vote = True` on `{0,1}`. |
| `5` | `E6-S5` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + honest train on unmodified `(X_loc, y_loc)` with frozen `clean_pw[k]`, then submit $\tilde{\Delta}_{t,k} = -8.0\,\Delta_{t,k}$ & `drift_vote = True` on `{0,1}`. |

*(Excluded: `E6-S4` backdoor [no corpus-defined trigger] and `E6-S6` `ALIE` [established honest stress boundary in `GAP-2`/`GAP-3`].)*

- **Exact 6-Phase Round Loop & Arm-Specific Mechanics (Verbatim [`EXP_GAP_3_Protocol_v3_0.md`](../GAP-3/EXP_GAP_3_Protocol_v3_0.md) §3.1 & §5.1 Parity, *`M1`*):**
  1. **Phase 1 (Benign Environment Prequential Eval):** Evaluate $M_{t-1}$ across all `10` clients strictly on the **benign environment stream** (`k ∈ {0,1}` ALWAYS keep unmodified `(X_{t,k}, y_{t,k})` during Phase 1 on `E6-S2`/`E6-S5` so attacker poisoning never contaminates evaluation ground truth!). Compute fleet `fixed-0.50` Macro-F1 (primary), `tau_val` Macro-F1 (secondary), `ROC-AUC`, `PR-AUC`, and per-client unweighted `[1e-6, 1 - 1e-6]`-clipped `local_pre_bce[k]`.
  2. **Phase 2 (Local Drift Proposals & Attacker Isolation):** Honest clients compute `local_psi[k] = det_k.detect(X_loc[k]).max_psi` (`FeatureDriftDetector(0.25, n_bins=5)` fitted on `D_val_psi_ref[ref_parts[k]]`) and `local_ph_triggered[k] = ph_k.update(local_pre_bce[k])` (`PageHinkleyDetector(0.005, 0.10, 3)`), proposing `drift_vote[k] = (local_psi[k] >= 0.25) or local_ph_triggered[k]`. Attackers `k ∈ {0,1}` on `R4..R10` of `E6-S2`/`E6-S5` compute `local_psi[k]` on **unmodified** `X_{t,k}`, update `ph_k.update(local_pre_bce[k])`, and submit adversarial `drift_vote[k] = True`.
  3. **Phase 3 (Raw Quorum Gate `q_min = 3`):** Static arms (`ARM_ID 0, 7, 9`) never adapt (`0` steps, `0` B payload, $M_t = M_{t-1}$). Adaptive arms (`ARM_ID 1–6, 8, 10`): if $|\mathcal{A}_t^{\text{cand}}| < 3$, `0` clients train (`0` steps, `0` B uplink/downlink, $M_t = M_{t-1}$, `C1` not invoked, `ema_state`/`strikes_state`/`PH_k` unchanged).
  4. **Phase 4 (Local `8`-Step Adaptation):** When $|\mathcal{A}_t^{\text{cand}}| \ge 3$, every $k \in \mathcal{A}_t^{\text{cand}}$ executes `N_adapt_steps = 8`, `batch_size = 64` (`512` presentations/client-round), `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, per-step Dropout RNG (`tag = 404`). `ARM_ID = 3` runs `64` curr / `0` rep (`fine_tune`); `ARM_ID 1, 2, 4, 5, 8, 10` run `GAP-3` client-proportional `32/32` replay (`cap = 500`, `|B_k| >= 32`); `ARM_ID = 6` runs `7B` `c3_minority_aware` (§4.2).
  5. **Phase 5 (`C1` Attribution & `C2` Aggregation):**
     - **`ARM_ID = 1` (`c3_only_no_c1_c2`, `C1` OFF):** Passive diagnostic `w_attr[k] = 1.00`, `action_tier = Accept`, `c2_quorum_veto = False`; aggregates via `WeightedFedAvg(deltas_cand, w_eff = |S_{t,k}|)`, logging `effective_norm_agg_weight[k] = |S_{t,k}| / sum_cand |S_{t,j}|`; `C1` `ECE`/`AURC`/`ROC-AUC`/`PR-AUC = null`.
     - **`ARM_ID = 2` (`c3_trimmed_mean_no_c1`, `C1` OFF):** Passive `w_attr[k] = 1.00`, `action_tier = Accept`, `c2_quorum_veto = False`; aggregates via unweighted coordinate-wise `TrimmedMean(deltas_cand, trim_ratio = 0.20)` (`k_trim = floor(0.20 * |A_t^cand|)`); logs **`effective_norm_agg_weight = null`**, **`normalized_agg_weight_share_by_role = null`**, and `C1` `ECE`/`AURC`/`ROC-AUC`/`PR-AUC = null`.
     - **`ARM_ID 3, 5, 6, 8, 10` (Frozen `v3` `C1` ON, 4-Tier `C2`):** Exact 6-arg zero-role-isolated `C1` (`tau_dw = 0.75, tau_hold = 1.15, tau_strike = 1.65`) evaluated against `D_val_probe` (`1,200` rows); `Quarantine (0.00)` if `catastrophic or strikes >= 2`, else `Hold (0.10)` if `e >= 1.15`, else `Downweight (0.35)` if `e >= 0.75`, else `Accept (1.00)`.
     - **`ARM_ID = 4` (`c1_binary_c3_no_c2_tiers`, Binary `C2`):** Identical frozen `v3` score, strikes (`tau_strike = 1.65`), and $\hat{p}_{\text{mal}}$ (`tau_hold = 1.15`), removing solely intermediate tiers: `Quarantine (0.00)` if `catastrophic or strikes >= 2`, else `Accept (1.00)` (`0` `uncertain_downweight`/`uncertain_hold`, `selective_coverage = 1.0`, `|BEWR - (1 - BFQR)| <= 1e-9`).
     - **`C2` Verified-Quorum Veto & `0.5/0.5` Aggregation (`ARM_ID 3, 4, 5, 6, 8, 10`):** Let $\mathcal{A}_t^{\text{acc}} = \{k \in C_t : \text{action\_tier}_{t,k} == \text{Accept}\}$. If $|\mathcal{A}_t^{\text{acc}}| < 3$: `c2_quorum_veto = True`, $M_t = M_{t-1}$, `0` downlink bytes, `effective_norm_agg_weight = null`, `PH_k` NOT reset. Else (`|kept| >= |A_t^acc| >= 3`, guaranteeing `all_zero_fallback_rounds == 0`, *`m4`*): set $w_k^{\text{eff}} = w_{t,k}^{\text{attr}} \cdot |S_{t,k}|$ for `k in kept`, aggregate via `0.5 * WeightedFedAvg(d_kept, w_eff) + 0.5 * TrimmedMean(d_kept, 0.15)` when `|kept| >= 5` else `WeightedFedAvg(d_kept, w_eff)`, broadcast $M_t$ (`10 * model_bytes` downlink), and log `WeightedFedAvg`-component `effective_norm_agg_weight[k] = w_eff[k] / sum(w_eff)`.
  6. **Phase 6 (Selective `PH_k` Reset):** On committed rounds (`not c2_quorum_veto`), call `ph_k.reset()` strictly on $k \in \mathcal{A}_t^{\text{acc}}$ (`ARM_ID 3, 4, 5, 6, 8, 10`) or $k \in \mathcal{A}_t^{\text{cand}}$ (`ARM_ID 1, 2`).

### 4.2 Exact `7B` `c3_minority_aware` Algorithm Specification (`ARM_ID = 6`, *`B4` Resolved*)
Used strictly in `ARM_ID = 6` (`full_dafidaf_c1_c2_c3_minaware`) sharing **identical** `M_0`, `clean_pw[k]`, `D_fl_train[k]`, `S_{t,k}`, `D_val_psi_ref`, and CRN tags `401/403/404/501/601` with `ARM_ID = 5` (`full_dafidaf_c1_c2_c3`, `GAP-3` proportional replay):

1. **Unique, Without-Replacement Local Minority-Preserving Reservoir Storage (`B_k`, `cap = 500`, Client `k` `D_fl_train[k]` Only):**
   - Given client `k`'s sorted global indices `idx_k` into `D_fl_train` and labels `y_k = y_train[idx_k]`:
     - Let $I_{k,0} = \{i \in \text{idx}_k : y_i = 0\}$ ($n_{k,0} = |I_{k,0}|$) and $I_{k,1} = \{i \in \text{idx}_k : y_i = 1\}$ ($n_{k,1} = |I_{k,1}|$).
     - Identify local minority class $c_{\min} = 0$ if $n_{k,0} \le n_{k,1}$ else $1$; $c_{\text{maj}} = 1 - c_{\min}$.
     - Compute exact **without-replacement** storage quotas (every index stored in `B_k` is unique; no duplicated rows are stored in memory):
       $$m_{k,c_{\min}} = \min\!\left(n_{k,c_{\min}},\; \lfloor 500 / 2 \rfloor = 250\right), \qquad m_{k,c_{\text{maj}}} = \min\!\left(n_{k,c_{\text{maj}}},\; 500 - m_{k,c_{\min}}\right)$$
     - For each class $c \in \{0, 1\}$, if $m_{k,c} > 0$, permute ascending $I_{k,c}$ via `np.random.default_rng(np.random.SeedSequence([seed, 51, 301, k, c])).permutation(I_kc)` and store the first $m_{k,c}$ unique indices.
     - Concatenate and sort `B_k = np.sort(concat(take_0, take_1))`.
     - **Fail-Closed Assertions:** `32 <= len(B_k) <= 500` (verified `min |B_k| = 63` across `100` `(seed, k)` cells), `len(set(B_k)) == len(B_k)` (unique without-replacement storage), `set(B_k) ∩ set(prior_audit_idx) == ∅`, and `set(B_k) ⊆ set(idx_k)` (zero cross-client leakage). Single-class reservoirs ($n_{k,c_{\min}} == 0$; verified `3/100` client-seeds) are permitted without synthetic generation.
2. **Fixed `16/16` Class-Balanced Shuffled-Cycle Replay Sampling (`32` curr + `32` rep = `64` / step, `N_adapt_steps = 8`, *`B4`*):**
   - *Storage vs. Sampling Distinction:* While `B_k` stores strictly unique without-replacement rows, **replay mini-batch sampling intentionally re-weights minority presentations** (`16` class-`0` + `16` class-`1` per step) and **explicitly permits shuffled-cycle repetition both across steps and within a single step when `1 <= |B_{k,c}| < 16`** (empirically verified on `12/100` `CICIoT2023` client-seeds: `10` with `1 <= n0 < 16` including `n0 = 1` on `(42, 2)`, `(808, 8)`, `(808, 9)`, and `2` with `1 <= n1 < 16`).
   - For each triggered round `t` and participating client `k`:
     - **Current Half-Batch (`32` / step, `256` / round):** Draw via the exact `GAP-3` shuffled-cycle CRN iterator (`SeedSequence([seed, 51, SC_ID, 0, 401, t, k, pass_idx])`), identical to `ARM_ID = 5`.
     - **Replay Half-Batch (`32` / step, `256` / round):**
       - *Two-class reservoir ($|B_{k,0}| \ge 1 \land |B_{k,1}| \ge 1$):* Maintain two independent shuffled-cycle iterators — `build_cyclic_indices(B_{k,0}, 8 * 16 = 128, seed_prefix=[seed, 51, SC_ID, 0, 402, t, k, 0])` and `build_cyclic_indices(B_{k,1}, 8 * 16 = 128, seed_prefix=[seed, 51, SC_ID, 0, 402, t, k, 1])` (appending `pass_c = 0, 1, ...` as the 9th `SeedSequence` element on each cycle wrap-around). At step `s ∈ {0..7}`, slice `16` class-`0` + `16` class-`1` indices (`32` total). When `1 <= |B_{k,c}| < 16`, within-step wrap-around cycles cleanly through newly shuffled passes of `B_{k,c}`.
       - *Single-class fallback ($|B_{k,0}| == 0 \lor |B_{k,1}| == 0$):* Draw `32` samples/step (`256` / round) from `B_k` via the exact `GAP-3` `8`-element `SeedSequence([seed, 51, SC_ID, 0, 402, t, k, pass_all])`.
     - **Combine, Loss Weight & Step:** Concatenate `[curr_32; rep_32]`, permute via `SeedSequence([seed, 51, SC_ID, 0, 403, t, k, s])`, lock PyTorch/Dropout RNG via `tag = 404`, and execute `AdamW(lr = 2e-3, weight_decay = 1e-4)` + `clip_grad_norm_(5.0)` using **the unchanged `GAP-3` `pos_weight` rule** (frozen `clean_pw[k]` on honest and `E6-S5` clients; recomputed clamped `pos_weight` on `E6-S2` attackers `k ∈ {0,1}` per §4.1; retained unmodified for strict single-factor attribution vs. `ARM_ID = 5`, *`N-m2`*; explicit disclosure: combining `clean_pw[k] = 0.10` with `16/16` replay yields `~3.5:1` benign-over-attack effective batch loss weight, making mandatory secondary `tau_val` F1 and `ROC-AUC`/`PR-AUC` essential companions to primary `fixed-0.50` F1).
   - **Required `7B` Telemetry:** Log `reservoir_size_per_client`, `benign_in_B_k_per_client`, `n_single_class_reservoirs`, and **`n_small_class_pools_lt16`** (count of clients in `{0..9}` with `1 <= |B_{k,0}| < 16` or `1 <= |B_{k,1}| < 16`) on every `ARM_ID = 6` run.

### 4.3 Complete Structured Hierarchical `SeedSequence` CRN Map (*`B4`, `M2` Resolved*)
`PARTITION_ID = {"CIC2023": 51, "EDGE_B": 52, "EDGE_A": 54}` (strictly disjoint from `ToN-IoT` `WINDOW_ID ∈ {1, 3}`). `PREP_ID` is intentionally omitted from `CICIoT2023` `SeedSequence` tuples so `ARM_ID 5, 7, 8, 9, 10` share exact CRN pairing for `F6_CIC_PREP_CLIP_SENS` (*`M2`*):

| Stream / RNG Role | Corpus Scope | Exact Deterministic Seed / `SeedSequence` Formula | CRN Sharing Scope |
|---|---|---|---|
| `CompactMLP(in_dim, 2)` weight init | All `3` (`51, 52, 54`) | `set_all_seeds(seed)` immediately before instantiation | Identical init across matched `in_dim` arms (`CIC`: `ARM 0–10`; `Edge-B Clean-19`: `ARM 11, 13`; `Edge-A Clean-19`: `ARM 14, 16`; `TCP-7` `in_dim=7`: `ARM 12, 15`) |
| `Train -> D_fl_train / D_prior_audit` | All `3` (`51, 52, 54`) | `StratifiedShuffleSplit(n_splits=1, test_size=0.15, random_state=seed)` | Identical across all arms of a corpus per `seed` |
| Base FL `D_fl_train` `Dir(0.5)` partition | All `3` (`51, 52, 54`) | `partition_clients_np(y_fl_train, 10, "label_skew", 0.5, seed)` | Identical across all arms of a corpus per `seed` |
| Base FL local SGD (`rnd ∈ {1..10}, k ∈ {0..9}`) | All `3` (`51, 52, 54`) | `seed * 1000 + rnd * 31 + k` (`GAP-3` Non-DP parity) | Shared $M_0$ on `CIC`; matched per-prep Base FL on `Edge-B`/`Edge-A` |
| `Val` inner 4-role split | `CIC2023` (`51`) | `SSS(0.55, seed)` → `SSS(1/3, seed+1)` → `SSS(0.50, seed+2)` → `SSS(1200, seed+3)` & `SKF(10, seed+4)` | Identical across all `11` CIC arms per `seed` |
| Stream/ref proportions & shuffles | `CIC2023` (`51`) | `SeedSequence([seed, 51, 201, c])`, `[seed, 51, 202, 0, c]`, `[seed, 51, 203, t, c]` | Identical across all `11` CIC arms per `seed` |
| Frozen reservoirs `B_k` | `CIC2023` (`51`) | `SeedSequence([seed, 51, 301, k, c])` (`c ∈ {0, 1}`) | Shared across proportional arms (`1,2,4,5,8,10`); minority-preserving quotas on `ARM 6` |
| Shuffled-cycle current pass `p` | `CIC2023` (`51`) | `SeedSequence([seed, 51, SC_ID, 0, 401, t, k, p])` (`ARM_TAG = 0`) | Exact CRN across all `11` CIC arms |
| Shuffled-cycle replay pass (proportional / fallback) | `CIC2023` (`51`) | **`8`-element** `SeedSequence([seed, 51, SC_ID, 0, 402, t, k, p])` | `ARM_ID 1, 2, 4, 5, 8, 10` & `ARM_ID 6` single-class fallback |
| Shuffled-cycle replay pass (`7B` two-class `c ∈ {0,1}`) | `CIC2023` (`51`) | **`9`-element** `SeedSequence([seed, 51, SC_ID, 0, 402, t, k, c, pass_c])` | `ARM_ID 6` two-class `16/16` replay (*`B4`*) |
| Per-step `[curr_32; rep_32]` shuffle (`s ∈ {0..7}`) | `CIC2023` (`51`) | `SeedSequence([seed, 51, SC_ID, 0, 403, t, k, s])` | Exact CRN across all replay arms |
| Per-step PyTorch / `Dropout(0.10)` RNG (`s ∈ {0..7}`) | `CIC2023` (`51`) | `step_seed = int(default_rng(SeedSequence([seed, 51, SC_ID, 0, 404, t, k, s])).integers(0, 2**31 - 1))`; `set_all_seeds(step_seed)` | Exact CRN across all adaptive CIC arms |
| Benign covariate shift (`E6-S1/S2/S5`, `k ∈ {2..9}`) | `CIC2023` (`51`) | `SeedSequence([seed, 51, SC_ID, 501, t, k])` | Exact CRN across all `11` CIC arms |
| Attack perturbation masks (`E6-S2`, `k ∈ {0,1}`) | `CIC2023` (`51`) | `SeedSequence([seed, 51, SC_ID, 0, 601, t, k])` | Exact CRN across all `11` CIC arms |

---

## 5. Exact Confirmatory Matrix & Reconciled Run Accounting (*`B1`, `M5` Resolved*)

### 5.1 `CICIoT2023` Closed-Loop `E6` Arms (`30` Reusable Shared Base-FL Anchors + `320` Confirmatory Trajectories)
| `ARM_ID` | Arm Name | `PREP_ID` | `C1` / `C2` & `C3` Config | Scenarios (`n = 10` seeds) | Confirmatory Runs | Role (`Primary Holm` vs. `Exploratory`) |
|---:|---|---|---|---|---:|---|
| `0` | `static_no_adapt` | `1` (`log1p [-20,20]`) | OFF ($M_t \equiv M_0$, `0` steps) | `E6-S0, S1, S2, S5` | `40` | `F1_CIC_RECOVERY` baseline |
| `1` | `c3_only_no_c1_c2` | `1` (`log1p [-20,20]`) | `C1` OFF, `WeightedFedAvg`, `GAP-3` prop `C3` | `E6-S0, S1, S2, S5` | `40` | `F2_CIC_DEFENSE` baseline |
| `2` | `c3_trimmed_mean_no_c1` | `1` (`log1p [-20,20]`) | `C1` OFF, `TrimmedMean(0.20)`, `GAP-3` prop `C3` | `E6-S0, S1, S2, S5` | `40` | Exploratory attribution-free robust baseline |
| `3` | `c1_c2_no_c3_finetune` | `1` (`log1p [-20,20]`) | Frozen `v3` `C1+C2` `0.5/0.5`, `fine_tune` (`64/0`) | `E6-S0, S1, S2, S5` | `40` | `F3_CIC_FORGET` baseline |
| `4` | `c1_binary_c3_no_c2_tiers` | `1` (`log1p [-20,20]`) | Frozen `v3` binary `0/1` `C2` + `0.5/0.5`, prop `C3` | `E6-S0, S1, S2, S5` | `40` | Exploratory `C2` intermediate-tier ablation |
| `5` | `full_dafidaf_c1_c2_c3` | `1` (`log1p [-20,20]`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, prop `C3` | `E6-S0, S1, S2, S5` | `40` | Primary treatment (`F1–F3, F6`); `F4–F5` baseline |
| `6` | `full_dafidaf_c1_c2_c3_minaware` | `1` (`log1p [-20,20]`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, **`7B` `c3_minority_aware`** (§4.2) | `E6-S0, S1, S2, S5` | `40` | `F4_CIC_MINAWARE_F1` & `F5_CIC_MINAWARE_FORGET` treatment |
| `7` | `sens_clip10_static` | `2` (`log1p [-10,10]`) | Static $M_t \equiv M_0$ | `E6-S1` | `10` | Exploratory within-regime `E6-S1` static baseline (`ARM 8 - ARM 7`, *`M5`*) |
| `8` | `sens_clip10_full_dafidaf` | `2` (`log1p [-10,10]`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, `GAP-3` prop `C3` (*`m4`*) | `E6-S1` | `10` | `F6_CIC_PREP_CLIP_SENS` clip sensitivity comparator |
| `9` | `sens_robust_static` | `3` (`RobustScaler`) | Static $M_t \equiv M_0$ | `E6-S1` | `10` | Exploratory within-regime `E6-S1` static baseline (`ARM 10 - ARM 9`, *`M5`*) |
| `10` | `sens_robust_full_dafidaf` | `3` (`RobustScaler`) | Frozen `v3` 4-tier `C1+C2` `0.5/0.5`, `GAP-3` prop `C3` (*`m4`*) | `E6-S1` | `10` | `F6_CIC_PREP_CLIP_SENS` prep sensitivity comparator |
| **Subtotal** | **`11` CIC Arms** | **`3` Shared Base Regimes (`30` $M_0$ anchors)** | — | **Primary `280` + Sens `40`** | **`320`** | — |

### 5.2 `Edge-IIoTset` Standalone Static Base-FL Arms (`60` Confirmatory Standalone Runs; `0` Synthetic-Drift `E6` Trajectories)
| `ARM_ID` | Arm Name | Corpus (`PARTITION_ID`) | Feature Set & `PREP_ID` | Evaluated Splits (`M_0` Static Only, *`M6`*) | Confirmatory Standalone Runs |
|---:|---|---|---|---|---:|
| `11` | `edge_b_clean19_log1p20` | `Edge Design B` (`52`) | `Clean-19`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit` (static), `Val`, untouched `Test` | `10` |
| `12` | `edge_b_tcp7_log1p20` | `Edge Design B` (`52`) | `TCP-7`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit` (static), `Val`, untouched `Test` | `10` |
| `13` | `edge_b_clean19_robust` | `Edge Design B` (`52`) | `Clean-19`, train-only `RobustScaler` (`3`) | `D_prior_audit` (static), `Val`, untouched `Test` | `10` |
| `14` | `edge_a_clean19_log1p20` | `Edge Design A (A-1)` (`54`) | `Clean-19`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit` (static), `Val`, untouched `Test` | `10` |
| `15` | `edge_a_tcp7_log1p20` | `Edge Design A (A-1)` (`54`) | `TCP-7`, `fixed_domain_log1p [-20,20]` (`1`) | `D_prior_audit` (static), `Val`, untouched `Test` | `10` |
| `16` | `edge_a_clean19_robust` | `Edge Design A (A-1)` (`54`) | `Clean-19`, train-only `RobustScaler` (`3`) | `D_prior_audit` (static), `Val`, untouched `Test` | `10` |
| **Subtotal** | **`6` Edge Static Arms** | **`Design B` (`30`) + `Design A` (`30`)** | — | **Strictly separated; zero pooling** | **`60`** |

### 5.3 Reconciled Disjoint Run Accounting (`D11`, Exact `GAP-3`/`GAP-4` Zero-Double-Counting Convention, *`B1` Resolved*)

| Artifact / Job Category | Count | Exact Breakdown | Added to Cross-Stage Additive Ledger Total? |
|---|---:|---|---|
| **Reusable Shared Base-FL $M_0$ Anchors (`CICIoT2023`)** | **`30`** | `3` `PREP_ID` regimes × `10` `SEEDS_10` | **NO** *(reusable initial checkpoints for `320` CIC trajectories, matching `GAP-3`'s `20` & `GAP-4`'s `260` shared $M_0$ exclusion rule)* |
| **Confirmatory `CICIoT2023` Closed-Loop `E6` Trajectories** | **`320`** | `280` primary (`7` arms × `4` sc × `10` seeds) + `40` sensitivity (`4` arms × `1` sc × `10` seeds) | **YES** (`+320` active confirmatory runs) |
| **Confirmatory Standalone `Edge-IIoTset` Static Base-FL Runs** | **`60`** | `30` `Edge Design B` (`3` arms × `10` seeds) + `30` `Edge Design A` (`3` arms × `10` seeds) | **YES** (`+60` active confirmatory runs) |
| **New Disjoint Confirmatory Ledger Runs (`D11` Total)** | **`380`** | `320` CIC `E6` + `60` Edge static (**`5,665 + 380 = 6,045`** projected cumulative disjoint grand total) | **YES (`+380`)** |
| **Total Gate 2 Executed Jobs (Anchors + Confirmatory Runs)** | **`410`** | `30` shared CIC $M_0$ anchors + `380` confirmatory runs (`= 90` Base-FL models trained + `320` `E6` trajectories) | *Execution workload total only (never added directly to `5,665`)* |
| **Excluded Gate 1 Determinism Pilot Runs** | **`2`** | `run_A` & `run_B` (`CICIoT2023`, `E6-S2`, `ARM_ID 6`, `PREP_ID 1`, `seed = 42`, Base FL from scratch) | **NO** (`is_pilot_excluded_from_confirmatory = true`) |

- **Estimated `GTX 1650` Runtime (ESTIMATE, anchored to `GAP-3` `49.6 min` & `GAP-4` `111.73 min`):** `~37–53 min` Gate 2 + `~2 min` Gate 1 Pilot (`< 1.2 GB` VRAM, `~40–60 MB` external disk).

---

## 6. Metrics, Telemetry Conservation & Pre-Registered Corpus-Separated Holm Plan (`20` Primary Tests)

### 6.1 Primary Metrics, Mandatory Secondary Metrics & Conservation Guards (*`M1`, `M3`, `M6`, `m3`*)
- **Primary Metrics:**
  - `CICIoT2023` `E6` utility: **`mean_r5_r10_pre_adapt_macro_f1_fixed050`** $= \frac{1}{6}\sum_{t=5}^{10}\text{Macro-F1}(M_{t-1}, S_t; \tau = 0.50)$.
  - `CICIoT2023` `E6` forgetting: **`final_prior_audit_forgetting_delta`** $= \mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$ (`< 0` favorable).
  - `Edge-IIoTset` (`Design B` & `Design A`) static generalization: **`x_test_m0_macro_f1_fixed050`** (on untouched `X_test`).
- **Mandatory Secondary & Companion Metrics (Logged on Every Run, Outside Primary Holm):**
  - Threshold-calibrated **`tau_val` Macro-F1** (`mean_r5_r10_pre_adapt_macro_f1_tau_val`, `x_test_m0_macro_f1_tau_val`, `x_test_m10_macro_f1_tau_val`; calibrated strictly on `D_val_cal` for `CICIoT2023` and `Val` for `Edge` static arms via `common_phase4.calibrate_threshold_val_np` on frozen `M_0`; `x_test_m10_macro_f1_tau_val = null` on Edge static arms, *`N-m3`*).
  - Threshold-free **`ROC-AUC`**, **`PR-AUC`**, `raw_ECE`, `raw_Brier` across `S_t` (CIC), `D_prior_audit`, `Val`, and untouched `Test`.
  - **Edge Static Schema & `D_prior_audit` Scope (*`M6`, `m3`*):** Edge static runs (`ARM_ID 11–16`) evaluate static `M_0` in-distribution holdout metrics on `D_prior_audit` (logging `final_prior_audit_forgetting_delta = null`, `reservoir_memory_bytes_per_client = 0`, `total_federation_adapt_steps = 0`, and `null` for `E6`-only `C1`/`C2` continual fields), plus per-attack-file recall breakdowns on `Test` (explicitly exposing `OS_Fingerprinting` and `Ransomware`).
  - **`CICIoT2023` `E6` Attribution, Safety & Conservation Guards (*`M1`*, Verbatim `GAP-3` §5.1):**
    - Aggregated over active triggered rounds `R4..R10` (`N_eval == 0 -> null`, never `0.0`); `MAR`/`MAMR`/`malicious_recall = null` on `E6-S0`/`E6-S1`; `macro_f1_3class = null` under 2-class active roles (`report present_classes` + `macro_f1_present_classes`); pre-rounding conservation `|BAPR - (BFQR + BHR + BDR)| <= 1e-9`; non-interchangeable `contingency_3x5`/`3x4`/`decisive_3x3` + Option A `AURC`; exact `total_uplink_bytes`, `total_downlink_bytes`, `reservoir_memory_bytes_per_client = |B_k| * (4 * d + 8)` (`0` on `ARM_ID 0, 3, 7, 9`), and `7B` telemetry `n_small_class_pools_lt16`.
    - **`E6-S1` Pre-Registered Benign-Safety Classification (`ARM_ID 5, 6, 8, 10`, *`M1`*):** `PASS` if mean `BEWR >= 0.90`, mean `BFQR <= 0.05`, and `0` total `c2_quorum_veto_rounds`; `MARGINAL_CAUTION` if `0.80 <= BEWR < 0.90` or `0.05 < BFQR <= 0.10` with `0` vetoes; else `HONEST_FALSIFICATION`.
    - **Desktop Hardware Fix (*`M3`*):** Reuse `GAP-4`'s 64-bit Windows `psapi` `ctypes` `argtypes`/`restype` implementation (`stage_b7_exp_gap4_dp_e6.py` L336–L368) so `peak_cpu_rss_mb > 0.0` is enforced by unit tests and runtime abort gates (`hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`).

### 6.2 Pre-Registered Primary Holm-Bonferroni Matrix (`8` Corpus-Separated Families, `20` Primary Tests Total, *`M5`, `M6`*)
Matched-seed paired Student-$t$ (`n = 10`, `df = 9`) + companion exact two-sided Wilcoxon signed-rank (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953`) + directional step-down Holm (`EXP-GAP-3` §5.2 exact degenerate zero-variance rules and 4-tier directional labels: `CONFIRMATORY_HOLM_FAVORABLE` / `CONFIRMATORY_HOLM_ADVERSE` / `EXPLORATORY_RAW_ONLY` / `NS`). **Datasets are strictly separated and NEVER pooled:**

| Corpus | Family ID | `m` | Primary Metric & Favorable Direction | Exact Matched-Seed Pairs `(Treatment, Baseline, Scenario)` |
|---|---|---:|---|---|
| **`CICIoT2023`** | **`F1_CIC_RECOVERY`** | `3` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf_c1_c2_c3, static_no_adapt)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F2_CIC_DEFENSE`** | `2` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf_c1_c2_c3, c3_only_no_c1_c2)` on `{E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F3_CIC_FORGET`** | `3` | `final_prior_audit_forgetting_delta` (`< 0`) | `(full_dafidaf_c1_c2_c3, c1_c2_no_c3_finetune)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F4_CIC_MINAWARE_F1`** | `3` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0`) | `(full_dafidaf_c1_c2_c3_minaware, full_dafidaf_c1_c2_c3)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F5_CIC_MINAWARE_FORGET`** | `3` | `final_prior_audit_forgetting_delta` (`< 0`) | `(full_dafidaf_c1_c2_c3_minaware, full_dafidaf_c1_c2_c3)` on `{E6-S1, E6-S2, E6-S5}` |
| **`CICIoT2023`** | **`F6_CIC_PREP_CLIP_SENS`** *(Note 1)* | `2` | `mean_r5_r10_pre_adapt_macro_f1_fixed050` (`> 0` = primary `log1p [-20,20]` advantage) | `(full_dafidaf_c1_c2_c3, sens_clip10_full_dafidaf)` & `(full_dafidaf_c1_c2_c3, sens_robust_full_dafidaf)` on `E6-S1` |
| **`Edge Design B`** | **`F7_EDGE_B_SENS`** *(Note 2)* | `2` | `x_test_m0_macro_f1_fixed050` (two-sided; `> 0` = `Clean-19 log1p20` higher) | `(edge_b_clean19_log1p20, edge_b_tcp7_log1p20)` & `(edge_b_clean19_log1p20, edge_b_clean19_robust)` |
| **`Edge Design A`** | **`F8_EDGE_A_SENS`** *(Note 2)* | `2` | `x_test_m0_macro_f1_fixed050` (two-sided; `> 0` = `Clean-19 log1p20` higher) | `(edge_a_clean19_log1p20, edge_a_tcp7_log1p20)` & `(edge_a_clean19_log1p20, edge_a_clean19_robust)` |
| **Total** | **`8` Families (`3` Corpora)** | **`20`** | — | **100% matched `n = 10` pairs verified present in §5** |

- *Note 1 (`F6_CIC_PREP_CLIP_SENS` Transformed-Space Shift Disclosure, `M5`):* In `E6-S1`, `+1.5 + N(0, 0.1^2)` applies in each regime's transformed space (`log1p [-20,20]` multiplicative `~4.48x` with `0%` pre-clip; `log1p [-10,10]` with `43.78%` pre-clip on `Rate`; `RobustScaler` `+1.5 * IQR` additive with `23.12%` pre-clip on `Max`). Preflight verifies `N_eval > 0` across all `SEEDS_10` on `PREP_ID 2, 3`.
- *Note 2 (`F7` / `F8` Protocol-Shortcut Interpretive Disclosure, `M6`):* On `(clean19_log1p20, tcp7_log1p20)`, `CONFIRMATORY_HOLM_FAVORABLE` (`mean_diff > 0`) quantifies confirmed **`MQTT`/`HTTP` protocol-feature inflation** relative to pure-TCP features (NOT algorithmic superiority of `Clean-19`).
- *Exploratory Comparisons (`EXPLORATORY_NOT_IN_PRIMARY_HOLM`):* `ARM_ID 7` (`sens_clip10_static`) & `ARM_ID 9` (`sens_robust_static`) within-regime recovery deltas `(ARM 8 - ARM 7)` and `(ARM 10 - ARM 9)` (*`M5`*), `ARM_ID 2` (`c3_trimmed_mean_no_c1`), `ARM_ID 4` (`c1_binary_c3_no_c2_tiers`), `tau_val` Macro-F1, `ROC-AUC`/`PR-AUC`, `BEWR`/`MAR`, `E6-S0` savings, `Design B` vs. `Design A` descriptive delta, and per-attack-file recall.

---

## 7. Two-Gate Fail-Closed Governance, Unit-Test Suite & Enumerated Anchor Manifest (*`B1`, `M3`, `M4`*)

### 7.1 Gate 1 Determinism Pilot & Gate 2 Confirmatory Suite (Separate Authorizations Required)
1. **Protocol Freeze Gate (COMPLETED — `v2.0` FROZEN):** Independent read-only verification of [`EXP_GAP_5_Protocol_v1_1_CANDIDATE.md`](EXP_GAP_5_Protocol_v1_1_CANDIDATE.md) passed (`PASS FOR FREEZE REVIEW`, `16/16` prior findings resolved); promoted to frozen `EXP_GAP_5_Protocol_v2_0.md` incorporating `N-m1`–`N-m3` and adding `v1.1-CANDIDATE` as immutable Anchor `#20`.
2. **Planned Isolated External Artifacts (NOT Created Yet):** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset.py`, `test_stage_b8_exp_gap5.py`, and output root `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset\` (`base_models/`, `pilot_determinism_check/`, `runs/`, master summary, paired stats CSV, validation JSON, manifest + `.sha256`).
3. **Gate 1 — Determinism Pilot (`2` Excluded Runs, *`M3` Resolved*):**
   - Sequential `run_A` vs. `run_B` on **`(CICIoT2023, E6-S2, ARM_ID 6 = full_dafidaf_c1_c2_c3_minaware, PREP_ID 1 = fixed_domain_log1p_20, seed = 42)`** under `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only = False)`, training Base FL $M_0$ **completely from scratch** in both runs (covering Base FL, `C1`/`C2`, `E6-S2`, `7B` `c3_minority_aware`, and the `k = 2` `n0 = 1` small-pool wrap-around path).
   - **Pass Criteria:** `max_abs_diff <= 1e-6` across all `5` `.npy` pairs (`model_theta_0`, `model_theta_10`, `pre_adapt_probs_r1_r10`, `prior_audit_probs`, `x_test_probs`) and continuous JSON metrics; `0` discrete mismatches; `peak_cpu_rss_mb > 0.0`; normalized JSON diff excluding **ONLY** the exact `7` keys `{run_id, pilot_slot, generated_utc, *_wall_seconds, *_ms, peak_cpu_rss_mb, peak_gpu_vram_mb}`; complete `.sha256` sidecars + `pilot_manifest.json` (`is_pilot_excluded_from_confirmatory = true`); followed by independent read-only Post-Pilot Audit (`PASS`).
4. **Gate 2 — Confirmatory Suite (`30` Shared CIC $M_0$ Anchors + `380` Disjoint Confirmatory Runs = `410` Total Executed Jobs, *`B1`, `M4`*):**
   - **Preflight Checks:** Verify frozen `EXP_GAP_5_Protocol_v2_0.md` SHA-256, all `20` immutable anchors (§7.3), Gate 1 `pilot_manifest.json` (`PASS`), empty `runs/`, all `12` unit tests (`PASS`), and `VER-PSI` `N_eval > 0` across `SEEDS_10` on `PREP_ID 1, 2, 3`.
   - **Mandatory Runtime Fail-Closed Abort Gates (*`M4`*):** Abort immediately (zero silent retries, zero `n < 10` partial reporting) on any: `NaN`/`Inf` in weights/updates/logits/metrics; raw-array SHA-256 mutation; split/hash/index overlap; `d_val_probe_benign_n < 15`; `|B_k| < 32` or duplicate index in `B_k`; `N_eval == 0` on active `E6-S1/S2/S5`; `all_zero_fallback_rounds > 0` on `ARM_ID 3, 4, 5, 6, 8, 10`; `|BAPR - (BFQR+BHR+BDR)| > 1e-9`; `buf < max_timestamp_inversion_span(f) + 1`; or `peak_cpu_rss_mb <= 0.0`.
   - **Mandatory Sidecar Gate (*`B1`*):** Verify **`380/380` confirmatory run JSONs + `.sha256` sidecars** (`320` CIC `E6` + `60` Edge static) AND **`30/30` shared CIC Base-FL $M_0$ checkpoints/metadata + `.sha256` sidecars** plus master summary, paired Holm CSV, validation JSON, and manifest + `.sha256`. Followed by independent read-only Post-Confirmatory Audit (`PASS 7/7`) and append-only Ledger Addendum `v1.5` (`D11`).

### 7.2 Mandatory Pre-Execution Unit-Test Checklist (`12` Tests, *`M4`*)
1. `test_ciciot_zero_cross_split_hash_overlap` (validates `stride=200`, `45,019,234` valid, `9` malformed, `3/12` binary-conflict drop, `0` hash overlap, ascending `global_valid_idx` ordering)
2. `test_policy_b_nonfinite_handling` (`NaN -> 0.0`, `+Inf -> +clip`, `-Inf -> -clip` on `[-20, 20]` and `[-10, 10]`)
3. `test_train_only_robust_parity_and_no_val_leakage` (matches [`TrainOnlyPreprocessor`](../../../../src/dafidaf/data/preprocessing.py) `<= 1e-6`, `n_miss_ind == 0`, refutes `fit()` on non-train)
4. `test_edge_hex_parsing_zero_failures` (`0x` base-16 parsing on `tcp.flags`, `mqtt.conflags`, `mqtt.hdrflags`, `0` non-finite)
5. `test_edge_design_b_buffer_guard` (live `max_timestamp_inversion_span` matches `19`-row table and `buf >= span + 1`; `np.linspace` uniqueness)
6. `test_edge_design_a_file_disjointness` (exact file partition, canonical `Ord 1..19` concatenation, `0` file overlap)
7. `test_c3_minority_aware_unique_reservoir` (`len(set(B_k)) == len(B_k)`, `<= 250` minority, `32 <= |B_k| <= 500`, `0` `D_prior_audit` or cross-client leakage)
8. `test_c3_minority_aware_small_pool_behavior` (`1 <= |B_{k,c}| < 16` fixed `16/16` wrap-around, single-class fallback, exact `512` presentations, `n_small_class_pools_lt16` telemetry)
9. `test_attributor_zero_role_isolation` (6-arg `C1` signature cannot access hidden client roles)
10. `test_x_test_untouched` (`x_test_used_for_probe_psi_cal_or_adapt == False` and SHA-256 unchanged pre/post)
11. `test_psapi_cpu_rss_positive` (64-bit Windows `psapi` `ctypes` returns `peak_cpu_rss_mb > 0.0`)
12. `test_directional_holm_degenerate_rules` (exact `sd_diff == 0` rules, Wilcoxon exact floor `0.001953`, 4-tier directional labels)

### 7.3 Enumerated Immutable Provenance Anchor Manifest (`20` Verified Anchors, *`M4`*)
Every anchor below MUST remain byte-identical (verified by SHA-256 at Gate 2 preflight and Post-Confirmatory Audit):

| # | Anchor Artifact | Verified SHA-256 Digest |
|---:|---|---|
| `1` | `docs/research/DA-FIDAF/GAP-1/EXP_GAP_1_Protocol_v5_0.md` | `0ee5dbd15e2116ab0294bcd7d5f8a715837a97aa99cd761e024645f6e7899ad2` |
| `2` | `docs/research/DA-FIDAF/GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md` | `8de56f836a24309cec7365c15a5eff087c097921dc0650b6afac56a91dc60fa0` |
| `3` | `docs/research/DA-FIDAF/GAP-2/EXP_GAP_2_Protocol_v3_0.md` | `2b9c6b671ccfdc0b0db892245ab11f66e20ac7b36257dfb027a6b75f20984ac3` |
| `4` | `docs/research/DA-FIDAF/GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md` | `48bbd7cc28f06ae85bc61b2e06e0b6f196361faabd591645092312dcc8985565` |
| `5` | `docs/research/DA-FIDAF/GAP-3/EXP_GAP_3_Protocol_v3_0.md` | `8fbbfa2459675ea0064070769c7f9c773dc52f59759232669d47053593af326e` |
| `6` | `docs/research/DA-FIDAF/GAP-3/GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md` | `2ae0d80da3459b6e9ac3d5360e3690bf66d4c6d9cac7963b359f7b3e7acbbacb` |
| `7` | `docs/research/DA-FIDAF/GAP-4/EXP_GAP_4_Protocol_v2_0.md` | `6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287` |
| `8` | `docs/research/DA-FIDAF/GAP-4/GAP_4_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_4.md` | `6528919b993e4bf406b639732c3fd35c55020203193dfea954b373aeeba43cbe` |
| `9` | `docs/research/DA-FIDAF/GAP-4/GAP_4_FINAL_EXPERIMENT_REPORT.md` | `f30a13bdf9775dcc8c75958a6cf21dd56305f9574c108c5c464cac08cd74e35c` |
| `10` | `docs/research/DA-FIDAF/GAP-4/GAP_4_POST_PILOT_AUDIT_REPORT.md` | `dcf6c8dcfcb85e6c08b5cef78cbcdf42309f573c6ce4bd263554939ba267e7bb` |
| `11` | `docs/research/DA-FIDAF/GAP-4/GAP_4_POST_CONFIRMATORY_AUDIT_REPORT.md` | `3b6df21926d0a668438cca3194c0e8c68b3f58f236f9d97ad2e5c17c883bde14` |
| `12` | `docs/research/DA-FIDAF/GAP-4/README.md` | `fff952dbc574ca2bf0b41717bee43893ff2c1df93ca77465635711fa04f0331b` |
| `13` | `docs/research/DA-FIDAF/GAP-5/EXP_GAP_5_Protocol_v1_0_DRAFT.md` *(preserved snapshot)* | `1216b2a539e3d1546f06e93d4f2e9b18af829f8bd19c42f4981b90b51ec32e4d` |
| `14` | `src/dafidaf/data/schemas.py` | `2bdebddae85f23d6a1982f143e636e898bf892c91206d2e230f918514850748d` |
| `15` | `src/dafidaf/data/preprocessing.py` | `db62348f8e6388906a3354f1402022dbf728ef8667bbf64e574419e973d4fbeb` |
| `16` | `src/dafidaf/drift/core.py` | `74f18fdd045c7a7b27ef91d8b13df5e0b03e9d1cc11c92c93db175d9f78cae3a` |
| `17` | `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` | `f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f` |
| `18` | `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` | `47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335` |
| `19` | `C:\Users\Joseph\Downloads\DA_FIDAF_Research_Draft.pdf` | `37672bc8bb3b7612ead8157a1eabdc430303c2fdee33c0c97221f09cc3206161` |
| `20` | `docs/research/DA-FIDAF/GAP-5/EXP_GAP_5_Protocol_v1_1_CANDIDATE.md` *(preserved snapshot)* | `f3b80ad2ab5851218aa6aae2c4ae655178067884bb457a0c80c863f8acb14c94` |
