# DA-FIDAF `EXP-GAP-5` — Independent Post-Confirmatory Audit Report (Gate 2)

**Audit Date:** `2026-11-30`  
**Audit Verdict:** **`PASS (7 / 7)`** *(Independent read-only audit conducted by subagent `b5d77dac-0e18-454e-8ed0-299a5f2d4a9b`)*  
**Audited Protocol:** [`EXP_GAP_5_Protocol_v2_0.md`](EXP_GAP_5_Protocol_v2_0.md) (`SHA-256: 4b59bed66e56b36b7342980cfcfc0ebc26a14ced662a902683b0408c4e870eed`)  
**Audited Gate 2 Execution:** `generated_utc: 2026-11-29T20:11:09Z` | Wall Time: `2,353.344 s` (`39.22 min`) on `NVIDIA GeForce GTX 1650` CUDA  
**Audited Repository State:** `I:\Projects\da-fidaf` `HEAD = adf0d1a001719756d5304e771c41306119ba460f` (`0` tracked modifications)

---

## 1. Seven-Dimension Independent Audit Matrix (`7 / 7 PASS`)

| Dim. | Audit Dimension | Independent Verification Evidence | Verdict |
|---|---|---|---|
| **D1** | **Protocol Parity & Preflight** | All `380/380` run JSONs record exact `protocol_version = "EXP-GAP-5 v2.0"` and `protocol_sha256 = 4b59bed6...`. `VER-PSI` preflight passed `70/70` fleet hits on all `3` preprocessing regimes (`fixed_domain_log1p_20`, `fixed_domain_log1p_10`, `global_train_only_robust`). `CICIoT2023` audit (`45,019,234` scanned, `9` malformed, `225,085` kept, `0` cross-split hash overlaps) and `Edge-IIoTset` `19`-file `MAX_INVERSION_SPAN` safety margins (`margin >= 19` on every file) match frozen `v2.0` §2–§3 exactly. | **PASS** |
| **D2** | **Run Accounting & Job Reconciliation** | Exact reconciliation verified on disk: **`30`** shared `CICIoT2023` Base-FL $M_0$ anchors (`30` `.npy` + `30` `.json`, excluded from additive ledger count), **`320`** `CICIoT2023` `E6` trajectories (`280` primary + `40` sensitivity), **`60`** standalone `Edge-IIoTset` static Base-FL runs (`30` `Design B` + `30` `Design A`) = **`380` new disjoint confirmatory ledger runs / `410` total Gate 2 executed jobs**, with **`2`** Gate 1 pilot runs untouched and excluded (`is_pilot_excluded_from_confirmatory = true`). | **PASS** |
| **D3** | **Independent Statistical & Holm Recomputation** | All **`20 / 20`** primary paired `t`-tests, Wilcoxon signed-rank tests, Cohen's $d_z$, `95%` CIs, and corpus-separated Holm-Bonferroni step-down adjustments across `8` families (`F1`–`F8`) were independently recomputed directly from the `380` raw run JSONs using `scipy.stats`: **`0` tier mismatches**, **`max_abs_diff <= 5.000e-07`** against `stage_b8_paired_stats_holm.csv`. | **PASS** |
| **D4** | **Artifact & Sidecar Integrity** | **`457 / 457`** `.sha256` sidecars verified across `runs/` (`380`), `shared_m0/` (`60`), `pilot_determinism_check/` (`13`), and top-level outputs (`4`: `stage_b8_master_summary.json`, `stage_b8_paired_stats_holm.csv`, `stage_b8_validation.json`, `stage_b8_manifest.json`): **`0` hash mismatches**, **`0` missing/orphaned sidecars**. | **PASS** |
| **D5** | **Immutable Provenance Anchors** | **`21 / 21`** immutable SHA-256 anchors (`20` anchors in frozen `v2.0` §7.3 including `v1.0-DRAFT`, `v1.1-CANDIDATE`, `v1.0`–`v1.4` ledgers, upstream protocols, and `src/` modules + frozen `EXP_GAP_5_Protocol_v2_0.md` itself) verified byte-identical. | **PASS** |
| **D6** | **Ledger Isolation & Fail-Closed Guardrails** | Across `380/380` runs: `0` `NaN`/`Inf` values; `x_test_used_for_probe_psi_cal_or_adapt = False` (`380/380`); `dp_enabled = False` (`380/380`); `secure_aggregation_active = False` (`380/380`); `is_pilot_excluded_from_confirmatory = False` (`380/380`); `x_test_m10_macro_f1_tau_val = null` (`60/60` Edge static); `attribution.conservation_checks_passed = True` across all evaluated `C1` runs; `peak_cpu_rss_mb` `2,001.02–4,082.39 MiB` (mean `2,357.43 MiB`); `peak_gpu_vram_mb` `67.15–84.00 MiB` (mean `68.85 MiB`). Prior `v1.4` ledger (`5,665` runs) untouched; additive total `5,665 + 380 = 6,045` exact. | **PASS** |
| **D7** | **Repository & Git Boundaries** | `git status --short --branch` confirmed `main...origin/main`, `HEAD = adf0d1a001719756d5304e771c41306119ba460f`, `0` tracked modifications, `0` Git mutations. | **PASS** |

---

## 2. Verified Top-Level Gate 2 Artifact Digests

| Artifact (`I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset\`) | Verified `SHA-256` | Sidecar Status |
|---|---|---|
| `stage_b8_master_summary.json` | `edf2f2684044246428f11cc4f5e15c3c4d4aa53e40dd3ed8c99345dbbd7d471c` | **VERIFIED (`.sha256`)** |
| `stage_b8_paired_stats_holm.csv` | `01ab25ab9fcd7ecc65becd7204d43777427420cd70eaef331895c11eea123154` | **VERIFIED (`.sha256`)** |
| `stage_b8_validation.json` | `f782aa28b0f297de771482236dd2b58c5dd5142a09f6cf0edf74280e19e7d865` | **VERIFIED (`.sha256`)** |
| `stage_b8_manifest.json` | `7d24ef91f02e62e81b92e43d623a1c34b6f45a5529ab7dcf2aa71128f89e2c9a` | **VERIFIED (`.sha256`)** |
| `pilot_determinism_check/pilot_manifest.json` | `8ee1cf2ffc268e0dbfc36fecfc0a4dfcca03b6ccbd9f3b9549af159b5fee7aa4` | **VERIFIED (`.sha256`)** |

---

## 3. Audit Conclusion

All `7 / 7` audit dimensions **PASSED** with zero blocking or major defects. Gate 2 outputs are cleared for promotion into [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](GAP_5_FINAL_EXPERIMENT_REPORT.md) and the append-only cross-stage ledger addendum [`GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md`](GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md).
