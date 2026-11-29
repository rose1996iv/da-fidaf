# DA-FIDAF `EXP-GAP-4` — Independent Read-Only Post-Pilot Audit Report (Gate 1 Determinism Pilot)

**Audit Date:** `2026-11-29`  
**Audit Classification:** **Independent Read-Only Gate 1 Determinism & Code-Compliance Audit**  
**Overall Verdict:** **`PASS` (`0` Blockers, `0` Major Defects, `0` Minor Compliance Deviations)**  
**Authoritative Frozen Protocol:** [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) (`SHA-256: 6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287`)  
**Repository Provenance at Execution:** `I:\Projects\da-fidaf` (`main` synced with `origin/main` at `524cb814bae3530023d3bc4eb71f522b49330972`; `0` tracked modifications)  
**External Pilot Artifact Root:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b7_exp_gap4_dp_e6\pilot_determinism_check\`

---

## 1. Audited Pilot Scope & Gate 1 Isolation

Per frozen [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) §4.3, Gate 1 executed strictly **`2` excluded sequential runs (`run_A` and `run_B`)** on `(ToN-IoT W1, E6-S2 abrupt_drift_plus_label_flip, ARM_ID 6 = hcdp_c1_c2_c3_s10, PREP_ID 1 = fixed_domain_log1p, seed = 42)` under `NVIDIA GeForce GTX 1650` CUDA (`torch 2.6.0+cu124`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only = False)`). Both `run_A` and `run_B` trained Base FL $M_0$ (`T_base = 10` rounds) completely from scratch without sharing cached weights (`base_fl_trained_fresh_per_slot = true`), exercising end-to-end HMAC-SHA256 CTR-mode DRBG Gaussian noise determinism across Base FL and closed-loop adaptation.

- **Gate 1 Pilot Wall Time:** `28.161s` (`run_A` trajectory: `4.0816s`).
- **Gate 1 Isolation Verified:** Prior to Gate 2 authorization, `stage_b7_exp_gap4_dp_e6\` contained strictly `pilot_determinism_check\` (`base_models/` absent, `runs/` absent; `26` files total = `13` artifacts + `13` `.sha256` sidecars). Both pilot runs and `pilot_manifest.json` carry `"is_pilot_excluded_from_confirmatory": true`.

---

## 2. Independent Gate-by-Gate Audit Table (`PASS`)

| Audit Gate / Check | Status | Independently Verified Evidence |
|---|---|---|
| **1. Code Compliance (`stage_b7_exp_gap4_dp_e6.py` & `test_stage_b7_exp_gap4.py`)** | **PASS** | Exact parity with frozen `v2.0`: `26` arms (`ARM_ID 0..25`), `13` base regimes (`260` shared $M_0$), `4` scenarios (`SC_ID ∈ {0, 1, 2, 5}`), `64` window-separated primary Holm tests (`32`/win: `12 F1 + 9 F2 + 7 F3 + 4 F4`), `epochs = 2`, `batch_size = 1024`, `lr = 5e-3`, Base FL local seed `seed*100 + rnd*17 + k`, per-step Dropout RNG tag `404`. All **`10 / 10`** focused unit tests passed (`5.54s`; repo baseline `pytest -q`: **`59 / 59`** passed). |
| **1a. HMAC-SHA256 CTR DRBG & Dual-Adjacency DP Primitives** | **PASS** | Domain key `b"DA-FIDAF-EXP-GAP-4-DP-DRBG-v1"`, strict runtime assertions on canonical `dp_scope ∈ {"central_aggregate", "local_per_client"}` & `arm_tag == 0`, `<u8` IEEE-754 `float64` Box-Muller (§2.4), fixed-denominator `1 / K_pub` (`K_pub = 10`, zero sample-count weights), `C = 1.0`, fail-closed `post_n <= C + 1e-9`, and 6-bound dual-adjacency accounting (`AG <= Balle20 + 1e-6 <= M17 + 1e-6`) reproducing all `11` rows of `v2.0` §2.3. |
| **1b. `M5` Local DP Post-Processing & Heuristic `hcdp` Segregation** | **PASS** | Local DP `C1+C2` (`ARM_ID 10, 11, 19`) exposes strictly post-noise $\tilde{\Delta}_{t,k}$ to `evaluate_c1_val_loss_deltas`, `attribute_v3_frozen_6arg`, and `aggregate_equal_weight_c2` (`0.5/0.5 TrimmedMean(0.15)`). Heuristic Central DP (`ARM_ID 6, 7, 18`) enforces `use_trimmed_mean = False`, fixed `1 / K_pub`, `formal_dp_eps_valid = False`, `formal_cumulative_accounting = null`, and segregates `R1..R10` reference numbers under `nominal_reference_accounting_not_valid_dp_bound`. |
| **1c. Three Preprocessing Regimes, 64-Bit Windows RSS Fix & Abort Gates** | **PASS** | `fixed_domain_log1p` (`PREP_ID = 1`, `d = 10`, $\epsilon_{\text{prep}} = 0.0$), `global_non_dp_robust` (`PREP_ID = 2`), and `client_local_robust` (`PREP_ID = 3`, `PreprocessorConfig(add_missing_indicators=False, clip_abs_value=10.0)`). Explicit `ctypes` 64-bit `GetCurrentProcess` / `GetProcessMemoryInfo` signatures yield positive host RSS (`1151.352` / `1154.395 MiB`), resolving `EXP-GAP-3`'s `0.000` Windows RSS bug. |
| **2. `.sha256` Sidecar Integrity (`13 / 13`)** | **PASS** | Independently recomputed SHA-256 of all `13` pilot artifacts (`pilot_manifest.json`, `run_A/run_report.json`, `run_B/run_report.json`, `10` `.npy` files): **`13 / 13` exact matches**, `0` missing/orphan sidecars. |
| **3. `.npy` Bit-Exactness (`5 / 5` Pairs, `run_A` vs. `run_B`)** | **PASS** | All `5 / 5` saved `float64` arrays are `100%` finite with **`max_abs_diff = 0.000e+00`** and byte-identical `SHA-256` digests (table below). |
| **4. Normalized `run_report.json` Diff (`v2.0` §4.3)** | **PASS** | **`0` discrete mismatches** and **`0.000e+00` float diff** when excluding strictly the frozen §4.3 keys (`run_id`, `pilot_slot`, `generated_utc`, `*_wall_seconds`, `*_ms`, `peak_cpu_rss_mb`, `peak_gpu_vram_mb`). All `47` observed diffs fall exclusively inside those excluded keys. |
| **5. Privacy Contract, Exclusion & Hardware Flags** | **PASS** | Confirmed on both slots: `is_pilot_excluded_from_confirmatory = true`, `x_test_used_for_probe_psi_cal_or_adapt = false`, `formal_deployment_dp_claim = false`, `secure_aggregation_active = false`, `formal_dp_eps_valid = false`, `formal_cumulative_accounting = null`, `nominal_reference_accounting_not_valid_dp_bound != null` (`T_actual = 17`, `T_max = 20`), `base_fl_m0_formal_accounting != null` (`T = 10`), `peak_cpu_rss_mb > 0.0` (`1151.352 / 1154.395 MiB`), `peak_gpu_vram_mb = 66.699 MiB` (`NVIDIA GeForce GTX 1650`). |
| **6. `26` Immutable Provenance Anchors (`v2.0` §4.4 + `v2.0`)** | **PASS** | **`26 / 26`** anchors independently hashed on disk and verified byte-for-byte against frozen `v2.0` §4.4 and `pilot_manifest.json["immutable_anchors_verified"]` (`0` mismatches). |

---

## 3. Verified Bit-Exact `.npy` Comparisons & Pilot Telemetry Snapshot (`run_A == run_B`)

| Saved `.npy` Artifact | Shape (`float64`) | `max_abs_diff` (`run_A` vs. `run_B`) | Verified Exact `SHA-256` (`run_A == run_B`) |
|---|---|---:|---|
| `model_theta_0.npy` | `(3009,)` | `0.000e+00` | `566af7f29bc39cd509499624d16a8faebadc399b1e625c2c1c8aab93116883bf` |
| `model_theta_10.npy` | `(3009,)` | `0.000e+00` | `523ad94e99c20de73751d53ec7e940a6dc1d14f2ac5a5ff85b4b82b357afcb8e` |
| `pre_adapt_probs_r1_r10.npy` | `(7317,)` | `0.000e+00` | `423db6ffef0759d5357ccd91dad4da2c7ef3b4b04cc69d414a55aac7f616d3a2` |
| `prior_audit_probs.npy` | `(9374,)` | `0.000e+00` | `e617029eeb52ee098b22eb6ddacb053bd8ff7c385a4c60db58bc8653243d39ae` |
| `x_test_probs.npy` | `(13253,)` | `0.000e+00` | `53503b1ff475cb85b9320ed062744d57cb3303bddca1d6cf235f903b5ae7b490` |

- **Bit-Exact Pilot Metrics (`W1`, `E6-S2`, `hcdp_c1_c2_c3_s10`, `seed = 42`):** `mean_r5_r10_pre_adapt_macro_f1_fixed050 = 0.715158`, `mean_r5_r10_pre_adapt_roc_auc = 0.981366`, `final_prior_audit_forgetting_delta = -0.084795`, `x_test_m10_macro_f1_fixed050 = 0.836349`, `BEWR = 1.000000`, `BFQR = 0.000000`, `MAR = 0.567857`, `AURC = 0.062422`, `T_actual = 17` (`10` base + `7` `R4..R10`), `total_federation_adapt_steps = 560`, `total_comm_bytes = 1,685,040 B`.
- **Verified Manifest & Runner Digests:**
  - `pilot_manifest.json`: `2461882ec0d40d9fb6ee3afb0599275d5e254aeb6ae7e0dfd5319312600b27e5`
  - `run_A/run_report.json`: `98e266b87553b336117e6b17da09048a07e628bde3432651d95698ebba8dc080`
  - `run_B/run_report.json`: `83a2b23f3719b54d0c157e2812b1bfe60d320b0cf49d2cb079ec500652b59dec`
  - `stage_b7_exp_gap4_dp_e6.py`: `2e4b5a3efe236df1572248d28c9438f7887d9a25dc78bd02d783c139664b20fd`
  - `test_stage_b7_exp_gap4.py`: `6b65100ad7ee8d2e3a669cc1f7919abcb42a7ac75466ff1db24c8ff65c6dd76a`
