# DA-FIDAF `EXP-GAP-2` — `C1` Attribution Fidelity & Complete `v3` Telemetry Index

**Status:** **`COMPLETE & INDEPENDENTLY AUDITED (PASS 7/7)`** *(Git commit & push held pending separate explicit user approval)*  
**Confirmatory Corpus:** `960` confirmatory runs (`480` `ToN-IoT W1` + `480` `ToN-IoT W3`; `W1 ⊂ W3` never pooled; `86,400` active client-rounds; `2` Gate 1 determinism-pilot runs strictly excluded).  
**Headline Scientific Outcome:** **`24 / 28 CONFIRMATORY_HOLM_FAVORABLE`** (`14/14` `W1`, `10/14` `W3`; `0/28` adverse; `3` raw-only & `1` `NS` on `F3_W3`), paired with **`4 / 4 HONEST_FALSIFICATION`** of frozen `v3`'s absolute benign-safety target (`BFQR <= 0.05` & `BEWR >= 0.90`) on `S0`/`S1` controls due to previously unlogged `Hold (0.10)` and `Downweight (0.35)` attenuation.

---

## Authoritative Deliverables

| Document | Role | Status |
|---|---|---|
| [`EXP_GAP_2_Protocol_v3_0.md`](EXP_GAP_2_Protocol_v3_0.md) | Frozen pre-registration protocol (`OD-1`–`OD-7`, `UR-1`–`UR-6`, Option A `AURC`, `960` runs, `28` primary Holm tests) | **FROZEN** (`2b9c6b67...`) |
| [`GAP_2_POST_PILOT_AUDIT_REPORT.md`](GAP_2_POST_PILOT_AUDIT_REPORT.md) | Independent Gate 1 (`VER-3`) Post-Pilot Audit (`0.000e+00` bit-exact diff, `11/11` sidecars) | **PASS (`9/9`)** (`3cf7bd00...`) |
| [`GAP_2_FINAL_EXPERIMENT_REPORT.md`](GAP_2_FINAL_EXPERIMENT_REPORT.md) | Complete Gate 2 Confirmatory Report (`28` Holm tests, `Hold`/`Downweight`/`BEWR`/`MAR`/`BD-EWR`/calibration telemetry, honest falsification & boundaries) | **COMPLETE** (`ca598d69...`) |
| [`GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md`](GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md) | Independent Gate 2 Post-Confirmatory Audit (`975/975` sidecars, independent recomputation `<= 1.74e-8`, `0` tier mismatches) | **PASS (`7/7`)** (`66096660...`) |
| [`GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`](GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md) | Append-only cross-stage ledger addendum (`Domain D8`, `U-B5-01`–`U-B5-07`, `3,285` cumulative disjoint runs; preserves `v1.0` & `v1.1` untouched) | **COMPLETE** |

---

## Preserved Pre-Freeze Protocol Snapshots (All Untouched)

- [`EXP_GAP_2_Protocol_v1_0_DRAFT.md`](EXP_GAP_2_Protocol_v1_0_DRAFT.md) (`f82b5e6b...`)
- [`EXP_GAP_2_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_0_CANDIDATE.md) (`4168e36c...`)
- [`EXP_GAP_2_Protocol_v2_1_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_1_CANDIDATE.md) (`32967fa8...`)
- [`EXP_GAP_2_Protocol_v2_2_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_2_CANDIDATE.md) (`60b4b9cd...`)
- [`EXP_GAP_2_Protocol_v2_3_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_3_CANDIDATE.md) (`8ee0c1c3...`)
- [`EXP_GAP_2_Protocol_v2_4_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_4_CANDIDATE.md) (`73a6d9e4...`)

---

## External Runtime Artifacts (`I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\`)

- `stage_b5_exp_gap2_master_summary.json` + `.sha256` (`88e9ca3d...`)
- `stage_b5_exp_gap2_paired_stats_holm.csv` + `.sha256` (`e5337be3...`)
- `stage_b5_exp_gap2_validation.json` + `.sha256` (`326c7b40...`)
- `stage_b5_exp_gap2_manifest.json` + `.sha256` (`97d8b9fe...`)
- `runs/<cell>/run_report.json` + `.sha256` (`960` confirmatory runs)
- `pilot_determinism_check/` (`2` excluded Gate 1 pilot runs + `pilot_manifest.json` `5edb1977...`)
- Runner & tests: `../stage_b5_exp_gap2_c1_attr.py` (`4208531d...`), `../test_stage_b5_exp_gap2.py`
