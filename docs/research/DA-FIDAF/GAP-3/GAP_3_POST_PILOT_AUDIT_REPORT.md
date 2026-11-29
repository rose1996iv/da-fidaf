# DA-FIDAF `EXP-GAP-3` — Independent Post-Pilot Audit Report (`Gate 1 Determinism Pilot / VER-3`)

**Audit Date:** `2026-11-28`  
**Frozen Protocol Audited Against:** [`EXP_GAP_3_Protocol_v3_0.md`](EXP_GAP_3_Protocol_v3_0.md) (`SHA-256: 8fbbfa2459675ea0064070769c7f9c773dc52f59759232669d47053593af326e`)  
**Overall Post-Pilot Audit Verdict:** **`PASS (6 / 6 CHECKS)` — BIT-EXACT REPRODUCIBILITY (`0.000e+00`, `0` DISCRETE MISMATCHES)**  
**Gate 2 Authorization Status:** **HELD** *(Zero Gate 2 confirmatory runs or confirmatory `base_models/` created; awaits separate explicit user authorization for Gate 2)*

---

## 1. Audited Pilot Scope & Artifact Identity

- **Pilot Cell (`2` Strictly Excluded Runs):** Sequential `run_A` and `run_B` from clean initial state on `(ToN-IoT W1, E6-S2 abrupt_drift_plus_label_flip, Arm 5 full_dafidaf_c1_c2_c3, seed = 42)` under `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only = False)` (`32.551s` wall time).
- **Verified External Pilot & Runner Artifacts (`13 / 13` Pilot + `73 / 73` Phase A Sidecars Verified):**

| Artifact | Path | Verified `SHA-256` |
|---|---|---|
| Runner script (`phase_a_calibration`, `gate1_pilot` unlocked) | `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop.py` | `9454572f43cae94e73ea7c4e1dfb35348ccc4536091f1b5662fed50c82451577` |
| Unit test suite (`7 / 7 PASS`) | `I:\Projects\da-fidaf-runs\phase4_phd_execution\test_stage_b6_exp_gap3.py` | `cebf31900c3ac1595ed96d55d71dae69360810efb498a5a18f521bf82fd87956` |
| Phase A calibration manifest *(untouched)* | `stage_b6_exp_gap3_e6_closed_loop/c1_calibration_excluded/c1_calibration_manifest.json` | `64f5fc96b04bd2453eeb6197c7e2a79d76a306839159db85fe9e15dde6f0d615` |
| Gate 1 pilot manifest | `stage_b6_exp_gap3_e6_closed_loop/pilot_determinism_check/pilot_manifest.json` | `ee5905b350371dff1e83bdb1e2c0c3503e03b5b27056679c826d63936a40bdfb` |
| `run_A/run_report.json` | `stage_b6_exp_gap3_e6_closed_loop/pilot_determinism_check/run_A/run_report.json` | `77ec6cabfdc226d17da004d9fbfd0aa26bb5b0305c64398506a0b92ca5f2b2a5` |
| `run_B/run_report.json` | `stage_b6_exp_gap3_e6_closed_loop/pilot_determinism_check/run_B/run_report.json` | `3fc46b9875728d73a280c5146f79159c171e36094b70269badc6df2682fe84a1` |

---

## 2. Independent Bit-Exact Array & Normalized JSON Audit (`run_A` vs. `run_B`)

| Compared Artifact | Shape / Scope | Independent `max_abs_diff` | Bit-Exact `SHA-256` Match (`run_A == run_B`) | Verdict |
|---|---|---:|---|---|
| `model_theta_0.npy` | `[3073]` | **`0.000e+00`** | `7cab365a6d124653...` (Exact) | **PASS** |
| `model_theta_10.npy` | `[3073]` | **`0.000e+00`** | `5648e247e6dbca1e...` (Exact) | **PASS** |
| `pre_adapt_probs_r1_r10.npy` | `[7317]` | **`0.000e+00`** | `b4650e0f12ac8e54...` (Exact) | **PASS** |
| `prior_audit_probs.npy` | `[9374]` | **`0.000e+00`** | `c87a429ad58c1e4e...` (Exact) | **PASS** |
| `x_test_probs.npy` | `[13253]` | **`0.000e+00`** | `dccbf32a511bdba3...` (Exact) | **PASS** |
| Normalized `run_report.json` *(excluding ONLY `run_id`, `pilot_slot`, `generated_utc`, `*_wall_seconds`, `*_ms`, `peak_cpu_rss_mb`, `peak_gpu_vram_mb`)* | Full schema + `10` rounds + `70` active traces | **`0.000e+00`** | `0` discrete mismatches, `0` embedded paths | **PASS** |

---

## 3. Six-Point Independent Audit Checklist

| Check | Status | Verified Evidence |
|---|---|---|
| **1. No Gate 2 / Confirmatory Artifacts** | **PASS** | Neither `base_models/` nor `runs/` exists under `stage_b6_exp_gap3_e6_closed_loop/`. |
| **2. Complete Sidecar Integrity** | **PASS** | **`13 / 13`** Gate 1 pilot `.sha256` sidecars and **`73 / 73`** Phase A calibration `.sha256` sidecars verified exact (`86 / 86` total). |
| **3. Bit-Exact `.npy` Reproducibility** | **PASS** | All `5 / 5` saved `.npy` arrays match bit-for-bit (`max_abs_diff = 0.000e+00`, identical SHA-256 between `run_A` and `run_B`). |
| **4. Strict Normalized JSON Diff & Path Hygiene** | **PASS** | Recursive independent diff excluding ONLY the `7` frozen `v3.0` §5.3 field patterns returned `max_float_diff = 0.000e+00`, `0` discrete mismatches (including exact match on `total_federation_adapt_steps = 560`, `total_comm_bytes = 1,720,880`, `reservoir_memory_bytes_per_client`, `c2_quorum_veto_rounds = 0`, `contingency_3x5`), and `0` embedded filesystem paths. |
| **5. Exclusion, Split (`B2`), Conservation & Telemetry** | **PASS** | `is_pilot_excluded_from_confirmatory = true`, `is_calibration_excluded_from_confirmatory = false`, `protocol_sha256 = 8fbbfa24...`, `hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`, `d_fl_train_n = 53,114`, `d_prior_audit_n = 9,374`, `d_val_probe_benign_n = 67`, `N_eval = sum(contingency_3x5) = 70`, `all_zero_fallback_rounds = 0`, `BAPR == BFQR + BHR + BDR` exact. *(Pilot diagnostics excluded from confirmatory stats: `mean_r5_r10_f1 = 0.920012`, `forgetting_delta = 0.042121`, `BEWR = 1.000000`, `BFQR = 0.000000`, `MAR = 0.550000`, `AURC = 0.198250`, `x_test_m0_f1 = 0.982527`, `x_test_m10_f1 = 0.985236`.)* |
| **6. Immutable Anchors & Git Integrity** | **PASS** | **`16 / 16`** immutable anchors untouched (frozen `GAP-3 v3.0`, `v1.0`–`v2.2`, both frozen pre-GAP-1 ledgers, `GAP-1`, `GAP-2`); `HEAD = 5a5f74e251acf1013cb2a7b3f3e91ef297f83780`, `0` tracked modifications, `0` staged files. |

---

## 4. Gate Conclusion

**Gate 1 Determinism Pilot (`VER-3`) PASSED (`6 / 6`) with bit-exact `0.000e+00` reproducibility.** The two pilot runs (`run_A`, `run_B`) remain strictly excluded from confirmatory analysis. **Gate 2 Confirmatory execution (`20` shared base FL models + `980` trajectories) remains held pending separate explicit user authorization.**
