# DA-FIDAF `EXP-GAP-3` Protocol — `v2.0-CANDIDATE` (`C2` 4-Tier Graduated Response, Integrated `C1 + C2 + C3` Closed-Loop `E6` Ablation & Systems Overhead Telemetry)

**Document Version:** `v2.0-CANDIDATE` *(Pre-ratification candidate incorporating verified read-only `VER-1` / `VER-2` feasibility evidence; preserves [`EXP_GAP_3_Protocol_v1_0_DRAFT.md`](EXP_GAP_3_Protocol_v1_0_DRAFT.md) untouched)*  
**Date:** `2026-11-28`  
**Status:** **`PRE-RATIFICATION PROTOCOL CANDIDATE — NOT RATIFIED / NOT FROZEN / NOT APPROVED FOR EXECUTION`** *(Zero decisions `OD3-1`–`OD3-6` have been silently ratified; zero code, pilots, experiments, or Git commits/pushes are authorized until the user explicitly ratifies `OD3-1`–`OD3-6`, promotes to a locked candidate, and approves freeze/execution)*  
**Repository & Immutable Provenance Anchors (All Verified Untouched):**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780`)
- Preserved `GAP-3` Snapshot: [`EXP_GAP_3_Protocol_v1_0_DRAFT.md`](EXP_GAP_3_Protocol_v1_0_DRAFT.md) (`SHA-256: 4a2b7f28609dd74d7bf01dbb2b7418d3f26ac8e8aaa91041d472a3a4060300e2`)
- Closed `EXP-GAP-1` Anchors (`320` runs, `PASS 7/7`): [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`0ee5dbd1...`), [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`)
- Closed `EXP-GAP-2` Anchors (`960` runs, `PASS 7/7`): [`EXP_GAP_2_Protocol_v3_0.md`](../GAP-2/EXP_GAP_2_Protocol_v3_0.md) (`2b9c6b67...`), [`GAP_2_FINAL_EXPERIMENT_REPORT.md`](../GAP-2/GAP_2_FINAL_EXPERIMENT_REPORT.md) (`ca598d69...`), [`GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-2/GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md) (`66096660...`), [`GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`](../GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md) (`48bbd7cc...`)
- Frozen Pre-GAP-1 Ledgers (Untouched):
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and [`DA_FIDAF_METHOD_GAP_REGISTER.md`](../../../methodology/DA_FIDAF_METHOD_GAP_REGISTER.md), the original PhD proposal PDF/DOCX (`Methodology v1.0`) remains absent on disk (`GAP-01`). This candidate anchors directly to [`risk_aware_aggregation.md`](../../../architecture/risk_aware_aggregation.md), [`attribution_engine.md`](../../../architecture/attribution_engine.md), [`DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`](../../../architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md), [`EVALUATION_PROTOCOL.md`](../../../architecture/EVALUATION_PROTOCOL.md), frozen `GAP-1`/`GAP-2` protocols and ledgers, and verified Phase 4 code (`common_phase4.py`, `compact_mlp_continual.py`, `stage_b5_exp_gap2_c1_attr.py`).

---

## 1. Governance Status: Inherited Locks vs. `6` Open Decisions (`OD3-1` – `OD3-6`, PENDING RATIFICATION)

### 1.1 Inherited Locked Decisions (Reused Verbatim From `EXP-GAP-1` & `EXP-GAP-2`)
- **Window Separation (`OD-1: A`, `RD-4`):** `ToN-IoT W1` (`89,269`, `d = 11`) and `ToN-IoT W3` (`191,738`, `d = 10`) evaluated strictly separately (`W1 ⊂ W3`, never pooled); `train_test_network.csv`, `CICIoT2023`, `Edge-IIoTset` excluded; `E5` remains `HOLD`.
- **Model & Base FL Backbone (`common_phase4.CompactMLP`):** `Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)` (`3,073` params / `12,292 B` `W1`; `3,009` params / `12,036 B` `W3`), `K = 10` simulated gateways, `n_seeds = 10` (`SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)`, `df = 9`), pure `Dir(0.5)` base FL training on `D_fl_train` (`10` rounds, `2` local epochs/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`).
- **`C3` Continual Replay (`RD-1`, `RD-2`, `RD-3`, `RD-5`):** Frozen client-proportional stratified reservoirs `B_k` (`cap = 500`, `|B_k| >= 32`, single-class permitted without oversampling), shuffled-cycle CRN local adaptation sampler (`N_adapt_steps = 8`, `batch_size = 64`, `drop_last = False`, `32` curr + `32` rep for replay vs. `64` curr + `0` rep for compute-matched `fine_tune`, `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`), `p_min = 0.06` stream floor, `q_min = 3`, `cooldown = 0`, `PageHinkley(delta = 0.005, threshold = 0.10, min_samples = 3)`.
- **`C1` / `C2` Attribution & Aggregation (`OD-2: 2A`, `OD-4: A`, `UR-2: A`, `UR-3: A`):** Exact 6-arg zero-role-isolated attributors (`test_attributor_zero_role_isolation`), non-interchangeable `contingency_3x5`, `contingency_3x4`, and `decisive_3x3` (+ `selective_coverage`), Option A descending-confidence tie-invariant `AURC`, `0.5 * WeightedFedAvg + 0.5 * TrimmedMean(trim_ratio = 0.15)` when `|kept| >= 5` else `WeightedFedAvg`, safe fallback $w^{\text{eff}}_k = n_k$ when `|kept| < 3`, directional Holm tiers (`CONFIRMATORY_HOLM_FAVORABLE` / `CONFIRMATORY_HOLM_ADVERSE` / `EXPLORATORY_RAW_ONLY` / `NS`) + exact two-sided Wilcoxon companion.

### 1.2 Open Decisions Explicitly Unratified (`OD3-1` – `OD3-6`: **`PENDING USER RATIFICATION`**)
No option below is locked in `v2.0-CANDIDATE`; each dependent section specifies exact parameterized branches awaiting explicit user selection:

| ID | Status | Topic | Available Options (Recommendation Highlighted; Zero Silent Ratification) | Empirical / Methodological Anchor |
|---|---|---|---|---|
| **`OD3-1`** | **PENDING** | Addressing `EXP-GAP-2` `U-B5-05` (`v3` `S0`/`S1` `BEWR = 0.70–0.84` falsification) | **A (Rec.):** Keep `6` core arms (`840` runs) + add 7th arm `full_dafidaf_c1cal_c2_c3` with `(tau_dw, tau_hold)` fitted strictly on excluded `CAL_SEEDS = (13, 29)` (`980` runs).<br>**B:** Keep strictly `6` core arms (`840` runs; frozen `v3` vs. `c1_binary_c3_no_c2_tiers`).<br>**C:** Replace frozen `v3` in Arm `5` with `C1_cal` (`840` runs). | `U-B5-05` (`4/4` `HONEST_FALSIFICATION`); `VER-1`/`VER-2` verified `CAL_SEEDS = (13, 29)` 100% feasible (`min |B_k| = 95`, `probe_ben = 67/22`, `min_n = 43/111`, `min_ben = 2`). |
| **`OD3-2`** | **PENDING** | Covariate drift cohort geometry (`R4..R10`) | **A (Rec.):** Honest-fleet drift (`drift = {2..9}` across `E6-S1..E6-S6`; `{0,1}` honest stationary on `E6-S1`, malicious on `E6-S2..E6-S6`).<br>**B:** Partial `3`-client drift (`drift = {2,3,4}`, `stat = {5..9}`, `{0,1}` stationary on `E6-S1`, malicious on `E6-S2..E6-S6`). | `VER-2` verified `100.0%` (`560/560` & `210/210`) abrupt-drift PSI recall under both `A` and `B`; `A` matches `EXP-GAP-1` recovery severity while `B` dilutes fleet F1 shift by `3/8`. |
| **`OD3-3`** | **PENDING** | Unified row-disjoint `D_val_psi_ref` bin count & scope | **A1 (Rec. — Client-Local `n_bins = 5`):** `FeatureDriftDetector(psi_threshold=0.25, n_bins=5)` on `D_val_psi_ref[ref_parts[k]]` (`W1` fleet FAR **`5.0%`**, `W3` **`0.0%`**; direct `EXP-GAP-1` parity).<br>**A2 (Global `n_bins = 5`):** `FeatureDriftDetector(n_bins=5)` on global `D_val_psi_ref` (`W1` fleet FAR **`3.0%`**, `W3` **`0.0%`**; lowest noise, still 100% row-disjoint).<br>**B (`n_bins = 10` — EMPIRICALLY FALSIFIED BY `VER-2`):** `W1` fleet FAR **`72.0%`** (local) / **`48.0%`** (global) — **not viable** on `min_n = 43` slices. | Live `VER-2` (§4.2) proved `n_bins = 10` fails catastrophically on `W1` (`48%–72%` clean fleet FAR), whereas `n_bins = 5` passes cleanly (`3%–5%` `W1`, `0%` `W3`, `100%` recall). |
| **`OD3-4`** | **PENDING** | Closed-loop round cadence (`R1..R10`) | **A (Rec.):** Event-driven gated FL + adaptation from base FL $M_0$ (`0` steps when raw quorum `< 3`; `C1+C2+C3` run whenever quorum `>= 3`, with `C2` veto if `< 3` `Accept` remain).<br>**B:** Continuous per-round FL (`10` clients train every round `R1..R10`, `C1+C2` run every round, `C3` switches `64/0 -> 32/32` on verified quorum `>= 3`). | `A` preserves `EXP-GAP-1` `98%–100%` stationary compute savings (`F3` continuity); `B` evaluates `C1` on all `70` active client-rounds of `E6-S0` at the cost of stationary compute savings. |
| **`OD3-5`** | **PENDING** | Temporal drift dynamics in scenario roster | **A (Rec.):** Exact `7` core scenarios (`E6-S0` stationary, `E6-S1` pure abrupt drift, `E6-S2..S5` abrupt drift + `label_flip`/`data_poisoning`/`backdoor`/`sign_flip`, `E6-S6` abrupt drift + `ALIE` boundary).<br>**B:** Add `E6-S7` `gradual_drift_plus_label_flip` and/or `E6-S8` `recurring_drift_plus_sign_flip` (`+120–280` runs). | Core `7` scenarios keep compute `~30–60 min` while covering stationary control, pure drift, all `4` non-omniscient attacks, and `ALIE` boundary. |
| **`OD3-6`** | **PENDING** | Primary Holm-Bonferroni family scope (`F4_E6`) | **A (Rec.):** `F1_E6`–`F3_E6` (`24` tests) + `F4_E6` (`m = 5`/win on `BEWR` `c1cal - v3 > 0`, `34` tests total) if `OD3-1 = A`, else `24` tests (`F1_E6`–`F3_E6`).<br>**B:** Strictly `F1_E6`–`F3_E6` (`24` primary Holm tests) with all `BEWR`/`MAR` comparisons exploratory. | Keeps `F1_E6`–`F3_E6` sharply focused on closed-loop recovery, attack defense, and forgetting; promotes `U-B5-05` `BEWR` resolution to `F4_E6` only when `C1_cal` is ratified. |

---

## 2. Explicit Scope, Non-Claims & `C1 + C2 + C3` Mathematical Specification

### 2.1 Explicit Non-Claims & Mandatory Disclosures
`EXP-GAP-3` **cannot** support — and explicitly disclaims:
1. **`GAP-01`:** Original approved PhD proposal PDF/DOCX remains absent on disk.
2. **`GAP-04`:** Formal differential privacy (`dp_enabled = False`) or active cryptographic Secure Aggregation (`secure_aggregation_active = False`).
3. **`GAP-05`:** Multi-dataset generalization (`CICIoT2023`, `Edge-IIoTset`) or cross-dataset transfer (`E5: HOLD`); `W1 ⊂ W3` are never pooled.
4. **`GAP-08` (Desktop-GPU vs. Embedded-IoT Boundary):** Desktop `GTX 1650` / Python 3.12 timing and memory metrics quantify *relative algorithmic overhead across ablation arms only* (`hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`), **NOT** physical IoT gateway latency, energy (mJ), or MCU RAM limits.
5. **Drift & Adversary Boundaries:** Controlled synthetic covariate shift only (not natural chronological or conditional $P(y \mid x)$ concept drift); `E6-S6` omniscient `ALIE` (`Stage B2/B3` `prob = 0.75, z_max ≈ 0.67449`) is an **honest adversarial stress boundary** excluded from positive recall claims (`U-B3-03`, `U-B5-06`).

### 2.2 Complete Closed-Loop `C1 -> C2 -> C3` Equations & Verification Contract
1. **Shared Leak-Free `C1` Attributor Contract (Exact 6-Arg Signature Across All Arms):**
   - Signature: `(round_id, deltas, client_psi, client_vloss_delta, ema_state, strikes_state)` — verified by `test_attributor_zero_role_isolation` (zero `true_role`, `attackers`, `benign_drift`, or `scenario` arguments).
   - Signals: $\tilde{\Delta}_t = \operatorname{coord\_median}_k(\Delta_{t,k})$ (over finite updates), $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, $c_{t,k} = \langle \Delta_{t,k}, \tilde{\Delta}_t \rangle / (\max(\|\Delta_{t,k}\|_2, 10^{-9}) \cdot \max(\|\tilde{\Delta}_t\|_2, 10^{-9}))$, $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, $\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$.
   - Exact `v3` equations (`EXP-GAP-2` `v3.0` §3.3 verbatim): drift-stratified median $m^{\text{ref}}_{t,k}$, MAD floor `0.015`, $v_{t,k}$, $g_{t,k}$, drift-cohort alignment dampening (`0.25`/`0.40` when $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$), $s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5, v_{t,k})$, EMA `0.60/0.40` (initialized $e_{t_0,k} = s^{\text{inst}}_{t_0,k}$ on first active attribution round $t_0$), $\text{catastrophic}_{t,k} = \text{non\_finite}_k \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)$, strikes `+1` if `catastrophic or e >= tau_strike` else `max(0, strikes - 1)`, and fixed link $\hat{p}_{\text{mal}}(t,k) = 0.999999$ if `catastrophic` else $\sigma(e_{t,k} - \tau_{\text{hold}})$ (with frozen `v3`: $\tau_{\text{dw}} = 0.75, \tau_{\text{hold}} = 1.15, \tau_{\text{strike}} = 1.65$).
2. **Validation-Isolated `C1_cal` Threshold Calibration Protocol (Active ONLY if `OD3-1 ∈ {A, C}`):**
   - Strictly isolated on **`CAL_SEEDS = (13, 29)`** (excluded from `SEEDS_10` confirmatory runs and stats) over `E6-S0`, `E6-S1`, `E6-S2` (`X_test` `100%` untouched).
   - Fixed grid: $\tau_{\text{dw}} \in \{0.95, 1.15, 1.35\}$, $\tau_{\text{hold}} \in \{1.35, 1.55, 1.75\}$ with $\tau_{\text{dw}} < \tau_{\text{hold}}$, $\tau_{\text{strike}} = \max(1.65, \tau_{\text{hold}} + 0.15)$ (`8` grid pairs).
   - Selection rule: choose the lowest $(\tau_{\text{dw}}, \tau_{\text{hold}})$ achieving mean `BEWR >= 0.90` AND `BFQR <= 0.05` on `CAL_SEEDS` `E6-S0` & `E6-S1` while minimizing `MAR` on `CAL_SEEDS` `E6-S2` (tie-break: higher `E6-S1` `BEWR`, then lower $\tau_{\text{dw}}$; fallback if none meets `0.90`: highest mean `E6-S0`/`E6-S1` `BEWR`). Selected tuple logged in `c1_calibration_manifest.json` + `.sha256` BEFORE Gate 1 Pilot and frozen across all `SEEDS_10`.
3. **`C2` Four-Tier Graduated Response, `0.5 / 0.5` Aggregator & `C2 -> C3` Verified-Quorum Veto:**
   - Action tiers: `Accept` (`w = 1.00`, eligible for verified `C3` quorum vote & `PH_k` reset), `Downweight` (`w = 0.35`, attenuated, blocked from `C3` vote/reset), `Hold` (`w = 0.10`, attenuated, blocked from `C3` vote/reset), `Quarantine` (`w = 0.00`, excluded from aggregation & `C3` vote/reset).
   - Let $\mathcal{A}_t^{\text{acc}} = \{k \in \mathcal{A}_t^{\text{cand}} : \text{action\_tier}_{t,k} == \text{Accept}\}$. If $|\mathcal{A}_t^{\text{acc}}| < q_{\min}$ (`3`), `C2` sets `c2_quorum_veto = True`, vetoes the global model update ($M_t = M_{t-1}$), and skips `PH_k` reset. Otherwise (`|A_t^acc| >= 3`), `C2` aggregates over `kept = [k for k in A_t^cand if w_attr[k] > 0]` with $w^{\text{eff}}_k = w_{t,k}^{\text{attr}} \cdot |S_{t,k}|$ via `0.5 * WeightedFedAvg(d_eff, w_eff) + 0.5 * TrimmedMean(d_eff, trim_ratio = 0.15)` when `|kept| >= 5` else `WeightedFedAvg(d_eff, w_eff)`, updates $M_t = M_{t-1} + \Delta_t^{\text{agg}}$, and calls `ph_k.reset()` strictly on $k \in \mathcal{A}_t^{\text{acc}}$.
   - Safe fallback rule (relevant if `OD3-4 = B` continuous FL triggers `|kept| < 3` on non-vetoed routine rounds): `fallback_triggered = True`, `kept = [0..9]`, $w^{\text{eff}}_k = |S_{t,k}|$, pre-fallback $w^{\text{attr}}$ preserved in attribution metrics.
4. **Exact Factorial `E6` Ablation Arms (`6` Core Arms + Optional Arm `6` per `OD3-1`):**
   - `0`: `static_no_adapt` (`C1=OFF, C2=OFF, C3=OFF`)
   - `1`: `c3_only_no_c1_c2` (`C1=OFF, C2=WeightedFedAvg, C3=ON 32/32`)
   - `2`: `c3_trimmed_mean_no_c1` (`C1=OFF, C2=TrimmedMean(0.20), C3=ON 32/32`)
   - `3`: `c1_c2_no_c3_finetune` (`C1=v3, C2=4-tier+0.5/0.5+veto, C3=OFF fine_tune 64/0 compute-matched`)
   - `4`: `c1_binary_c3_no_c2_tiers` (`C1=v3 score/strikes, C2=binary 0.00/1.00+0.5/0.5+veto, C3=ON 32/32`)
   - `5`: `full_dafidaf_c1_c2_c3` (`C1=v3, C2=4-tier+0.5/0.5+veto, C3=ON 32/32`)
   - `6` *(if `OD3-1 = A`; replaces Arm `5` if `OD3-1 = C`)*: `full_dafidaf_c1cal_c2_c3` (`C1=C1_cal, C2=4-tier+0.5/0.5+veto, C3=ON 32/32`)

---

## 3. Scenarios, Disjoint 4-Way `X_val` Partitioning & Complete RNG/CRN Map

### 3.1 Core Scenario Roster (`E6-S0`–`E6-S6`; `T = 10`, `onset_round = 4`, Active `R4..R10`)
- **`E6-S0` (`clean_stationary_control`):** `0` drift, `0` attackers.
- **`E6-S1` (`pure_abrupt_benign_drift`):** Abrupt covariate shift `x[:, :3] += 1.5 + N(0, 0.1^2)` on drifted cohort (`{2..9}` if `OD3-2 = A`, `{2,3,4}` if `OD3-2 = B`), `0` attackers.
- **`E6-S2` (`abrupt_drift_plus_label_flip`):** `E6-S1` drift + `40%` `label_flip` on `{0,1}` (+ spoofed `drift_vote = True`).
- **`E6-S3` (`abrupt_drift_plus_data_poisoning`):** `E6-S1` drift + `40%` $\mathcal{N}(0, 3.0^2)$ `data_poisoning` on `{0,1}` (no re-clipping).
- **`E6-S4` (`abrupt_drift_plus_backdoor`):** `E6-S1` drift + `30%` `y==1` `backdoor` (`X[:, :2] = 5.0, y = 0`) on `{0,1}`.
- **`E6-S5` (`abrupt_drift_plus_sign_flip`):** `E6-S1` drift + `-8.0Δ` `byzantine_sign_flip` on `{0,1}`.
- **`E6-S6` (`abrupt_drift_plus_alie_boundary`):** `E6-S1` drift + omniscient Stage `B2/B3` `ALIE` (`prob = 0.75, z_max ≈ 0.67449`) on `{0,1}` *(pre-registered honest stress boundary)*.
- *(Optional `E6-S7`/`E6-S8` gradual/recurring mixed scenarios per `OD3-5`.)*

### 3.2 Complete Hierarchical `SeedSequence` CRN Map
1. `X_train` `85/15` split (`seed`), `D_fl_train` `Dir(0.5)` partition (`seed`), reservoirs `B_k` (`[seed, WINDOW_ID, 301, k, c]`), `4`-way `X_val` split (`seed`, `seed+1`, `seed+2`, `seed+3`, `seed+4`), `D_val_psi_ref`/`S_1..S_10` simplex-floored partitioning (`[seed, WINDOW_ID, 201/202/203, ...]`), and shared base FL model $M_0$ (`set_all_seeds(seed)`) constructed once per `(window, seed)` and shared across all `(scenario, arm)` runs.
2. Covariate drift noise (`j ∈ {0,1,2}`): `[seed, WINDOW_ID, SC_ID, 501, t, k]` (`float64 -> float32`).
3. Poisoning masks (`E6-S2`, `E6-S3`, `E6-S4`): `[seed, WINDOW_ID, SC_ID, 0, 502, t, k]` (`ARM_TAG = 0` enforces CRN bit-identical masks across arms).
4. Local `C3` shuffled-cycle sampler (`RD-1`): current pass `[seed, WINDOW_ID, SC_ID, 0, 401, t, k, p]`, replay pass `[..., 402, t, k, p]`, mini-batch shuffle `[..., 403, t, k, s]`.

---

## 4. Independently Verified Read-Only `VER-1` & `VER-2` Feasibility Evidence

Executed read-only on `2026-11-28` (`0` model training, `0` writes, raw `X_train`/`X_val`/`X_test` SHA-256 invariance = `True`) across all `20` confirmatory `(W1/W3 × SEEDS_10)` cells PLUS all `4` calibration `(W1/W3 × CAL_SEEDS = (13, 29))` cells:

### 4.1 `VER-1`: Reservoir Feasibility (`200` Confirmatory + `40` Calibration Reservoirs)

| Metric (`cap = 500`, guard `\|B_k\| >= 32`) | `ToN-IoT W1` (`SEEDS_10`) | `ToN-IoT W3` (`SEEDS_10`) | `CAL_SEEDS = (13, 29)` (`W1` / `W3`) |
|---|---:|---:|---:|
| `2×` Deterministic & Disjoint from `D_prior_audit` | `10 / 10` (`True`) | `10 / 10` (`True`) | `2/2` / `2/2` (`True`) |
| `min / max` Reservoir Size `\|B_k\|` | **`38`** / `500` | **`36`** / `500` | `132, 165` / `500, 95` |
| Guard Failures (`\|B_k\| < 32`) | **`0 / 100`** | **`0 / 100`** | **`0 / 20`** / **`0 / 20`** |
| Single-Class Reservoirs (`RD-3` permitted) | `3 / 100` | `5 / 100` | Verified feasible |
| `min1_benign_floor` / `below_cap` | `4 / 100` / `7 / 100` | `11 / 100` / `6 / 100` | — |

### 4.2 `VER-2`: 4-Way Disjoint `X_val` Split & Empirical `OD3-3` (`n_bins = 5` vs. `10`) Comparison

| Metric (`15% cal / 15% probe->1200 / 15% psi_ref / 55% S_1..S_10`) | `ToN-IoT W1` (`SEEDS_10`) | `ToN-IoT W3` (`SEEDS_10`) | `CAL_SEEDS = (13, 29)` (`W1` / `W3`) |
|---|---:|---:|---:|
| `2×` Deterministic & Pairwise Disjoint (`7` roles) | `10 / 10` (`True`) | `10 / 10` (`True`) | `2/2` / `2/2` (`True`) |
| `d_val_probe_benign_n` (`guard >= 15`) | **`67`** (`min = max`) | **`22`** (`min = max`) | `67, 67` / `22, 22` |
| `D_val_cal` min benign rows | `112` | `94` | Verified |
| `D_val_psi_ref` per-client `min (total / ben / atk)` | `120 / 6 / 112` | `302 / 5 / 297` | Verified |
| `S_1..S_10` per-client `min (total / ben / atk)` (`2,000` c-r) | **`43 / 2 / 41`** | **`111 / 2 / 109`** | `43, 44 (ben>=2)` / `111, 111 (ben>=2)` |
| Stream Guard Failures (`n < 30` or missing class) | **`0 / 1,000`** | **`0 / 1,000`** | **`0 / 200`** / **`0 / 200`** |
| **Clean FAR — Local `n_bins = 5` (`OD3-3: A1`)** | `8.3%` client / **`5.0%` fleet** | `1.2%` client / **`0.0%` fleet** | — |
| **Clean FAR — Global `n_bins = 5` (`OD3-3: A2`)** | `4.7%` client / **`3.0%` fleet** | `0.6%` client / **`0.0%` fleet** | — |
| **Clean FAR — Local `n_bins = 10` (`OD3-3: B`, FALSIFIED)** | `31.4%` client / **`72.0%` fleet** | `2.4%` client / `0.0%` fleet | — |
| **Clean FAR — Global `n_bins = 10` (FALSIFIED)** | `24.6%` client / **`48.0%` fleet** | `1.8%` client / `0.0%` fleet | — |
| **Abrupt Drift Recall (`R4..R10`, `560/560` `8`-client & `210/210` `3`-client)** | **`100.0%`** (all 4 configs) | **`100.0%`** (all 4 configs) | — |

> **Key `VER-2` Finding:** On `W1`'s `min_n = 43` per-client stream slices, `n_bins = 10` (`OD3-3: B`) suffers catastrophic finite-sample clean fleet quorum FAR (**`72.0%`** local / **`48.0%`** global) and is empirically non-viable, whereas `n_bins = 5` achieves **`5.0%`** (local `A1`) or **`3.0%`** (global `A2`) `W1` fleet FAR, **`0.0%`** `W3` fleet FAR, and **`100.0%`** abrupt-shift recall across all `10` seeds.

---

## 5. Metrics, Systems-Overhead Telemetry, Statistical Plan & Execution Governance

- **Integrated Metric & Telemetry Schema:** Combines `EXP-GAP-1` (`mean_r5_r10_pre_adapt_macro_f1`, `final_prior_audit_forgetting_delta`, `x_test_m0/m10`, `fleet_quorum_far`, `backdoor_trigger_evasion_rate`), `EXP-GAP-2` (`contingency_3x5`, `contingency_3x4`, `decisive_3x3`, `BEWR`, `BD-EWR`, `BFQR`, `BHR`, `BDR`, `BAPR`, `MAR`, `MAMR`, `ECE`, `Brier`, Option A `AURC`, `WeightedFedAvg`-component `normalized_agg_weight_share_by_role`, `c2_quorum_veto_rounds`, `all_zero_fallback_rounds`), and `E6` desktop relative overhead (`client_local_train_ms`, `c1_probe_eval_ms`, `c1_attribution_ms`, `c2_aggregation_ms`, `c3_replay_sampling_ms`, `round_total_ms`, `total_federation_adapt_steps`, `total_federation_sample_presentations`, `total_uplink_bytes`, `total_downlink_bytes`, `total_comm_bytes`, `peak_gpu_vram_mb`, `peak_cpu_rss_mb`, `reservoir_memory_bytes_per_client`, plus `"hardware_telemetry_scope": "desktop_gpu_relative_overhead_only_not_embedded_iot"`).
- **Run Matrix & Primary Holm Families (Parameterized on `OD3-1`, `OD3-5`, `OD3-6`):**
  - **`OD3-1 = B/C`, `OD3-5 = A`:** `20` base FL models + `840` trajectories (`6` arms × `7` scenarios × `2` windows × `10` seeds; `24` primary Holm tests `F1_E6`–`F3_E6`).
  - **`OD3-1 = A`, `OD3-5 = A`, `OD3-6 = A`:** `20` base FL models + `980` trajectories (`7` arms × `7` scenarios × `2` windows × `10` seeds; `34` primary Holm tests `F1_E6`–`F4_E6`, with `F4_E6` testing `BEWR` `c1cal - v3 > 0` across `{E6-S1..E6-S5}`; `CAL_SEEDS = (13, 29)` calibration runs strictly excluded).
- **Two-Gate Fail-Closed Governance & Append-Only Ledger (`v1.3`):**
  - **Gate 1 Pilot (`VER-3`, `2` excluded runs):** `ToN-IoT W1`, `E6-S2`, `full_dafidaf_c1_c2_c3`, `seed = 42`; `max_abs_diff <= 1e-6`, `0` discrete mismatches (including `total_federation_adapt_steps`, `total_comm_bytes`, `reservoir_memory_bytes_per_client`, `c2_quorum_veto_rounds`), normalized JSON diff excluding ONLY `run_id`, `pilot_slot`, `generated_utc`, `*_wall_seconds`/`*_ms`, and `peak_cpu_rss_mb`/`peak_gpu_vram_mb`; independent Post-Pilot Audit required before Gate 2.
  - **Gate 2 Confirmatory Suite:** Preflight verifies `pilot_determinism_check/pilot_manifest.json` + `.sha256` (`PASS`), `c1_calibration_manifest.json` + `.sha256` (if `OD3-1 ∈ {A, C}`), empty `runs/`, and all frozen pre-GAP-1/`GAP-1`/`GAP-2` hashes; complete `N/N` Sidecar Gate before computing paired Student-$t$ / exact Wilcoxon / directional Holm; independent Post-Confirmatory Audit required before writing append-only `GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md` (`Domain D9`, `U-B6-01`–`U-B6-07`, `3,285 + N_GAP3` cumulative disjoint runs).
- **Pre-Freeze Hold:** `EXP_GAP_3_Protocol_v2_0_CANDIDATE.md` remains **NOT RATIFIED / NOT FROZEN / NOT APPROVED FOR EXECUTION** until the user explicitly decides `OD3-1`–`OD3-6`.
