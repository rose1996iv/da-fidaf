# DA-FIDAF `EXP-GAP-4` — Independent Read-Only Post-Confirmatory Audit Report (Gate 2 Suite)

**Audit Date:** `2026-11-29`  
**Audit Classification:** **Independent Read-Only Gate 2 Confirmatory Audit (Raw File Verification & Independent Recomputation)**  
**Overall Verdict:** **`PASS (7 / 7)`** *(Zero violations, zero sidecar mismatches, zero statistical recomputation mismatches, zero anchor drift)*  
**Authoritative Frozen Protocol:** [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) (`SHA-256: 6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287`)  
**Repository Provenance:** `I:\Projects\da-fidaf` (`main` synced with `origin/main` at `524cb814bae3530023d3bc4eb71f522b49330972`; `0` tracked modifications)  
**External Confirmatory Root:** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b7_exp_gap4_dp_e6\`

---

## 1. Seven-Gate Independent Audit Summary (`PASS 7 / 7`)

| Gate | Audit Dimension | Verdict | Exact Independently Verified Counts, Hashes & Evidence |
|---:|---|---|---|
| **1** | **Protocol, Runner & `26` Immutable Anchors** | **PASS** | Frozen [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) (`6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287`), audited `stage_b7_exp_gap4_dp_e6.py` (`2e4b5a3efe236df1572248d28c9438f7887d9a25dc78bd02d783c139664b20fd`, byte-identical to Gate 1), Gate 1 `pilot_manifest.json` (`2461882ec0d40d9fb6ee3afb0599275d5e254aeb6ae7e0dfd5319312600b27e5`, `PASS`, strictly excluded), and all **`26 / 26`** immutable anchors (`25` §4.4 pre-freeze anchors + `v2.0`) verified byte-identical on disk and in `stage_b7_master_summary.json` (`0` mismatches, `0` extra keys). |
| **2** | **`100%` Artifact Completeness & Sidecar Integrity** | **PASS** | Total directory inventory: `3,872` files (`1,935` artifacts + `1,935` `.sha256` sidecars + `2` runtime logs `gate2_execution.log`, `gate2_gpu_telemetry.csv`). Exact breakdown: `520` base FL files (`260` `*_theta0.npy` + `260` `*_meta.json`, `260` unique `(win, seed, prep, scope, sigma)` cells, `0` internal `theta0_npy_sha256` mismatches), `1,400` confirmatory `runs/*.json` (`700 W1 + 700 W3`, exact `26` arms × §3.3 rosters × `SEEDS_10`, `0` missing, `0` extra, `0` duplicates, `0` pilot contamination), `13` Gate 1 pilot files, `2` top-level outputs (`stage_b7_master_summary.json`, `stage_b7_paired_stats_holm.csv`). Independently verified **`1,935 / 1,935`** artifact-sidecar pairs (`0` mismatches, `0` orphans). |
| **3** | **Per-Run Protocol & Privacy-Contract Compliance (`1,400 / 1,400`)** | **PASS** | **`0` violations** across all `1,400` JSONs: `is_pilot_excluded_from_confirmatory == False` (`1400/1400`), `x_test_used_for_probe_psi_cal_or_adapt == False` (`1400/1400`), `protocol_sha256` match (`1400/1400`), `formal_deployment_dp_claim == False` & `secure_aggregation_active == False` (`1400/1400`), `hardware_telemetry_scope == "desktop_gpu_relative_overhead_only_not_embedded_iot"` (`1400/1400`), `peak_cpu_rss_mb > 0` (`[535.75, 1179.90]` MiB, median `681.72` MiB), `peak_gpu_vram_mb > 0` (`[66.69, 66.72]` MiB, median `66.70` MiB), `0` `NaN`/`Inf`. Across all `1,200` `dp_enabled == True` runs (`6,078` triggered DP rounds): `max(post_clip_max_l2_norm) = 1.000000000 <= 1.0 + 1e-9`, `t_actual_executed_dp_rounds ∈ [10, 19] <= 20` (`== 10` on all `180` static `ARM_ID 12–14` runs), `0` dual-adjacency ordering violations (`AG <= Balle20 + 1e-6 <= M17 + 1e-6`). **Strict `M5` accounting segregation (`100%`):** `200` Heuristic DP (`ARM_ID 6, 7, 18`: `formal_dp_eps_valid = False`, `formal_cumulative_accounting = None`, `nominal_reference_accounting_not_valid_dp_bound != None`, `base_fl_m0_formal_accounting != None`), `1,000` Formal DP (`formal_dp_eps_valid = True`, `formal_cumulative_accounting != None`, `nominal = None`), `200` Non-DP (`both None`). `conservation_checks_passed == True` (`1400/1400`), `all_zero_fallback_rounds == 0` on all `C1+C2` arms, `n_eval > 0` on all active `E6-S1/S2/S5` runs, internal `mean_r5_r10` & `forgetting_delta` cross-checks `0` mismatches. |
| **4** | **Independent Recomputation of `64 / 64` Primary Holm Tests** | **PASS** | Independently loaded all `1,400` raw `runs/*.json` and recomputed all `64 / 64` tests (`32 W1 + 32 W3`, paired Student-$t$ `df = 9`, exact two-sided Wilcoxon `zero_method="wilcox", method="exact"`, directional step-down Holm). **`0` mismatches** vs. BOTH `stage_b7_paired_stats_holm.csv` AND `stage_b7_master_summary.json` (`0` tier mismatches; max `|diff|`: `mean_diff`/`median_diff`/`treat_mean`/`base_mean` = `5.000e-07`, `p_value` = `4.873e-09`, `p_wilcoxon` = `5.000e-09`, `holm_p` = `4.451e-08` — serialization rounding only). |
| **5** | **Scientific Sanity & Honest Negative-Boundary Verification** | **PASS** | Independently recomputed per-window (`W1` & `W3` strictly separate) arm means across `E6-S0`, `E6-S1`, `E6-S2`, and `E6-S5`. All favorable, adverse (`23/24` `F1_DP_UTIL`), raw-only adverse (`3/3` `W3` $\sigma = 4.0$ `F2_DP_RECOVERY`), Local DP SNR collapse (`MAR = 0.8596–0.8704`), and `client_local_robust` `W1` `X_test` collapse (`0.3666 / 0.2494`) results are mathematically coherent and preserved without overstatement. |
| **6** | **Confirmed Live GPU & Runtime Telemetry** | **PASS** | Confirmed actual `NVIDIA GeForce GTX 1650` CUDA execution (NOT estimates): `gate2_execution.log` (`PRE_LAUNCH_CUDA_OK: NVIDIA GeForce GTX 1650 2.6.0+cu124`, driver `617.42`, start `2026-11-29T18:02:27.763+05:30`, end `2026-11-29T19:54:17.808+05:30`, `6,703.8166s` / `111.73 min`, **`EXIT=0`**); `gate2_gpu_telemetry.csv` (**`224` live 30s `nvidia-smi` samples**, GPU util `%` min/med/max = `3 / 33.0 / 41` [mean `30.4%`], memory util `2 / 14.0 / 29%`, VRAM `1,501 / 2,057 / 2,433 MiB` of `4,096 MiB`, temp `27 / 31.0 / 42 °C`); per-run wall time (`1,400` runs): min `0.28s`, median `3.68s`, max `8.41s`, sum `4,276.9s` (plus `260` base FL models). |
| **7** | **Git Repository Integrity** | **PASS** | `HEAD == origin/main == 524cb814bae3530023d3bc4eb71f522b49330972`, `0` tracked modifications, `0` staged files, `GAP-1`–`GAP-3` & prior `GAP-4` snapshots byte-identical, unrelated untracked paths untouched. |

---

## 2. Independently Verified `64`-Test Holm Tier Matrix (`32 W1 + 32 W3`)

| Family | `m` | `CONFIRMATORY_HOLM_FAVORABLE` | `CONFIRMATORY_HOLM_ADVERSE` | `EXPLORATORY_RAW_ONLY` | `NS` | Audit Cross-Check (`0` Mismatches) |
|---|---:|---:|---:|---:|---:|---|
| **`F1_DP_UTIL_W1`** | `12` | `0` | **`12`** | `0` | `0` | `12/12` confirmed DP utility cost (`-0.0666` to `-0.6412`, all `holm_p <= 0.00181`, Wilcoxon `p = 0.00195`). |
| **`F2_DP_RECOVERY_W1`** | `9` | `0` | `0` | `0` | **`9`** | `9/9` positive point estimates (`+0.0276` to `+0.1853`), `0/9` significant (`holm_p >= 0.4665`). |
| **`F3_DP_FORGET_W1`** | `7` | **`2`** | `0` | `2` *(fav)* | `3` | `2` Holm-favorable (`hcdp_s10` `E6-S2` `-0.2637`, `ldp_c1c2_s10` `E6-S5` `-0.3064`, both `holm_p = 0.0242`); `2` raw-only favorable. |
| **`F4_PREP_SENS_W1`** | `4` | **`2`** | `0` | `0` | `2` | `fixed_domain_log1p` beats `global_non_dp_robust` on `non_dp` (`+0.1876`, `holm_p = 4.0e-8`) & `cdp_s10` (`+0.1638`, `holm_p = 8.49e-4`); `0` adverse. |
| **`F1_DP_UTIL_W3`** | `12` | `0` | **`11`** | `0` | `1` | `11/12` confirmed adverse (`-0.0857` to `-0.4488`, `holm_p <= 0.0482`); only `cdp_s05` `E6-S1` is `NS` (`-0.0171`, `holm_p = 0.0657`). |
| **`F2_DP_RECOVERY_W3`** | `9` | `0` | `0` | **`3` *(adv)*** | `6` | All `3` $\sigma = 4.0$ arms adverse raw-only (`-0.1305` to `-0.2806`, raw $p \le 0.0385$); all `6` $\sigma = 1.0$ `NS`. |
| **`F3_DP_FORGET_W3`** | `7` | `0` | `0` | `0` | **`7`** | `6/7` favorable direction, `0/7` significant at `n = 10`. |
| **`F4_PREP_SENS_W3`** | `4` | **`1`** | `0` | `0` | `3` | `fixed_domain_log1p` beats `global_non_dp_robust` on `non_dp` (`+0.0482`, `holm_p = 0.00381`); `0` adverse. |
| **Grand Total** | **`64`** | **`5`** | **`23`** | **`5`** (`2` fav / `3` adv) | **`31`** | **`64 / 64` independently reproduced (`<= 5.0e-7`)** |

---

## 3. Verified Top-Level Artifact `SHA-256` Digests

| Artifact | Verified Full 64-Hex `SHA-256` Digest |
|---|---|
| `stage_b7_master_summary.json` | `09bc788548c958c3f186831d3ecbbfc024ce7a8c38aa737053922ff54c3a660f` |
| `stage_b7_paired_stats_holm.csv` | `3f33a8f13203cf146ad0ff87f0ad98891c48cec01d9d9d1669f32ec6f2c6f7e9` |
| `pilot_determinism_check/pilot_manifest.json` | `2461882ec0d40d9fb6ee3afb0599275d5e254aeb6ae7e0dfd5319312600b27e5` |
| `stage_b7_exp_gap4_dp_e6.py` | `2e4b5a3efe236df1572248d28c9438f7887d9a25dc78bd02d783c139664b20fd` |
| `test_stage_b7_exp_gap4.py` | `6b65100ad7ee8d2e3a669cc1f7919abcb42a7ac75466ff1db24c8ff65c6dd76a` |
| [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) | `6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287` |
