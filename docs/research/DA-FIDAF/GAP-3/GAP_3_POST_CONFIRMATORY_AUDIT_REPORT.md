# DA-FIDAF `EXP-GAP-3` — Independent Post-Confirmatory Audit Report (`Gate 2: 980 Confirmatory Trajectories + 20 Shared Base FL Models`)

**Audit Date:** `2026-11-29`  
**Frozen Protocol Audited Against:** [`EXP_GAP_3_Protocol_v3_0.md`](EXP_GAP_3_Protocol_v3_0.md) (`SHA-256: 8fbbfa2459675ea0064070769c7f9c773dc52f59759232669d47053593af326e`)  
**Overall Post-Confirmatory Audit Verdict:** **`PASS (7 / 7 INTEGRITY & STATISTICAL CHECKS)`** *(With `2` explicitly disclosed runtime telemetry limitations documented in §3)*

---

## 1. Audited Execution Scope & Artifact Provenance

- **Authoritative Corpus Audited (`stage_b6_exp_gap3_e6_closed_loop/`):**
  - **Confirmatory Shared Base FL Models:** `20 / 20` (`2` windows [`W1`, `W3`] × `10` `SEEDS_10`; `40` `.npy`+`.json` artifacts + `40` `.sha256` sidecars).
  - **Confirmatory Closed-Loop Trajectories:** **`980 / 980`** (`490` `W1` + `490` `W3`; `2` windows × `7` scenarios [`E6-S0`–`E6-S6`] × `7` arms [`0`–`6`] × `10` seeds; `48,883` active `R4..R10` evaluated client-rounds; `2,978.396s` total wall time).
  - **Strictly Excluded Pre-Confirmatory Runs (Zero Leakage Into Stats/Ledger):** `64` Phase A `CAL_SEEDS = (13, 29)` calibration trajectories + `4` calibration base FL models (`c1_calibration_excluded/`, `73/73` sidecars untouched, `x_test_accessed = False`) and `2` Gate 1 determinism-pilot runs (`pilot_determinism_check/`, `13/13` sidecars untouched, `0.000e+00` bit-exact diff in [`GAP_3_POST_PILOT_AUDIT_REPORT.md`](GAP_3_POST_PILOT_AUDIT_REPORT.md)).
- **Audited Top-Level Artifact `SHA-256` Registry:**

| Artifact | Path | Verified `SHA-256` |
|---|---|---|
| Runner script (`Gate 2` executed) | `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop.py` | `9229f79ec0f1cc0a853bce252f56177667f8fff954c17961a1d18c23e1a0a159` |
| Unit test suite (`7 / 7 PASS`) | `I:\Projects\da-fidaf-runs\phase4_phd_execution\test_stage_b6_exp_gap3.py` | `cebf31900c3ac1595ed96d55d71dae69360810efb498a5a18f521bf82fd87956` |
| Phase A calibration manifest *(untouched)* | `stage_b6_exp_gap3_e6_closed_loop/c1_calibration_excluded/c1_calibration_manifest.json` | `64f5fc96b04bd2453eeb6197c7e2a79d76a306839159db85fe9e15dde6f0d615` |
| Gate 1 pilot manifest *(untouched)* | `stage_b6_exp_gap3_e6_closed_loop/pilot_determinism_check/pilot_manifest.json` | `ee5905b350371dff1e83bdb1e2c0c3503e03b5b27056679c826d63936a40bdfb` |
| Gate 2 Master Summary JSON | `stage_b6_exp_gap3_e6_closed_loop/stage_b6_exp_gap3_master_summary.json` | `eb9dd3462035807f0527162736b3fa509ef42d087a27d02106bd686f769797a9` |
| Gate 2 Paired Stats & Holm CSV (`120` rows: `34` primary + `86` exploratory) | `stage_b6_exp_gap3_e6_closed_loop/stage_b6_exp_gap3_paired_stats_holm.csv` | `9c2c5983b11a669d74f2e8dcb935bfc57d91b2ea756b2857d1da3c0339891d87` |
| Gate 2 Validation JSON | `stage_b6_exp_gap3_e6_closed_loop/stage_b6_exp_gap3_validation.json` | `cc0b31574eeb8830fc810133c3be647b16ab0bc4085739b1778f4d83ee0ba118` |
| Gate 2 Manifest JSON | `stage_b6_exp_gap3_e6_closed_loop/stage_b6_exp_gap3_manifest.json` | `41d96c24892da7e24d10871322975acc2f85af7614bcd14fe99d5fe6bfa29608` |

---

## 2. Seven-Point Independent Audit Verification (`PASS 7 / 7`)

All checks were executed by a standalone read-only script directly against the raw files on disk without importing `stage_b6_exp_gap3_e6_closed_loop.py`.

| Audit Check | Status | Independently Verified Evidence |
|---|---|---|
| **1. Complete Sidecar Integrity (`1,110 / 1,110`)** | **PASS** | `100%` raw-byte SHA-256 match across all `1,110` sidecars: `73` Phase A (`c1_calibration_excluded/`), `13` Gate 1 pilot (`pilot_determinism_check/`), `40` Gate 2 base FL (`base_models/`), `980` Gate 2 confirmatory runs (`runs/`), and `4` top-level Gate 2 summaries/manifests. |
| **2. Complete `980 / 980` Matrix & Exclusion Hygiene** | **PASS** | Exact `980` unique `(window, sc_key, arm_name, seed)` cells (`490 W1 + 490 W3`, strictly `SEEDS_10`); `0` duplicate cells; `0` `CAL_SEEDS` or pilot runs mixed into `runs/`; `is_calibration_excluded_from_confirmatory = false`, `is_pilot_excluded_from_confirmatory = false`, `"pilot_slot"` absent, `protocol_sha256 = 8fbbfa24...`, `dp_enabled = false`, `secure_aggregation_active = false`, `hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"` on all `980/980` runs; `0` `NaN`/`Infinity`; `0` embedded filesystem paths (`I:\` or `C:\`). |
| **3. Split Integrity (`B2`), Leakage & Role Isolation** | **PASS** | Verified across all `980/980` runs: `psi_ref_is_row_disjoint = true`, `psi_ref_labels_accessed = false`, `x_test_used_for_probe_psi_cal_or_adapt = false`, `attributor_received_true_roles = false`, `source_arrays_immutable = true`; exact `B2` `scikit-learn` `ceil(0.15*N)` counts (`W1: D_fl_train = 53,114, D_prior_audit = 9,374, d_val_probe_benign_n = 67`; `W3: D_fl_train = 125,251, D_prior_audit = 22,104, d_val_probe_benign_n = 22`). |
| **4. Accounting Conservation & Veto Invariants** | **PASS** | Across `48,883` active `R4..R10` evaluated client-rounds: `N_eval > 0` on 100% of `E6-S1..E6-S6` active arms; `sum(contingency_3x5) == N_eval` on 100% of triggered runs; `max |BAPR - (BFQR + BHR + BDR)| = 1.000e-6` on 6-dp serialized JSON (`<= 1e-9` pre-rounding); `max |BEWR - (1 - BFQR)| = 0.000e+00` on binary Arm `4`; `BEWR == BD_EWR` on `E6-S2..S6`; `macro_f1_3class = null` on all `2`-class scenarios; `all_zero_fallback_rounds == 0` invariant held across all `C1` arms (`3, 4, 5, 6`). |
| **5. Independent Recomputation of All `34 / 34` Primary Holm Tests** | **PASS** | Recomputed all `34` matched-seed (`n = 10`, `df = 9`) paired Student-$t$, exact two-sided Wilcoxon signed-rank (`zero_method="wilcox"`, `method="exact"`), step-down Holm within all `8` strictly window-separated families (`F1_E6_W1`–`F4_E6_W3`), and directional tier labels directly from the `980` raw JSON files: **`0` tier mismatches**, `max_p_diff = 4.86e-9`, `max_holm_diff = 2.24e-8`, `max_wilcoxon_diff = 5.00e-9`. Confirmed **`13 / 34 CONFIRMATORY_HOLM_FAVORABLE`** (all `13/13` with concordant median direction), **`0 / 34 CONFIRMATORY_HOLM_ADVERSE`**, `5 / 34 EXPLORATORY_RAW_ONLY`, `16 / 34 NS`. |
| **6. GPU Execution Telemetry Verification** | **PASS** *(with `2` disclosed gauge caveats)* | Direct CUDA runtime execution confirmed across all three manifests (`"device": "cuda"`, `"cuda_available": true`, `"cuda_device_name": "NVIDIA GeForce GTX 1650"`, `"cublas_workspace_config": ":4096:8"`, `"torch_deterministic_algorithms": true`) and **`980 / 980` non-zero `torch.cuda.max_memory_allocated()` readings (`66.685–66.716 MB`, median `66.700 MB`)** — see §3 for exact evidence strength and unavailable gauges. |
| **7. Immutable Anchors (`17 / 17`) & Pre-Doc Git Integrity** | **PASS** | All `17 / 17` immutable anchors verified byte-identical (frozen `GAP-3 v3.0`, `v1.0`–`v2.2`, `GAP_3_POST_PILOT_AUDIT_REPORT.md`, both frozen pre-GAP-1 ledgers, `GAP-1` [`3`], `GAP-2` [`6`]); `I:\Projects\da-fidaf` `HEAD = 5a5f74e251acf1013cb2a7b3f3e91ef297f83780`, `0` tracked modifications. |

---

## 3. Direct GPU Execution Evidence vs. Disclosed Telemetry Limitations

### 3.1 Confirmed GPU Execution Evidence (**Direct / Strong**)
- **Runtime Device Configuration (Logged in Phase A, Gate 1, and Gate 2 Manifests):** Every execution phase independently recorded `"device": "cuda"`, `"cuda_available": true`, `"cuda_device_name": "NVIDIA GeForce GTX 1650"`, `"cublas_workspace_config": ":4096:8"`, `"cudnn_benchmark": false`, `"cudnn_deterministic": true`, `"torch_deterministic_algorithms": true`, `"torch_deterministic_warn_only": false`.
- **Per-Run CUDA Allocation Proof (`980 / 980` Non-Zero):** Every single confirmatory trajectory reset CUDA peak memory stats (`torch.cuda.reset_peak_memory_stats()`) and recorded non-zero PyTorch CUDA allocator peak usage (`peak_gpu_vram_mb`: `min = 66.685 MB`, `median = 66.700 MB`, `max = 66.716 MB`, **`980 / 980` non-zero**).

### 3.2 Disclosed Unavailable / Embedded Telemetry Gauges (Do NOT Overstate)
1. **`peak_cpu_rss_mb` Unavailable (`0.000` Across `980 / 980` Runs):** `get_cpu_rss_mb()` invoked `ctypes.windll.psapi.GetProcessMemoryInfo` without explicit 64-bit `argtypes`, causing handle truncation on 64-bit Windows Python and returning `0.000` on all `980` runs. **CPU RSS is therefore classified as `UNAVAILABLE` (not `0 MB`)**; this affects only the secondary OS-level RSS gauge and has zero effect on model training, attribution, determinism (`0.000e+00`), or any primary/exploratory metric.
2. **`c3_replay_sampling_ms` Embedded Inside `client_local_train_ms`:** Because `compact_mlp_continual.adapt_client_compact_mlp` was reused verbatim without modification (`B1` parity), replay batch sampling time is included inside `client_local_train_ms` rather than timed as a standalone sub-timer (`c3_replay_sampling_ms = 0.0`).
3. **No External `nvidia-smi` / Physical IoT Telemetry (`GAP-08`):** External GPU SM-utilization / power-wattage logs were not captured, and desktop `GTX 1650` timing measures *relative algorithmic overhead across arms only*, **not** physical embedded IoT gateway latency, energy (mJ), or MCU RAM feasibility.

---

## 4. Audit Conclusion

**`EXP-GAP-3` Gate 2 passes independent read-only Post-Confirmatory Audit (`7 / 7`)** and is verified eligible for final experimental reporting ([`GAP_3_FINAL_EXPERIMENT_REPORT.md`](GAP_3_FINAL_EXPERIMENT_REPORT.md)) and append-only cross-stage ledger integration ([`GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md`](GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md), Domain `D9`, `+980` active runs → **`4,265`** cumulative disjoint runs).
