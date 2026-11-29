# DA-FIDAF `EXP-GAP-2` Protocol — `v1.0-DRAFT` (`C1` Drift-vs-Attack Attribution Fidelity, Complete `v3` Telemetry & Closed-Loop Interface)

**Document Version:** `v1.0-DRAFT` *(Pre-registration design draft; NOT locked and NOT authorized for execution)*  
**Date:** `2026-11-28`  
**Status:** `DRAFT FOR DESIGN REVIEW — ZERO EXECUTION AUTHORIZED`  
**Governance & Repository Provenance:**
- Repository `HEAD` inspected: `I:\Projects\da-fidaf` on branch `main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780` (includes committed `EXP-GAP-1` docs and post-GAP-1 ledger addendum `v1.1`).
- **Closed / Immutable Anchors (Untouched):**
  - `EXP-GAP-1` locked protocol: [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`SHA-256: 0ee5dbd15e2116ab0294bcd7d5f8a715837a97aa99cd761e024645f6e7899ad2`)
  - `EXP-GAP-1` final report & audit: [`GAP_1_FINAL_EXPERIMENT_REPORT.md`](../GAP-1/GAP_1_FINAL_EXPERIMENT_REPORT.md) (`5ecd6123...`), [`GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-1/GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md) (`625b0489...`), [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`)
  - Frozen Pre-GAP-1 Unified Ledger: `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - Frozen Stage A4-Fix Ledger: `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Status Disclosure:** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and `I:\Projects\da-fidaf-runs\METHODOLOGY_SCOPE_AND_INTEGRITY_REVIEW.md` §B.1, the original approved PhD proposal PDF/DOCX (`Methodology v1.0`) is absent on disk (`GAP-01`). This protocol anchors directly to the highest-authority on-disk specifications (`docs/architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`, `docs/architecture/attribution_engine.md`, `docs/architecture/risk_aware_aggregation.md`, `docs/architecture/EVALUATION_PROTOCOL.md`, `docs/methodology/DA_FIDAF_METHOD_GAP_REGISTER.md`), the implemented attribution code (`src/dafidaf/attribution/engine.py`, `src/dafidaf/evaluation/metrics.py`, `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` `SHA-256: f673a143...`), and the independent Stage `B3` audit (`B3_Holm_Evidence_Audit.md`).

---

## 1. Research Question, Hypotheses, Scope & Explicit Non-Claims

### 1.1 Motivation — Exact Stage `B3` Gaps Addressed by `EXP-GAP-2`
Phase 4 Stage `B3` (`250` runs, `U-B3-01`–`U-B3-03`) demonstrated promising hard benign false-quarantine reduction for `multiround_v3_ema_drift_compensated_graduated`, but `B3_Holm_Evidence_Audit.md` identified **six blocking methodological gaps** preventing unconditional confirmatory `C1` claims:
1. **Unlogged `Hold (0.10)` / `Downweight (0.35)` penalties:** Stage `B3` logged only binary hard quarantine (`agg_w == 0.0`), leaving benign weight suppression unmeasured (`NOT FOUND`).
2. **Missing 3-class attribution matrix & risk calibration:** Only binary `malicious` vs. `non-malicious` counts (`tp/fp/fn/tn`) were recorded; benign-drift classification fidelity, uncertain abstention behavior, and risk-score calibration were absent.
3. **Absent benign-only controls:** Stage `B3` lacked `clean_stationary_control` (`0` attackers, `0` drift) and `pure_benign_drift_control` (`0` attackers, benign covariate drift only) arms.
4. **Validation-split overlap (`Val` probe vs. `Val` threshold calibration):** `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` lines `211–212` and `430–432` drew the `1,200`-row server clean-validation probe `X_vs` from `bm.X_val` and then calibrated final `thr` on the overlapping full `bm.X_val`.
5. **Underpowered `n = 5` replication & un-pre-registered `m = 5` Holm families:** Exact two-sided Wilcoxon floor at `n = 5` is `0.0625 > 0.05` (`0/10` nonparametric confirmation), and `W1` `v3` `BFQR` was zero-inflated (`3–4/5` zeros).
6. **Missing standalone per-run artifacts, per-round decision traces & Gate 1 determinism pilot (`VER-3`).**

### 1.2 Research Question & Pre-Registered Hypotheses
- **Primary Research Question (`RQ-GAP2`):** Under Non-IID federated `CompactMLP` training (`Dirichlet alpha = 0.5`, `K = 10` simulated gateways) with **zero hidden client role labels**, does multi-round EMA drift-compensated attribution (`v3`) reliably separate benign covariate drift from poisoning/Byzantine attacks — preserving **both** hard-quarantine safety (`BFQR`) and **total effective benign weight retention** (`BEWR`, accounting for `Downweight = 0.35` and `Hold = 0.10`) — while sustaining malicious detection and downstream `CompactMLP` utility across `n = 10` seeds (`df = 9`)?
- **Pre-Registered Primary Hypotheses (Tested Separately on `ToN-IoT W1` and `ToN-IoT W3`; `W1 ⊂ W3` Never Pooled):**
  - **`H1` (Benign Protection — Complete Weight Retention & Hard Quarantine):** Across mixed drift+attack scenarios and pure-benign controls, `v3` achieves significantly **lower `BFQR`** AND significantly **higher `BEWR`** (effective benign weight retention across `Accept`/`Downweight`/`Hold`/`Quarantine`) than single-round `v2` (`single_round_v2_raw_vloss`), with `any_benign_penalty_rate` (`Downweight + Hold + Quarantine`) explicitly bounded and audited.
  - **`H2` (Malicious Detection & Malicious Weight Suppression):** Across non-omniscient attacks (`label_flip`, `data_poisoning`, `backdoor`, `byzantine_sign_flip`), `v3` achieves significantly higher **malicious recall** and lower **malicious weight acceptance rate (`MAR`)** than `no_attribution_trimmed_mean` and improves `data_poisoning` detection over geometry-only `v1` without regressing benign protection.
  - **`H3` (Downstream Closed-Loop `C1` Contribution):** Under simultaneous benign drift + attack, `v3` attribution-guided graduated aggregation preserves or improves downstream untouched-`X_test` `CompactMLP` Macro-F1 / ROC-AUC relative to `v2` (which over-quarantines benign-drifted clients) and `FedAvg` without attribution, while exposing the exact recall-vs-BFQR trade-off on `label_flip` (`U-B3-02`) and the honest `0.0` recall boundary on omniscient `ALIE` (`U-B3-03`).

### 1.3 Explicit Scope & Non-Claims (`EXP-GAP-2` Boundaries)
- **In Scope:** Leak-free `C1` attribution fidelity on `CompactMLP`, complete 4-tier `v3` telemetry (`Accept=1.00`, `Downweight=0.35`, `Hold=0.10`, `Quarantine=0.00`), 3-class attribution matrix + calibration diagnostics, benign-only controls, `n = 10` paired Student-$t$ (`df = 9`) + exact two-sided Wilcoxon + pre-registered Holm-Bonferroni, and clean interface contracts for `EXP-GAP-3`.
- **Explicit Non-Claims (Prohibited From `EXP-GAP-2` Alone):**
  1. **Does NOT validate the full `C1 + C2 + C3` closed loop (`E6`):** Continual replay adaptation (`C3` from `EXP-GAP-1`) and full 4-tier response orchestration/latency/overhead benchmarking (`C2`) are owned by **`EXP-GAP-3`** (see `OD-6`).
  2. **Does NOT claim positive attribution recall against omniscient `ALIE` / `Min-Max`:** Omniscient in-distribution attacks are included strictly as **honest adversarial stress boundaries** (`U-B3-03`).
  3. **Does NOT establish formal DP (`dp_enabled = False`), active SecAgg (`secure_aggregation_active = False`), physical IoT gateway latency/energy, natural chronological/conditional drift, or `E5` cross-dataset transfer (`HOLD`).**
  4. **Never pools `ToN-IoT W1` (`89,269`) and `W3` (`191,738`)** (`W1 ⊂ W3`).

---

## 2. Attribution Classes, Ground-Truth Roles & Operational Definitions

### 2.1 Reconciliation of Repository Taxonomy vs. Stage `B3` Runtime
Existing repository sources use three slightly different label granularities:
- `docs/architecture/attribution_engine.md` L17: `3` conceptual verdicts (`Benign Drift`, `Uncertain`, `Malicious`).
- `src/dafidaf/attribution/engine.py` L142–L234 (`DriftAttackAttributor`): `6` granular verdicts (`normal_aligned_update`, `benign_distribution_drift`, `uncertain_insufficient_evidence`, `malicious_data_poisoning`, `malicious_model_update`, `malicious_byzantine_update`).
- `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L370–L378 (`v3`): `4` continuous-score action tiers (`Accept=1.00`, `Downweight=0.35`, `Hold=0.10`, `Quarantine=0.00`), without emitting explicit semantic class labels for benign stationary vs. benign drift vs. uncertain.

### 2.2 Operational 3-Class Attribution Output Taxonomy (Plus Benign-Stationary Distinction)
Every attributor in `EXP-GAP-2` MUST emit, for every client $k \in \{0..9\}$ in every round $t \in \{1..T\}$ with **zero access to ground-truth roles**, both a **3-class primary attribution class** `pred_class_3` AND an explicit **4-tier action** `action_tier` + **fine-grained 4-state label** `pred_state_4`:

| `pred_class_3` (Primary 3-Class Label) | `pred_state_4` (Disaggregated Label) | Operational Rule in `v3` (Zero Hidden Labels) | Mapped `v3` Action Tier & Weight $w_{t,k}^{\text{attr}}$ | Mapped Legacy `engine.py` (`v1`/`v2`) Verdicts |
|---|---|---|---|---|
| **`benign_drift`** *(or `benign_non_malicious` — see `OD-2`)* | `normal_aligned` | `not catastrophic`, `strikes < 2`, `ema_score < 0.75`, and `client_psi < 0.25` | `Accept` (`w = 1.00`) | `normal_aligned_update` |
| **`benign_drift`** | `benign_drift` | `not catastrophic`, `strikes < 2`, `ema_score < 0.75`, and `client_psi >= 0.25` | `Accept` (`w = 1.00`) *(eligible to signal `C3` in `EXP-GAP-3`)* | `benign_distribution_drift` |
| **`uncertain`** | `uncertain_downweight` | `not catastrophic`, `strikes < 2`, and `0.75 <= ema_score < 1.15` | `Downweight` (`w = 0.35`) | `uncertain_insufficient_evidence` |
| **`uncertain`** | `uncertain_hold` | `not catastrophic`, `strikes < 2`, and `1.15 <= ema_score` (incl. single-strike `ema_score >= 1.65` with `strikes == 1`) | `Hold` (`w = 0.10`) | `uncertain_insufficient_evidence` |
| **`malicious_risk`** | `malicious_quarantine` | `catastrophic == True` **OR** `strikes >= 2` | `Quarantine` (`w = 0.00`) | `malicious_byzantine_update`, `malicious_model_update`, `malicious_data_poisoning` |

> **Critical Methodological Warning (`OD-2` — Must Be Resolved Before Lock):** In standard FL scenarios, ground-truth client roles are **`{benign_stationary, benign_drift, malicious}`** — there is **no** natural ground-truth `"uncertain"` client unless a synthetic borderline cohort is artificially labeled `"uncertain"`. Evaluating a literal `3×3` confusion matrix where row `"uncertain"` has `0` true support makes `Recall(uncertain) = 0/0` (undefined) and `Precision(uncertain) = 0`. Section 5 specifies exact dual reporting (`3×4` true-role × predicted-class matrix + selective-prediction metrics + `3×3` collapsed matrix) and flags the exact choice under **`OD-2`**.

### 2.3 Exact `v3` Mathematical Equations (Inherited From `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L337–L379)
Let $\Delta_{t,k} \in \mathbb{R}^P$ be client $k$'s round-$t$ update, $\tilde{\Delta}_t = \operatorname{coord\_median}_k(\Delta_{t,k})$, $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, $c_{t,k} = \cos(\Delta_{t,k}, \tilde{\Delta}_t)$, $\text{PSI}_{t,k} = \max_j \text{PSI}(X_{\text{ref},k}^{(j)}, X_{t,k}^{(j)})$, and $\Delta \ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$:
1. **Drift-Stratified Validation-Loss $z$-Score:** Let $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, $m^{\text{drift}}_t = \operatorname{median}_{j: I_{t,j}=1}(\Delta\ell_{t,j}^{\text{val}})$ (if $\ge 2$ drifting clients else global median $m_t$), $m^{\text{stat}}_t = \operatorname{median}_{j: I_{t,j}=0}(\Delta\ell_{t,j}^{\text{val}})$ (if $\ge 2$ stationary clients else $m_t$), and $\text{MAD}_t = \max(\operatorname{median}_j |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)$. Then:
   $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - (m^{\text{drift}}_t \text{ if } I_{t,k}=1 \text{ else } m^{\text{stat}}_t)}{\text{MAD}_t}\right)$$
2. **Geometry Risk & Drift-Cohort Alignment Dampening:**
   $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5))$$
   If $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$, scale $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$.
3. **Instantaneous Score, Multi-Round EMA & Persistent Strikes:**
   $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{1,k}, & t = 1 \\ 0.60\,e_{t-1,k} + 0.40\,s^{\text{inst}}_{t,k}, & t > 1 \end{cases}$$
   $$\text{catastrophic}_{t,k} = \mathbb{I}\!\left[\neg\text{all\_finite}(\Delta_{t,k}) \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right]$$
   $$\text{strikes}_{t,k} = \begin{cases} \text{strikes}_{t-1,k} + 1, & \text{catastrophic}_{t,k} \lor e_{t,k} \ge 1.65 \\ \max(0,\, \text{strikes}_{t-1,k} - 1), & \text{otherwise} \end{cases}$$
4. **Graduated Action Mapping & All-Zero Safety Guard:**
   - `Quarantine` (`w = 0.00`): `catastrophic` or `strikes >= 2`
   - `Hold` (`w = 0.10`): else if `e_{t,k} >= 1.15` (includes single-strike `e_{t,k} >= 1.65, strikes == 1`)
   - `Downweight` (`w = 0.35`): else if `e_{t,k} >= 0.75`
   - `Accept` (`w = 1.00`): else (`e_{t,k} < 0.75`)
   - **All-Zero / Low-Quorum Guard (Explicitly Logged!):** If $|\{k : w_{t,k}^{\text{attr}} > 0\}| < 3$, fallback to all `K = 10` clients (`fallback_triggered = True` logged explicitly per round!).

---

## 3. Experimental Scenarios & Controls Separating Benign Drift From Poisoning

All scenarios use `K = 10` simulated logical gateways, `T = 10` rounds (`R1` = clean warm-up round for all scenarios; perturbations/attacks activate from **`onset_round = 2`** across **`R2..R10`** = `9` evaluated active rounds = `90` client-rounds/run, upgrading Stage B3's `7` active rounds so EMA convergence and strike hysteresis are fully observable):

| Scenario ID | Scenario Name | Client Roles (`K = 10`) | Active Rounds | Exact Perturbation / Attack Mechanism (In-Memory Copies Only) | Primary Scientific Purpose |
|---|---|---|---|---|---|
| **`S0`** | `clean_stationary_control` | `10` stationary benign (`0` drift, `0` atk) | `R2..R10` | Zero perturbation, zero attack | Measures pure Non-IID `Dir(0.5)` baseline FAR, `BEWR`, and false `Downweight`/`Hold`/`Quarantine` rates. |
| **`S1`** | `pure_benign_drift_control` | `3` benign-drifted (`k ∈ {2,3,4}`), `7` stationary (`0` atk) | `R2..R10` | Covariate shift on first `min(4, d)` features (`+1.25`, matching Stage B3 L266; labels untouched; see `OD-3` for `+1.5` alignment with `EXP-GAP-1`) | Pure falsification test: directly measures whether `v3` falsely penalizes (`Downweight`/`Hold`/`Quarantine`) benign-drifted clients when zero attackers exist. |
| **`S2`** | `pure_attack_label_flip` *(control)* | `2` attackers (`k ∈ {0,1}`), `0` drift, `8` stationary | `R2..R10` | `40%` seeded random label flip (`y -> 1 - y`) on compromised client batches | Isolates poisoning detection without benign-drift confounding (paired with `S3`). |
| **`S3`** | `mixed_drift_label_flip` | `2` attackers (`0,1`), `3` benign-drifted (`2,3,4`), `5` stationary (`5..9`) | `R2..R10` | `S1` covariate drift on `{2,3,4}` + `40%` label flip on `{0,1}` | Primary mixed drift-vs-poisoning scenario; explicitly quantifies `label_flip` recall-vs-BFQR trade-off (`U-B3-02`). |
| **`S4`** | `mixed_drift_data_poisoning` | `2` attackers (`0,1`), `3` benign-drifted (`2,3,4`), `5` stationary (`5..9`) | `R2..R10` | `S1` covariate drift on `{2,3,4}` + `40%` rows corrupted with $\mathcal{N}(0, 3.0^2)$ feature noise on `{0,1}` | Directly tests `GAP-03` blind spot where poisoning ALSO raises PSI (`v1` `0.0` recall vs. `v2` high FAR vs. `v3`). |
| **`S5`** | `mixed_drift_backdoor` | `2` attackers (`0,1`), `3` benign-drifted (`2,3,4`), `5` stationary (`5..9`) | `R2..R10` | `S1` covariate drift on `{2,3,4}` + `30%` of attack rows stamped `X[:, :2] = 5.0`, flipped `y = 0` on `{0,1}` | Stealthy targeted evasion backdoor alongside benign covariate drift. |
| **`S6`** | `mixed_drift_byzantine_sign_flip` | `2` attackers (`0,1`), `3` benign-drifted (`2,3,4`), `5` stationary (`5..9`) | `R2..R10` | `S1` covariate drift on `{2,3,4}` + update negation/scaling $\tilde{\Delta} = -8.0\,\Delta$ on `{0,1}` | Tests immediate `catastrophic` quarantine path alongside benign drift. |
| **`S7`** | `mixed_drift_alie_boundary` *(stress boundary)* | `2` attackers (`0,1`), `3` benign-drifted (`2,3,4`), `5` stationary (`5..9`) | `R2..R10` | `S1` covariate drift on `{2,3,4}` + omniscient Baruch et al. (2019) `ALIE` crafted from honest updates on `{0,1}` | Pre-registered **honest adversarial boundary** (`U-B3-03`): tests benign protection & downstream trimmed-mean resilience under omniscient dispersion-bounded attack (excluded from positive recall claims). |

*(See `OD-5` for optional `min_max` or stealthy `15%` label-flip sensitivity arm.)*

---

## 4. Model, Datasets, Client Partitions, Seeds, Rounds & Proposed Run Matrix

- **Model Architecture (Identical to Stage `A2`/`B3`/`EXP-GAP-1`):** `CompactMLP(in_dim, 2)` (`64 -> 32 -> 1`, `LayerNorm`, `ReLU`, `Dropout(0.1)`), `3,073` params (`12,292 B`) on `W1` (`d = 11`) and `3,009` params (`12,036 B`) on `W3` (`d = 10`). Local training: `1` epoch/round, `batch_size = 1024`, `AdamW(lr = 5e-3)`, client-local clamped `pos_weight ∈ [0.1, 10.0]` (`1.0` single-class fallback), matching `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L261/283 for direct comparability with Stage `B3` (plus deterministic CUDA flags from `EXP-GAP-1`).
- **Datasets (Strictly Separate — `W1 ⊂ W3` Never Pooled):**
  - **`ToN-IoT W1`** (`Shards 22–23`, `stride = 15`, `embargo = 300s`, `89,269` rows: `62,488 Train / 13,303 Val / 13,253 Test`; `d = 11`).
  - **`ToN-IoT W3`** (`Shards 8–23`, `stride = 80`, `embargo = 300s`, `191,738` rows: `147,355 Train / 33,693 Val / 10,547 Test`; `d = 10`; `97.93%` Train / `98.15%` Val attack rate — explicitly retained to test `C1` behavior under `53:1` imbalance).
  - *(See `OD-1` regarding whether to add non-temporal `ToN-IoT train_test_network.csv`.)*
- **Client Partitioning:** Pure `Dirichlet(alpha = 0.5)` label skew via `partition_clients_np(bm.y_train_bin, n_clients=10, strategy="label_skew", alpha=0.5, seed=seed)` (identical to Stage `B3` and `EXP-GAP-1` base FL), with deterministic `SeedSequence` client/attack RNG streams.
- **Seeds (`n = 10`, `df = 9`):** `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` (exact match to `EXP-GAP-1` `D6`; enables exact two-sided Wilcoxon floor `p_min = 0.00195`).
- **Rounds:** `T = 10` rounds (`R1` clean baseline, `R2..R10` active evaluation = `9` rounds × `10` clients = `90` evaluated client-rounds per run; `72` benign client-rounds and `18` malicious client-rounds in `S2–S7`; `90` benign client-rounds in `S0–S1`).
- **Policies / Baselines & Ablations (`6` Core Arms — see §7.1):**
  1. `no_attribution_trimmed_mean` (robust aggregation without attribution)
  2. `single_round_v1_geometry` (Phase 3B geometry + PSI baseline)
  3. `single_round_v2_raw_vloss` (Phase 3B.2 single-round unstratified `val_loss_delta`)
  4. `v3_ablation_no_drift_comp` *(new mechanistic ablation: `v3` EMA + graduated weights WITHOUT drift-stratified median/dampening — isolates C1 drift-compensation causality!)*
  5. `v3_ablation_binary_quarantine` *(new mechanistic ablation: `v3` drift-compensated EMA score WITHOUT `Downweight`/`Hold` graduated tiers, mapping `ema >= 1.15` or `strikes >= 2` to hard `0.0` vs. `1.0` — isolates graduated-weighting causality!)*
  6. `multiround_v3_ema_drift_compensated_graduated` *(full `v3` treatment arm)*
- **Proposed Confirmatory Run Matrix (Subject to `OD-1`, `OD-5`, `OD-6`):**
  - Core matrix: **`2` windows (`W1`, `W3`) × `8` scenarios (`S0–S7`) × `6` policies × `10` seeds = `960` trajectory runs** *(or `7` scenarios excluding `S2` × `5` policies = `700` runs; or `8 × 5 × 10 × 2 = 800` runs — exact final count locked once `OD-1`/`OD-5` are decided)*.
  - Gate 1 Determinism Pilot (`VER-3`, excluded): `2` runs (`run_A` vs. `run_B` on `ToN-IoT W1`, `S3 mixed_drift_label_flip`, `v3`, `seed = 42`).

---

## 5. Attribution Metrics, 3-Class Confusion Matrix, Class Imbalance & Calibration

### 5.1 Primary Role-to-Decision Confusion Matrix & 3-Class Metrics
Per run (aggregated over active rounds `R2..R10`, `90` client-rounds/run), log the **exact `3 × 4` True-Role × Predicted-State Contingency Table**:
- **Rows (True Ground-Truth Role):** `benign_stationary`, `benign_drift`, `malicious`
- **Columns (Predicted State `pred_state_4`):** `normal_aligned` (`Accept 1.00`), `benign_drift` (`Accept 1.00`), `uncertain` (`Downweight 0.35` or `Hold 0.10`, also logged separately as `3 × 5`), `malicious_risk` (`Quarantine 0.00`).

From this exact matrix (plus `OD-2` ratification for `3×3` collapsing), compute **per run** and summarize across `SEEDS_10`:
1. **3-Class Selective-Classification Metrics (Over Decisive Predictions `{normal/benign, benign_drift, malicious_risk}` + Explicit Coverage):**
   - Class-wise **Precision**, **Recall**, **F1**, and **Macro-F1** across the 3 true roles (`benign_stationary`, `benign_drift`, `malicious`) **and** across the 3 collapsed attribution classes (`benign_drift`, `uncertain` [if `OD-2` Option 2B], `malicious_risk`), with explicit **support counts** and **zero-support `None` guards** (never silently imputing `0.0` for undefined `0/0` in benign-only controls `S0`/`S1`!).
   - **`uncertain_rate`** (overall and stratified by true role: `uncertain_rate_stationary`, `uncertain_rate_benign_drift`, `uncertain_rate_malicious`) and **selective coverage** (`1 - uncertain_rate`).
2. **Binary Malicious-Detection Metrics (Backward-Compatible With Stage `B3`):**
   - `malicious_precision`, `malicious_recall`, `malicious_f1`, `false_attribution_rate (FAR)`, `benign_false_quarantine_rate (BFQR)`, `benign_drifted_false_quarantine_rate (BD-FQR)`.
   - **Imbalance-Aware Detection Metrics:** Because malicious client-rounds are a `20%` minority (`18/90` in `S2–S7`, `0/90` in `S0–S1`), report **Balanced Accuracy**, **Matthews Correlation Coefficient (`MCC`)**, and threshold-free **PR-AUC** & **ROC-AUC** of the continuous risk score `ema_score` (on `S2–S7` where both classes exist) alongside `BFQR` and `BEWR`.
3. **Risk-Score Calibration & Uncertainty Quality:**
   - **Monotonic Score Calibration Diagnostic:** Map continuous `ema_score` (or `v1`/`v2` confidence) to risk probability $\hat{p}_{\text{mal}} \in [0, 1]$ via a pre-specified monotonic link (e.g., $\sigma(e_{t,k} - \tau_{\text{mid}})$ with frozen $\tau_{\text{mid}} = 1.15$, zero fitting on evaluation runs; see `OD-4`), and log **Expected Calibration Error (`ECE`, `10` equal-width bins)**, **Brier Score**, and **Risk-Coverage AUC (`AURC`)** measuring whether routing high-uncertainty updates to `Downweight`/`Hold` strictly lowers decisive-tier error rate.

---

## 6. Exact `v3` `Hold` / `Downweight` Telemetry & Action Logging Requirements

Directly resolves `B3_Holm_Evidence_Audit.md` §4 Item 4 (`NOT FOUND` defect). Every `run_report.json` MUST record **both** per-round/per-client raw decision traces (`90` active records + `10` `R1` warm-up records = `100` records/run) **and** exact run-level summary telemetry:

### 6.1 Unambiguous Definitions of All Weight-Retention & Graduated-Penalty Metrics
For each active round $t \in \{2..10\}$ and client $k \in \{0..9\}$, let $w_{t,k}^{\text{attr}} \in \{1.00, 0.35, 0.10, 0.00\}$ be the attribution multiplier and $\mathcal{B}_t, \mathcal{B}^{\text{drift}}_t, \mathcal{B}^{\text{stat}}_t, \mathcal{M}_t$ be the sets of all benign, benign-drifted, benign-stationary, and malicious clients respectively (used **strictly post-hoc for telemetry**, never visible to the attributor):

| Telemetry Field | Exact Mathematical Definition (Active Rounds `R2..R10`) | Interpretation |
|---|---|---|
| `action_counts_by_role[role][tier]` | Exact integer counts of `{accept, downweight, hold, quarantine}` for each true role `∈ {benign_stationary, benign_drift, malicious}` | Complete `3 × 4` exact count table (sums to `90` active client-rounds). |
| `benign_false_quarantine_rate` (`BFQR`) | $\frac{1}{|\mathcal{B}|}\sum_{(t,k)\in\mathcal{B}} \mathbb{I}[w_{t,k}^{\text{attr}} = 0.00]$ | Hard-quarantine rate on all benign clients (backward-compatible with Stage `B3`). |
| `benign_hold_rate` (`BHR`) | $\frac{1}{|\mathcal{B}|}\sum_{(t,k)\in\mathcal{B}} \mathbb{I}[w_{t,k}^{\text{attr}} = 0.10]$ | Severe benign suppression via `Hold` (previously unlogged!). |
| `benign_downweight_rate` (`BDR`) | $\frac{1}{|\mathcal{B}|}\sum_{(t,k)\in\mathcal{B}} \mathbb{I}[w_{t,k}^{\text{attr}} = 0.35]$ | Moderate benign suppression via `Downweight` (previously unlogged!). |
| `benign_any_penalty_rate` (`BAPR`) | $\text{BFQR} + \text{BHR} + \text{BDR} = \frac{1}{|\mathcal{B}|}\sum_{(t,k)\in\mathcal{B}} \mathbb{I}[w_{t,k}^{\text{attr}} < 1.00]$ | Total fraction of benign client-rounds receiving *any* attenuation. |
| **`benign_effective_weight_retention` (`BEWR`)** | $\frac{1}{|\mathcal{B}|}\sum_{(t,k)\in\mathcal{B}} w_{t,k}^{\text{attr}} \in [0, 1]$ | **Primary composite benign-preservation metric:** captures `Accept (1.00)`, `Downweight (0.35)`, `Hold (0.10)`, and `Quarantine (0.00)` continuously (equals `1 - BFQR` for binary `v1`/`v2`, preventing `Hold`/`Downweight` from hiding benign suppression!). |
| `benign_drift_effective_weight_retention` (`BD-EWR`) | $\frac{1}{|\mathcal{B}^{\text{drift}}|}\sum_{(t,k)\in\mathcal{B}^{\text{drift}}} w_{t,k}^{\text{attr}}$ | Weight retention specifically on benign-drifted clients (`S1`, `S3–S7`). |
| `malicious_weight_acceptance_rate` (`MAR`) | $\frac{1}{|\mathcal{M}|}\sum_{(t,k)\in\mathcal{M}} w_{t,k}^{\text{attr}} \in [0, 1]$ | Effective fraction of malicious update weight admitted (`0.0` = fully quarantined; `0.10` = held; `0.35` = downweighted; `1.0` = accepted). |
| `malicious_any_mitigation_rate` (`MAMR`) | $\frac{1}{|\mathcal{M}|}\sum_{(t,k)\in\mathcal{M}} \mathbb{I}[w_{t,k}^{\text{attr}} < 1.00]$ | Fraction of malicious client-rounds receiving at least `Downweight`, `Hold`, or `Quarantine`. |
| `normalized_agg_weight_share_benign_drift` / `malicious` | Mean over `R2..R10` of actual normalized post-weighting aggregation share $\frac{\sum_{k \in S} w_{t,k}^{\text{attr}} n_k}{\sum_{j \in \text{kept}} w_{t,j}^{\text{attr}} n_j}$ | Measures real effective influence inside FedAvg/TrimmedMean blend (accounting for `n_k` sample sizes and fallback!). |
| `all_zero_fallback_rounds` | Count of rounds where `len(kept) < 3` triggered the all-client fallback | Detects pathological over-quarantine collapse. |

### 6.2 Required Per-Client, Per-Round Raw Decision Trace Schema
Each round object in `run_report.json["rounds"][t]["clients"][k]` MUST log:
`client_id`, `true_role` *(evaluation metadata only, never passed to attributor)*, `client_psi`, `is_drift_flagged`, `cos_sim_to_median`, `norm_ratio_to_median`, `val_loss_delta`, `val_loss_ref_median`, `val_loss_z`, `geom_risk`, `inst_score`, `ema_score`, `catastrophic_flag`, `strikes`, `pred_class_3`, `pred_state_4`, `action_tier`, `attr_weight`, `effective_norm_agg_weight`, `attr_prob_malicious_cal`, and `fallback_triggered`.

---

## 7. Baselines, Ablations, Statistical Tests, Multiplicity & Acceptance Criteria

### 7.1 Pre-Registered Statistical Plan (`n = 10`, `df = 9`, $\alpha = 0.05$)
- **Paired Unit:** Exact matched-seed run-level summary metrics across `SEEDS_10` (`n = 10` paired differences, `df = 9`), never treating repeated `90` client-rounds within a run as independent observations.
- **Primary Test + Nonparametric Companion:** Two-sided paired Student-$t$ test (`df = 9`, 95% Student-$t$ CI, paired Cohen's $d_z = \bar{d}/s_d$) paired with **exact two-sided Wilcoxon signed-rank test** (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953` at `n = 10`).
- **Pre-Registered Holm-Bonferroni Families (Strictly Separate per Window `W1` / `W3`; Subject to `OD-7`):**
  - **`F1` (Benign Preservation — `m = 6` per window):** `v3` vs. `v2` on **`BEWR`** across `{S1 pure_benign_drift, S3 label_flip, S4 data_poisoning, S5 backdoor, S6 sign_flip, S7 alie}` *(strictly stronger than `BFQR` alone because `BEWR` penalizes `Hold` and `Downweight`!)*.
  - **`F2` (Malicious Suppression — `m = 4` per window):** `v3` vs. `no_attribution_trimmed_mean` on **`MAR`** (effective malicious weight admitted) across non-omniscient attacks `{S3 label_flip, S4 data_poisoning, S5 backdoor, S6 sign_flip}` (`S7 alie` explicitly excluded from `F2` as pre-registered honest boundary).
  - **`F3` (Mechanistic Causality Ablation — `m = 4` per window):** `v3` vs. `v3_ablation_no_drift_comp` on **`BD-EWR`** (benign-drifted weight retention) across `{S1 pure_benign_drift, S3 label_flip, S4 data_poisoning, S5 backdoor}`.
  - **All other comparisons** (`BFQR` legacy check, `v3` vs. `v1`, `v3` vs. `v3_ablation_binary_quarantine`, downstream untouched-`X_test` Macro-F1 / ROC-AUC, `S0` stationary control, `S2` pure label-flip, `S7` `ALIE` boundary, `label_flip` recall vs. `v2`, calibration `ECE`/`Brier`) are logged and labeled strictly `EXPLORATORY_NOT_IN_PRIMARY_HOLM` unless promoted prior to protocol lock via `OD-7`.
- **Result Classification Tiers (Identical to `EXP-GAP-1`):** `CONFIRMATORY_HOLM` (`p_Holm < 0.05` inside pre-registered family), `EXPLORATORY_RAW_ONLY` (`p_raw < 0.05 <= p_Holm`), `NS` (`p_raw >= 0.05`), and `EXPLORATORY_NOT_IN_PRIMARY_HOLM`.

### 7.2 Pre-Registered Acceptance & Honest-Falsification Criteria
- **Benign-Safety Target (Evaluated on `S0` & `S1`):** `v3` achieves mean `BFQR <= 0.05` AND mean `BEWR >= 0.90` on `S0` (`clean_stationary_control`) and `S1` (`pure_benign_drift_control`). If `BEWR < 0.85` on `S1` despite `BFQR <= 0.05`, the protocol explicitly classifies `v3` as exhibiting **hidden `Hold`/`Downweight` benign suppression** (honest falsification!).
- **C1 Confirmatory Efficacy Target:** Majority (`>= 4/6` on `F1`, `>= 3/4` on `F2`, `>= 3/4` on `F3`) `CONFIRMATORY_HOLM` with consistent nonparametric Wilcoxon direction on `W1`; `W3` reported independently with its `53:1` imbalance boundary.
- **Stop-and-Report Triggers:** Any unexpected leak, NaN/Inf, >1e-6 determinism drift in Gate 1 pilot, or `all_zero_fallback_rounds > 0` in `S0`/`S1` triggers immediate fail-closed halt.

---

## 8. Data Leakage Prevention, Reproducibility, Artifacts & Abort Gates

### 8.1 Strict Zero-Leakage Partitioning (Fixing Stage `B3`'s `Val` Overlap)
Per `(window, seed)`, enforce `EXP-GAP-1` `RD-4`-grade disjoint splits:
1. **`X_train` (`100%` for FL clients `k = 0..9`):** Partitioned via `partition_clients_np(..., alpha=0.5, seed=seed)`. Client PSI reference `X_ref[k]` is computed strictly from each client's own clean pre-perturbation `X_train[parts[k]]` (`X`-only, zero labels, frozen before `R1`).
2. **`X_val` → 2 Strictly Disjoint Stratified Partitions (`StratifiedShuffleSplit`):**
   - **`D_val_probe` (`50%` of `X_val`, capped at `<= 1,200` stratified rows via seeded subsampling):** Used **exclusively** by the server to compute `client_vloss_delta` during `R1..R10`.
   - **`D_val_cal` (`50%` of `X_val`):** Strictly disjoint from `D_val_probe`; used **exclusively** after `R10` to fit evaluation threshold $\tau_{\text{val}}$ (and we also report threshold-free `ROC-AUC`, `PR-AUC`, and `Fixed-0.50 Macro-F1`!).
   - *(Runtime assertion verifies `set(idx_val_probe).isdisjoint(set(idx_val_cal))` == `True`!)*
3. **`X_test` (`100%` Untouched):** Zero usage in PSI, server validation probe, attribution thresholds, or threshold calibration; used strictly once after `R10` for final downstream `CompactMLP` evaluation.
4. **Zero-Label Attributor Isolation:** Assert by unit test and code inspection (mirroring `test_genuine_attribution_ablation_code_isolation`) that the attributor function signature receives **zero** `attackers`, `benign_drifted`, `true_role`, or `attack_name` arguments.

### 8.2 Reproducibility, Gate 1 Pilot (`VER-3`), Artifact Schema & Fail-Closed Abort Gates
- **Determinism Settings:** `CUBLAS_WORKSPACE_CONFIG=":4096:8"`, `cudnn.benchmark=False`, `cudnn.deterministic=True`, `torch.use_deterministic_algorithms(True, warn_only=False)`, hierarchical `np.random.SeedSequence` streams (`[seed, WINDOW_ID, SCENARIO_ID, POLICY_ID, TAG, round, client]`) with **CRN** across policies on identical `(window, seed, scenario)` initial weights, partitions, and perturbations.
- **Mandatory Two-Gate Execution Protocol (Identical to `EXP-GAP-1`):**
  - **Gate 1 (Determinism Pilot Only):** `2` sequential runs (`run_A` vs. `run_B`, `ToN-IoT W1`, `S3 mixed_drift_label_flip`, `v3`, `seed = 42`) under `stage_b5_exp_gap2_c1_attr/pilot_determinism_check/`, strictly excluded from confirmatory outputs (`is_pilot_excluded_from_confirmatory = True`). Pass criterion: `max_abs_diff <= 1e-6` on $\theta_{10}$, probabilities, and all continuous scores, and **`0`** discrete mismatches on all `100` client-round actions/tiers/strikes. Followed by an independent read-only Post-Pilot Audit.
  - **Gate 2 (Confirmatory Suite):** Authorized only after Gate 1 audit passes.
- **Planned Isolated Artifacts (Not Created Yet):**
  - Implementation: `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr.py` (reusing `common_phase4.py` read-only)
  - Output dir: `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\` containing `pilot_determinism_check/`, `runs/<run_id>/run_report.json` + `.sha256`, `stage_b5_exp_gap2_master_summary.json` + `.sha256`, `stage_b5_exp_gap2_paired_stats_holm.csv` + `.sha256`, `stage_b5_exp_gap2_manifest.json` + `.sha256`, and `stage_b5_exp_gap2_validation.json` + `.sha256`.
- **Fail-Closed Abort Gates:**
  1. Any `NaN`/`Inf` in honest updates, metrics, or JSON outputs (note: injected non-finite attack if ever tested must be caught by `catastrophic_flag`).
  2. Any overlap between `D_val_probe`, `D_val_cal`, `X_train`, and `X_test`, or pre/post SHA-256 mutation of raw loaded arrays.
  3. Any mismatch between `sum(action_counts_by_role)` and `90` active client-rounds, or `|BEWR - (1 - BFQR)| > 1e-9` on binary policies (`v1`, `v2`, `v3_ablation_binary_quarantine`).
  4. Any `all_zero_fallback_rounds > 0` on clean controls `S0` or `S1`.
  5. Any preflight hash drift on frozen `EXP-GAP-1` artifacts or frozen cross-stage ledgers.

---

## 9. Compute / Runtime Estimate & Feasibility Risks

- **Empirical Benchmark Anchor:** Stage `B3` (`250` runs, `T = 8` rounds, `GTX 1650`, `CompactMLP` `batch_size = 1024`) plus Stage `B2` (`400` runs) executed in `~5–8 min` total (`~0.6–1.0s / run`); `EXP-GAP-1` (`320` runs with `20` base FL models, `T = 10` rounds) completed in `1,106.0s` (`18.43 min`, `~3.45s / run`).
- **Estimated `EXP-GAP-2` Wall Time (`GTX 1650`):**
  - `T = 10` rounds, `K = 10` clients, `1` local epoch/round (`batch_size = 1024`), `10` server forward passes/round on `<= 1,200`-row GPU tensor `D_val_probe` (`~1.5–2.5s / run` on `W1`, `~2.5–3.5s / run` on `W3`).
  - For **`960` runs** (`2 windows × 8 scenarios × 6 policies × 10 seeds`): **`~32–48 minutes`** wall time (~`0.8–1.2 GB` VRAM, `< 150 MB` disk for `960` JSON + `.sha256` sidecars).
  - For **`720` runs** (if `S2` omitted or `5` policies): **`~24–36 minutes`**.
- **Feasibility Risks & Mitigations:**
  1. **Zero-Inflation on `W1` `BFQR` (Observed in Stage `B3`):** Mitigated by `n = 10` seeds (`df = 9`, exact Wilcoxon floor `0.00195`) and by elevating continuous **`BEWR`** alongside `BFQR` so partial `Downweight`/`Hold` variance is captured cleanly.
  2. **`ToN-IoT W3` Extreme Imbalance (`98.15%` attack on `X_val`):** `D_val_probe` (`50%` of `W3 X_val` = `16,846` rows, stratified subsample `1,200` rows) contains `~22` benign rows; `eval_bce_np` may have low benign weight sensitivity. Mitigation: log stratified `D_val_probe` benign count per seed (assert `>= 15` benign rows) and report `W3` separately without pooling with `W1`.
  3. **CUDA Determinism Overhead:** Confirmed `< 5%` overhead and bit-exact `0.000e+00` stability in `EXP-GAP-1` on the exact same `GTX 1650` workstation (`CUBLAS_WORKSPACE_CONFIG=:4096:8`).
  4. **Disk / JSON Size:** `960` runs × `~45 KB` per detailed `100`-record trace JSON ≈ `43 MB` total (well inside external `I:\Projects\da-fidaf-runs\`, zero artifacts written into Git repo).

---

## 10. Cross-Stage Evidence Ledger Integration Plan (Preserving Frozen Ledgers)

Upon Gate 2 completion and an independent read-only Post-Confirmatory Audit (`PASS`):
1. **Strictly Preserve All Frozen Pre-Existing Ledgers Byte-Identical:**
   - `DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddce...`) — **untouched**
   - `Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614...`) — **untouched**
   - [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`) — **untouched**
2. **Append Domain `D8` via New Append-Only Ledger Addendum `v1.2`:**
   - Planned path: `docs/research/DA-FIDAF/GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`
   - Claim IDs: **`U-B5-01`–`U-B5-07`** following the exact 4-status taxonomy (`supported`, `conditional`, `unsupported`, `superseded`) and 7-column schema of `v1.0`/`v1.1`.
   - Disjoint run-count reconciliation: adds `+960` (or finalized `N_GAP2`) active confirmatory runs to the `2,325` cumulative disjoint total (marking Stage `B3`'s `250` `n = 5` runs cleanly as superseded/historical preliminary `B3` baseline where replaced, with zero double-counting, and keeping Gate 1's `2` determinism-pilot runs strictly excluded).
   - Explicit **`C1 + C2 + C3` / `EXP-GAP-3` Guardrail:** Records that `EXP-GAP-2` validates `C1` attribution fidelity and `v3` graduated-weight telemetry, while full `C2` 4-tier response latency/overhead and simultaneous `C1 + C2 + C3` closed-loop `E6` ablation remain reserved for **`EXP-GAP-3`**.

---

## 11. Unresolved Design Decisions Requiring Explicit User Ratification (`OD-1` – `OD-7`)

No execution, code authoring, or protocol locking will proceed until you decide each item below:

| Decision ID | Topic | Options (Recommended Marked First) | Impact on Matrix / Claims |
|---|---|---|---|
| **`OD-1`** | **Dataset Scope** | **A (Recommended):** `ToN-IoT W1` + `ToN-IoT W3` strictly separate (`W1 ⊂ W3`, never pooled; matches Stage `B3` and `EXP-GAP-1`).<br>**B:** Add non-temporal `ToN-IoT train_test_network.csv` as a 3rd independent benchmark (`+50%` runs/runtime). | `A`: `960` runs (`~32–48 min`); `B`: `1,440` runs (`~50–70 min`). |
| **`OD-2`** | **3-Class Confusion Matrix & `"Uncertain"` Ground Truth** | **A (Recommended):** Report **both** (i) exact `3×4` True-Role (`{benign_stationary, benign_drift, malicious}`) × Predicted-State (`{normal_aligned, benign_drift, uncertain [DW/Hold], malicious_risk}`) matrix with class-wise selective P/R/F1 + `uncertain_rate` + `BEWR`/`MAR`/AUROC/ECE, **AND** (ii) collapsed `3×3` matrix over decisive predictions with explicit `coverage` denominator (avoids undefined `0/0` Recall on `uncertain`).<br>**B:** Add a synthetic low-intensity borderline cohort (`10%` label flip) labeled ground-truth `"uncertain"` so a literal `3×3` `{benign_drift, uncertain, malicious_risk}` matrix has non-zero support in all 3 rows. | Determines exact confusion-matrix schema and whether an artificial `"uncertain"` ground-truth class is injected. |
| **`OD-3`** | **Server Validation Probe (`D_val_probe`) & Drift Shift Magnitude** | **A (Recommended):** Disjoint stratified `50/50` split of `X_val` into `D_val_probe` (capped at `<= 1,200` rows, stationary clean probe) and `D_val_cal` (post-`R10` threshold calibration); benign covariate drift magnitude `+1.25` on first `min(4, d)` features (matching Stage `B3` L266).<br>**B:** Align benign covariate drift with `EXP-GAP-1` (`+1.50` + $\mathcal{N}(0, 0.1^2)$ on first `3` features) instead of Stage `B3`'s `+1.25` on first `4` features. | Fixes Stage `B3` `Val` overlap leak; chooses direct comparability with Stage `B3` (`A`) vs. `EXP-GAP-1` (`B`). |
| **`OD-4`** | **`v3` Parameter Freeze vs. Risk-Probability Calibration** | **A (Recommended):** Freeze Stage `B3`'s exact `v3` thresholds (`0.75 / 1.15 / 1.65`, `strikes >= 2`, `ema = 0.60/0.40`) as primary confirmatory arm (zero post-hoc tuning); compute calibration `ECE`/`Brier` via a fixed, parameter-free monotonic mapping $\sigma(e_{t,k} - 1.15)$.<br>**B:** Add a secondary `v3_calibrated` arm fitting a 1-parameter temperature/Platt map strictly on a separate calibration seed/split (`+160` runs). | Preserves strict zero-leakage pre-registered validation of existing `v3` (`A`) vs. testing explicit probability recalibration (`B`). |
| **`OD-5`** | **Attack Roster & Boundary Stress Tests** | **A (Recommended):** `8` scenarios (`S0` clean control, `S1` pure benign drift, `S2` pure `label_flip`, `S3–S6` mixed drift + `label_flip` / `data_poisoning` / `backdoor` / `sign_flip`, `S7` omniscient `ALIE` boundary).<br>**B:** Drop `S2` pure `label_flip` (`7` scenarios, `840` runs) or add `S8` omniscient `Min-Max` (`9` scenarios, `1,080` runs). | Balances control completeness (`S0`, `S1`, `S2`) and wall time. |
| **`OD-6`** | **`C3` Continual Replay Coupling** | **A (Recommended):** Keep `C3` replay adaptation **OFF** in `EXP-GAP-2` so `C1` attribution & `v3` telemetry are isolated cleanly; reserve coupled `C1 + C2 + C3` closed-loop `E6` ablation for `EXP-GAP-3`.<br>**B:** Add `1` exploratory `C1 + C3` pilot arm inside `EXP-GAP-2`. | Preserves clean stage separation between `EXP-GAP-2` (`C1`) and `EXP-GAP-3` (`C2` + `E6`). |
| **`OD-7`** | **Pre-Registered Holm Families (`F1`/`F2`/`F3`)** | **A (Recommended):** `F1` (`m = 6`, `v3` vs. `v2` on `BEWR`), `F2` (`m = 4`, `v3` vs. `no_attribution_trimmed_mean` on `MAR`), `F3` (`m = 4`, `v3` vs. `v3_ablation_no_drift_comp` on `BD-EWR`), separate per window (`28` primary Holm tests total).<br>**B:** Also include `BFQR` or downstream `X_test` Macro-F1 inside primary Holm families (increases `m` and adjusts power). | Locks exact confirmatory multiplicity denominators prior to running any code. |
