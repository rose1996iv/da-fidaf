# DA-FIDAF `EXP-GAP-4` — Privacy-Preserving Closed-Loop FL (`GAP-04`) Index

**Status:** **`COMPLETE & INDEPENDENTLY AUDITED (PASS 7/7)`**  
**Confirmatory Corpus:** `1,400` closed-loop trajectories + `260` shared base FL models (`700` `ToN-IoT W1` + `700` `ToN-IoT W3`; `W1 ⊂ W3` never pooled; `26` arms across `13` base FL regimes; `2` Gate 1 determinism-pilot runs strictly excluded; confirmed `NVIDIA GeForce GTX 1650` CUDA execution, `6,703.82s` / `111.73 min`, `224` live `nvidia-smi` samples, `1,935/1,935` `.sha256` sidecars verified).  
**Headline Scientific Outcome (`64` Primary Holm Tests, `32 W1 + 32 W3`):** **`5` `CONFIRMATORY_HOLM_FAVORABLE`** | **`23` `CONFIRMATORY_HOLM_ADVERSE`** | **`5` `EXPLORATORY_RAW_ONLY`** (`2` favorable on `W1`, `3` adverse on `W3`) | **`31` `NS`**. Specifically: severe confirmed DP privacy-utility cost (`F1_DP_UTIL`: `23/24` adverse), neutralized/reversed closed-loop DP recovery (`F2_DP_RECOVERY`: `0/18` favorable; `3/3` `W3` $\sigma = 4.0$ adverse raw-only), selective `W1` moderate-DP replay forgetting protection (`F3_DP_FORGET`: `2/14` Holm-favorable), zero-leakage preprocessing breakthrough (`F4_PREP_SENS`: `fixed_domain_log1p` [$\epsilon_{\text{prep}} = 0.0$] achieves `3/8` Holm-favorable and `0/8` adverse vs. `global_non_dp_robust`, whereas `client_local_robust` collapses on `W1` server-holdout `X_test` `0.249–0.367`), sharp `E6-S5` privacy-robustness asymmetry (pre-noise heuristic `hcdp` filters sign-flip `MAR = 0.055–0.114` but breaks formal Central DP [`formal_dp_eps_valid = False`], whereas formally post-processed Local DP `C1+C2` hits the `SNR ≈ 0.018` wall at `MAR = 0.860–0.870`), and `90.7%–96.9%` (`W1`) / `98.9%–100.0%` (`W3`) stationary compute savings (`E6-S0`).

---

## Authoritative Deliverables

| Document | Role | Verified Status & Exact `SHA-256` |
|---|---|---|
| [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) | Frozen pre-registration protocol (`OD4-1: A`–`OD4-7: A`, `M1`–`M5`/`m1`–`m6`/`B1-v1.2` resolved, `26` arms, `260` base models, `1,400` runs, `64` Holm tests) | **FROZEN** (`6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287`) |
| [`GAP_4_POST_PILOT_AUDIT_REPORT.md`](GAP_4_POST_PILOT_AUDIT_REPORT.md) | Independent Gate 1 Determinism Post-Pilot Audit (`0.000e+00` bit-exact diff across `5/5` `.npy` & JSON, `13/13` sidecars, 64-bit Windows RSS fix verified) | **PASS** (`dcf6c8dcfcb85e6c08b5cef78cbcdf42309f573c6ce4bd263554939ba267e7bb`) |
| [`GAP_4_FINAL_EXPERIMENT_REPORT.md`](GAP_4_FINAL_EXPERIMENT_REPORT.md) | Complete Gate 2 Confirmatory Report (`64` Holm tests, per-window `E6-S0`/`S1`/`S2`/`S5` tables, `A4F-08` preprocessing audit, privacy-robustness asymmetry & non-claims) | **COMPLETE** (`f30a13bdf9775dcc8c75958a6cf21dd56305f9574c108c5c464cac08cd74e35c`) |
| [`GAP_4_POST_CONFIRMATORY_AUDIT_REPORT.md`](GAP_4_POST_CONFIRMATORY_AUDIT_REPORT.md) | Independent Gate 2 Post-Confirmatory Audit (`1,935/1,935` sidecars, `64/64` independent Holm recomputations `<= 5.0e-7`, `224` live GPU telemetry samples, `26/26` anchors) | **PASS (`7/7`)** (`3b6df21926d0a668438cca3194c0e8c68b3f58f236f9d97ad2e5c17c883bde14`) |
| [`GAP_4_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_4.md`](GAP_4_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_4.md) | Append-only cross-stage ledger addendum (`Domain D10`, `U-B7-01`–`U-B7-07`, **`5,665` cumulative disjoint runs**; preserves `v1.0`–`v1.3` untouched) | **COMPLETE** (`6528919b993e4bf406b639732c3fd35c55020203193dfea954b373aeeba43cbe`) |

---

## Preserved Pre-Freeze Protocol Snapshots (All `4` Untouched)

- [`EXP_GAP_4_Protocol_v1_0_DRAFT.md`](EXP_GAP_4_Protocol_v1_0_DRAFT.md) (`f2fe9ec3b5c11cffef89e2caa1e0f9e0555cab0551c9c169773c8db2a4dfb34d`)
- [`EXP_GAP_4_Protocol_v1_1_CANDIDATE.md`](EXP_GAP_4_Protocol_v1_1_CANDIDATE.md) (`e17df41619533f680eb35d22ebc28689fe6a6b4a4d14c8fb362670d998fa12a3`)
- [`EXP_GAP_4_Protocol_v1_2_CANDIDATE.md`](EXP_GAP_4_Protocol_v1_2_CANDIDATE.md) (`413b36161ef419159c07a4de4158448042583e69f00066d1aa42ae5c4cad8aff`)
- [`EXP_GAP_4_Protocol_v1_3_CANDIDATE.md`](EXP_GAP_4_Protocol_v1_3_CANDIDATE.md) (`7857a5bfec5944173d1e38bd717846b39d90310d94ecde98f2202e0b584ba0ec`)

---

## External Runtime Artifacts (`I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b7_exp_gap4_dp_e6\`)

- `stage_b7_master_summary.json` + `.sha256` (`09bc788548c958c3f186831d3ecbbfc024ce7a8c38aa737053922ff54c3a660f`)
- `stage_b7_paired_stats_holm.csv` + `.sha256` (`3f33a8f13203cf146ad0ff87f0ad98891c48cec01d9d9d1669f32ec6f2c6f7e9`)
- `base_models/` (`260` shared base FL `*_theta0.npy` + `260` `*_meta.json`, `520/520` sidecars)
- `runs/` (`1,400` confirmatory trajectory `.json`, `1,400/1,400` sidecars)
- `pilot_determinism_check/` (`2` excluded Gate 1 pilot runs + `pilot_manifest.json` `2461882ec0d40d9fb6ee3afb0599275d5e254aeb6ae7e0dfd5319312600b27e5`, `13/13` sidecars)
- `gate2_execution.log` & `gate2_gpu_telemetry.csv` (`224` live `nvidia-smi` samples)
- Runner & tests: `../stage_b7_exp_gap4_dp_e6.py` (`2e4b5a3efe236df1572248d28c9438f7887d9a25dc78bd02d783c139664b20fd`), `../test_stage_b7_exp_gap4.py` (`6b65100ad7ee8d2e3a669cc1f7919abcb42a7ac75466ff1db24c8ff65c6dd76a`)
