# DA-FIDAF `EXP-GAP-2` Protocol — `v2.0-CANDIDATE` (`C1` Drift-vs-Attack Attribution Fidelity, Complete `v3` Telemetry & Closed-Loop Interface)

**Document Version:** `v2.0-CANDIDATE` *(Supersedes [`EXP_GAP_2_Protocol_v1_0_DRAFT.md`](EXP_GAP_2_Protocol_v1_0_DRAFT.md) for review; `v1.0-DRAFT` preserved untouched as an immutable draft snapshot)*  
**Date:** `2026-11-28`  
**Status:** **`PROTOCOL CANDIDATE — NOT FROZEN / NOT APPROVED FOR EXECUTION`** *(Implementation, determinism pilot, confirmatory suite, and Git commit/push remain blocked pending resolution of `UR-1`–`UR-4` and explicit user authorization)*  
**Repository & Frozen Evidence Provenance:**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780`)
- Preserved `v1.0` draft snapshot (immutable): [`EXP_GAP_2_Protocol_v1_0_DRAFT.md`](EXP_GAP_2_Protocol_v1_0_DRAFT.md) (`SHA-256: f82b5e6b2704768e9e106b877432ee1b04a9d7a30a6e70357dbd730b5aa92913`)
- Closed `EXP-GAP-1` anchors (all untouched): [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`0ee5dbd1...`), [`GAP_1_FINAL_EXPERIMENT_REPORT.md`](../GAP-1/GAP_1_FINAL_EXPERIMENT_REPORT.md) (`5ecd6123...`), [`GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-1/GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md) (`625b0489...`), [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`)
- Frozen Pre-GAP-1 Ledgers (both strictly untouched):
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and `I:\Projects\da-fidaf-runs\METHODOLOGY_SCOPE_AND_INTEGRITY_REVIEW.md` §B.1, the original PhD proposal PDF/DOCX (`Methodology v1.0`) is not located on disk. This candidate anchors directly to on-disk specifications (`docs/architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`, `attribution_engine.md`, `risk_aware_aggregation.md`, `EVALUATION_PROTOCOL.md`, `docs/methodology/DA_FIDAF_METHOD_GAP_REGISTER.md`), implemented code (`src/dafidaf/attribution/engine.py`, `src/dafidaf/evaluation/metrics.py`, `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` `f673a143...`), and `B3_Holm_Evidence_Audit.md`.

---

## 1. Ratified User Decision Log (`OD-1` – `OD-7`)

All seven design choices from `v1.0-DRAFT` §11 were explicitly ratified by the user and incorporated into `v2.0-CANDIDATE`:

| Decision ID | Ratified Choice | Operational Specification Locked Into `v2.0-CANDIDATE` |
|---|---|---|
| **`OD-1`** | **`A`** | Evaluate **`ToN-IoT W1`** (`89,269`) and **`ToN-IoT W3`** (`191,738`) strictly separately (`W1 ⊂ W3`, never pooled; do not add `train_test_network.csv`). |
| **`OD-2`** | **`2A`** | Dual reporting: exact **`3×5` / `3×4` true-role × predicted-state contingency matrices** + selective-prediction P/R/F1/`coverage`/`uncertain_rate` + **collapsed decisive `3×3` matrix** over `{benign_stationary, benign_drift, malicious}` vs. `{normal_accept, benign_drift_accept, malicious_quarantine}`. **No synthetic `"uncertain"` ground-truth cohort.** |
| **`OD-3`** | **`A`** | Stage `B3`-comparable **`+1.25` covariate drift** on the first `min(4, d)` features (`0, 1, 2, 3`; labels untouched) + strictly disjoint **`D_val_probe` / `D_val_cal`** split from `X_val` (`X_test` `100%` untouched) with runtime disjointness assertions. |
| **`OD-4`** | **`A`** | Freeze Stage `B3`'s exact `v3` thresholds (`Downweight >= 0.75`, `Hold >= 1.15`, `strike >= 1.65`, `Quarantine: catastrophic or strikes >= 2`, `ema = 0.60/0.40`) and fixed monotonic calibration link $\hat{p}_{\text{mal}} = \sigma(e_{t,k} - 1.15)$ — **zero confirmatory parameter tuning**. |
| **`OD-5`** | **`A`** | Retain exact **`8` scenarios (`S0–S7`)**: `S0` clean stationary control, `S1` pure benign drift control, `S2` pure `label_flip`, `S3–S6` mixed drift + `label_flip` / `data_poisoning` / `backdoor` / `byzantine_sign_flip`, and `S7` omniscient `ALIE` honest stress boundary. Do not add `S8`. |
| **`OD-6`** | **`A`** | Keep `C3` continual replay adaptation **OFF** throughout `EXP-GAP-2` to isolate `C1` attribution and `v3` telemetry cleanly; reserve coupled `C1 + C2 + C3` closed-loop `E6` ablation for `EXP-GAP-3`. |
| **`OD-7`** | **`A`** | Retain the **`3` pre-registered Holm-Bonferroni families** per window (`F1` `m = 6` `BEWR`, `F2` `m = 4` `MAR`, `F3` `m = 4` `BD-EWR` → `28` primary Holm tests across `W1` & `W3`), specified formally in §7. |

---

## 2. Research Question, Hypotheses, Scope & Explicit Non-Claims

### 2.1 Research Question & Pre-Registered Hypotheses
- **Primary Research Question (`RQ-GAP2`):** Under Non-IID federated `CompactMLP` training (`Dirichlet alpha = 0.5`, `K = 10` simulated gateways, `n = 10` seeds) with **zero hidden client role labels**, does frozen multi-round EMA drift-compensated attribution (`v3`) reliably separate benign covariate drift from poisoning/Byzantine attacks — preserving **both** hard-quarantine safety (`BFQR`) and **total effective benign weight retention** (`BEWR`, accounting for `Downweight = 0.35` and `Hold = 0.10`) — while suppressing malicious update weight (`MAR`) and maintaining downstream untouched-`X_test` `CompactMLP` utility?
- **Pre-Registered Directional Hypotheses (Tested Two-Sided at $\alpha = 0.05$ Separately on `W1` and `W3`; `W1 ⊂ W3` Never Pooled):**
  - **`H1` (`F1`, Benign Weight Retention):** `v3` achieves higher **`BEWR`** than single-round `v2` (`single_round_v2_raw_vloss`) across pure benign drift (`S1`) and all five mixed drift+attack scenarios (`S3–S7`), without hiding benign attenuation inside `Hold`/`Downweight`.
  - **`H2` (`F2`, Malicious Weight Suppression):** `v3` achieves lower **`MAR`** (admitted malicious update weight) than `no_attribution_trimmed_mean` across all four non-omniscient mixed attacks (`S3 label_flip`, `S4 data_poisoning`, `S5 backdoor`, `S6 sign_flip`).
  - **`H3` (`F3`, Mechanistic Drift-Compensation Causality):** `v3` achieves higher **`BD-EWR`** (benign-drifted client weight retention) than `v3_ablation_no_drift_comp` across `{S1, S3, S4, S5}`, proving that drift-stratified validation-loss referencing and cohort-alignment dampening — not EMA/graduated weighting alone — protect benign-drifted clients.

### 2.2 Explicit Non-Claims & Boundaries
`EXP-GAP-2` **CAN** support pre-registered `n = 10` (`df = 9`) claims on `C1` drift-vs-attack attribution fidelity, complete `v3` `Accept`/`Downweight`/`Hold`/`Quarantine` weight-retention telemetry, benign-only control safety (`S0`, `S1`), and `C1` attribution-to-aggregation downstream impact on `ToN-IoT W1` and `W3` (`W1 ⊂ W3`, never pooled, Non-DP, simulated gateways).

`EXP-GAP-2` **CANNOT** support — and explicitly disclaims:
1. Full **`C1 + C2 + C3` closed-loop (`E6`)** validation or `C3` replay interaction under simultaneous attack (`C3` is OFF per `OD-6`; owned by `EXP-GAP-3`).
2. `C2` 4-tier graduated response orchestration latency/overhead benchmarking on embedded IoT hardware (owned by `EXP-GAP-3`).
3. Positive malicious recall on omniscient in-distribution `ALIE` (`S7` is a pre-registered **honest adversarial stress boundary**, excluded from `F2`, per `U-B3-03`).
4. Formal differential privacy (`dp_enabled = False`), active cryptographic Secure Aggregation (`secure_aggregation_active = False`), natural chronological/conditional concept drift, or `E5` cross-dataset transfer (`HOLD`).

---

## 3. Exact Reconciliation of Ground-Truth Roles, Action Tiers & Output Labels

To eliminate all terminology ambiguity between `docs/architecture/attribution_engine.md`, `src/dafidaf/attribution/engine.py`, and `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py`, `EXP-GAP-2` enforces a strict **three-layer non-interchangeable label schema**:

### 3.1 Layer 1 — Ground-Truth Client Role (`true_role`, Evaluation-Only, Never Passed to Attributor)
- `benign_stationary`: honest client with unmodified local training batch.
- `benign_drift`: honest client whose local features receive pure covariate shift `+1.25` on first `min(4, d)` features (`R2..R10`), labels unchanged.
- `malicious`: compromised client executing the scenario's poisoning or Byzantine perturbation (`R2..R10`).
- *(Per ratified `OD-2: 2A`, there is **no** ground-truth `"uncertain"` role.)*

### 3.2 Layer 2 & Layer 3 — Implemented Action Tiers & Exact Predicted States (`pred_state_5`, `pred_state_4`, `pred_decisive_3`)

| `pred_state_5` (Exact Granular Output) | `pred_state_4` (Primary `3×4` Column) | `pred_decisive_3` (Decisive `3×3` Column; `None` if `uncertain`) | `action_tier` & Weight $w_{t,k}^{\text{attr}}$ | Exact Trigger Condition in `v3` (`OD-4: A`) | Mapping in Legacy `v1` / `v2` & Ablations |
|---|---|---|---|---|---|
| `normal_accept` | `normal_accept` | `normal_accept` | `Accept` (`1.00`) | `not catastrophic`, `strikes < 2`, `ema < 0.75`, `client_psi < 0.25` | `not flagged` and `client_psi < 0.25` (maps to `engine.py` `normal_aligned_update`) |
| `benign_drift_accept` | `benign_drift_accept` | `benign_drift_accept` | `Accept` (`1.00`) | `not catastrophic`, `strikes < 2`, `ema < 0.75`, `client_psi >= 0.25` | `not flagged` and `client_psi >= 0.25` (maps to `engine.py` `benign_distribution_drift`) |
| `uncertain_downweight` | `uncertain` | `None` *(abstained)* | `Downweight` (`0.35`) | `not catastrophic`, `strikes < 2`, `0.75 <= ema < 1.15` | Emitted ONLY by `v3` & `v3_ablation_no_drift_comp`; `0` in `v1`/`v2`/`v3_ablation_binary_quarantine`/`no_attribution` |
| `uncertain_hold` | `uncertain` | `None` *(abstained)* | `Hold` (`0.10`) | `not catastrophic`, `strikes < 2`, `ema >= 1.15` *(incl. single-strike `ema >= 1.65, strikes == 1`)* | Emitted ONLY by `v3` & `v3_ablation_no_drift_comp`; `0` in `v1`/`v2`/`v3_ablation_binary_quarantine`/`no_attribution` |
| `malicious_quarantine` | `malicious_quarantine` | `malicious_quarantine` | `Quarantine` (`0.00`) | `catastrophic == True` **OR** `strikes >= 2` | `flagged == True` (`v1`, `v2`, `v3_ablation_binary_quarantine`; maps to `engine.py` `malicious_*`); `0` in `no_attribution` |

**Explicit Terminology Reconciliation Notice:**
- `v1.0-DRAFT` had tentatively collapsed `normal_accept` and `benign_drift_accept` under a single label `benign_drift`; `v2.0-CANDIDATE` corrects this cleanly so `normal_accept` (`benign_stationary`), `benign_drift_accept` (`benign_drift`), and `malicious_quarantine` (`malicious`) have exact `1-to-1` semantic correspondence in the decisive `3×3` matrix, while `uncertain` (`uncertain_downweight` + `uncertain_hold`) is accounted for explicitly as the 4th column of the `3×4` matrix (and columns 3–4 of the `3×5` matrix).
- `src/dafidaf/attribution/engine.py` (`DriftAttackAttributor` L234) emits `uncertain_insufficient_evidence` on ambiguous single-round inputs, whereas Stage `B3`'s `single_round_v1_geometry` and `single_round_v2_raw_vloss` (L319–L331) are strictly binary (`Accept 1.00` vs. `Quarantine 0.00`). `EXP-GAP-2` retains Stage `B3`'s exact binary `v1`/`v2` rules for direct comparability with `U-B3-01`–`U-B3-03` and logs this distinction explicitly.

### 3.3 Exact `v3` Scoring, Strike & Aggregation Specification (`OD-4: A`)
Exact equations frozen from `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L337–L379 & L407–L422:
1. Cohort median $\tilde{\Delta}_t = \operatorname{coord\_median}_k(\Delta_{t,k})$, $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, $c_{t,k} = \cos(\Delta_{t,k}, \tilde{\Delta}_t)$, $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, $\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$.
2. Drift-stratified validation-loss $z$-score:
   $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - m^{\text{ref}}_{t,k}}{\max(\operatorname{median}_j |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)}\right), \qquad m^{\text{ref}}_{t,k} = \begin{cases} \operatorname{median}_{j: I_{t,j}=1}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=1 \land \sum_j I_{t,j} \ge 2 \\ \operatorname{median}_{j: I_{t,j}=0}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=0 \land \sum_j (1-I_{t,j}) \ge 2 \\ m_t, & \text{otherwise} \end{cases}$$
3. Geometry risk & drift-cohort alignment dampening:
   $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5))$$
   If $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$: $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$. *(In `v3_ablation_no_drift_comp`, BOTH drift-stratified $m^{\text{ref}}_{t,k}$ and this `0.25/0.40` dampening are disabled, replacing $m^{\text{ref}}_{t,k}$ with global $m_t$.)*
4. Instantaneous score, EMA & strikes:
   $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{1,k}, & t = 1 \\ 0.60\,e_{t-1,k} + 0.40\,s^{\text{inst}}_{t,k}, & t > 1 \end{cases}$$
   $$\text{catastrophic}_{t,k} = \mathbb{I}\!\left[\neg\text{all\_finite}(\Delta_{t,k}) \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right]$$
   $$\text{strikes}_{t,k} = \begin{cases} \text{strikes}_{t-1,k} + 1, & \text{catastrophic}_{t,k} \lor e_{t,k} \ge 1.65 \\ \max(0,\, \text{strikes}_{t-1,k} - 1), & \text{otherwise} \end{cases}$$
5. **Fixed Monotonic Calibration Link (`OD-4: A`, zero fitting):** $\hat{p}_{\text{mal}}(t,k) = \frac{1}{1 + \exp(-(e_{t,k} - 1.15))}$ (if `catastrophic`, clamp $\hat{p}_{\text{mal}} = 0.999999$).
6. **Aggregation Rule (Exact Stage `B3` Code Verification Note):** In `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L415–L419, the inline comment says `"70%/30%"`, **but actual executed code blends `0.5 * weighted_fedavg(d_eff, w_eff) + 0.5 * trimmed_mean(d_eff, trim_ratio=0.15)`** when `|kept| >= 5` (else `weighted_fedavg`), where `kept = {k : w_attr[k] > 0}` (fallback to all `K = 10` if `|kept| < 3`) and `w_eff[k] = w_attr[k] * n_k`. `v2.0-CANDIDATE` documents the exact `0.5 / 0.5` executed code formula and applies the **identical** aggregator to `v3`, `v3_ablation_no_drift_comp`, and `v3_ablation_binary_quarantine` so ablations are unconfounded (see **`UR-2`**).

---

## 4. Scenarios, Disjoint Splits, Policies & Verified 960-Run Matrix

### 4.1 Exact Disjoint Split Construction & Leakage Verification (`OD-3: A`)
Per `(window, seed)`, fixing Stage `B3`'s `Val` overlap defect (`L211` vs. `L430`):
1. **`X_train` (`100%` of Train split):** `W1 = 62,488` (`15,270` benign / `47,218` attack); `W3 = 147,355` (`3,043` benign / `144,312` attack). Partitioned across `K = 10` gateways via `partition_clients_np(bm.y_train_bin, n_clients=10, strategy="label_skew", alpha=0.5, seed=seed)`.
2. **`X_val` → Strictly Disjoint `D_val_probe` + `D_val_cal`:**
   - **Step A:** `StratifiedShuffleSplit(n_splits=1, test_size=0.50, random_state=seed)` partitions `X_val` into `D_val_probe_pool` (`floor(0.5 * N_val)`) and `D_val_cal` (`ceil(0.5 * N_val)`):
     - `W1` (`13,303`): `D_val_probe_pool = 6,651` (`373` benign), `D_val_cal = 6,652` (`374` benign).
     - `W3` (`33,693`): `D_val_probe_pool = 16,846` (`312` benign), `D_val_cal = 16,847` (`313` benign).
   - **Step B:** `StratifiedShuffleSplit(n_splits=1, train_size=1200, random_state=seed + 1)` draws `D_val_probe` (`1,200` stratified rows) strictly inside `D_val_probe_pool`:
     - `W1 D_val_probe`: `1,200` rows (`67` benign / `1,133` attack).
     - `W3 D_val_probe`: `1,200` rows (`22` benign / `1,178` attack; guard: assert `n_benign >= 15`).
   - **Role Lock:** Server `client_vloss_delta` accesses **only** `D_val_probe`; post-`R10` threshold $\tau_{\text{val}}$ calibration accesses **only** `D_val_cal`.
3. **`X_test` (`100%` Untouched):** `W1 = 13,253` (`1,811` benign / `11,442` attack); `W3 = 10,547` (`3,261` benign / `7,286` attack). Never accessed during `R1..R10`, PSI, probe, or calibration; evaluated once post-`R10` (reporting both `Val`-calibrated Macro-F1 at $\tau_{\text{val}}$ and threshold-free `ROC-AUC`, `PR-AUC`, and `Fixed-0.50 Macro-F1`).
4. **PSI Reference Source (`UR-1` — Flagged Open Decision):** See §9 **`UR-1`** comparing Stage `B3`'s global `4,000`-row `X_train` reference (`bins = 10`, authentic Non-IID PSI noise) vs. a disjoint `D_val_psi_ref` (`X`-only) split.
5. **Mandatory Runtime Leakage Assertions:**
   - `set(idx_val_probe).isdisjoint(set(idx_val_cal)) == True`
   - `x_test_used_for_probe_psi_or_cal == False`
   - `attributor_received_true_roles == False` (enforced by isolated function signature + unit test)
   - Pre- vs. post-run SHA-256 invariance of raw loaded `X_train`, `y_train`, `X_val`, `y_val`, `X_test`, `y_test`.

### 4.2 Exact `8` Scenarios (`OD-5: A`) & Active-Round Client-Role Support (`R2..R10`, `90` Client-Rounds/Run)

| ID | Scenario (`SCENARIO_ID`) | True-Role Counts per Active Round (`K=10`) | Active Total (`9` rds = `90`) `stat / drift / mal` | Mechanism (`R2..R10`; `R1` clean warm-up) |
|---|---|---|---:|---|
| **`S0`** | `clean_stationary_control` (`0`) | `10 / 0 / 0` | `90 / 0 / 0` | None (pure Non-IID `Dir(0.5)` control) |
| **`S1`** | `pure_benign_drift_control` (`1`) | `7 / 3 / 0` | `63 / 27 / 0` | `k ∈ {2,3,4}`: `X[:, :min(4,d)] += 1.25`, `y` untouched |
| **`S2`** | `pure_attack_label_flip` (`2`) | `8 / 0 / 2` | `72 / 0 / 18` | `k ∈ {0,1}`: `40%` seeded `y -> 1 - y` |
| **`S3`** | `mixed_drift_label_flip` (`3`) | `5 / 3 / 2` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + `40%` `label_flip` on `{0,1}` |
| **`S4`** | `mixed_drift_data_poisoning` (`4`) | `5 / 3 / 2` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + `40%` rows `+= N(0, 3.0^2)` on `{0,1}` |
| **`S5`** | `mixed_drift_backdoor` (`5`) | `5 / 3 / 2` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + `30%` of `y==1` stamped `X[:, :2]=5.0, y=0` on `{0,1}` |
| **`S6`** | `mixed_drift_byzantine_sign_flip` (`6`) | `5 / 3 / 2` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + update negation $\tilde{\Delta} = -8.0\Delta$ on `{0,1}` |
| **`S7`** | `mixed_drift_alie_boundary` (`7`) | `5 / 3 / 2` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + omniscient `ALIE` (Baruch et al. 2019) on `{0,1}` *(honest stress boundary)* |

### 4.3 Verified 960-Run Confirmatory Matrix Arithmetic

| Dimension | Cardinality | Exact Elements |
|---|---:|---|
| Chronological Windows (`OD-1: A`) | **`2`** | `ToN-IoT W1` (`d = 11`, `3,073` params), `ToN-IoT W3` (`d = 10`, `3,009` params) — *strictly separate* |
| Scenarios (`OD-5: A`) | **`8`** | `S0, S1, S2, S3, S4, S5, S6, S7` |
| Attribution Policies (`6` Arms) | **`6`** | `no_attribution_trimmed_mean`, `single_round_v1_geometry`, `single_round_v2_raw_vloss`, `v3_ablation_no_drift_comp`, `v3_ablation_binary_quarantine`, `multiround_v3_ema_drift_compensated_graduated` |
| Matched Seeds (`n = 10`, `df = 9`) | **`10`** | `(42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` |
| **Total Confirmatory Runs** | **`960`** | $2 \times 8 \times 6 \times 10 = 960$ (`480` on `W1`, `480` on `W3`; `96` `(window, scenario, policy)` cells × `10` seeds; `90` active client-rounds/run → `86,400` active client-rounds total) |
| **Excluded Gate 1 Pilot (`VER-3`)** | **`2`** | `run_A` & `run_B` (`ToN-IoT W1`, `S3 mixed_drift_label_flip`, `v3`, `seed = 42`), strictly excluded from the `960` confirmatory runs |

---

## 5. Mathematical Metric Estimability & Zero-Denominator Map Across All `8` Scenarios

Every metric below is computed **per run** over `R2..R10` (`90` active client-rounds), never silently imputing `0.0` for undefined `0/0` ratios unless explicitly defined by standard convention and paired with an explicit degeneracy flag:

| Metric Group / Metric | Exact Denominator | `S0` (`90/0/0`) | `S1` (`63/27/0`) | `S2` (`72/0/18`) | `S3–S7` (`45/27/18`) | Zero-Denominator / Degenerate Rule |
|---|---|---|---|---|---|---|
| **`BEWR`** ($\frac{1}{|\mathcal{B}|}\sum_{\mathcal{B}} w_{t,k}^{\text{attr}}$) | `90` (`S0–S1`), `72` (`S2–S7`) | **Defined** | **Defined (`F1`)** | **Defined** | **Defined (`F1`)** | Always $\ge 72$; strictly estimable everywhere. |
| `BFQR`, `BHR`, `BDR`, `BAPR` | `90` (`S0–S1`), `72` (`S2–S7`) | **Defined** | **Defined** | **Defined** | **Defined** | Always $\ge 72$; identity `BAPR == BFQR + BHR + BDR` asserted. |
| **`BD-EWR`**, `BD-FQR` | `27` (`S1, S3–S7`), `0` (`S0, S2`) | `None` (`0` drift) | **Defined (`F3`)** | `None` (`0` drift) | **Defined (`F3` on `S3–S5`)** | Logged as `null` in JSON on `S0`/`S2`. |
| **`MAR`**, `MAMR`, `malicious_recall` | `18` (`S2–S7`), `0` (`S0–S1`) | `None` (`0` mal) | `None` (`0` mal) | **Defined** | **Defined (`F2` on `S3–S6`)** | Logged as `null` in JSON on `S0`/`S1`. |
| `malicious_precision` | `TP_mal + FP_mal` | `None` | `None` | Defined if pred `>0`, else `None` | Defined if pred `>0`, else `None` | When `TP_mal + FP_mal == 0` (e.g., `no_attribution` or `ALIE`), log `null` + `precision_undefined = True` (never silently `0.0`). |
| `malicious_f1` | `2*TP + FP + FN` | `None` | `None` | **Defined** | **Defined** | Equals `0.0` when `TP == 0` and support `18 > 0` (`FN = 18`). |
| `uncertain_rate`, `selective_coverage` | `90` (plus per-role denoms) | **Defined** | **Defined** | **Defined** | **Defined** | `selective_coverage = 1 - uncertain_rate`; per-role rates `None` if role support `== 0`. |
| **Decisive `3×3` Class P/R/F1 & `Macro-F1_3class`** (`OD-2: 2A`) | Decisive subset $N_{\text{dec}}$ per present role | `stat` only (`Macro-F1_3class = None`) | `stat` + `drift` (`2`-class Macro-F1; `3`-class `None`) | `stat` + `mal` (`2`-class Macro-F1; `3`-class `None`) | **All 3 classes defined** (`Macro-F1_3class` defined if `N_dec > 0`) | Never average over absent (`0`-support) classes; report explicit `present_classes` & `selective_coverage`; class `Precision = None` if `col_sum == 0`. |
| `MCC`, `Balanced_Accuracy` (binary mal) | `72` benign + `18` mal | `None` | `None` | **Defined** | **Defined** | If `TP+FP == 0` or `TN+FN == 0`, `MCC = 0.0` with `mcc_degenerate_zero_pred = True`. |
| `ROC-AUC`, `PR-AUC`, `ECE`, `AURC` (`ema_score` / $\hat{p}_{\text{mal}}$) | `72` benign + `18` mal (`S2–S7`) | `None` (`Brier` defined against `y=0`) | `None` (`Brier` defined against `y=0`) | **Defined** | **Defined** | Defined ONLY for continuous-score policies (`v3`, `v3_ablation_*`); binary `v1`/`v2` log step-score `Brier` only and `auc_continuous = None`. |
| Downstream untouched `X_test` (`Cal-F1`, `Fixed-0.50 F1`, `ROC-AUC`, `PR-AUC`) | `13,253` (`W1`), `10,547` (`W3`) | **Defined** | **Defined** | **Defined** | **Defined** | Always estimable on all `960` runs. |

---

## 6. Exact `v3` `Hold` / `Downweight` Telemetry & Raw Decision Trace Schema

Directly closes `B3_Holm_Evidence_Audit.md` §4 Items 4 & 6 (`NOT FOUND` defects):
- **Run-Level Telemetry (`run_report.json["attribution_telemetry"]`):**
  - `contingency_3x5`: exact integer counts `[benign_stationary, benign_drift, malicious] × [normal_accept, benign_drift_accept, uncertain_downweight, uncertain_hold, malicious_quarantine]` (assert sum == `90`).
  - `contingency_3x4`: exact `OD-2: 2A` matrix merging `uncertain_downweight + uncertain_hold -> uncertain`.
  - `decisive_3x3`: decisive subset matrix (`N_dec`, `selective_coverage`, per-class P/R/F1, `macro_f1_present_classes`, `macro_f1_3class`).
  - `graduated_weights`: `BEWR`, `BD-EWR`, `BFQR`, `BHR`, `BDR`, `BAPR`, `MAR`, `MAMR`, `normalized_agg_weight_share_by_role` (mean over `R2..R10`), `all_zero_fallback_rounds`, and `all_zero_fallback_round_ids`.
- **Per-Client, Per-Round Raw Trace (`run_report.json["rounds"][t]["clients"][k]`, `100` records/run):**
  - Logs `round_id`, `client_id`, `true_role` *(post-hoc evaluation metadata only)*, `client_psi`, `is_drift_flagged`, `cos_sim_to_median`, `norm_ratio_to_median`, `val_loss_delta`, `val_loss_ref_median`, `val_loss_z`, `geom_risk`, `inst_score`, `ema_score`, `catastrophic_flag`, `strikes`, `pred_state_5`, `pred_state_4`, `pred_decisive_3`, `action_tier`, `attr_weight`, `effective_norm_agg_weight`, `attr_prob_malicious_cal`, and round-level `fallback_triggered`.

---

## 7. Formal Pre-Registered Statistical Families (`OD-7: A`), Multiplicity & Acceptance Criteria

### 7.1 Exact Pre-Registered Primary Holm-Bonferroni Families (`28` Confirmatory Tests Total)
All primary tests use **matched-seed run-level differences** across `SEEDS_10` (`n = 10`, `df = 9`), two-sided paired Student-$t$ test ($\alpha = 0.05$, 95% $t$-CI, Cohen's $d_z$) + companion **exact two-sided Wilcoxon signed-rank test** (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953`). Degenerate constant nonzero differences (`sd_diff == 0, mean_diff != 0`) set `degenerate_zero_var = True`, `t_stat = None`, `cohens_dz = None`, `p_value = 0.0` (matching `EXP-GAP-1`). Step-down Holm-Bonferroni is applied **strictly per family, separately for `ToN-IoT W1` and `ToN-IoT W3` (`W1 ⊂ W3` never pooled)**:

| Family ID (`W ∈ {W1, W3}`) | `m` | Treatment Arm | Baseline Arm | Primary Metric (Expected Direction) | Scenarios Included | Rationale & Window Handling |
|---|---:|---|---|---|---|---|
| **`F1_W1` / `F1_W3`** | **`6`** each (`12` total) | `multiround_v3_...` | `single_round_v2_raw_vloss` | **`BEWR`** (`v3 - v2 > 0`, higher better) | `S1, S3, S4, S5, S6, S7` | Tests complete benign protection (penalizing `Hold`/`Downweight`/`Quarantine` jointly) across every scenario containing benign drift. |
| **`F2_W1` / `F2_W3`** | **`4`** each (`8` total) | `multiround_v3_...` | `no_attribution_trimmed_mean` | **`MAR`** (`v3 - base < 0`, lower better) | `S3, S4, S5, S6` | Tests malicious weight suppression across all non-omniscient mixed drift+attack scenarios (`S7 ALIE` excluded as honest stress boundary). |
| **`F3_W1` / `F3_W3`** | **`4`** each (`8` total) | `multiround_v3_...` | `v3_ablation_no_drift_comp` | **`BD-EWR`** (`v3 - abl > 0`, higher better) | `S1, S3, S4, S5` | Isolates causal value of drift-stratified referencing + cohort dampening on benign-drifted clients under pure drift and non-catastrophic poisoning (`S6`/`S7` `BD-EWR` reported in exploratory table; see `UR-4`). |

- **Strict Tier Classification:** `CONFIRMATORY_HOLM` (`p_Holm < 0.05` within its pre-registered family), `EXPLORATORY_RAW_ONLY` (`p_raw < 0.05 <= p_Holm`), `NS` (`p_raw >= 0.05`).
- **Pre-Designated Exploratory Table (`EXPLORATORY_NOT_IN_PRIMARY_HOLM`):** All remaining comparisons — including `S0` stationary control (`v3` vs. `v2`), `S2` pure `label_flip`, `S7` `ALIE` recall/MAR boundary, `BFQR` legacy comparison vs. Stage `B3`, `v3` vs. `v1` (`data_poisoning` blind-spot check), `v3` vs. `v3_ablation_binary_quarantine`, `label_flip` recall trade-off (`v3` vs. `v2`), calibration `ECE`/`Brier`/`AURC`, and downstream untouched-`X_test` Macro-F1 / ROC-AUC — are pre-designated exploratory and may never be promoted into `F1`/`F2`/`F3` post-hoc.

### 7.2 Pre-Registered Acceptance, Honest-Falsification & Fail-Closed Abort Criteria
- **Pre-Registered `v3` Benign-Safety Acceptance Criteria (Evaluated Post-Run on `S0` & `S1`):**
  - **Pass:** Mean `BFQR <= 0.05` AND mean `BEWR >= 0.90` AND `all_zero_fallback_rounds == 0` across `10/10` seeds for `v3` on `S0` and `S1`.
  - **Honest Falsification Trigger:** If `v3` achieves `BFQR <= 0.05` yet `BEWR < 0.85` on `S0` or `S1`, the final report MUST classify `v3` as exhibiting **hidden `Hold`/`Downweight` benign suppression** (never claiming benign-drift safety).
- **Pre-Registered Confirmatory Efficacy Benchmark (Window-Specific):**
  - Strong `C1` support on a window requires `>= 4/6` `CONFIRMATORY_HOLM` on `F1`, `>= 3/4` on `F2`, and `>= 3/4` on `F3` with concordant Wilcoxon direction (`W3` evaluated independently under its known `53:1` imbalance regime).
- **Hard Fail-Closed Technical Abort Gates (Halt Execution Immediately — Zero Retries):**
  1. **Gate 1 Determinism Pilot (`VER-3`) Failure:** Any `max_abs_diff > 1e-6` on $\theta_{10}$, probabilities, or continuous scores, OR `> 0` discrete mismatches on actions/tiers/strikes between `run_A` and `run_B`.
  2. **Numerical / Integrity Fault:** Any `NaN`/`Inf` in honest updates, metrics, or JSON outputs; any overlap between `D_val_probe`, `D_val_cal`, `X_train`, and `X_test`; any pre/post SHA-256 mutation of raw loaded arrays; or `D_val_probe` benign count `< 15`.
  3. **Accounting Conservation Fault:** Any run where `sum(contingency_3x5) != 90`, `|BAPR - (BFQR + BHR + BDR)| > 1e-9`, or `|BEWR - (1 - BFQR)| > 1e-9` on binary policies (`v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution`).
  4. **Preflight Immutability Fault:** Any hash mismatch on frozen ledgers or frozen `EXP-GAP-1` artifacts before launch.
  - *(Correction from `v1.0-DRAFT`: `all_zero_fallback_rounds > 0` on legacy baseline `v2` is **logged as a diagnostic**, NOT a suite-aborting error, because known over-quarantining baseline `v2` may legitimately trigger fallback on `S1`/`S3–S7`; `all_zero_fallback_rounds == 0` on `S0`/`S1` is enforced as a `v3` acceptance criterion above.)*

---

## 8. Execution Governance, Compute Estimate & Cross-Stage Ledger Plan

- **Two-Gate Approval Architecture (Mirroring `EXP-GAP-1`):**
  - **Gate 1 (Pilot Only):** `2` excluded runs (`run_A`/`run_B`, `W1`, `S3`, `v3`, `seed = 42`) under `stage_b5_exp_gap2_c1_attr/pilot_determinism_check/` + independent read-only Post-Pilot Audit.
  - **Gate 2 (Confirmatory `960` Runs):** Authorized only after Gate 1 audit passes; writes `960` standalone `runs/<run_id>/run_report.json` + `.sha256` sidecars, master summary, paired Holm CSV, validation JSON, and manifest JSON + `.sha256` sidecars under isolated `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\`, followed by an independent read-only Post-Confirmatory Audit.
- **Estimated Wall Time & Footprint (`GTX 1650`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`):** `~32–48 minutes` (`~1.5–2.5s/run` on `W1`, `~2.5–3.5s/run` on `W3`), `< 1.2 GB` VRAM, `~45 MB` JSON + `.sha256` storage outside Git.
- **Append-Only Ledger Integration (Preserving All Frozen Ledgers):** After Post-Confirmatory Audit `PASS`, append Domain `D8` (`U-B5-01`–`U-B5-07`) via a new file `docs/research/DA-FIDAF/GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`, updating cumulative disjoint runs (`2,325 + 960 = 3,285`, marking Stage `B3`'s `250` preliminary `n = 5` runs cleanly without double-counting and keeping Gate 1's `2` pilot runs excluded) while preserving both pre-GAP-1 frozen ledgers and `GAP-1` addendum `v1.1` byte-identical.

---

## 9. Remaining Unresolved Decisions Requiring Final Confirmation Before Locking (`UR-1` – `UR-4`)

Four concrete technical ambiguities surfaced during the `v2.0` methodological audit that MUST be resolved before locking `EXP_GAP_2_Protocol_v2_0.md` (final):

| ID | Technical Ambiguity | Options (Recommended First) | Why It Matters |
|---|---|---|---|
| **`UR-1`** | **PSI Reference Source & Bin Count (`client_psi`)** | **A (Recommended):** Use Stage `B3`'s exact global `4,000`-row seeded `X_train` reference (`bins = 10`, `stage_b2_b3` L166/214) for direct Stage `B3` comparability AND realistic Non-IID PSI noise on stationary clients.<br>**B:** Split `X_val` 3-way (`D_val_probe`, `D_val_cal`, `D_val_psi_ref` `X`-only) and fit client-local PSI (`n_bins = 5`, matching `EXP-GAP-1`). *(Note: fitting `X_ref[k]` directly on `X_train[parts[k]]` is rejected because it yields unrealistic exact `PSI == 0.0` on unmodified static training partitions!)* | Directly affects `client_psi >= 0.25` (`normal_accept` vs. `benign_drift_accept` accuracy and `v3` drift-stratification trigger rate) on `S0` and `S1`. |
| **`UR-2`** | **`v3_ablation_binary_quarantine` Quarantine Threshold & Aggregator Parity** | **A (Recommended):** Keep `v3`'s exact quarantine trigger (`catastrophic or strikes >= 2` → `0.0`, else `1.0`) AND identical `0.5 * weighted_fedavg + 0.5 * trimmed_mean(0.15)` aggregator — pure ablation removing ONLY `Downweight (0.35)` and `Hold (0.10)`.<br>**B:** Convert `Hold` (`ema >= 1.15`) directly to hard `Quarantine (0.0)` so binary quarantine captures the `Hold` band. | Ensures `v3` vs. `v3_ablation_binary_quarantine` is unconfounded (`A`) vs. testing aggressive binary thresholding (`B`). |
| **`UR-3`** | **Stage `B3` Aggregator Comment (`70/30`) vs. Executed Code (`50/50`)** | **A (Recommended):** Retain Stage `B3`'s **exact executed code formula** (`0.5 * weighted_fedavg + 0.5 * trimmed_mean(trim_ratio=0.15)` when `|kept| >= 5`, `stage_b2_b3` L417–L419) for exact comparability with Stage `B3` results, and document the legacy comment mismatch transparently.<br>**B:** Change weights to `0.70 / 0.30` to match the inline comment (breaks exact Stage `B3` code equivalence). | Guarantees zero hidden algorithmic drift from Stage `B3`'s audited `v3` implementation. |
| **`UR-4`** | **Scenario Set in `F3` (`m = 4` vs. `m = 6`)** | **A (Recommended — preserves `OD-7: A`):** Keep `F3` (`v3` vs. `v3_ablation_no_drift_comp` on `BD-EWR`) at `m = 4` over `{S1, S3, S4, S5}` (non-catastrophic/poisoning regimes where drift-stratified `val_loss` is primary; `S6`/`S7` `BD-EWR` logged in exploratory table).<br>**B:** Expand `F3` to `m = 6` over all benign-drift scenarios `{S1, S3, S4, S5, S6, S7}` (`32` primary Holm tests total). | Locks exact `F3` family denominator before protocol freeze. |
