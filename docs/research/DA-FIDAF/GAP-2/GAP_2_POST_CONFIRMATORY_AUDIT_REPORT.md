# DA-FIDAF `EXP-GAP-2` — Independent Post-Confirmatory Audit Report (Gate 2)

**Audit Date:** `2026-11-28`  
**Execution & Statistical Integrity Verdict:** **`PASS` (`7 / 7` Audit Requirements Verified, Zero Blocking Discrepancies)**  
**Scientific Outcome Note (Honest Reporting):** All `960` confirmatory runs executed cleanly with zero integrity or abort-gate failures. Scientifically, frozen `v3` achieved **`24 / 28 CONFIRMATORY_HOLM_FAVORABLE`** (`14/14` on `W1`, `10/14` on `W3`; `0/28` adverse), while pre-registered benign-safety checks on `S0` & `S1` honestly recorded **`4 / 4 HONEST_FALSIFICATION`** (`W1` `BEWR = 0.8312 / 0.8357`, `BFQR = 0.0589 / 0.0733`; `W3` `BEWR = 0.6991 / 0.7498`, `BFQR = 0.1267 / 0.1222`) due to previously unlogged `Hold (0.10)` and `Downweight (0.35)` penalties, and `F3_W3` did not reach Holm significance (`0/4` `CONFIRMATORY_HOLM`, `3/4` `EXPLORATORY_RAW_ONLY`, `1/4` `NS`).

**Governing Frozen Protocol:** [`EXP_GAP_2_Protocol_v3_0.md`](EXP_GAP_2_Protocol_v3_0.md) (`SHA-256: 2b9c6b671ccfdc0b0db892245ab11f66e20ac7b36257dfb027a6b75f20984ac3`)  
**Audited Runner:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr.py` (`SHA-256: 4208531daa33632c70033122406bc48ba6ba0d442444dc159af3fe4b1bb71b3f`, byte-identical to Gate 1 Pilot)  
**Post-Pilot Audit Anchor:** [`GAP_2_POST_PILOT_AUDIT_REPORT.md`](GAP_2_POST_PILOT_AUDIT_REPORT.md) (`PASS`, `pilot_manifest.json` `SHA-256: 5edb1977f6166309807cda72976bed86829d10f67c60ee3a95084d9537550fde`)

---

## 1. Seven-Point Independent Audit Summary (`7 / 7 PASS`)

| # | Audit Requirement | Independent Read-Only Verification Result | Verdict |
|---|---|---|---|
| **1** | Complete `960`-run matrix & pilot exclusion | Verified `960 / 960` unique `(window, scenario, policy, seed)` JSONs (`480` `W1` + `480` `W3`; `86,400` active client-rounds); `100%` record `is_pilot_excluded_from_confirmatory = False` and omit `pilot_slot`; `pilot_determinism_check/` (`2` runs) preserved untouched and excluded. | **PASS** |
| **2** | Raw-byte `.sha256` sidecar completeness | Verified **`975 / 975`** `.sha256` sidecars exact (`960` confirmatory `run_report.json` + `4` Gate 2 summary/manifest/CSV/validation artifacts + `11` Gate 1 pilot artifacts). | **PASS** |
| **3** | Frozen protocol, code & ledger immutability | Verified `EXP_GAP_2_Protocol_v3_0.md` (`2b9c6b67...`), `v1.0`–`v2.4`, both frozen pre-GAP-1 ledgers (`f51eddce...`, `47f28614...`), `EXP_GAP_1_Protocol_v5_0.md` (`0ee5dbd1...`), `GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md` (`8de56f83...`), and `stage_b5_exp_gap2_c1_attr.py` (`4208531d...`) byte-identical. | **PASS** |
| **4** | Leakage, split & PSI integrity (`960/960` runs) | Verified `val_probe_cal_disjoint_asserted = True`, `x_test_used_for_probe_psi_or_cal = False`, `attributor_received_true_roles = False`, `source_arrays_immutable = True`, `psi_ref_is_row_disjoint = False`, `d_val_probe_benign_n >= 15` (`W1: 67`, `W3: 22`), and `sum(psi_ref_overlap_count_by_client) == 4000` on `960 / 960` runs. | **PASS** |
| **5** | Accounting conservation (`960/960` runs) | Verified `sum(contingency_3x5) == 90` on `960 / 960` runs; exact unrounded recomputation from `contingency_3x5` matches `BAPR == BFQR + BHR + BDR` to `0.000e+00` (`max 6-dp JSON rounding diff = 1.000e-6`), and `|BEWR - (1 - BFQR)| <= 1.110e-16` on all binary policies. | **PASS** |
| **6** | Independent recomputation of all `28` primary Holm tests & exact Wilcoxon | Recomputed all `28` paired Student-$t$, exact two-sided Wilcoxon signed-rank, step-down Holm-Bonferroni `p_Holm`, and directional tier classifications directly from the `960` raw per-run JSONs: `max |p_diff| = 4.623e-9`, `max |holm_diff| = 1.740e-8`, `max |wilcoxon_diff| = 5.000e-9`, **`0` tier mismatches**. | **PASS** |
| **7** | Abort-gate & fallback accounting | `all_abort_gates_passed = True`, `0` `NaN`/`Inf`, `0` silent retries; `all_zero_fallback_rounds = 0` on `v3`, `v3_ablation_*`, `v1`, and `no_attribution`, and `6` diagnostic fallback rounds solely on legacy baseline `single_round_v2_raw_vloss` (explicitly non-aborting per Protocol `v3.0` §7.2 L263). | **PASS** |

---

## 2. Verified Gate 2 Artifact SHA-256 Registry

| Artifact | Path (Under `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\`) | Verified SHA-256 |
|---|---|---|
| **Master Summary JSON** | `stage_b5_exp_gap2_master_summary.json` | `88e9ca3d4b198ab5bb07b99ed25804184fd1c4a58dad19307273ca62a4b68499` |
| **Paired Stats & Holm CSV (`134` rows: `28` primary + `106` exploratory)** | `stage_b5_exp_gap2_paired_stats_holm.csv` | `e5337be34712f55a964b4dd15d83e1bf57cd136295d9980195642f62044f942b` |
| **Validation JSON** | `stage_b5_exp_gap2_validation.json` | `326c7b4069d12011abad4c9938203c6a4b4e744c728ee3bcb7e5008f8d9f3a44` |
| **Confirmatory Manifest JSON (`960` runs)** | `stage_b5_exp_gap2_manifest.json` | `97d8b9fe1f931cb484cfe9726e0ef089a623e31336a6fd0b870dc50f4fdaac18` |
| **Excluded Gate 1 Pilot Manifest (`2` runs)** | `pilot_determinism_check/pilot_manifest.json` | `5edb1977f6166309807cda72976bed86829d10f67c60ee3a95084d9537550fde` |

---

## 3. Independently Verified Summary of Pre-Registered Tests (`28` Primary Holm)

- **Exact Distribution Across `28` Primary Holm Tests:**
  - **`CONFIRMATORY_HOLM_FAVORABLE`:** **`24 / 28`** (`14 / 14` on `W1`: `F1_W1` `6/6`, `F2_W1` `4/4`, `F3_W1` `4/4`; `10 / 14` on `W3`: `F1_W3` `6/6`, `F2_W3` `4/4`, `F3_W3` `0/4`) — all `24/24` exhibit concordant nonparametric `median_diff` direction.
  - **`CONFIRMATORY_HOLM_ADVERSE`:** **`0 / 28`**.
  - **`EXPLORATORY_RAW_ONLY`:** **`3 / 28`** (all inside `F3_W3`: `S1`, `S4`, `S5` raw `p = 0.0198–0.0380`, step-down Holm `p_Holm = 0.0794–0.0901`).
  - **`NS`:** **`1 / 28`** (`F3_W3 S3`: `+0.0233`, `p = 0.2155`).
- **Pre-Registered `v3` Benign-Safety Classification (`S0` & `S1`, `4 / 4 HONEST_FALSIFICATION`):**
  - `W1 S0`: `BEWR = 0.8312`, `BFQR = 0.0589`, `BHR = 0.0611`, `BDR = 0.0844`, `BAPR = 0.2044` (`HONEST_FALSIFICATION`).
  - `W1 S1`: `BEWR = 0.8357`, `BFQR = 0.0733`, `BHR = 0.0489`, `BDR = 0.0722`, `BAPR = 0.1944` (`HONEST_FALSIFICATION`).
  - `W3 S0`: `BEWR = 0.6991`, `BFQR = 0.1267`, `BHR = 0.1367`, `BDR = 0.0789`, `BAPR = 0.3422` (`HONEST_FALSIFICATION`).
  - `W3 S1`: `BEWR = 0.7498`, `BFQR = 0.1222`, `BHR = 0.0756`, `BDR = 0.0922`, `BAPR = 0.2900` (`HONEST_FALSIFICATION`).
- **Audit Note on Serialization Precision:** Each run's `run_report.json` verifies `|BAPR - (BFQR + BHR + BDR)| <= 1e-9` in `float64` prior to `round(..., 6)` serialization; summing the three individually 6-decimal-rounded JSON scalars can differ from rounded `BAPR` by at most `1.0e-6` (`0.000e+00` discrepancy when recomputed from integer `contingency_3x5` counts).

---

## 4. Audit Conclusion & Ledger Clearance

Execution, data hygiene, sidecar integrity (`975/975`), and statistical computations pass **`7 / 7`** audit checks with zero blocking discrepancies. Cleared for final experiment reporting ([`GAP_2_FINAL_EXPERIMENT_REPORT.md`](GAP_2_FINAL_EXPERIMENT_REPORT.md)) and append-only cross-stage ledger integration ([`GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`](GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md)), strictly preserving the honest falsification disclosure on `S0`/`S1` benign safety, `F3_W3` non-significance, and the `S7` `ALIE` zero-recall boundary.
