# DA-FIDAF `EXP-GAP-5` — Independent Post-Pilot Determinism Audit Report (Gate 1)

**Audit Date:** `2026-11-29`  
**Audit Verdict:** **`PASS`** *(following remediation of Blocking Finding `B-PA-1` and fresh independent re-audit)*  
**Audited Protocol:** [`EXP_GAP_5_Protocol_v2_0.md`](EXP_GAP_5_Protocol_v2_0.md) (`SHA-256: 4b59bed66e56b36b7342980cfcfc0ebc26a14ced662a902683b0408c4e870eed`)  
**Audited Repository State:** `I:\Projects\da-fidaf` `HEAD = adf0d1a001719756d5304e771c41306119ba460f` (`0` tracked modifications)  
**Pilot Manifest Anchor:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset\pilot_determinism_check\pilot_manifest.json` (`SHA-256: 8ee1cf2ffc268e0dbfc36fecfc0a4dfcca03b6ccbd9f3b9549af159b5fee7aa4`)  
**Confirmatory Ledger Exclusion:** `is_pilot_excluded_from_confirmatory = true` (`2` pilot runs strictly excluded from the `380`-run confirmatory ledger)

---

## 1. Pilot Specification & Execution Environment

Per `EXP_GAP_5_Protocol_v2_0.md` §7.2 (incorporating pre-freeze finding `M3`), the Gate 1 determinism pilot executed **two independent runs from scratch** (`run_A` and `run_B`, including independent Base-FL $M_0$ training) on the minority-aware stress configuration:

- **Configuration:** `CICIoT2023` / `E6-S2` (`sc_id = 2`) / `ARM_ID 6` (`full_dafidaf_c1_c2_c3_minaware`) / `PREP_ID 1` (`fixed_domain_log1p_20`) / `seed = 42`
- **Why this slot:** Exercises the new `c3_minority_aware` (`7B`) reservoir construction + `16/16` shuffled-cycle wrap-around path (`n_small_class_pools_lt16 = 2` on `seed = 42`, covering the `1 <= |B_{k,c}| < 16` edge case) alongside `C1 v3` attribution and `E6-S2` attacker `pos_weight` recomputation.
- **Deterministic CUDA Environment:** `NVIDIA GeForce GTX 1650`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only=False)`.
- **Pre-Execution Unit Tests:** `pytest` on `test_stage_b8_exp_gap5.py` (`SHA-256: f27116e194c91e86abce0576a96df935b9236bb15b88a02e9ab7043978ff126f`) — **`13 / 13` PASSED** in `129.32 s` (`12/12` §7.2 protocol tests + `test_ece_10bin_gap3_binary_parity` regression test).

---

## 2. Initial Audit Finding (`B-PA-1`) & Remediation Verification

During the first independent Post-Pilot Audit (subagent `161c47c1-94db-432e-85a3-77b3dba36293`), one blocking defect was identified:

- **Finding `B-PA-1` (Blocking — Resolved):** `_compute_ece_10bin` in `stage_b8_exp_gap5_multidataset.py` originally compared predicted accuracy `(y_true == (probs >= 0.5))` against `probs.mean()` rather than the exact GAP-3 binary positive-class ECE formula (`|y_true[mask].mean() - probs[mask].mean()|`, matching `stage_b6.compute_ece_10bin`).
- **Authorized Remediation:**
  1. Corrected `_compute_ece_10bin` in `stage_b8_exp_gap5_multidataset.py` (`SHA-256: 983dc0cab90b38977be16a3275c08e2c033f909baa6c28fc8fd4ef6f5368146a`) to the exact GAP-3 binary positive-class ECE definition.
  2. Added `test_ece_10bin_gap3_binary_parity` to `test_stage_b8_exp_gap5.py` and verified all **`13 / 13`** unit tests pass.
  3. Cleared only the failed `pilot_determinism_check/` artifacts and re-executed the exact `2`-run Gate 1 pilot (`generated_utc: 2026-11-29T19:26:31Z`).
  4. Conducted a fresh independent, read-only Post-Pilot Re-Audit (subagent `8125f5f6-a947-4097-a4a5-d265372b22f8`), confirming exact parity: `x_test_m10_raw_ece = 0.034778` (exact match to `stage_b6.compute_ece_10bin`) and `attribution.ECE = 0.208583`.

---

## 3. Re-Audit Verification Summary (`PASS`)

| Audit Check | Observed Result | Threshold / Requirement | Verdict |
|---|---|---|---|
| **`.npy` Bit-Exact Determinism (`5/5` pairs)** | `max_abs_diff = 0.000e+00` (`model_theta_0`, `model_theta_10`, `pre_adapt_probs_r1_r10`, `prior_audit_probs`, `x_test_probs`) | `0.0` (bit-exact) | **PASS** |
| **Normalized JSON Determinism** | `max_float_diff = 0.0`, `0` discrete mismatches (excluding the `7` approved non-deterministic telemetry/id keys) | `0.0` float diff, `0` discrete diffs | **PASS** |
| **Pilot Sidecar Integrity** | `13 / 13` `.sha256` sidecars verified (`12` run artifacts + `pilot_manifest.json`) | `100%` match | **PASS** |
| **Telemetry & Resource Sanity** | `run_A`: `4.5025 s`, `1999.50 MiB` RSS, `67.174 MiB` VRAM; `run_B`: `4.2964 s`, `2004.22 MiB` RSS, `67.174 MiB` VRAM | Positive GPU VRAM & valid RSS | **PASS** |
| **Minority-Aware Edge-Case Coverage** | `n_small_class_pools_lt16 = 2` (identical in `run_A` & `run_B`), `mean_r5_r10_macro_f1_fixed050 = 0.767084`, `forgetting_delta = +0.072170` | Covers `1 <= |B_{k,c}| < 16` wrap-around | **PASS** |
| **Data & Split Integrity (`CICIoT2023`)** | `45,019,234` scanned, `9` malformed skipped, `225,085` kept (`5,206` benign / `219,879` attack), `0` cross-split hash overlaps (`Tr_Va = Tr_Te = Va_Te = 0`), `n_miss_ind = 0` | Exact §2.1 / §3 parity | **PASS** |
| **Provenance Anchors** | `21 / 21` immutable SHA-256 anchors verified (`20` §7.3 anchors + frozen `v2.0`) | `21 / 21` intact | **PASS** |
| **Confirmatory Exclusion** | `is_pilot_excluded_from_confirmatory = true` in both pilot JSONs and `pilot_manifest.json` | Strictly excluded from Gate 2 | **PASS** |

**Gate 1 Disposition:** **APPROVED TO PROCEED TO GATE 2** (`380` new disjoint confirmatory runs / `410` total Gate 2 executed jobs).
