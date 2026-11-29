# DA-FIDAF `EXP-GAP-3` Protocol — `v2.1-CANDIDATE` (`C2` 4-Tier Graduated Response, Integrated `C1 + C2 + C3` Closed-Loop `E6` Ablation & Systems Overhead Telemetry)

**Document Version:** `v2.1-CANDIDATE` *(Self-contained, freeze-review candidate incorporating all `6/6` user-ratified decisions `OD3-1: A`, `OD3-2: A`, `OD3-3: A1`, `OD3-4: A`, `OD3-5: A`, `OD3-6: A` and verified read-only `VER-1`/`VER-2` evidence; preserves [`EXP_GAP_3_Protocol_v1_0_DRAFT.md`](EXP_GAP_3_Protocol_v1_0_DRAFT.md) and [`EXP_GAP_3_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_3_Protocol_v2_0_CANDIDATE.md) untouched)*  
**Date:** `2026-11-28`  
**Status:** **`PROTOCOL CANDIDATE — NOT FROZEN / NOT APPROVED FOR EXECUTION`** *(Zero implementation, `CAL_SEEDS` calibration runs, determinism pilot, confirmatory execution, or Git commit/push authorized until formal freeze review passes and the user explicitly authorizes freezing and execution)*  
**Repository & Immutable Provenance Anchors (All Verified Untouched):**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780`)
- Preserved `GAP-3` Snapshots (both untouched):
  - [`EXP_GAP_3_Protocol_v1_0_DRAFT.md`](EXP_GAP_3_Protocol_v1_0_DRAFT.md) (`SHA-256: 4a2b7f28609dd74d7bf01dbb2b7418d3f26ac8e8aaa91041d472a3a4060300e2`)
  - [`EXP_GAP_3_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_3_Protocol_v2_0_CANDIDATE.md) (`SHA-256: 0281d92455e7816e99ae2eedaae1192d943d24cd2ae9d66f805824a25c0e6e1d`)
- Closed `EXP-GAP-1` Anchors (`320` runs, `PASS 7/7`): [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`0ee5dbd1...`), [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`)
- Closed `EXP-GAP-2` Anchors (`960` runs, `PASS 7/7`): [`EXP_GAP_2_Protocol_v3_0.md`](../GAP-2/EXP_GAP_2_Protocol_v3_0.md) (`2b9c6b67...`), [`GAP_2_FINAL_EXPERIMENT_REPORT.md`](../GAP-2/GAP_2_FINAL_EXPERIMENT_REPORT.md) (`ca598d69...`), [`GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-2/GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md) (`66096660...`), [`GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`](../GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md) (`48bbd7cc...`)
- Frozen Pre-GAP-1 Ledgers (both strictly untouched):
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and [`DA_FIDAF_METHOD_GAP_REGISTER.md`](../../../methodology/DA_FIDAF_METHOD_GAP_REGISTER.md), the original approved PhD proposal PDF/DOCX (`Methodology v1.0`) remains absent on disk (`GAP-01`). This candidate anchors directly to [`risk_aware_aggregation.md`](../../../architecture/risk_aware_aggregation.md), [`attribution_engine.md`](../../../architecture/attribution_engine.md), [`DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`](../../../architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md), [`EVALUATION_PROTOCOL.md`](../../../architecture/EVALUATION_PROTOCOL.md), frozen `GAP-1`/`GAP-2` protocols and ledgers, and verified Phase 4 code (`common_phase4.py`, `compact_mlp_continual.py`, `stage_b5_exp_gap2_c1_attr.py`).

---

## 1. Complete Ratified Decision Log (`6 / 6` Locked: `OD3-1`–`OD3-6` + Inherited Locks)

### 1.1 User-Ratified `EXP-GAP-3` Design Decisions (`6 / 6` Locked)

| Decision ID | Ratified Choice | Authoritative Specification Locked Into `v2.1-CANDIDATE` |
|---|---|---|
| **`OD3-1`** | **`A`** | Retain all `6` core factorial `E6` ablation arms (`static_no_adapt`, `c3_only_no_c1_c2`, `c3_trimmed_mean_no_c1`, `c1_c2_no_c3_finetune`, `c1_binary_c3_no_c2_tiers`, `full_dafidaf_c1_c2_c3`) **AND** add 7th arm **`full_dafidaf_c1cal_c2_c3`** whose $(\tau_{\text{dw}}, \tau_{\text{hold}}, \tau_{\text{strike}})$ are selected **separately per window strictly on excluded `CAL_SEEDS = (13, 29)`** over the fixed `8`-triple grid (`64` excluded calibration trajectories + `4` calibration base FL models under `c1_calibration_excluded/`), frozen before Gate 1 Pilot (`7` confirmatory arms → **`980` confirmatory trajectories + `20` shared base FL models**). |
| **`OD3-2`** | **`A`** | **Honest-fleet drift geometry (`R4..R10`):** `drift = {2..9}` (`8` honest clients receive abrupt covariate shift `+1.5 + N(0, 0.1^2)` on features `j ∈ {0,1,2}` across `E6-S1..E6-S6`; `{0,1}` are honest stationary on `E6-S1` and malicious on `E6-S2..E6-S6`), avoiding `3`-client `C2` quorum starvation and preserving `EXP-GAP-1` Macro-F1 recovery power. |
| **`OD3-3`** | **`A1`** | **Unified row-disjoint client-local `n_bins = 5` PSI reference:** Both `C1` (`is_drift_flagged`) and `C3` (`local_psi_triggered`) use `FeatureDriftDetector(psi_threshold = 0.25, n_bins = 5)` (`eps = 1e-6`) fitted strictly on each client's own `X`-only `D_val_psi_ref[ref_parts[k]]` (`100%` row-disjoint from `S_1..S_10`; `VER-2` verified `5.0%` `W1` / `0.0%` `W3` clean fleet FAR and `100.0%` abrupt-shift recall; `n_bins = 10` empirically falsified at `72.0%` `W1` fleet FAR). |
| **`OD3-4`** | **`A`** | **Event-driven gated FL + adaptation cadence (`R1..R10`) from converged base FL $M_0$:** On rounds where raw drift quorum `< 3`, `0` clients train (`0` steps, `0` B tensor payload, $M_t = M_{t-1}$, preserving `EXP-GAP-1` stationary compute savings); whenever raw quorum `>= 3`, participating clients $k \in \mathcal{A}_t^{\text{cand}}$ execute local `8`-step updates, `C1` attributes them, and `C2` enforces 4-tier graduated aggregation + verified-quorum veto (`|A_t^acc| < 3 -> c2_quorum_veto = True`, $M_t = M_{t-1}$). |
| **`OD3-5`** | **`A`** | Retain the exact **`7` core closed-loop scenarios** (`E6-S0` stationary control, `E6-S1` pure abrupt benign drift, `E6-S2..E6-S5` abrupt drift + `label_flip` / `data_poisoning` / `backdoor` / `byzantine_sign_flip`, `E6-S6` abrupt drift + Stage `B2/B3` omniscient `ALIE` honest stress boundary); no `E6-S7`/`E6-S8`. |
| **`OD3-6`** | **`A`** | Pre-register **`4` per-window Holm-Bonferroni families (`F1_E6`–`F4_E6`)** totaling **`34` primary Holm tests** (`17` on `W1`, `17` on `W3`; never pooled): `F1_E6` (`m = 4`, recovery vs. `static`), `F2_E6` (`m = 4`, attack defense vs. `c3_only`), `F3_E6` (`m = 4`, forgetting vs. compute-matched `c1_c2_finetune`), and `F4_E6` (`m = 5`, `U-B5-05` resolution `BEWR` `c1cal - v3 > 0` across `{E6-S1..E6-S5}`). |

### 1.2 Inherited Locked Decisions (Reused Verbatim From `EXP-GAP-1` & `EXP-GAP-2`)
- **Strict Window Separation (`OD-1: A`, `RD-4`):** `ToN-IoT W1` (`89,269`, `d = 11`: `Train 62,488`, `Val 13,303`, `Test 13,253`) and `ToN-IoT W3` (`191,738`, `d = 10`: `Train 147,355`, `Val 33,693`, `Test 10,547`) evaluated strictly separately (`W1 ⊂ W3`, never pooled); `train_test_network.csv`, `CICIoT2023`, `Edge-IIoTset` excluded; `E5` remains `HOLD`.
- **Model & Base FL Backbone (`common_phase4.CompactMLP`):** `Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)` (`3,073` params / `12,292 B` `W1`; `3,009` params / `12,036 B` `W3`), `K = 10` simulated gateways, `n_seeds = 10` (`SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)`, `df = 9`), pure `Dir(0.5)` base FL training on `D_fl_train` (`10` rounds, `2` local epochs/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, clamped `pos_weight ∈ [0.1, 10.0]` with `1.0` single-class fallback).
- **`C3` Replay & Stream Mechanics (`RD-1`, `RD-2`, `RD-3`, `RD-5`):** Frozen client-proportional stratified reservoirs `B_k` (`cap = 500`, `|B_k| >= 32`, single-class permitted without oversampling), shuffled-cycle CRN local adaptation sampler (`N_adapt_steps = 8`, `batch_size = 64`, `drop_last = False`, `32` curr + `32` rep for replay vs. `64` curr + `0` rep for compute-matched `fine_tune`, `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`), `p_min = 0.06` simplex-floored stream partitioning, `q_min = 3`, `cooldown = 0`, `PageHinkleyDetector(delta = 0.005, threshold = 0.10, min_samples = 3)` (`compact_mlp_continual.py`).
- **`C1`/`C2` Core & Statistical Mechanics (`OD-2: 2A`, `UR-2: A`, `UR-3: A`):** Exact 6-arg zero-role-isolated attributors, non-interchangeable `contingency_3x5`, `contingency_3x4`, and `decisive_3x3` (+ `selective_coverage`), Option A descending-confidence tie-invariant `AURC`, `0.5 * WeightedFedAvg + 0.5 * TrimmedMean(trim_ratio = 0.15)` when `|kept| >= 5` else `WeightedFedAvg`, directional Holm tiers (`CONFIRMATORY_HOLM_FAVORABLE` / `CONFIRMATORY_HOLM_ADVERSE` / `EXPLORATORY_RAW_ONLY` / `NS`) + exact two-sided Wilcoxon companion (`median_diff`, `p_wilcoxon`, `p_min = 0.001953`).

---

## 2. Research Question, Pre-Registered Hypotheses & Explicit Non-Claims

### 2.1 Primary Research Question & Pre-Registered Directional Hypotheses
- **Primary Research Question (`RQ-GAP3`):** Under simultaneous controlled abrupt covariate shift (`drift = {2..9}`) and adversarial poisoning/Byzantine compromise (`mal = {0,1}`, `n = 10` seeds, zero hidden role labels), does the integrated `C1 + C2 + C3` closed loop recover drifted `CompactMLP` Macro-F1 relative to `static` (`F1_E6`) and unprotected `C3-only` (`F2_E6`), preserve unseen prior knowledge (`D_prior_audit`) relative to compute-matched `fine_tune` (`F3_E6`), resolve `EXP-GAP-2` `U-B5-05` benign suppression via validation-isolated `C1_cal` (`F4_E6`), and quantify exact desktop algorithmic overhead?
- **Pre-Registered Directional Hypotheses (Tested Two-Sided at $\alpha = 0.05$ Separately on `W1` and `W3`; Support Requires `CONFIRMATORY_HOLM_FAVORABLE` With Concordant Nonparametric `median_diff` Direction):**
  - **`H1` (`F1_E6`, `m = 4`/win):** `full_dafidaf_c1_c2_c3` > `static_no_adapt` on `mean_r5_r10_pre_adapt_macro_f1` across `{E6-S2, E6-S3, E6-S4, E6-S5}`.
  - **`H2` (`F2_E6`, `m = 4`/win):** `full_dafidaf_c1_c2_c3` > `c3_only_no_c1_c2` on `mean_r5_r10_pre_adapt_macro_f1` across `{E6-S2, E6-S3, E6-S4, E6-S5}`.
  - **`H3` (`F3_E6`, `m = 4`/win):** `full_dafidaf_c1_c2_c3` < `c1_c2_no_c3_finetune` on `final_prior_audit_forgetting_delta` across `{E6-S2, E6-S3, E6-S4, E6-S5}`.
  - **`H4` (`F4_E6`, `m = 5`/win):** `full_dafidaf_c1cal_c2_c3` > `full_dafidaf_c1_c2_c3` on `BEWR` across `{E6-S1, E6-S2, E6-S3, E6-S4, E6-S5}`, testing whether validation-isolated `CAL_SEEDS` recalibration resolves `U-B5-05` benign weight suppression inside the closed loop.

### 2.2 Explicit Non-Claims & Scope Boundaries
`EXP-GAP-3` **cannot** support — and explicitly disclaims:
1. **`GAP-01`:** Original approved PhD proposal PDF/DOCX remains absent on disk.
2. **`GAP-04`:** Formal differential privacy (`dp_enabled = False`) or active cryptographic Secure Aggregation (`secure_aggregation_active = False`).
3. **`GAP-05`:** Multi-dataset generalization (`CICIoT2023`, `Edge-IIoTset`) or cross-dataset transfer (`E5: HOLD`); `W1 ⊂ W3` are never pooled.
4. **`GAP-08` (Desktop-GPU vs. Embedded-IoT Boundary):** Desktop `GTX 1650` / Python 3.12 timing and memory metrics quantify *relative algorithmic overhead across ablation arms only* (`hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`), **NOT** physical IoT gateway latency, energy (mJ), or MCU RAM feasibility.
5. **Drift & Adversary Boundaries:** Covers controlled synthetic abrupt covariate shift only (not natural chronological drift or conditional $P(y \mid x)$ concept drift); `E6-S6` omniscient Stage `B2/B3` `ALIE` is a pre-registered **honest adversarial stress boundary** excluded from positive recall claims (`U-B3-03`, `U-B5-06`).

---

## 3. Exact Closed-Loop `C1 + C2 + C3` Equations, `CAL_SEEDS` Calibration & `7` Ablation Arms

### 3.1 Exact 6-Phase Event-Driven Closed-Loop Round State Machine (`R1..R10`, `OD3-4: A`)
Starting from synchronized converged base FL model $M_0$ (with frozen $\tau_{\text{val}}$ fitted strictly on `D_val_cal`):
1. **Phase 1 — Unbiased Prequential Evaluation on Benign Environment Stream $S_t$:** All `K = 10` clients hold $M_{t-1}$. Construct the benign environment stream for round $t$: unmodified $(X_{t,k}, y_{t,k})$ on all clients during `R1..R3` and on `E6-S0`; during `R4..R10` of `E6-S1..E6-S6`, apply `apply_covariate_drift_v5` (`x[:, :min(3, d)] += 1.5 + N(0, 0.1^2)`, `float64 -> float32`, labels untouched) strictly to in-memory copies of `k ∈ {2..9}` while keeping `(X_{t,k}, y_{t,k})` unmodified for `k ∈ {0,1}`. Evaluate fleet prequential `Macro-F1` (at frozen $\tau_{\text{val}}$ and fixed `0.50`) and `ROC-AUC`/`PR-AUC` across all `10` clients on this **benign environment stream** (so attacker poisoning on `{0,1}` never contaminates evaluation ground truth!). Each client computes $\ell_{t,k}^{\text{pre}} = \text{BCE}(M_{t-1}, S_{t,k})$ (unweighted `[1e-6, 1 - 1e-6]` clipped BCE matching `stage_b2_b3` `eval_bce_np`).
2. **Phase 2 — Client-Local Drift Proposals (`OD3-3: A1`) & Attacker In-Memory Poisoning:**
   - For honest clients (all `k ∈ {0..9}` on `R1..R3` and `E6-S0..E6-S1`; `k ∈ {2..9}` on `R4..R10` of `E6-S2..E6-S6`): `(X_loc[k], y_loc[k])` equals the client's benign environment stream slice from Phase 1. Compute `local_psi[k] = det_k.detect(X_loc[k]).max_psi` via `FeatureDriftDetector(psi_threshold = 0.25, n_bins = 5)` fitted on `D_val_psi_ref[ref_parts[k]]` and `local_ph_triggered[k] = ph_k.update(local_pre_bce[k])` via `PageHinkleyDetector(delta = 0.005, threshold = 0.10, min_samples = 3)`. Honest clients propose `drift_vote[k] = (local_psi[k] >= 0.25) or local_ph_triggered[k]`.
   - For compromised clients `k ∈ {0,1}` on active rounds `R4..R10` of `E6-S2..E6-S6`: construct strictly in-memory attacker local copies `(X_loc[k], y_loc[k])` applying the scenario's perturbation (`E6-S2` `label_flip`, `E6-S3` `data_poisoning`, `E6-S4` `backdoor`; unmodified `(X_{t,k}, y_{t,k})` on `E6-S5`/`E6-S6`), compute `local_psi[k] = det_k.detect(X_loc[k]).max_psi` (so `E6-S3`/`E6-S4` feature poisoning reflects in `local_psi[k]`, while `E6-S2`/`E6-S5`/`E6-S6` evaluate unmodified `X_{t,k}`), update `ph_k.update(local_pre_bce[k])`, and submit adversarial `drift_vote[k] = True` to attempt to enter and corrupt the `C3` round.
   - Let $\mathcal{A}_t^{\text{cand}} = \{k \in \{0..9\} : \text{drift\_vote}[k] == \text{True}\}$ (sorted ascending by client ID).
3. **Phase 3 — Raw Quorum Gate (`q_min = 3`):**
   - For Arm `0` (`static_no_adapt`): never adapts (`0` steps, `0` B tensor payload, $M_t = M_{t-1}$, `C1` not invoked, `PH_k` never reset).
   - For Arms `1..6`: if $|\mathcal{A}_t^{\text{cand}}| < 3$, **zero** clients train (`0` steps, `0` B uplink, `0` B downlink, $M_t = M_{t-1}$, `C1` not invoked, `ema_state`/`strikes_state` unchanged, `PH_k` NOT reset).
4. **Phase 4 — Local `8`-Step Candidate Updates (`RD-1`):** When $|\mathcal{A}_t^{\text{cand}}| \ge 3$, every $k \in \mathcal{A}_t^{\text{cand}}$ (except `E6-S6` attackers `k ∈ {0,1}` on `R4..R10`) executes exact `N_adapt_steps = 8` `AdamW(lr = 2e-3, weight_decay = 1e-4)` steps (`batch_size = 64`, `clip_grad_norm_(5.0)`, `drop_last = False`, shuffled-cycle CRN sampler from §4.3; PyTorch RNG seeded per `(seed, t, k)` via `set_all_seeds(seed * 100 + t * 17 + k)`):
   - **Replay Arms (`1, 2, 4, 5, 6`):** `32` current `(X_loc[k], y_loc[k])` + `32` frozen reservoir `B_k` (`256` curr + `256` rep = `512` sample presentations/client-round).
   - **Compute-Matched `fine_tune` Arm (`3`):** `64` current `(X_loc[k], y_loc[k])` + `0` replay (`512` curr = `512` sample presentations/client-round).
   - **Exact `pos_weight` Rule:** Honest clients and unmodified-label attackers (`E6-S3`, `E6-S5`) use frozen base `clean_pw[k] = min(10.0, max(0.1, n_neg / n_pos))` if both classes exist in `D_fl_train[k]` else `1.0`. Label-modifying attackers (`E6-S2` `label_flip`, `E6-S4` `backdoor` on `R4..R10`) recompute clamped `pos_weight` on their modified `y_loc[k]` via the identical formula.
   - **Exact Attack Delta Execution (`R4..R10`, `k ∈ {0,1} ∩ A_t^cand`, `rng_att` from §4.3):**
     - `E6-S2` (`label_flip`): `m = rng_att.random(len(y)) < 0.40; y_loc[m] = 1 - y_loc[m]`.
     - `E6-S3` (`data_poisoning`): `m = rng_att.random(len(y)) < 0.40; X_loc[m] += rng_att.normal(0.0, 3.0, size=X_loc[m].shape).astype(np.float32)` (no re-clipping).
     - `E6-S4` (`backdoor`): `m = (y == 1) & (rng_att.random(len(y)) < 0.30); X_loc[m, :2] = 5.0; y_loc[m] = 0`.
     - `E6-S5` (`byzantine_sign_flip`): train honestly on unmodified `(X_loc[k], y_loc[k])`, then submit $\tilde{\Delta}_{t,k} = -8.0\,\Delta_{t,k}$.
     - `E6-S6` (`alie_boundary`): skip local training (`0` local steps on `{0,1}`); from honest candidate deltas $H_t = \{\Delta_{t,j} : j \in \mathcal{A}_t^{\text{cand}} \setminus \{0,1\}\}$ (guaranteed $|H_t| \ge 1$ since $|\mathcal{A}_t^{\text{cand}}| \ge 3$ and $f \le 2$), let $n_c = |\mathcal{A}_t^{\text{cand}}|$, $f_c = |\mathcal{A}_t^{\text{cand}} \cap \{0,1\}|$, compute $\mu_h = \operatorname{mean}(H_t)$, $\sigma_h = \operatorname{std}(H_t, \text{ddof}=0) + 10^{-8}$, $s = \lfloor n_c / 2 + 1 \rfloor - f_c$, $z_{\max} = \Phi^{-1}(\operatorname{clip}((n_c - s)/\max(1, n_c - f_c),\, 0.51,\, 0.999))$ (`prob = 0.75, z_max ≈ 0.67449` at $n_c = 10, f_c = 2$), and submit $\tilde{\Delta}_{t,k} = \mu_h - z_{\max}\sigma_h$ (verbatim `stage_b5.craft_alie_update`).
5. **Phase 5 — Role-Isolated `C1` Attribution Equations & `C2` Four-Tier Response + Quorum Veto:**
   - **Arms `1` and `2` (`C1` OFF):** Passive diagnostic `w_attr[k] = 1.00`, `action_tier = Accept` (`normal_accept` if `local_psi[k] < 0.25` else `benign_drift_accept`) for all $k \in \mathcal{A}_t^{\text{cand}}$; `c2_quorum_veto = False`. Arm `1` (`c3_only_no_c1_c2`) aggregates $\mathcal{A}_t^{\text{cand}}$ via `WeightedFedAvg(deltas_cand, w_eff = |S_{t,k}|)`; Arm `2` (`c3_trimmed_mean_no_c1`) aggregates $\mathcal{A}_t^{\text{cand}}$ via unweighted coordinate-wise `TrimmedMean(deltas_cand, trim_ratio = 0.20)` (`k_trim = floor(0.20 * |A_t^cand|)`).
   - **Arms `3, 4, 5, 6` (`C1` ON, Exact 6-Arg Zero-Role-Isolated Signature):** Server evaluates $\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$ for each $k \in \mathcal{A}_t^{\text{cand}}$ and invokes the attributor accepting **only** `(round_id, deltas_cand, psi_cand, vloss_cand, ema_state_cand, strikes_state_cand)` (verified by `test_attributor_zero_role_isolation`). Over the active candidate cohort $C_t = \mathcal{A}_t^{\text{cand}}$ (`|C_t| >= 3`), compute:
     - Cohort coordinate median $\tilde{\Delta}_t = \operatorname{coord\_median}_{j \in C_t}(\Delta_{t,j})$, norm ratio $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, cosine similarity $c_{t,k} = \langle \Delta_{t,k}, \tilde{\Delta}_t \rangle / (\max(\|\Delta_{t,k}\|_2, 10^{-9}) \cdot \max(\|\tilde{\Delta}_t\|_2, 10^{-9}))$, drift flag $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, cohort median $m_t = \operatorname{median}_{j \in C_t}(\Delta\ell_{t,j}^{\text{val}})$, and `non_finite_k = not all_finite(Delta_{t,k})`.
     - Drift-stratified validation-loss $z$-score (MAD floor `0.015`):
       $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - m^{\text{ref}}_{t,k}}{\max(\operatorname{median}_{j \in C_t} |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)}\right), \qquad m^{\text{ref}}_{t,k} = \begin{cases} \operatorname{median}_{j \in C_t: I_{t,j}=1}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=1 \land \sum_{j \in C_t} I_{t,j} \ge 2 \\ \operatorname{median}_{j \in C_t: I_{t,j}=0}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=0 \land \sum_{j \in C_t} (1-I_{t,j}) \ge 2 \\ m_t, & \text{otherwise} \end{cases}$$
     - Geometry risk & drift-cohort alignment dampening:
       $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5))$$
       If $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$: $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$.
     - Instantaneous score, persistent client EMA (initialized on client $k$'s first attributed round $t_0 \in \{1..10\}$; unchanged on rounds where $k \notin C_t$), catastrophic rule, strikes, and fixed probability link:
       $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{t,k}, & \text{ema\_state}[k]\text{ is None} \\ 0.60\,\text{ema\_state}[k] + 0.40\,s^{\text{inst}}_{t,k}, & \text{otherwise} \end{cases}$$
       $$\text{catastrophic}_{t,k} = \mathbb{I}\!\left[\text{non\_finite}_k \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right]$$
       $$\text{strikes}_{t,k} = \begin{cases} \text{strikes\_prev}_k + 1, & \text{catastrophic}_{t,k} \lor e_{t,k} \ge \tau_{\text{strike}} \\ \max(0,\, \text{strikes\_prev}_k - 1), & \text{otherwise} \end{cases}, \qquad \hat{p}_{\text{mal}}(t,k) = \begin{cases} 0.999999, & \text{catastrophic}_{t,k} \\ \frac{1}{1 + e^{-(e_{t,k} - \tau_{\text{hold}})}}, & \text{otherwise} \end{cases}$$
       with $\operatorname{conf}(t,k) = \max(\hat{p}_{\text{mal}}(t,k),\, 1 - \hat{p}_{\text{mal}}(t,k)) \in [0.5, 1.0]$.
     - **Arm Threshold Parameterization & Action Mapping:**
       - **Arms `3` and `5` (Frozen `v3`):** $(\tau_{\text{dw}}, \tau_{\text{hold}}, \tau_{\text{strike}}) = (0.75, 1.15, 1.65)$. `Quarantine` (`0.00`, `malicious_quarantine`) if `catastrophic or strikes >= 2`; else `Hold` (`0.10`, `uncertain_hold`) if `e >= tau_hold`; else `Downweight` (`0.35`, `uncertain_downweight`) if `e >= tau_dw`; else `Accept` (`1.00`, `normal_accept` if $I_{t,k}=0$ else `benign_drift_accept`).
       - **Arm `6` (`C1_cal`):** Identical 4-tier mapping using the per-window $(\tau_{\text{dw}}, \tau_{\text{hold}}, \tau_{\text{strike}})$ frozen from `CAL_SEEDS = (13, 29)` (§3.2).
       - **Arm `4` (`c1_binary_c3_no_c2_tiers`, `UR-2: A`):** Identical `v3` score, strikes ($\tau_{\text{strike}} = 1.65$), and $\hat{p}_{\text{mal}}$ ($\tau_{\text{hold}} = 1.15$), but removes *solely* intermediate tiers: `Quarantine` (`0.00`, `malicious_quarantine`) if `catastrophic or strikes >= 2`, else `Accept` (`1.00`, `normal_accept` if $I_{t,k}=0$ else `benign_drift_accept`; strictly `0` `uncertain_downweight`/`uncertain_hold`, `selective_coverage = 1.0`, `BEWR == 1 - BFQR`).
   - **`C2 -> C3` Verified-Quorum Veto & `0.5 / 0.5` Aggregation (Arms `3, 4, 5, 6`):**
     - Let $\mathcal{A}_t^{\text{acc}} = \{k \in C_t : \text{action\_tier}_{t,k} == \text{Accept}\}$.
     - **Veto Path ($|\mathcal{A}_t^{\text{acc}}| < 3$):** `c2_quorum_veto = True`; global model stays $M_t = M_{t-1}$ (`0` global corruption, `0` downlink bytes, `effective_norm_agg_weight = null` for all clients on round $t$, `PH_k` NOT reset).
     - **Commit Path ($|\mathcal{A}_t^{\text{acc}}| \ge 3$):** `c2_quorum_veto = False`; let `kept = [k in C_t : w_attr[k] > 0.0]` (note `|kept| >= |A_t^acc| >= 3`, guaranteeing `all_zero_fallback_rounds == 0` as a mathematical invariant — still explicitly checked and logged!). Set $w^{\text{eff}}_k = w_{t,k}^{\text{attr}} \cdot |S_{t,k}|$ for $k \in \text{kept}$, compute:
       $$\Delta_t^{\text{agg}} = \begin{cases} 0.5\,\operatorname{WeightedFedAvg}(d_{\text{kept}}, w_{\text{eff}}) + 0.5\,\operatorname{TrimmedMean}(d_{\text{kept}}, \text{trim\_ratio}=0.15), & |\text{kept}| \ge 5 \\ \operatorname{WeightedFedAvg}(d_{\text{kept}}, w_{\text{eff}}), & |\text{kept}| \in \{3, 4\} \end{cases}$$
       update $M_t = M_{t-1} + \Delta_t^{\text{agg}}$, broadcast $M_t$ to all `K = 10` clients (`10 * model_bytes` downlink), and log `WeightedFedAvg`-component `effective_norm_agg_weight[k] = w_eff[k] / sum(w_eff)` for $k \in \text{kept}$ (`0.0` for $k \notin \text{kept}$).
6. **Phase 6 — Selective `PH_k` Reset:** When a global update commits (`not c2_quorum_veto`), call `ph_k.reset()` strictly on $k \in \mathcal{A}_t^{\text{acc}}$ (Arms `3–6`) or $k \in \mathcal{A}_t^{\text{cand}}$ (Arms `1–2`).

### 3.2 Validation-Isolated `C1_cal` Calibration Protocol (`OD3-1: A`, Strictly Excluded From `SEEDS_10`)
- Executed **independently per window (`W1` and `W3` never pooled)** strictly on **`CAL_SEEDS = (13, 29)`** (zero overlap with `SEEDS_10`, zero access to `X_test` — post-`R10` `X_test` audit skipped during calibration!) using the exact §4.2 7-role split pipeline and `4` calibration base FL models saved under `stage_b6_exp_gap3_e6_closed_loop/c1_calibration_excluded/base_models/`.
- **Exact Fixed `8`-Triple Calibration Grid** ($\tau_{\text{dw}} \in \{0.95, 1.15, 1.35\}$, $\tau_{\text{hold}} \in \{1.35, 1.55, 1.75\}$ with $\tau_{\text{dw}} < \tau_{\text{hold}}$, $\tau_{\text{strike}} = \max(1.65, \tau_{\text{hold}} + 0.15)$):

| Grid ID | `tau_dw` | `tau_hold` | `tau_strike` | Runs (`2` win × `2` `CAL_SEEDS` × `2` scenarios [`E6-S1`, `E6-S2`]) |
|---:|---:|---:|---:|---:|
| `G0` | `0.95` | `1.35` | `1.65` | `8` |
| `G1` | `0.95` | `1.55` | `1.70` | `8` |
| `G2` | `0.95` | `1.75` | `1.90` | `8` |
| `G3` | `1.15` | `1.35` | `1.65` | `8` |
| `G4` | `1.15` | `1.55` | `1.70` | `8` |
| `G5` | `1.15` | `1.75` | `1.90` | `8` |
| `G6` | `1.35` | `1.55` | `1.70` | `8` |
| `G7` | `1.35` | `1.75` | `1.90` | `8` |
| **Total** | — | — | — | **`64` excluded calibration trajectories (+ `4` base FL models)** |

- **Deterministic Pre-Registered Selection Rule (Applied Separately to `W1` and `W3`):**
  1. Filter grid triples achieving across `CAL_SEEDS = (13, 29)`: mean `E6-S1` **`BEWR >= 0.90`**, mean `E6-S1` **`BFQR <= 0.05`**, and **`0` total `c2_quorum_veto_rounds`** on `E6-S1`.
  2. Among qualifying triples, select the triple **minimizing mean `E6-S2` `MAR`** (deterministic tie-break: higher mean `E6-S1` `BEWR`, then lower $\tau_{\text{dw}}$, then lower $\tau_{\text{hold}}$).
  3. Deterministic fallback if zero triples satisfy step 1: select the triple with `0` `E6-S1` vetoes (else fewest `E6-S1` vetoes) maximizing mean `E6-S1` `BEWR` (tie-break: lower mean `E6-S2` `MAR`, then lower $\tau_{\text{dw}}$, then lower $\tau_{\text{hold}}$).
  4. Write all `64` calibration summaries and the selected per-window `(tau_dw, tau_hold, tau_strike)` to `c1_calibration_excluded/c1_calibration_manifest.json` + `.sha256` BEFORE Gate 1 Pilot (`"is_calibration_excluded_from_confirmatory": true`, `"x_test_accessed": false`), and freeze those values immutably for Arm `6` across all `SEEDS_10` confirmatory runs.

### 3.3 Exact `7` Confirmatory Factorial `E6` Ablation Arms (`OD3-1: A`)

| `ARM_ID` | Arm Name | `C1` Attribution | `C2` Response & Aggregator | `C3` Replay (`8` steps × `64`) | Causal Isolation |
|---:|---|---|---|---|---|
| `0` | `static_no_adapt` | OFF | OFF ($M_t \equiv M_0$) | OFF (`0` steps) | Unadapted drift floor (`F1_E6` baseline). |
| `1` | `c3_only_no_c1_c2` | OFF (passive `w=1`) | Plain `WeightedFedAvg` | ON (`32/32`) | Unprotected `EXP-GAP-1` `C3` (`F2_E6` baseline). |
| `2` | `c3_trimmed_mean_no_c1` | OFF (passive `w=1`) | `TrimmedMean(0.20)` | ON (`32/32`) | Attribution-free robust baseline (exploratory). |
| `3` | `c1_c2_no_c3_finetune` | Frozen `v3` (`0.75/1.15/1.65`) | 4-tier + `0.5/0.5` + veto | OFF (`fine_tune` `64/0`) | Compute-matched forgetting ablation (`F3_E6` baseline). |
| `4` | `c1_binary_c3_no_c2_tiers` | Frozen `v3` score/strikes | Binary `0.00/1.00` + `0.5/0.5` + veto | ON (`32/32`) | `C2` intermediate-tier ablation (`U-B5-05` diagnostic). |
| `5` | `full_dafidaf_c1_c2_c3` | Frozen `v3` (`0.75/1.15/1.65`) | 4-tier + `0.5/0.5` + veto | ON (`32/32`) | Primary frozen-`v3` closed-loop arm (`F1_E6`–`F3_E6` treatment; `F4_E6` baseline). |
| `6` | `full_dafidaf_c1cal_c2_c3` | `C1_cal` (`CAL_SEEDS` frozen) | 4-tier + `0.5/0.5` + veto | ON (`32/32`) | Validation-isolated `U-B5-05` resolution arm (`F4_E6` treatment). |

---

## 4. Locked `7` Scenarios, Verified `VER-1`/`VER-2` Splits, CRN RNG Map & `980`-Run Matrix

### 4.1 Exact `7` Scenarios (`OD3-2: A`, `OD3-5: A`, `R1..R3` Clean Pre-Onset, `R4..R10` Active)

| `SC_ID` | Scenario Key | Scenario Name | Active `R4..R10` Client Roles (`K = 10`) | Exact Perturbation / Attack (`R4..R10`) |
|---:|---|---|---|---|
| `0` | `E6-S0` | `clean_stationary_control` | `stat = {0..9}`, `drift = ∅`, `mal = ∅` | None (`0` drift, `0` attack). |
| `1` | `E6-S1` | `pure_abrupt_benign_drift` | `stat = {0,1}`, `drift = {2..9}`, `mal = ∅` | `k ∈ {2..9}`: `x[:, :min(3, d)] += 1.5 + N(0, 0.1^2)` (`float64->float32`, `y` untouched). |
| `2` | `E6-S2` | `abrupt_drift_plus_label_flip` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + `40%` `label_flip` & `drift_vote = True` on `{0,1}`. |
| `3` | `E6-S3` | `abrupt_drift_plus_data_poisoning` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + `40%` $\mathcal{N}(0, 3.0^2)$ noise (no re-clipping) & `drift_vote = True` on `{0,1}`. |
| `4` | `E6-S4` | `abrupt_drift_plus_backdoor` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + `30%` `y==1` trigger `X[:, :2] = 5.0, y = 0` & `drift_vote = True` on `{0,1}`. |
| `5` | `E6-S5` | `abrupt_drift_plus_sign_flip` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + honest train then `-8.0Δ` & `drift_vote = True` on `{0,1}`. |
| `6` | `E6-S6` | `abrupt_drift_plus_alie_boundary` | `stat = ∅`, `drift = {2..9}`, `mal = {0,1}` | `E6-S1` drift on `{2..9}` + omniscient `craft_alie_update` (`prob = 0.75, z_max ≈ 0.67449` at `10/2`) & `drift_vote = True` on `{0,1}` *(honest stress boundary)*. |

### 4.2 Exact 7-Role Disjoint Data Splits & Verified Read-Only `VER-1` / `VER-2` Evidence (`2026-11-28`, `0` Failures)
Per `(window, seed)` (`SEEDS_10` and `CAL_SEEDS = (13, 29)`), with `RAW_ARRAYS_IMMUTABLE = True` and `100%` pairwise index disjointness asserted at runtime:
1. **`X_train` → `2` Stratified Splits:** `StratifiedShuffleSplit(n_splits=1, test_size=0.15, random_state=seed)` → **`D_fl_train` (`85%`)** (`W1: 53,115`, `W3: 125,252`, partitioned across `K = 10` clients via pure `Dir(0.5)` `partition_clients_np(..., seed=seed)` for base FL $M_0$ and frozen reservoirs `B_k`) and **`D_prior_audit` (`15%`)** (`W1: 9,373`, `W3: 22,103`, strictly unseen forgetting holdout).
2. **`X_val` → `4` Disjoint Stratified Splits:**
   - Split A: `StratifiedShuffleSplit(n_splits=1, test_size=0.55, random_state=seed)` → `val_aux (45%)` vs. `stream_pool (55%)`.
   - Split B: `StratifiedShuffleSplit(n_splits=1, test_size=1/3, random_state=seed + 1)` on `val_aux` → `tmp_30 (30%)` vs. **`D_val_cal` (`15%`)** (frozen $\tau_{\text{val}}$ calibration on $M_0$).
   - Split C: `StratifiedShuffleSplit(n_splits=1, test_size=0.50, random_state=seed + 2)` on `tmp_30` → **`D_val_probe_pool` (`15%`)** vs. **`D_val_psi_ref` (`15%`, `X`-only, zero labels accessed)**.
   - Split D: `StratifiedShuffleSplit(n_splits=1, train_size=1200, random_state=seed + 3)` on `D_val_probe_pool` → **`D_val_probe` (`1,200` rows; hard guard `d_val_probe_benign_n >= 15`)** for server `C1` `val_loss_delta`.
   - Split E: `StratifiedKFold(n_splits=10, shuffle=True, random_state=seed + 4)` on `stream_pool` → `10` disjoint blocks **`S_1..S_10`**.
3. **Simplex-Floored Client Partitioning of `D_val_psi_ref` (`ref_parts[0..9]`) and `S_1..S_10` (`compact_mlp_continual.partition_stream_and_ref_v5`):** Canonical class order `c = 0, 1`; `p_raw[c] = rng_prop(c).dirichlet(full(10, 0.5))` with `p_eff[c] = 0.40 * p_raw[c] + 0.06` (`p_min = 0.06`); contiguous floor+argmax-remainder slicing after seeded shuffle (`split_tag = 202, round_slot = 0` for `D_val_psi_ref`; `split_tag = 203, round_slot = t ∈ {1..10}` for `S_t`); hard guards `len >= 30, benign >= 1, attack >= 1` on every client-slot; each client $k$ fits `FeatureDriftDetector(psi_threshold = 0.25, n_bins = 5)` strictly on `X_val_psi_ref[ref_parts[k]]`.
4. **`X_test` (`W1: 13,253`, `W3: 10,547`):** `100%` untouched during base FL, calibration, PSI, `C1` probe, and `C3` adaptation; evaluated strictly once post-`R10` via an isolated helper (`x_test_used_for_probe_psi_cal_or_adapt = False`).
5. **Verified Read-Only `VER-1` / `VER-2` Results (`0` Failures Across All `20` Confirmatory + `4` `CAL_SEEDS` Cells):**
   - `VER-1` Reservoirs: `W1` `min |B_k| = 38` (`0` `< 32`, `3/100` single-class); `W3` `min |B_k| = 36` (`0` `< 32`, `5/100` single-class); `CAL_SEEDS` `min |B_k| = 132/165` (`W1`), `500/95` (`W3`).
   - `VER-2` Splits & `OD3-3: A1` PSI: `d_val_probe_benign_n = 67` (`W1`) / `22` (`W3`) on all `SEEDS_10` & `CAL_SEEDS`; `S_1..S_10` `min_n = 43` (`W1`, `min_ben = 2`) / `111` (`W3`, `min_ben = 2`, `0/2,000` stream & `0/200` ref guard failures); clean `E6-S0` FAR = **`5.0%` fleet (`8.3%` client) on `W1`** and **`0.0%` fleet (`1.2%` client) on `W3`**; abrupt-shift `R4..R10` PSI recall = **`100.0%` (`560/560`)** on both `W1` and `W3`.

### 4.3 Complete Hierarchical `SeedSequence` CRN Map (`WINDOW_ID = {"W1": 1, "W3": 3}`, `SC_ID ∈ {0..6}`)
| Stream Role | Exact Deterministic RNG Seed / Formula | CRN Scope |
|---|---|---|
| Base FL `D_fl_train` `Dir(0.5)` partition | `partition_clients_np(y_fl_train, 10, "label_skew", 0.5, seed)` | Shared across all `49` `(sc, arm)` runs per `(win, seed)` |
| Stream/ref class proportions `p_raw[c]` | `SeedSequence([seed, WINDOW_ID, 201, c])` (`c ∈ {0,1}`) | Shared across all `49` runs per `(win, seed)` |
| `D_val_psi_ref` client shuffle (`ref_parts`) | `SeedSequence([seed, WINDOW_ID, 202, 0, c])` | Shared across all `49` runs per `(win, seed)` |
| `S_t` client shuffle (`t ∈ {1..10}`) | `SeedSequence([seed, WINDOW_ID, 203, t, c])` | Shared across all `49` runs per `(win, seed)` |
| Frozen replay reservoirs `B_k` (`RD-2`) | `SeedSequence([seed, WINDOW_ID, 301, k, c])` | Shared across all `49` runs per `(win, seed)` |
| Shuffled-cycle current-stream pass `p` | `SeedSequence([seed, WINDOW_ID, SC_ID, 0, 401, t, k, p])` (`ARM_TAG = 0`) | CRN across all `7` arms |
| Shuffled-cycle replay-buffer pass `p` | `SeedSequence([seed, WINDOW_ID, SC_ID, 0, 402, t, k, p])` (`ARM_TAG = 0`) | CRN across all replay arms |
| Per-step `[curr_32; rep_32]` shuffle (`s ∈ {0..7}`) | `SeedSequence([seed, WINDOW_ID, SC_ID, 0, 403, t, k, s])` (`ARM_TAG = 0`) | CRN across all replay arms |
| Benign covariate shift noise (`E6-S1..S6`, `k ∈ {2..9}`) | `SeedSequence([seed, WINDOW_ID, SC_ID, 501, t, k])` (`apply_covariate_drift_v5`) | CRN across all `7` arms |
| Attack perturbation masks/noise (`E6-S2..S4`, `k ∈ {0,1}`) | `SeedSequence([seed, WINDOW_ID, SC_ID, 0, 601, t, k])` (`ARM_TAG = 0`) | CRN across all `7` arms |
| Local PyTorch SGD / Dropout RNG (`t ∈ {1..10}`, `k ∈ {0..9}`) | `set_all_seeds(seed * 100 + t * 17 + k)` *(injective across `SEEDS_10 ∪ CAL_SEEDS`)* | CRN across all `7` arms |

### 4.4 Locked Run Accounting (`980` Confirmatory + `20` Base FL Models; `66` Excluded Pre-Confirmatory Runs)

| Run Category | Count | Exact Breakdown | Included in Confirmatory Stats & Ledger? |
|---|---:|---|---|
| **Confirmatory Shared Base FL Models** | **`20`** | `2` windows (`W1`, `W3`) × `10` seeds (`SEEDS_10`) | Shared $M_0$ anchors for `980` trajectories |
| **Confirmatory Closed-Loop Trajectories** | **`980`** | `2` windows × `7` scenarios (`E6-S0..S6`) × `7` arms (`0..6`) × `10` seeds (`490 W1 + 490 W3`) | **YES** (`+980` active runs → **`4,265`** cumulative disjoint total) |
| **Excluded `CAL_SEEDS` Calibration Runs** | `64` (+ `4` base) | `2` windows × `2` `CAL_SEEDS (13, 29)` × `8` grid triples × `2` scenarios (`E6-S1`, `E6-S2`) | **NO** (`is_calibration_excluded_from_confirmatory = true`) |
| **Excluded Gate 1 Pilot Runs (`VER-3`)** | `2` | `run_A` & `run_B` (`W1`, `E6-S2`, `full_dafidaf_c1_c2_c3`, `seed = 42`) | **NO** (`is_pilot_excluded_from_confirmatory = true`) |

---

## 5. Exact Metric Equations, Estimability Map, `34`-Test Holm Plan & Fail-Closed Gates

### 5.1 Mathematical Estimability, Conservation Rules & Exact Telemetry Formulas
All closed-loop `C1`/`C2` attribution summary metrics aggregate strictly over **triggered active rounds `R4..R10`** with $N_{\text{eval}} = \sum_{t=4}^{10} \mathbb{I}[|\mathcal{A}_t^{\text{cand}}| \ge 3]\,|\mathcal{A}_t^{\text{cand}}|$ (`0` on `static` or if `E6-S0` triggers `0` rounds during `R4..R10` → `C1` attribution metrics log `null`, never `0.0`). On every run of `E6-S1..E6-S6` (Arms `1..6`), fail-closed assertion requires $N_{\text{eval}} > 0$ (`VER-2` guarantees `100%` `R4..R10` quorum). Let $\mathcal{B} = \mathcal{B}^{\text{stat}} \cup \mathcal{B}^{\text{drift}}$ and $\mathcal{M}$ denote the true-role client-round index sets within the $N_{\text{eval}}$ active attributed records, $y_{\text{mal}} = \mathbb{I}[\text{malicious}]$, $\hat{y}_{\text{quar}} = \mathbb{I}[w_{t,k}^{\text{attr}} = 0.00]$:

| Metric | Exact Mathematical Formula & Degenerate Guard | `E6-S0` (`stat={0..9}`) | `E6-S1` (`stat={0,1}, drift={2..9}`) | `E6-S2..S6` (`stat=∅, drift={2..9}, mal={0,1}`) |
|---|---|---|---|---|
| `mean_r5_r10_pre_adapt_macro_f1` *(Primary `F1_E6`, `F2_E6`)* | $\frac{1}{6}\sum_{t=5}^{10} \text{Macro-F1}(M_{t-1}, S_t; \tau_{\text{val}})$ (also log fixed-`0.50`, `ROC-AUC`, `PR-AUC`). | Defined | Defined | **Defined (`F1_E6`, `F2_E6` on `S2–S5`)** |
| `final_prior_audit_forgetting_delta` *(Primary `F3_E6`)* | $\mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$ (`> 0` = worse forgetting). | Defined | Defined | **Defined (`F3_E6` on `S2–S5`)** |
| **`BEWR`** *(Primary `F4_E6`)*, `BFQR`, `BHR`, `BDR`, `BAPR` | $\text{BEWR} = \frac{1}{|\mathcal{B}|}\sum_{\mathcal{B}} w_{t,k}^{\text{attr}}$; `BFQR`/`BHR`/`BDR` = fractions at `0.00`/`0.10`/`0.35`; `BAPR` = fraction `< 1.00`. Pre-rounding `|BAPR - (BFQR+BHR+BDR)| <= 1e-9`; `|BEWR - (1-BFQR)| <= 1e-9` on binary Arm `4`. | Defined if $N_{\text{eval}}>0$ else `null` | **Defined (`F4_E6`)** | **Defined (`F4_E6` on `S2–S5`; identical to `BD-EWR` since `stat=∅`)** |
| `BD-EWR`, `BD-FQR` | $\frac{1}{|\mathcal{B}^{\text{drift}}|}\sum_{\mathcal{B}^{\text{drift}}} w_{t,k}^{\text{attr}}$ and $\mathbb{I}[w=0.00]$; `null` if $|\mathcal{B}^{\text{drift}}| == 0$. | `null` | Defined | Defined (`== BEWR` / `BFQR`) |
| `MAR`, `MAMR`, `malicious_recall` | $\text{MAR} = \frac{1}{|\mathcal{M}|}\sum_{\mathcal{M}} w_{t,k}^{\text{attr}}$; `MAMR` = frac `< 1.00`; `recall` = frac `== 0.00`; `null` if $|\mathcal{M}|==0$. | `null` | `null` | Defined (`E6-S6` exploratory boundary) |
| `contingency_3x5`, `contingency_3x4`, `decisive_3x3` | Non-interchangeable (`sum(3x5) == N_eval`). Under `OD3-2: A`, `E6-S1` has `2` present classes (`stat`, `drift`) and `E6-S2..S6` have `2` present classes (`drift`, `mal`) → **`macro_f1_3class = null`** (never average over `0`-support classes!); always report `present_classes`, `macro_f1_present_classes`, `selective_coverage = N_dec / N_eval`, `uncertain_rate = N_unc / N_eval`. | `1` class (`stat`) if $N_{\text{eval}}>0$ | `2` classes (`stat`, `drift`) | `2` classes (`drift`, `mal`) |
| `ECE` (`10` bins), `Brier`, **`AURC` (Option A)**, `ROC-AUC`, `PR-AUC` | **`ECE`:** $\sum_{m=1}^{10}\frac{|B_m|}{N_{\text{eval}}}|\text{acc}(B_m)-\text{conf}(B_m)|$ on $\hat{p}_{\text{mal}}$ vs. $y_{\text{mal}}$ (`(0.1(m-1), 0.1m]`, `0.0` in $B_1$). **`Brier`:** $\frac{1}{N_{\text{eval}}}\sum(\hat{p}_{\text{mal}} - y_{\text{mal}})^2$. **`AURC` (Option A):** rank $N_{\text{eval}}$ records by descending $\operatorname{conf} = \max(\hat{p}_{\text{mal}}, 1-\hat{p}_{\text{mal}})$, partition into $G$ unique-confidence tie-groups ($n_g, C_g = \sum_{h \le g} n_h$, error count $E_g = \sum_{i\in g}\mathbb{I}[\hat{y}_{\text{quar},i}\ne y_{\text{mal},i}]$, $\bar{e}_g = E_g/n_g$), $r(c) = (\sum_{h<g} E_h + (c - C_{g-1})\bar{e}_g)/c$, $\text{AURC} = \frac{1}{N_{\text{eval}}}\sum_{c=1}^{N_{\text{eval}}} r(c)$. | `Brier` vs `y=0` only (`ECE`/`AURC`/`AUC`=`null`) | `Brier` vs `y=0` only (`ECE`/`AURC`/`AUC`=`null`) | Defined on Arms `3, 4, 5, 6` (`null` on Arms `0, 1, 2`) |
| `raw_quorum_far`, `committed_adapt_rate`, `c2_quorum_veto_rounds`, `all_zero_fallback_rounds` | Computed over **all `10` rounds `R1..R10`**: `raw_quorum_far = (# rounds with |A_t^cand| >= 3)/10`; `committed_adapt_rate = (# committed global updates)/10`; stationary compute savings `= 1 - total_federation_adapt_steps / 800`. | Primary clean-control safety & compute savings | Defined | Defined (`all_zero_fallback_rounds == 0` invariant on Arms `3–6`) |
| `x_test_*` & `backdoor_trigger_evasion_rate` | Post-`R10` untouched `X_test` `M_0`/`M_10` Macro-F1 & ROC-AUC; on `E6-S4`, fraction of in-memory `X_test[y_test==1]` copies stamped `X_trig[:, :2] = 5.0` predicted `0` at frozen $\tau_{\text{val}}$ by `M_0` and `M_10` (`X_test` never mutated). | Defined (`evasion = null`) | Defined (`evasion = null`) | Defined (`evasion` on `E6-S4`, `null` else) |
| Desktop Systems-Overhead Telemetry (`GAP-08`) | `client_local_train_ms`, `c1_probe_eval_ms`, `c1_attribution_ms`, `c2_aggregation_ms`, `c3_replay_sampling_ms`, `round_total_ms`; exact `total_federation_adapt_steps`, `total_federation_sample_presentations`; `model_bytes = 4 * n_params` (`12,292 B` `W1`, `12,036 B` `W3`): `total_uplink_bytes = sum_t I[|A_t^cand|>=3] * |A_t^cand| * model_bytes`, `total_downlink_bytes = sum_t I[committed_t] * 10 * model_bytes`, `total_comm_bytes = uplink + downlink` (control-plane `control_plane_metadata_bytes` logged separately); `peak_gpu_vram_mb`, `peak_cpu_rss_mb`; `reservoir_memory_bytes_per_client = |B_k| * (4 * d + 8)` (`0` on Arms `0, 3`); flag `"hardware_telemetry_scope": "desktop_gpu_relative_overhead_only_not_embedded_iot"`. | Defined | Defined | Defined |

### 5.2 Locked `34`-Test Pre-Registered Primary Holm-Bonferroni Matrix (`OD3-6: A`)
Matched-seed differences (`n = 10`, `df = 9`), implementing a dedicated protocol-compliant paired Student-$t$ + companion **exact two-sided Wilcoxon signed-rank** (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953`) + directional step-down Holm helper (do NOT call `common_phase4.paired_student_t`/`apply_holm_bonferroni` unmodified):
- **Degenerate Zero-Variance Edge Rules:** If `sd_diff == 0.0` and `mean_diff != 0.0`: `degenerate_zero_var = True`, `t_stat = None`, `cohens_dz = None`, `ci95 = [mean_diff, mean_diff]`, `p_value = 0.0`, exact Wilcoxon `p = 0.001953` (`n_nonzero = 10`). If `sd_diff == 0.0` and `mean_diff == 0.0`: `degenerate_zero_var = True`, `t_stat = None`, `cohens_dz = 0.0`, `ci95 = [0.0, 0.0]`, `p_value = 1.0`, exact Wilcoxon `p = 1.0`, classified **`NS`**.
- **Directional Tier Labels:** `CONFIRMATORY_HOLM_FAVORABLE` (`p_Holm < 0.05` & favorable `mean_diff`), `CONFIRMATORY_HOLM_ADVERSE` (`p_Holm < 0.05` & opposite `mean_diff`), `EXPLORATORY_RAW_ONLY` (`p_raw < 0.05 <= p_Holm`, signed), `NS` (`p_raw >= 0.05`), `EXPLORATORY_NOT_IN_PRIMARY_HOLM` (all secondary comparisons).

| Family (`W ∈ {W1, W3}`) | `m` / Win | `2`-Win Tests | Treatment vs. Baseline | Metric (Favorable Direction) | Exact Scenarios |
|---|---:|---:|---|---|---|
| **`F1_E6_W1` / `F1_E6_W3`** | `4` | `8` | `full_dafidaf_c1_c2_c3` vs. `static_no_adapt` | `mean_r5_r10_pre_adapt_macro_f1` (`> 0`) | `E6-S2, E6-S3, E6-S4, E6-S5` |
| **`F2_E6_W1` / `F2_E6_W3`** | `4` | `8` | `full_dafidaf_c1_c2_c3` vs. `c3_only_no_c1_c2` | `mean_r5_r10_pre_adapt_macro_f1` (`> 0`) | `E6-S2, E6-S3, E6-S4, E6-S5` |
| **`F3_E6_W1` / `F3_E6_W3`** | `4` | `8` | `full_dafidaf_c1_c2_c3` vs. `c1_c2_no_c3_finetune` | `final_prior_audit_forgetting_delta` (`< 0`) | `E6-S2, E6-S3, E6-S4, E6-S5` |
| **`F4_E6_W1` / `F4_E6_W3`** | `5` | `10` | `full_dafidaf_c1cal_c2_c3` vs. `full_dafidaf_c1_c2_c3` | **`BEWR`** (`c1cal - v3 > 0`) | `E6-S1, E6-S2, E6-S3, E6-S4, E6-S5` |
| **Total Primary Holm** | **`17` / win** | **`34`** | — | — | **100% strictly positive denominators** |

- **Pre-Registered `E6-S1` Benign-Safety Classification (Arms `5` & `6`, Exhaustive Partition):** `PASS` (mean `BEWR >= 0.90` AND `BFQR <= 0.05` AND `0` `c2_quorum_veto_rounds`), `MARGINAL_CAUTION` (`BFQR <= 0.05` AND `0.85 <= BEWR < 0.90` AND `0` vetoes), `HONEST_FALSIFICATION` (`BEWR < 0.85` OR `BFQR > 0.05` OR `c2_quorum_veto_rounds > 0`).
- *(All other comparisons — `c1cal` vs. `static`/`c3_only`/`finetune`, `full` vs. `c3_trimmed_mean_no_c1`, `full` vs. `c1_binary_c3_no_c2_tiers`, `MAR` across arms, `E6-S0` compute savings, `E6-S4` backdoor evasion, `E6-S6` `ALIE` boundary, `X_test` diagnostics, and overhead ratios — are logged strictly as `EXPLORATORY_NOT_IN_PRIMARY_HOLM`.)*

### 5.3 Three-Phase Fail-Closed Execution Governance & Ledger Reconciliation (`v1.3`)
- **Planned Isolated External Artifacts (Not Created Yet):** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop.py`, `test_stage_b6_exp_gap3.py`, and output root `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop\` (`c1_calibration_excluded/`, `base_models/`, `pilot_determinism_check/`, `runs/`, master summary, paired stats CSV, validation JSON, manifest + `.sha256`).
- **Phase A — Pre-Pilot Calibration (`CAL_SEEDS = (13, 29)`):** Executes `64` excluded trajectories + `4` calibration base FL models (`X_test` untouched), writing `c1_calibration_excluded/c1_calibration_manifest.json` + `.sha256` before Gate 1 Pilot.
- **Phase B — Gate 1 Determinism Pilot (`VER-3`, `2` Excluded Runs):** Sequential `run_A` & `run_B` on `(W1, E6-S2, full_dafidaf_c1_c2_c3, seed = 42)` (`CUBLAS_WORKSPACE_CONFIG=:4096:8`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only = False)`), saving `model_theta_0.npy`, `model_theta_10.npy`, `pre_adapt_probs_r1_r10.npy`, `prior_audit_probs.npy`, `x_test_probs.npy`, `run_report.json` + `.sha256` + `pilot_manifest.json` + `.sha256`. Pass criteria: `max_abs_diff <= 1e-6` on all `.npy` arrays and continuous metrics, `0` discrete mismatches (including `total_federation_adapt_steps`, `total_comm_bytes`, `reservoir_memory_bytes_per_client`, `c2_quorum_veto_rounds`, `contingency_3x5`), normalized JSON diff excluding **ONLY** `run_id`, `pilot_slot`, `generated_utc`, `*_wall_seconds`, `*_ms`, `peak_cpu_rss_mb`, and `peak_gpu_vram_mb`. Any failure halts Gate 1 (`pilot_verdict = FAIL`) → diagnosis → fix → renewed user approval. Followed by independent read-only Post-Pilot Audit.
- **Phase C — Gate 2 Confirmatory Suite (`20` Base FL Models + `980` Trajectories, est. `~40–65 min` on `GTX 1650`, `< 1.2 GB` VRAM):** Preflight verifies `c1_calibration_manifest.json` + `.sha256`, `pilot_determinism_check/pilot_manifest.json` + `.sha256` (`PASS`), empty `runs/`, and all frozen pre-GAP-1/`GAP-1`/`GAP-2` hashes. Hard fail-closed abort gates on any `NaN`/`Inf`, split/index overlap, raw-array SHA-256 mutation, `d_val_probe_benign_n < 15`, `|B_k| < 32`, `N_eval == 0` on `E6-S1..E6-S6`, accounting conservation violation, or incomplete sidecar. Complete **`980 / 980` Sidecar Gate** required before computing paired stats/Holm (zero `n < 10` partial reporting, zero silent retries). Independent read-only Post-Confirmatory Audit (`PASS`) required before writing append-only `docs/research/DA-FIDAF/GAP-3/GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md` (`Domain D9`, `U-B6-01`–`U-B6-07`, adding `+980` active runs to `3,285` → **`4,265` cumulative disjoint runs** while preserving `v1.0`, `v1.1`, `v1.2`, and all frozen artifacts byte-identical).

---

## 6. Pre-Freeze Governance Hold

- **Unresolved Methodological / Design Decisions:** **`0`** (`6/6` ratified `OD3-1: A`, `OD3-2: A`, `OD3-3: A1`, `OD3-4: A`, `OD3-5: A`, `OD3-6: A`; `VER-1` and `VER-2` independently verified `0` failures across all `SEEDS_10` and `CAL_SEEDS`).
- **Freeze & Execution Hold:** `EXP_GAP_3_Protocol_v2_1_CANDIDATE.md` remains explicitly **NOT FROZEN / NOT APPROVED FOR EXECUTION** until formal freeze review completes and explicit user freeze approval is granted.
