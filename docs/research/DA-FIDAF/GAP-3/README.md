# DA-FIDAF `EXP-GAP-3` — Integrated `C1 + C2 + C3` Closed-Loop `E6` Ablation & Overhead Index

**Status:** **`COMPLETE & INDEPENDENTLY AUDITED (PASS 7/7)`**  
**Confirmatory Corpus:** `980` closed-loop trajectories + `20` shared base FL models (`490` `ToN-IoT W1` + `490` `ToN-IoT W3`; `W1 ⊂ W3` never pooled; `48,883` active client-rounds; `64` Phase A `CAL_SEEDS = (13, 29)` calibration runs and `2` Gate 1 determinism-pilot runs strictly excluded).  
**Headline Scientific Outcome:** **`13 / 34 CONFIRMATORY_HOLM_FAVORABLE`** (`12/12` on `W1` core families `F1_E6`–`F3_E6`, `1/4` on `F2_E6_W3` `E6-S5` `sign_flip` rescue; `0/34` adverse; `5/34` raw-only; `16/34` `NS`), **`4 / 4 PASS`** on `E6-S1` closed-loop benign safety (`BEWR = 0.992–1.000`, `BFQR = 0.000`, `0` vetoes; `F4_E6` `0/10` Holm ceiling effect), `98.1%–99.4%` stationary compute savings (`E6-S0`), and `+3.3%–3.7%` relative desktop `GTX 1650` wall-time overhead (`GAP-08` desktop-only scope; stealthy small-step poisoning & `ALIE` remain `MAR = 0.956–1.000`).

---

## Authoritative Deliverables

| Document | Role | Status |
|---|---|---|
| [`EXP_GAP_3_Protocol_v3_0.md`](EXP_GAP_3_Protocol_v3_0.md) | Frozen pre-registration protocol (`OD3-1: A`–`OD3-6: A`, `B1`/`B2`/`M1`–`M3` resolved, `980` runs, `34` primary Holm tests) | **FROZEN** (`8fbbfa24...`) |
| [`GAP_3_POST_PILOT_AUDIT_REPORT.md`](GAP_3_POST_PILOT_AUDIT_REPORT.md) | Independent Gate 1 (`VER-3`) Post-Pilot Audit (`0.000e+00` bit-exact diff, `13/13` pilot + `73/73` Phase A sidecars) | **PASS (`6/6`)** (`ae058094...`) |
| [`GAP_3_FINAL_EXPERIMENT_REPORT.md`](GAP_3_FINAL_EXPERIMENT_REPORT.md) | Complete Gate 2 Confirmatory Report (`34` Holm tests, `98`-cell ablation tables, benign safety, boundaries & desktop overhead) | **COMPLETE** |
| [`GAP_3_POST_CONFIRMATORY_AUDIT_REPORT.md`](GAP_3_POST_CONFIRMATORY_AUDIT_REPORT.md) | Independent Gate 2 Post-Confirmatory Audit (`1,110/1,110` sidecars, independent recomputation `<= 2.24e-8`, GPU evidence audit) | **PASS (`7/7`)** |
| [`GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md`](GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md) | Append-only cross-stage ledger addendum (`Domain D9`, `U-B6-01`–`U-B6-07`, `4,265` cumulative disjoint runs; preserves `v1.0`–`v1.2` untouched) | **COMPLETE** |

---

## Preserved Pre-Freeze Protocol Snapshots (All `4` Untouched)

- [`EXP_GAP_3_Protocol_v1_0_DRAFT.md`](EXP_GAP_3_Protocol_v1_0_DRAFT.md) (`4a2b7f28...`)
- [`EXP_GAP_3_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_3_Protocol_v2_0_CANDIDATE.md) (`0281d924...`)
- [`EXP_GAP_3_Protocol_v2_1_CANDIDATE.md`](EXP_GAP_3_Protocol_v2_1_CANDIDATE.md) (`5c119933...`)
- [`EXP_GAP_3_Protocol_v2_2_CANDIDATE.md`](EXP_GAP_3_Protocol_v2_2_CANDIDATE.md) (`3c0918ef...`)

---

## External Runtime Artifacts (`I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop\`)

- `stage_b6_exp_gap3_master_summary.json` + `.sha256` (`eb9dd346...`)
- `stage_b6_exp_gap3_paired_stats_holm.csv` + `.sha256` (`9c2c5983...`)
- `stage_b6_exp_gap3_validation.json` + `.sha256` (`cc0b3157...`)
- `stage_b6_exp_gap3_manifest.json` + `.sha256` (`41d96c24...`)
- `base_models/` (`20` shared base FL `.npy` + `20` meta `.json`, `40/40` sidecars)
- `runs/` (`980` confirmatory trajectory `.json`, `980/980` sidecars)
- `c1_calibration_excluded/` (`64` excluded `CAL_SEEDS` calibration runs + `4` base FL models + `c1_calibration_manifest.json` `64f5fc96...`, `73/73` sidecars)
- `pilot_determinism_check/` (`2` excluded Gate 1 pilot runs + `pilot_manifest.json` `ee5905b3...`, `13/13` sidecars)
- Runner & tests: `../stage_b6_exp_gap3_e6_closed_loop.py` (`9229f79e...`), `../test_stage_b6_exp_gap3.py` (`cebf3190...`)
