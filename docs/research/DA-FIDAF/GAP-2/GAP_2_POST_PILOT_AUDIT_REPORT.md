# DA-FIDAF `EXP-GAP-2` — Independent Post-Pilot Audit Report (Gate 1 / `VER-3`)

**Audit Date:** `2026-11-28`  
**Audit Verdict:** **`PASS` (`9 / 9` Requirements Verified, Zero Blocking Discrepancies)**  
**Governing Frozen Protocol:** [`EXP_GAP_2_Protocol_v3_0.md`](EXP_GAP_2_Protocol_v3_0.md) (`SHA-256: 2b9c6b671ccfdc0b0db892245ab11f66e20ac7b36257dfb027a6b75f20984ac3`)  
**Audited Implementation:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr.py` (`SHA-256: 4208531daa33632c70033122406bc48ba6ba0d442444dc159af3fe4b1bb71b3f`)  
**Pilot Manifest:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\pilot_determinism_check\pilot_manifest.json` (`SHA-256: 5edb1977f6166309807cda72976bed86829d10f67c60ee3a95084d9537550fde`)

---

## 1. Gate 1 Pilot Configuration & Isolation Verification

- **Pilot Cell (`2` Sequential Excluded Runs):** `ToN-IoT W1`, `S3 mixed_drift_label_flip`, `multiround_v3_ema_drift_compensated_graduated`, `seed = 42` (`run_A` wall time `6.5241s`, `run_B` wall time `3.5667s`, `NVIDIA GeForce GTX 1650`, `PyTorch 2.6.0+cu124`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`).
- **Pre-Pilot Unit & 20-Cell Preflight Suite (`test_stage_b5_exp_gap2.py`):**
  - `test_attributor_zero_role_isolation`: **PASS** (all `6/6` policy attributors enforce exact 6-parameter signature `(round_id, deltas, client_psi, client_vloss_delta, ema_state, strikes_state)` with zero role/scenario parameters).
  - `test_aurc_option_a_and_ece`: **PASS** (verified descending-confidence Option A `AURC`, tie-order permutation invariance, perfect=`0.0`, inverted=`1.0`, `ECE` bin-1 `0.0` boundary).
  - `test_safe_fallback_and_nonfinite`: **PASS** (verified `len(kept) < 3 -> w_eff = n_k`, zero `NaN`, and `null` weight-share on `no_attribution_trimmed_mean`).
  - `test_directional_holm_and_zero_var`: **PASS** (verified `cohens_dz = 0.0` on zero-diff, `CONFIRMATORY_HOLM_FAVORABLE` vs. `CONFIRMATORY_HOLM_ADVERSE`).
  - `20`-cell (`W1`/`W3` × `SEEDS_10`) split/PSI preflight: **PASS** (`W1`: `d_val_probe_benign_n = 67` across all `10` seeds, per-client PSI overlap `2.33%–9.09%`; `W3`: `d_val_probe_benign_n = 22` across all `10` seeds, per-client PSI overlap `0.00%–4.24%`; conservation `sum == 4000` on `20/20` cells).

---

## 2. Independent Post-Pilot Verification Checklist (`9 / 9 PASS`)

| # | Audit Criterion (Protocol `v3.0` §7.2) | Independent Check Result | Verdict |
|---|---|---|---|
| 1 | Frozen `v3.0` protocol & immutable anchors unchanged | `protocol_v3_0`, both frozen pre-GAP-1 ledgers, `EXP_GAP_1_Protocol_v5_0.md`, and `GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md` exact SHA-256 match | **PASS** |
| 2 | `.sha256` sidecar completeness (`pilot_manifest.json` + `run_{A,B}` artifacts) | `11 / 11` raw-byte `.sha256` sidecars verified exact against `pilot_manifest.json` | **PASS** |
| 3 | Flattened `float64` parameter determinism (`model_theta_0.npy`, `model_theta_10.npy`) | Independent NumPy recomputation: `max_abs_diff = 0.000e+00` (`<= 1e-6`) | **PASS** |
| 4 | Probability vector determinism (`x_test_probs.npy`, `val_cal_probs.npy`) | Independent NumPy recomputation: `max_abs_diff = 0.000e+00` (`<= 1e-6`) | **PASS** |
| 5 | Normalized `run_report.json` diff (excluding ONLY `run_id`, `pilot_slot`, `generated_utc`, `*_wall_seconds`) | `max_json_float_diff = 0.000e+00`, `0` key/value mismatches | **PASS** |
| 6 | Discrete field equality across all `100` client-round traces (`10` `R1` + `90` `R2..R10`) | `0` discrete mismatches across `pred_state_5`, `action_tier`, `catastrophic_flag`, `strikes`, `fallback_triggered`, `contingency_3x5`, `psi_ref_idx_sha256` | **PASS** |
| 7 | Pilot exclusion metadata flags | `is_pilot_excluded_from_confirmatory == true` on both runs; `pilot_slot == "run_A"` / `"run_B"`; strictly outside `runs/` | **PASS** |
| 8 | Split & leakage invariants | `val_probe_cal_disjoint_asserted = True`, `sum(psi_ref_overlap_count_by_client) = 4000`, `x_test_used_for_probe_psi_or_cal = False`, `attributor_received_true_roles = False`, `source_arrays_immutable = True` | **PASS** |
| 9 | Accounting conservation on pilot telemetry | `sum(contingency_3x5) = 90`, `BAPR = 0.125 == BFQR (0.041667) + BHR (0.027778) + BDR (0.055556)`, `all_zero_fallback_rounds = 0` | **PASS** |

---

## 3. Pilot Diagnostic Snapshot (Strictly Excluded From Confirmatory Analysis)

For transparency only (never included in the `960`-run confirmatory suite): on `(W1, S3 mixed_drift_label_flip, v3, seed=42)`, both bit-identical pilot runs recorded `BEWR = 0.897222`, `BD-EWR = 0.774074`, `BFQR = 0.041667`, `BHR = 0.027778`, `BDR = 0.055556`, `BAPR = 0.125000`, `MAR = 0.758333`, `MAMR = 0.277778`, `malicious_recall = 0.055556`, `ECE = 0.133385`, `Brier = 0.171884`, Option A `AURC = 0.143061`, `attr_ROC-AUC = 0.626543`, `attr_PR-AUC = 0.310592`, and untouched `X_test` `Cal-F1 = 0.982444` (`ROC-AUC = 0.997686`).

---

## 4. Gate 2 Clearance

Gate 1 Determinism Pilot (`VER-3`) passed `9/9` checks with bit-exact **`0.000e+00`** reproducibility and zero modifications to `stage_b5_exp_gap2_c1_attr.py`. Cleared to proceed directly to Gate 2 Confirmatory execution (`960` runs) under the user's continuous execution authorization while keeping `pilot_determinism_check/` strictly preserved and excluded.
