# DA-FIDAF `EXP-GAP-2` Protocol — `v3.0` (`C1` Drift-vs-Attack Attribution Fidelity, Complete `v3` Telemetry & Closed-Loop Interface)

**Document Version:** `v3.0` *(Frozen pre-registration protocol promoted from verified [`EXP_GAP_2_Protocol_v2_4_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_4_CANDIDATE.md); all six prior snapshots [`v1.0`](EXP_GAP_2_Protocol_v1_0_DRAFT.md)–[`v2.4`](EXP_GAP_2_Protocol_v2_4_CANDIDATE.md) preserved untouched)*  
**Date:** `2026-11-28`  
**Status:** **`FROZEN PRE-REGISTERED PROTOCOL (v3.0) — EXECUTION REQUIRES EXPLICIT GATE 1 / GATE 2 AUTHORIZATION`** *(Protocol text locked and immutable; no implementation, determinism pilot, confirmatory execution, or Git commit/push authorized without separate explicit user approval)*  
**Repository & Immutable Provenance Anchors:**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780`)
- Preserved `GAP-2` Snapshots (all untouched):
  - [`EXP_GAP_2_Protocol_v1_0_DRAFT.md`](EXP_GAP_2_Protocol_v1_0_DRAFT.md) (`SHA-256: f82b5e6b2704768e9e106b877432ee1b04a9d7a30a6e70357dbd730b5aa92913`)
  - [`EXP_GAP_2_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_0_CANDIDATE.md) (`SHA-256: 4168e36c7b6e37c1df7ab5f8c9249edcff3cdf1474451e079704f38e6e59c41f`)
  - [`EXP_GAP_2_Protocol_v2_1_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_1_CANDIDATE.md) (`SHA-256: 32967fa81a2eb788af02be16bac82821265aeb8b7f6ac494810e1eda50d4c256`)
  - [`EXP_GAP_2_Protocol_v2_2_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_2_CANDIDATE.md) (`SHA-256: 60b4b9cd55c63f0330e00e221b7c55b16b559ab7799f12230c4f6dc92c571dc2`)
  - [`EXP_GAP_2_Protocol_v2_3_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_3_CANDIDATE.md) (`SHA-256: 8ee0c1c3a7b08bfb13ee9e8ee112ed23890e52683eddd271a9e2cb3126a9dd15`)
  - [`EXP_GAP_2_Protocol_v2_4_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_4_CANDIDATE.md) (`SHA-256: 73a6d9e42fe1bbb77dc706a776dfa5dac20d575b66a188017ae5635cf66670ff`)
- Closed `EXP-GAP-1` Anchors (all untouched): [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`0ee5dbd1...`), [`GAP_1_FINAL_EXPERIMENT_REPORT.md`](../GAP-1/GAP_1_FINAL_EXPERIMENT_REPORT.md) (`5ecd6123...`), [`GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-1/GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md) (`625b0489...`), [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`)
- Frozen Pre-GAP-1 Ledgers (both strictly untouched):
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and `I:\Projects\da-fidaf-runs\METHODOLOGY_SCOPE_AND_INTEGRITY_REVIEW.md` §B.1, the original PhD proposal PDF/DOCX (`Methodology v1.0`) is absent on disk. This frozen protocol anchors directly to the highest-authority on-disk specifications (`docs/architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`, `attribution_engine.md`, `risk_aware_aggregation.md`, `EVALUATION_PROTOCOL.md`, `docs/methodology/DA_FIDAF_METHOD_GAP_REGISTER.md`), implemented code (`src/dafidaf/attribution/engine.py`, `src/dafidaf/evaluation/metrics.py`, `I:\Projects\da-fidaf-runs\phase4_phd_execution\common_phase4.py`, `stage_a2_nonlinear_and_personalization.py`, `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` `f673a143...`), and `B3_Holm_Evidence_Audit.md`.

---

## 1. Complete Ratified Decision Log (`13 / 13` Preserved Intact: `OD-1`–`OD-7`, `UR-1`–`UR-6`)

| Decision ID | Ratified Choice | Authoritative Specification Locked Into `v3.0` (FROZEN) |
|---|---|---|
| **`OD-1`** | **`A`** | Evaluate `ToN-IoT W1` (`89,269`) and `ToN-IoT W3` (`191,738`) strictly separately (`W1 ⊂ W3`, never pooled); exclude `train_test_network.csv`. |
| **`OD-2`** | **`2A`** | Dual non-interchangeable matrix reporting: exact `3×5` (`contingency_3x5`) and `3×4` (`contingency_3x4`) true-role × predicted-state contingency matrices + selective P/R/F1/`coverage`/`uncertain_rate` + collapsed decisive `3×3` confusion matrix (`decisive_3x3`) over `{benign_stationary, benign_drift, malicious}` ↔ `{normal_accept, benign_drift_accept, malicious_quarantine}`. Zero synthetic `"uncertain"` ground-truth cohort. |
| **`OD-3`** | **`A`** | Stage `B3`-comparable `+1.25` covariate drift on first `min(4, d)` features (labels untouched, no post-drift clipping) + strictly disjoint `StratifiedShuffleSplit` `D_val_probe` (`1,200` rows) and `D_val_cal` (`W1: 6,652`, `W3: 16,847`) from `X_val` (`X_test` `100%` untouched). |
| **`OD-4`** | **`A`** | Freeze Stage `B3`'s exact `v3` thresholds (`Downweight >= 0.75`, `Hold >= 1.15`, `strike >= 1.65`, `Quarantine: catastrophic or strikes >= 2`, `ema = 0.60/0.40`) and fixed monotonic calibration link $\hat{p}_{\text{mal}} = \sigma(e_{t,k} - 1.15)$ (`0.999999` if `catastrophic`); zero confirmatory tuning. |
| **`OD-5`** | **`A`** | Retain exact `8` scenarios `S0–S7` (`S0` clean stationary control, `S1` pure benign drift control, `S2` pure `label_flip`, `S3–S6` mixed drift + `label_flip`/`data_poisoning`/`backdoor`/`byzantine_sign_flip`, `S7` omniscient Stage `B2/B3` `ALIE` honest stress boundary); no `S8`. |
| **`OD-6`** | **`A`** | Keep `C3` continual replay adaptation **OFF** throughout `EXP-GAP-2` to isolate `C1` attribution and `v3` telemetry cleanly; reserve coupled `C1 + C2 + C3` closed-loop `E6` ablation for `EXP-GAP-3`. |
| **`OD-7`** | **`A`** | Retain `3` pre-registered per-window Holm-Bonferroni families (`F1`, `F2`, `F3`) totaling `28` primary Holm tests (`14` on `W1`, `14` on `W3`; never pooled). |
| **`UR-1`** | **`A`** | Use Stage `B3`'s seeded `4,000`-row global `X_train` PSI reference with `10` quantile bins (`min_edges >= 3`, `eps = 1e-5`, `X`-only, zero labels, frozen before `R1`); self-referential client-partition PSI strictly prohibited. |
| **`UR-2`** | **`A`** | `v3_ablation_binary_quarantine` retains `v3`'s exact quarantine trigger (`catastrophic or strikes >= 2 -> w = 0.00`, else `w = 1.00`) and identical `0.5/0.5` aggregator, isolating solely the removal of intermediate `Downweight (0.35)` and `Hold (0.10)` tiers (§3.3). |
| **`UR-3`** | **`A`** | Match Stage `B3`'s exact executed `0.5 / 0.5` aggregation code (`0.5 * weighted_fedavg + 0.5 * trimmed_mean(trim_ratio=0.15)` when `|kept| >= 5`, else `weighted_fedavg`) and document the stale inline `70/30` comment in `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L416 as a source-code inconsistency without modifying that file. |
| **`UR-4`** | **`A`** | Retain `F3` (`v3` vs. `v3_ablation_no_drift_comp` on `BD-EWR`) at `m = 4` over `{S1, S3, S4, S5}` separately per `W1` and `W3`; keep `S6` and `S7` `BD-EWR` strictly exploratory (`EXPLORATORY_NOT_IN_PRIMARY_HOLM`). |
| **`UR-5`** | **`A`** | Retain Stage `B3`'s exact `100%`-`X_train` partitioning (`W1: 62,488`, `W3: 147,355`) with the global `4,000`-row `X_train` PSI reference. **Explicitly disclose measured raw-row overlap (`~6.40%` `W1` / `~2.71%` `W3`); NEVER describe this PSI design as row-disjoint.** Prioritize direct Stage `B3` comparability and log exact per-client overlap counts/fractions in every run (§4.4). |
| **`UR-6`** | **`A`** | Use a dedicated deterministic RNG stream `np.random.default_rng(np.random.SeedSequence([seed, WINDOW_ID, 301]))` (`WINDOW_ID = {"W1": 1, "W3": 3}`) decoupled from `D_val_probe` / `D_val_cal`, drawing sorted without-replacement indices once per `(window, seed)` (§4.4). |

---

## 2. Research Question, Hypotheses, Scope & Explicit Non-Claims

### 2.1 Research Question & Pre-Registered Directional Hypotheses
- **Primary Research Question (`RQ-GAP2`):** Under Non-IID federated `CompactMLP` training (`Dirichlet alpha = 0.5`, `K = 10` simulated gateways, `n_seeds = 10`) with **zero hidden client role labels**, does frozen multi-round EMA drift-compensated attribution (`v3`) reliably separate benign covariate drift from poisoning/Byzantine attacks — preserving **both** hard-quarantine safety (`BFQR`) and **total effective benign weight retention** (`BEWR`, accounting for `Downweight = 0.35` and `Hold = 0.10`) — while suppressing malicious update weight (`MAR`) and maintaining downstream untouched-`X_test` `CompactMLP` utility?
- **Pre-Registered Directional Hypotheses (Tested Two-Sided at $\alpha = 0.05$ Separately on `W1` and `W3`; `W1 ⊂ W3` Never Pooled; Directional Support Requires `CONFIRMATORY_HOLM_FAVORABLE` per §7.1):**
  - **`H1` (`F1`, `m = 6`/window):** `v3` achieves higher **`BEWR`** (`v3 - v2 > 0`) than `single_round_v2_raw_vloss` across `{S1, S3, S4, S5, S6, S7}`, confirming benign preservation without hidden `Hold`/`Downweight` suppression.
  - **`H2` (`F2`, `m = 4`/window):** `v3` achieves lower **`MAR`** (`v3 - base < 0`) than `no_attribution_trimmed_mean` across all four non-omniscient mixed attacks `{S3, S4, S5, S6}`.
  - **`H3` (`F3`, `m = 4`/window):** `v3` achieves higher **`BD-EWR`** (`v3 - abl > 0`) than `v3_ablation_no_drift_comp` across `{S1, S3, S4, S5}`, isolating the causal effect of drift-stratified validation referencing and cohort-alignment dampening.

### 2.2 Explicit Non-Claims & Scope Boundaries
`EXP-GAP-2` **cannot** support — and explicitly disclaims:
1. Full **`C1 + C2 + C3` closed-loop (`E6`)** validation or coupled `C3` replay under simultaneous attack (`C3` is OFF per `OD-6: A`; owned by `EXP-GAP-3`).
2. `C2` 4-tier graduated response orchestration latency/overhead benchmarking on physical IoT edge hardware (owned by `EXP-GAP-3`).
3. Positive malicious recall on omniscient in-distribution `ALIE` (`S7` is a pre-registered **honest adversarial stress boundary**, excluded from `F2`, per `U-B3-03`).
4. Row-disjoint PSI reference independence from unperturbed training partitions (`UR-5: A` explicitly discloses `~6.40%` `W1` / `~2.71%` `W3` raw-row overlap for Stage `B3` comparability).
5. Pure aggregator-independent attribution comparison in `F1` (`v3` vs. `v2` compares complete Stage `B3`-comparable policies using `0.5/0.5` vs. `FedAvg`; strictly aggregator-matched mechanistic attribution causality is isolated by `F3` and `v3_ablation_binary_quarantine`, §3.4).
6. Formal differential privacy (`dp_enabled = False`), active cryptographic Secure Aggregation (`secure_aggregation_active = False`), natural chronological/conditional concept drift, or `E5` cross-dataset transfer (`HOLD`).

---

## 3. Exact Label Schema, Matrix Semantics, Policy Equations & Aggregation Rules

### 3.1 Three-Layer Label & Action Taxonomy (Never Conflated)
1. **Layer 1 — Ground-Truth Client Role (`true_role`, post-hoc evaluation only, never visible to attributor):** `benign_stationary`, `benign_drift`, `malicious` (strictly `3` roles; zero synthetic `"uncertain"` ground-truth role per `OD-2: 2A`).
2. **Layer 2 — Implemented Action Tier (`action_tier` & pre-fallback weight $w_{t,k}^{\text{attr}}$):** `Accept` (`1.00`), `Downweight` (`0.35`), `Hold` (`0.10`), `Quarantine` (`0.00`).
3. **Layer 3 — Exact Predicted States (`pred_state_5`, `pred_state_4`, `pred_decisive_3`):**

| `pred_state_5` (`3×5` Col) | `pred_state_4` (`3×4` Col) | `pred_decisive_3` (`3×3` Col) | `action_tier` ($w$) | Exact Trigger in `v3` (`OD-4: A`) | Mapping in Other `5` Policies |
|---|---|---|---|---|---|
| `normal_accept` | `normal_accept` | `normal_accept` | `Accept` (`1.00`) | `not catastrophic`, `strikes < 2`, `ema < 0.75`, `client_psi < 0.25` | `not flagged` and `client_psi < 0.25` (`v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution`; maps to `engine.py` `normal_aligned_update`) |
| `benign_drift_accept` | `benign_drift_accept` | `benign_drift_accept` | `Accept` (`1.00`) | `not catastrophic`, `strikes < 2`, `ema < 0.75`, `client_psi >= 0.25` | `not flagged` and `client_psi >= 0.25` (maps to `engine.py` `benign_distribution_drift`) |
| `uncertain_downweight` | `uncertain` | `None` *(abstained)* | `Downweight` (`0.35`) | `not catastrophic`, `strikes < 2`, `0.75 <= ema < 1.15` | Emitted ONLY by `v3` and `v3_ablation_no_drift_comp`; strictly `0` in `v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution` |
| `uncertain_hold` | `uncertain` | `None` *(abstained)* | `Hold` (`0.10`) | `not catastrophic`, `strikes < 2`, `ema >= 1.15` *(incl. single-strike `ema >= 1.65, strikes == 1`)* | Emitted ONLY by `v3` and `v3_ablation_no_drift_comp`; strictly `0` in `v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution` |
| `malicious_quarantine` | `malicious_quarantine` | `malicious_quarantine` | `Quarantine` (`0.00`) | `catastrophic == True` **OR** `strikes >= 2` | `flagged == True` (`v1`, `v2`, `v3_ablation_binary_quarantine`; maps to `engine.py` `malicious_*`); strictly `0` in `no_attribution` |

### 3.2 Exact Dimensions, Semantics & Non-Interchangeability of the Three Matrices
The three matrices serve distinct analytical functions and are **explicitly NOT interchangeable**:

| Matrix Name | Exact Dimensions | Row Semantics (True Role) | Column Semantics (Predicted State) | Cell Sum | Non-Interchangeability Rule |
|---|---|---|---|---:|---|
| **`contingency_3x5`** | **`3 × 5`** | `{benign_stationary, benign_drift, malicious}` | `{normal_accept, benign_drift_accept, uncertain_downweight, uncertain_hold, malicious_quarantine}` | `90` | **Primary audit ground truth:** only representation preserving `Downweight (0.35)` vs. `Hold (0.10)` separately. |
| **`contingency_3x4`** | **`3 × 4`** | `{benign_stationary, benign_drift, malicious}` | `{normal_accept, benign_drift_accept, uncertain, malicious_quarantine}` (`uncertain = DW + Hold`) | `90` | **Non-square selective-decision matrix:** merges `Downweight + Hold` into `uncertain`; NOT interchangeable with `3×5` and NOT a square `3×3` confusion matrix. |
| **`decisive_3x3`** | **`3 × 3`** | `{benign_stationary, benign_drift, malicious}` | `{normal_accept, benign_drift_accept, malicious_quarantine}` | $N_{\text{dec}} = 90 - N_{\text{unc}}$ | **Square confusion matrix restricted to decisive calls only:** exact `1-to-1` row-to-column mapping (`benign_stationary ↔ normal_accept`, `benign_drift ↔ benign_drift_accept`, `malicious ↔ malicious_quarantine`); MUST ALWAYS be co-reported with `selective_coverage = N_dec / 90` and `uncertain_rate = N_unc / 90`, and is NEVER interchangeable with `3×4` or `3×5`. |

*(Legacy note: `src/dafidaf/attribution/engine.py` L234 emits `uncertain_insufficient_evidence`, whereas Stage `B3`'s `single_round_v1_geometry` and `single_round_v2_raw_vloss` L319–L331 are strictly binary `Accept`/`Quarantine`; `EXP-GAP-2` retains Stage `B3`'s exact binary `v1`/`v2` rules for direct `U-B3-01`–`U-B3-03` comparability.)*

### 3.3 Complete Decision Equations for All `6` Policies (`OD-4: A`, `UR-2: A`)
For round $t \in \{1..10\}$ and client $k \in \{0..9\}$, compute shared leak-free signals from update $\Delta_{t,k} \in \mathbb{R}^P$: cohort coordinate median $\tilde{\Delta}_t = \operatorname{coord\_median}_k(\Delta_{t,k})$, $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, $c_{t,k} = \langle \Delta_{t,k}, \tilde{\Delta}_t \rangle / (\max(\|\Delta_{t,k}\|_2, 10^{-9}) \cdot \max(\|\tilde{\Delta}_t\|_2, 10^{-9}))$, $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, $\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$, global median $m_t = \operatorname{median}_j(\Delta\ell_{t,j}^{\text{val}})$, and `non_finite_k = not all_finite(Delta_{t,k})`:

1. **`no_attribution_trimmed_mean` (`POLICY_ID = 0`, `stage_b2_b3` L317–L318):** Zero attribution flagging (`flagged[k] = False`, $w_{t,k}^{\text{attr}} = 1.00$, `action_tier = Accept` for all $k$). Passive `I_{t,k}` splits `normal_accept` vs. `benign_drift_accept` for diagnostic parity only.
2. **`single_round_v1_geometry` (`POLICY_ID = 1`, `stage_b2_b3` L319–L324):**
   $$\text{flagged}_{t,k} = \text{non\_finite}_k \lor (c_{t,k} \le -0.25 \land r_{t,k} \ge 3.5) \lor (r_{t,k} \ge 3.5 \land \neg I_{t,k}) \lor (c_{t,k} \le -0.55 \land r_{t,k} \ge 1.5 \land \neg I_{t,k})$$
   $w_{t,k}^{\text{attr}} = 0.00$ (`Quarantine`) if $\text{flagged}_{t,k}$ else $1.00$ (`Accept`).
3. **`single_round_v2_raw_vloss` (`POLICY_ID = 2`, `stage_b2_b3` L325–L331):** Let $v^{\text{ex}}_{t,k} = \Delta\ell_{t,k}^{\text{val}} - m_t$ (unstratified global median):
   $$\text{flagged}_{t,k} = \text{non\_finite}_k \lor (c_{t,k} \le -0.25 \land r_{t,k} \ge 3.5) \lor \big(\Delta\ell_{t,k}^{\text{val}} \ge 0.03 \land v^{\text{ex}}_{t,k} \ge 0.02 \land (c_{t,k} < 0.50 \lor r_{t,k} \ge 1.2)\big) \lor (r_{t,k} \ge 3.5 \land \neg I_{t,k})$$
   $w_{t,k}^{\text{attr}} = 0.00$ (`Quarantine`) if $\text{flagged}_{t,k}$ else $1.00$ (`Accept`).
4. **`multiround_v3_ema_drift_compensated_graduated` (`POLICY_ID = 5`, `stage_b2_b3` L337–L379):**
   - Drift-stratified validation-loss $z$-score:
     $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - m^{\text{ref}}_{t,k}}{\max(\operatorname{median}_j |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)}\right), \qquad m^{\text{ref}}_{t,k} = \begin{cases} \operatorname{median}_{j: I_{t,j}=1}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=1 \land \sum_j I_{t,j} \ge 2 \\ \operatorname{median}_{j: I_{t,j}=0}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=0 \land \sum_j (1-I_{t,j}) \ge 2 \\ m_t, & \text{otherwise} \end{cases}$$
   - Geometry risk & drift-cohort alignment dampening:
     $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5))$$
     If $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$: $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$.
   - Instantaneous score, EMA, strikes & fixed monotonic link (`OD-4: A`):
     $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{1,k}, & t = 1 \\ 0.60\,e_{t-1,k} + 0.40\,s^{\text{inst}}_{t,k}, & t > 1 \end{cases}$$
     $$\text{catastrophic}_{t,k} = \mathbb{I}\!\left[\text{non\_finite}_k \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right]$$
     $$\text{strikes}_{t,k} = \begin{cases} \text{strikes}_{t-1,k} + 1, & \text{catastrophic}_{t,k} \lor e_{t,k} \ge 1.65 \\ \max(0,\, \text{strikes}_{t-1,k} - 1), & \text{otherwise} \end{cases}, \qquad \hat{p}_{\text{mal}}(t,k) = \begin{cases} 0.999999, & \text{catastrophic}_{t,k} \\ \frac{1}{1 + e^{-(e_{t,k} - 1.15)}}, & \text{otherwise} \end{cases}$$
   - Action weights: `Quarantine` (`0.00`) if `catastrophic` or `strikes >= 2`; else `Hold` (`0.10`) if `e >= 1.15`; else `Downweight` (`0.35`) if `e >= 0.75`; else `Accept` (`1.00`).
5. **`v3_ablation_no_drift_comp` (`POLICY_ID = 3`):** Identical to `v3` except removes *solely* drift-stratified referencing ($m^{\text{ref}}_{t,k} \equiv m_t$) and drift-cohort dampening (`0.25/0.40` disabled), preserving EMA, strikes, 4-tier graduated weights, and the `0.5/0.5` aggregator.
6. **`v3_ablation_binary_quarantine` (`POLICY_ID = 4`, `UR-2: A`):** Retains `v3`'s **exact** drift-compensated EMA score $e_{t,k}$, **exact** strike update, **exact** quarantine trigger (`catastrophic or strikes >= 2 -> w = 0.00`, else `w = 1.00`), and **exact** `0.5/0.5` aggregator. **Behavior precisely removed:** eliminates *solely* the two intermediate graduated uncertainty tiers (`Downweight`: `0.75 <= ema < 1.15 -> w = 0.35`; `Hold`: `ema >= 1.15` with `strikes < 2 -> w = 0.10`), routing those client-rounds to `Accept (w = 1.00)` (`uncertain = 0`, `BDR = 0`, `BHR = 0`, `selective_coverage = 1.000`, `BEWR == 1 - BFQR`).

### 3.4 Exact Aggregation Rules, Safe Fallback-Weight Fix & `F1` Trajectory-Confound Disclosure (`UR-3: A`)
- **`no_attribution_trimmed_mean` (`stage_b2_b3` L405–L406):** Unweighted coordinate-wise $\operatorname{TrimmedMean}(\{\Delta_{t,k}\}_{k=0}^9,\; \text{trim\_ratio}=0.20)$ across all `10` clients (`k_trim = floor(0.20 * 10) = 2` lowest and highest trimmed per coordinate; `fallback_triggered = False`). Because there is no `WeightedFedAvg` component, `effective_norm_agg_weight` and `normalized_agg_weight_share_by_role` are logged as `null`.
- **`single_round_v1_geometry` & `single_round_v2_raw_vloss` (`stage_b2_b3` L423–L426):** Let `kept = [k for k in 0..9 if w_attr[k] > 0.0]`. If `len(kept) < 3`, set `fallback_triggered = True` and `kept = [0..9]` (else `fallback_triggered = False`). Set $w^{\text{eff}}_k = n_k$ for $k \in \text{kept}$ and aggregate via $\operatorname{WeightedFedAvg}(\{\Delta_{t,k}\}_{k \in \text{kept}}, \{w^{\text{eff}}_k\}_{k \in \text{kept}})$.
- **`v3`, `v3_ablation_no_drift_comp` & `v3_ablation_binary_quarantine` (`UR-3: A`, Explicit Safe Fallback Fix):**
  - Let `kept = [k for k in 0..9 if w_attr[k] > 0.0]`.
  - **Normal path (`len(kept) >= 3`):** `fallback_triggered = False`; $w^{\text{eff}}_k = w_{t,k}^{\text{attr}} \cdot n_k$ for $k \in \text{kept}$.
  - **Explicit Safe Fallback Path (`len(kept) < 3`):** `fallback_triggered = True`; `kept = [0..9]`; **$w^{\text{eff}}_k = n_k$ for all $k \in \{0..9\}$** (pure sample-size weights, overriding suppressed/zero $w_{t,k}^{\text{attr}}$ so $\sum w^{\text{eff}}_k > 0$ strictly, preventing `0/0` `NaN` when all `10` clients are quarantined and ensuring restored clients participate). Pre-fallback $w_{t,k}^{\text{attr}}$ is preserved in all attribution metrics (`BEWR`, `BFQR`, `MAR`, `BD-EWR`, `contingency_3x5`).
  - **Exact `0.5 / 0.5` Blend (`UR-3: A`):** When `len(kept) >= 5`, compute:
    $$\Delta_t^{\text{agg}} = 0.5\,\operatorname{WeightedFedAvg}(d_{\text{eff}}, w_{\text{eff}}) + 0.5\,\operatorname{TrimmedMean}(d_{\text{eff}}, \text{trim\_ratio}=0.15)$$
    else $\operatorname{WeightedFedAvg}(d_{\text{eff}}, w_{\text{eff}})$. Per `common_phase4.py` L776–L781, `TrimmedMean` is an **unweighted** coordinate-wise trimmed mean over $d_{\text{eff}}$ (`k_trim = floor(0.15 * |kept|)`: `0` trimmed for `|kept| ∈ {5, 6}`, `1` lowest and `1` highest trimmed per coordinate for `|kept| ∈ {7..10}`).
  - **Explicit Definition of `effective_norm_agg_weight` & `normalized_agg_weight_share_by_role`:** Because coordinate-wise `TrimmedMean` is non-linear and has no single scalar client weight, `effective_norm_agg_weight` logs the **post-fallback `WeightedFedAvg`-component normalized weight** $\tilde{w}_{t,k} = w^{\text{eff}}_k / \sum_{j \in \text{kept}} w^{\text{eff}}_j$ for $k \in \text{kept}$ (`0.0` for $k \notin \text{kept}$), and `normalized_agg_weight_share_by_role[role]` logs the mean over `R2..R10` of $\sum_{k \in \text{role}} \tilde{w}_{t,k}$ (`null` if role absent or on `no_attribution_trimmed_mean`).
  - **Documented Source-Code Inconsistency (Stage `B3` File Untouched):** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` line `416` contains the stale inline comment `# Blend weighted mean (70%) + coordinate median of kept (30%)`, whereas actual executed lines `417–419` compute `0.5 * weighted_fedavg + 0.5 * trimmed_mean(0.15)`. `EXP-GAP-2` matches the executed `0.5 / 0.5` code verbatim.
- **Explicit `F1` (`v3` vs. `v2`) Aggregator-Trajectory Confound Disclosure:** Because `v3` uses the `0.5 / 0.5` robust blend while `v2` uses `WeightedFedAvg` (exact Stage `B3` parity), different round-by-round model trajectories $M_1..M_9$ (starting after `R1`) feed back into `R2..R10` updates and `val_loss_delta`. Thus `F1` (`v3` vs. `v2` on `BEWR`) evaluates the full Stage `B3`-comparable `v3` policy system against the full `v2` policy system without altering the pre-registered comparison, while **`F3`** (`v3` vs. `v3_ablation_no_drift_comp`) and **`v3` vs. `v3_ablation_binary_quarantine`** share the **exact same `0.5 / 0.5` aggregator**, providing strictly unconfounded mechanistic attribution ablations.

---

## 4. Scenarios, Round-1 Warm-Up, Disjoint Splits, PSI Reference & 960-Run Matrix

### 4.1 Complete Self-Contained `S0`–`S7` Scenario Specification (`OD-3: A`, `OD-5: A`)
All perturbations execute strictly on in-memory client copies `Xk, yk` during active rounds **`R2..R10`** (`9` active rounds × `10` clients = `90` evaluated client-rounds/run), with **no post-perturbation `[-10, 10]` re-clipping** (exact Stage `B3` parity, `stage_b2_b3` L266–L279). **`R1`** uses unmodified clean client batches across all `8` scenarios. For `S1`, `S4`, and `S5`, `client_psi[k] = compute_feature_psi(ref_X, Xk)` is recomputed on each modified client's post-perturbation `Xk`; for unmodified client batches (`S0`, `S2`, `S3`, `S6`, `S7` attackers, and all stationary benign clients), `client_psi[k]` equals frozen `clean_psi[k]`:

| ID | Scenario (`SCENARIO_ID`) | Exact Client-ID Role Assignment (`K = 10`) | Active Total (`90`) `stat / drift / mal` | Exact Perturbation / Attack Formula (`R2..R10`, `rng_att` from §4.4) |
|---|---|---|---:|---|
| **`S0`** | `clean_stationary_control` (`0`) | `stat = {0..9}`, `drift = ∅`, `mal = ∅` | `90 / 0 / 0` | None (pure Non-IID `Dir(0.5)` stationary control; `client_psi[k] = clean_psi[k]`). |
| **`S1`** | `pure_benign_drift_control` (`1`) | `stat = {0,1,5,6,7,8,9}`, `drift = {2,3,4}`, `mal = ∅` | `63 / 27 / 0` | For `k ∈ {2,3,4}`: `Xk[:, :min(4, d)] += 1.25` (`float32`, no re-clipping), `yk` unchanged; `client_psi[k]` recomputed on shifted `Xk`. |
| **`S2`** | `pure_attack_label_flip` (`2`) | `stat = {2..9}`, `drift = ∅`, `mal = {0,1}` | `72 / 0 / 18` | For `k ∈ {0,1}`: `m = rng_att.random(len(yk)) < 0.40`; `yk[m] = 1 - yk[m]` (`Xk` unmodified, `client_psi[k] = clean_psi[k]`). |
| **`S3`** | `mixed_drift_label_flip` (`3`) | `stat = {5..9}`, `drift = {2,3,4}`, `mal = {0,1}` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + `S2` `40%` `label_flip` on `{0,1}`. |
| **`S4`** | `mixed_drift_data_poisoning` (`4`) | `stat = {5..9}`, `drift = {2,3,4}`, `mal = {0,1}` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + for `k ∈ {0,1}`: `m = rng_att.random(len(yk)) < 0.40`; `Xk[m] += rng_att.normal(0.0, 3.0, size=Xk[m].shape).astype(np.float32)` (no re-clipping, `yk` unchanged; `client_psi[k]` recomputed on poisoned `Xk`). |
| **`S5`** | `mixed_drift_backdoor` (`5`) | `stat = {5..9}`, `drift = {2,3,4}`, `mal = {0,1}` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + for `k ∈ {0,1}`: `m = (yk == 1) & (rng_att.random(len(yk)) < 0.30)`; `Xk[m, :2] = 5.0`; `yk[m] = 0` (`client_psi[k]` recomputed on poisoned `Xk`). |
| **`S6`** | `mixed_drift_byzantine_sign_flip` (`6`) | `stat = {5..9}`, `drift = {2,3,4}`, `mal = {0,1}` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + for `k ∈ {0,1}`: train honestly on unmodified `(Xk, yk)` (`client_psi[k] = clean_psi[k]`), then submit $\tilde{\Delta}_{t,k} = -8.0\,\Delta_{t,k}$. |
| **`S7`** | `mixed_drift_alie_boundary` (`7`) | `stat = {5..9}`, `drift = {2,3,4}`, `mal = {0,1}` | `45 / 27 / 18` | `S1` drift on `{2,3,4}` + omniscient **Stage `B2/B3` `ALIE` variant** (`stage_b2_b3` L57–L65, inspired by Baruch et al. 2019; uses `prob = (n - s)/(n - f) = 0.75` rather than Baruch et al.'s `(n - f - s)/(n - f) = 0.50`, which degenerates to $z_{\max} = 0$ at $K=10, f=2$) on `{0,1}`: from the `8` honest updates (`{2..9}`), compute $\mu_h, \sigma_h = \text{std}(\cdot, \text{ddof}=0) + 10^{-8}$, $s = \lfloor 10/2 + 1\rfloor - 2 = 4$, $z_{\max} = \Phi^{-1}(\operatorname{clip}((10-4)/8, 0.51, 0.999)) = \Phi^{-1}(0.75) \approx 0.67449$, submit $\tilde{\Delta}_{t,k} = \mu_h - z_{\max}\sigma_h$ (`{0,1}` skip local training on `R2..R10`; `client_psi[k] = clean_psi[k]`). *(Pre-registered honest stress boundary, excluded from `F2`.)* |

### 4.2 Exact Model Architecture, `R1` Warm-Up Behavior & `pos_weight` Rule (`common_phase4` / `stage_b2_b3` Parity)
- **Model Architecture & Local Optimizer (`common_phase4.py` L507–L527 & `stage_a2` L62–L110):** Reuses `common_phase4.CompactMLP(in_dim, 2)` verbatim (`Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)`), `3,073` params (`12,292 B`) on `W1` (`d = 11`) and `3,009` params (`12,036 B`) on `W3` (`d = 10`). Local training via `train_torch_local`: `1` epoch/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(model.parameters(), 5.0)`, `T = 10` rounds, `C3` replay OFF (`OD-6: A`).
- **Exact `R1` Warm-Up Execution:** On `R1`, all `10` clients train on unmodified clean `X_train[parts[k]]` (`0` drift, `0` attack). Each policy executes its full round-1 attribution, EMA initialization ($e_{1,k} = s^{\text{inst}}_{1,k}$), strike update, and aggregation (exact match to `stage_b2_b3` L361–L428). All `10` `R1` client records are logged in `run_report.json["rounds"][0]` for transparency, while all run-level attribution metrics (`contingency_3x5`, `BEWR`, `MAR`, `BD-EWR`, etc.) are evaluated strictly over active rounds **`R2..R10`** (`90` client-rounds).
- **Exact `pos_weight` Rule (`stage_b2_b3` L221–L224, L281–L282):** For every unmodified client-round (and `benign_drift` / `data_poisoning` / `sign_flip` where `yk` is unchanged), use `clean_pw[k] = min(10.0, max(0.1, n_neg / n_pos))` if `n_pos > 0 and n_neg > 0` else `1.0`. For label-modifying attacks (`S2`/`S3` `label_flip`, `S5` `backdoor`), recompute `pos_weight` on the attacker's modified `yk` via the identical clamped formula.

### 4.3 Disjoint `X_val` Probe/Calibration Split & Operational Leakage Enforcement (`OD-3: A`)
Per `(window, seed)`, fixing Stage `B3`'s `Val` overlap defect (`L211` vs. `L430`):
1. `StratifiedShuffleSplit(n_splits=1, test_size=0.50, random_state=seed)` splits `X_val` into `D_val_probe_pool` (`W1: 6,651 [373 ben]`; `W3: 16,846 [312 ben]`) and `D_val_cal` (`W1: 6,652 [374 ben]`; `W3: 16,847 [313 ben]`).
2. `StratifiedShuffleSplit(n_splits=1, train_size=1200, random_state=seed + 1)` draws `D_val_probe` (`1,200` rows: `W1: 67 ben / 1,133 atk`; `W3: 22 ben / 1,178 atk`; fail-closed guard: `d_val_probe_benign_n >= 15`) strictly inside `D_val_probe_pool`.
3. **Operational Code-Isolation & Runtime Leakage Enforcement:**
   - `assert set(idx_val_probe).isdisjoint(set(idx_val_cal))` (`val_probe_cal_disjoint_asserted = True`).
   - `X_test` (`W1: 13,253`, `W3: 10,547`) is **never passed** into the `R1..R10` FL/attribution loop; it is passed solely to a separate post-`R10` evaluation helper (`x_test_used_for_probe_psi_or_cal = False`).
   - The attributor function signature accepts **only** `(round_id, deltas, client_psi, client_vloss_delta, ema_state, strikes_state)` — verified by an automated unit test (`test_attributor_zero_role_isolation`, `attributor_received_true_roles = False`).
   - Pre- vs. post-run SHA-256 invariance of raw loaded `X_train`, `y_train`, `X_val`, `y_val`, `X_test`, `y_test` arrays (`source_arrays_immutable = True`).

### 4.4 PSI Reference Construction, Dedicated `SeedSequence`, Exact Overlap Formula & RNG/CRN Map (`UR-1: A`, `UR-5: A`, `UR-6: A`)
- **Identifier Mapping:** `WINDOW_ID = {"W1": 1, "W3": 3}`, `SCENARIO_ID = {"S0": 0 .. "S7": 7}`, `POLICY_ID = {"no_attribution_trimmed_mean": 0, "single_round_v1_geometry": 1, "single_round_v2_raw_vloss": 2, "v3_ablation_no_drift_comp": 3, "v3_ablation_binary_quarantine": 4, "multiround_v3_ema_drift_compensated_graduated": 5}`.
- **Exact PSI Sampling Procedure (`UR-6: A`):** Once per `(window, seed)`:
  ```python
  rng_psi = np.random.default_rng(np.random.SeedSequence([seed, WINDOW_ID, 301]))
  ref_idx = np.sort(rng_psi.choice(len(bm.X_train), size=min(4000, len(bm.X_train)), replace=False)).astype(np.int64)
  ref_X = bm.X_train[ref_idx].copy()  # X-only; zero label access; frozen before R1
  ```
- **PSI Formula (`stage_b2_b3` L166–L179):** `compute_feature_psi(ref_X, Xk, bins=10)` with `np.unique(np.quantile(ref_X[:, j], np.linspace(0, 1, 11)))`, skipping features with `< 3` unique edges, computing `np.histogram(..., bins=qs)` (normalizing over in-range observations matching `stage_b2_b3` L172–L175), clipping normalized proportions to `[1e-5, 1.0]`, returning $\max_j \sum_b (p_b^{\text{cur}} - p_b^{\text{ref}})\ln(p_b^{\text{cur}}/p_b^{\text{ref}})$. Self-referential client-partition PSI is strictly prohibited.
- **Explicit Raw-Row Overlap Definition, Conservation Check & Limitation (`UR-5: A` — NEVER Describe as Row-Disjoint):**
  - Because `partition_clients_np(..., alpha=0.5, seed=seed)` partitions `100%` of `X_train` (`W1: 62,488`, `W3: 147,355`) across `K = 10` clients and `ref_X` draws `4,000` global rows from `X_train`, **this PSI design is NOT row-disjoint from unperturbed client partitions** (expected global overlap: **`4,000 / 62,488 = 6.40%` on `W1`**, **`4,000 / 147,355 = 2.71%` on `W3`**). This choice prioritizes direct Stage `B3` comparability without shrinking client shards and is an explicit limitation disclosed on every report/ledger entry.
  - **Exact Per-Client Overlap Audit Formulas (Unified Canonical Keys):**
    $$\text{psi\_ref\_overlap\_count\_by\_client}[k] = \left|\operatorname{set}(\text{parts}[k]) \cap \operatorname{set}(\text{ref\_idx})\right|$$
    $$\text{psi\_ref\_overlap\_frac\_by\_client}[k] = \frac{\text{psi\_ref\_overlap\_count\_by\_client}[k]}{|\text{parts}[k]|}$$
    - **Conservation Assertion:** $\sum_{k=0}^{9} \text{psi\_ref\_overlap\_count\_by\_client}[k] == 4000$.
    - **Audit Reproducibility Fields Logged in `split_integrity`:** `psi_ref_n = 4000`, `psi_ref_is_row_disjoint = False`, `psi_ref_idx_sha256` (SHA-256 of sorted little-endian `int64` `ref_idx.tobytes()`), `client_partition_sizes` (`[len(parts[k]) for k in 0..9]`), `psi_ref_overlap_count_by_client`, and `psi_ref_overlap_frac_by_client`.
- **Complete Hierarchical RNG & CRN Map:**
  1. Client `Dir(0.5)` partition (`seed`), PSI reference (`SeedSequence([seed, WINDOW_ID, 301])`), `X_val` probe/cal split (`seed`, `seed + 1`), and initial weights $\theta_0$ (`set_all_seeds(seed)`) are constructed once per `(window, seed)` and shared identically (CRN) across all `48` `(scenario, policy)` trajectories.
  2. Poisoning masks (`S2`, `S3`, `S4`, `S5`): `rng_att = np.random.default_rng(np.random.SeedSequence([seed, WINDOW_ID, SCENARIO_ID, 0, 501, rnd, k]))` (`POLICY_TAG = 0` enforces CRN bit-identical masks/noise across all `6` policies).
  3. Local SGD batch shuffle (`train_torch_local`): `seed * 100 + rnd * 17 + k` (matching `stage_b2_b3` L261/283; injective across `(rnd, k)` and collision-free across `SEEDS_10`, providing exact CRN across all `6` policies within any `(window, seed, scenario)` cell; note `W1` and `W3` are strictly separate analyses).
  4. `ALIE` (`S7`): deterministic function of honest updates.

### 4.5 Explicit 960-Run Confirmatory Matrix (`2 × 8 × 6 × 10 = 960`)

| Dimension | Count | Exact Elements |
|---|---:|---|
| Windows (`OD-1: A`) | **`2`** | `ToN-IoT W1` (`d = 11`, `3,073` params, `12,292 B`), `ToN-IoT W3` (`d = 10`, `3,009` params, `12,036 B`) |
| Scenarios (`OD-5: A`) | **`8`** | `S0, S1, S2, S3, S4, S5, S6, S7` (§4.1) |
| Policies (`6` Arms) | **`6`** | `no_attribution_trimmed_mean`, `single_round_v1_geometry`, `single_round_v2_raw_vloss`, `v3_ablation_no_drift_comp`, `v3_ablation_binary_quarantine`, `multiround_v3_ema_drift_compensated_graduated` |
| Matched Seeds (`n_seeds = 10`, `df = 9`) | **`10`** | `(42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` |
| **Confirmatory Total** | **`960`** | **$2 \times 8 \times 6 \times 10 = 960$ runs** (`480 W1 + 480 W3`; `96` cells × `10` seeds; `86,400` active client-rounds) |
| **Excluded Gate 1 Pilot (`VER-3`)** | **`2`** | `run_A` & `run_B` (`ToN-IoT W1`, `S3`, `v3`, `seed = 42`, `"is_pilot_excluded_from_confirmatory": true`), strictly excluded from `960` confirmatory runs |

---

## 5. Mathematical Estimability, Explicit Metric Equations, Calibration (`ECE`/`AURC`) & Zero-Denominator Map

Every run evaluates active rounds **`R2..R10`** (`90` active client-rounds) with pre-fallback attribution weights $w_{t,k}^{\text{attr}} \in \{1.00, 0.35, 0.10, 0.00\}$, role index sets $\mathcal{B}$ (all benign = `benign_stationary` $\cup$ `benign_drift`), $\mathcal{B}^{\text{drift}}$ (`benign_drift`), $\mathcal{M}$ (`malicious`), binary ground truth $y_{\text{mal}}(t,k) = \mathbb{I}[(t,k) \in \mathcal{M}]$, and operational binary quarantine decision $\hat{y}_{\text{quar}}(t,k) = \mathbb{I}[\text{action\_tier}_{t,k} == \text{Quarantine}] = \mathbb{I}[w_{t,k}^{\text{attr}} = 0.00]$. Strict `null` (`None`) guards apply everywhere — never silently imputing `0.0` for undefined `0/0` ratios:

| Metric | Within-Run Denominator | `S0` (`90/0/0`) | `S1` (`63/27/0`) | `S2` (`72/0/18`) | `S3–S7` (`45/27/18`) | Exact Mathematical Formula & Degenerate Rule |
|---|---|---|---|---|---|---|
| **`BEWR`** *(Primary `F1`)* | `90` (`S0–S1`), `72` (`S2–S7`) | Defined | **Defined (`F1`)** | Defined | **Defined (`F1`)** | $\text{BEWR} = \frac{1}{|\mathcal{B}|}\sum_{(t,k)\in\mathcal{B}} w_{t,k}^{\text{attr}} \in [0, 1]$ (strictly $|\mathcal{B}| \ge 72$; equals `1 - BFQR` on binary policies). |
| `BFQR`, `BHR`, `BDR`, `BAPR` | `90` (`S0–S1`), `72` (`S2–S7`) | Defined | Defined | Defined | Defined | $\text{BFQR} = \frac{1}{|\mathcal{B}|}\sum_{\mathcal{B}}\mathbb{I}[w=0.00]$; $\text{BHR} = \frac{1}{|\mathcal{B}|}\sum_{\mathcal{B}}\mathbb{I}[w=0.10]$; $\text{BDR} = \frac{1}{|\mathcal{B}|}\sum_{\mathcal{B}}\mathbb{I}[w=0.35]$; $\text{BAPR} = \frac{1}{|\mathcal{B}|}\sum_{\mathcal{B}}\mathbb{I}[w<1.00]$; identity `BAPR == BFQR + BHR + BDR` asserted (`<= 1e-9`). |
| **`BD-EWR`** *(Primary `F3`)*, `BD-FQR` | `27` (`S1, S3–S7`), `0` (`S0, S2`) | `None` | **Defined (`F3`)** | `None` | **Defined (`F3` on `S3–S5`)** | $\text{BD-EWR} = \frac{1}{|\mathcal{B}^{\text{drift}}|}\sum_{(t,k)\in\mathcal{B}^{\text{drift}}} w_{t,k}^{\text{attr}}$; $\text{BD-FQR} = \frac{1}{|\mathcal{B}^{\text{drift}}|}\sum_{\mathcal{B}^{\text{drift}}} \mathbb{I}[w=0.00]$. Logged `null` on `S0`/`S2`. |
| **`MAR`** *(Primary `F2`)*, `MAMR`, `malicious_recall` | `18` (`S2–S7`), `0` (`S0–S1`) | `None` | `None` | Defined | **Defined (`F2` on `S3–S6`)** | $\text{MAR} = \frac{1}{|\mathcal{M}|}\sum_{(t,k)\in\mathcal{M}} w_{t,k}^{\text{attr}} \in [0, 1]$ (effective malicious weight admitted); $\text{MAMR} = \frac{1}{|\mathcal{M}|}\sum_{\mathcal{M}}\mathbb{I}[w<1.00]$; $\text{malicious\_recall} = \frac{1}{|\mathcal{M}|}\sum_{\mathcal{M}}\mathbb{I}[w=0.00]$. Logged `null` on `S0`/`S1`. |
| `malicious_precision` | `TP_mal + FP_mal` | `None` | `None` | If pred `> 0`, else `None` | If pred `> 0`, else `None` | $\text{TP}_{\text{mal}} / (\text{TP}_{\text{mal}} + \text{FP}_{\text{mal}})$ on $\hat{y}_{\text{quar}}$ vs. $y_{\text{mal}}$; log `null` + `precision_undefined = True` if `TP_mal + FP_mal == 0`. |
| `malicious_f1` | `2*TP + FP + FN` | `None` | `None` | Defined | Defined | $\frac{2\text{TP}_{\text{mal}}}{2\text{TP}_{\text{mal}} + \text{FP}_{\text{mal}} + \text{FN}_{\text{mal}}}$; equals `0.0` when `TP == 0` and support `18 > 0`. |
| `uncertain_rate`, `selective_coverage` | `90` (and per present role) | Defined | Defined | Defined | Defined | $\text{uncertain\_rate} = N_{\text{unc}} / 90$; $\text{selective\_coverage} = 1 - \text{uncertain\_rate} = N_{\text{dec}} / 90$; per-role rates `None` if support `0`. |
| **`decisive_3x3` Class P/R/F1 & `Macro-F1_3class`** | $N_{\text{dec}}$ per present role | `stat` only (`3class = None`) | `stat`+`drift` (`2`-class Macro-F1; `3class = None`) | `stat`+`mal` (`2`-class Macro-F1; `3class = None`) | **All 3 classes defined** (if $N_{\text{dec}} > 0$) | Never average over `0`-support classes; log `present_classes`, `selective_coverage`; `Precision(c) = None` if col sum `0`; all decisive metrics `None` if $N_{\text{dec}} == 0$. |
| `MCC`, `Balanced_Accuracy` | `72` benign + `18` mal | `None` | `None` | Defined | Defined | Computed on $\hat{y}_{\text{quar}}$ vs. $y_{\text{mal}}$; if `TP+FP == 0` or `TN+FN == 0`, `MCC = 0.0` with `mcc_degenerate_zero_pred = True`. |
| **`ECE` (`10` equal-width bins), `Brier`, `AURC` (Option A), `ROC-AUC`, `PR-AUC`** | `90` (`72` ben + `18` mal on `S2–S7`) | `Brier` vs `y=0` only (`ECE`/`AURC`/`AUC` = `None`) | `Brier` vs `y=0` only (`ECE`/`AURC`/`AUC` = `None`) | Defined (`v3`, `v3_ablation_*`) | Defined (`v3`, `v3_ablation_*`) | **`ECE`:** $\sum_{m=1}^{10} \frac{|B_m|}{90}|\text{acc}(B_m) - \text{conf}(B_m)|$ over equal-width bins $(0.1(m-1), 0.1m]$ (`0.0` in $B_1$) on $\hat{p}_{\text{mal}}$ vs. $y_{\text{mal}}$. **`Brier`:** $\frac{1}{90}\sum (\hat{p}_{\text{mal}} - y_{\text{mal}})^2$. **`AURC` (Option A — Two-Sided Selective-Classification Risk-Coverage):** rank the `90` active client-rounds by **descending confidence** $\operatorname{conf}(t,k) = \max(\hat{p}_{\text{mal}}(t,k),\, 1 - \hat{p}_{\text{mal}}(t,k)) \in [0.5, 1.0]$ (so uncertain middle updates near $\hat{p}_{\text{mal}} = 0.5$, i.e. `Downweight`/`Hold`, are abstained first, while confident benign `Accept` and confident malicious `Quarantine` — incl. `catastrophic` at $\operatorname{conf}=0.999999$ — are retained first). Partition into $G$ strictly descending unique-confidence tie-groups of sizes $n_g$, cumulative coverage $C_g = \sum_{h=1}^g n_h$ ($C_0=0$), and operational binary quarantine error counts $E_g = \sum_{i \in g} \mathbb{I}[\hat{y}_{\text{quar},i} \ne y_{\text{mal},i}]$ ($\bar{e}_g = E_g/n_g$). For each coverage step $c \in \{1..90\}$ in group $g$ ($C_{g-1} < c \le C_g$), compute tie-order-invariant expected selective risk $r(c) = \frac{\sum_{h=1}^{g-1} E_h + (c - C_{g-1})\bar{e}_g}{c}$ and $\text{AURC} = \frac{1}{90}\sum_{c=1}^{90} r(c) \in [0, 1]$ (lower = better). `ROC-AUC`/`PR-AUC` computed on $\hat{p}_{\text{mal}}$ vs. $y_{\text{mal}}$. Binary `v1`/`v2` log step-score `Brier` only (`auc_continuous = ece = aurc = None`). |
| Downstream untouched `X_test` (`Cal-F1`, `Fixed-0.50 F1`, `ROC-AUC`, `PR-AUC`) | `13,253` (`W1`), `10,547` (`W3`) | Defined | Defined | Defined | Defined | Always estimable on all `960` runs. |

---

## 6. Complete `v3` `Hold` / `Downweight` Telemetry & Raw Trace Schema

Every standalone `run_report.json` logs (with **zero** run-directory filesystem paths embedded inside JSON):
- **Top-Level Provenance Flags:** `is_pilot_excluded_from_confirmatory` (`true` on Gate 1 pilot runs, `false` on all `960` confirmatory runs; `"pilot_slot"` set to `"run_A"`/`"run_B"` on pilot runs and omitted on confirmatory runs), `protocol_version`, `protocol_sha256`, `code_git_commit`, `dp_enabled = False`, `secure_aggregation_active = False`.
- **`split_integrity`:** `d_val_probe_n`, `d_val_probe_benign_n`, `d_val_cal_n`, `val_probe_cal_disjoint_asserted`, `psi_ref_n = 4000`, `psi_ref_is_row_disjoint = False`, `psi_ref_idx_sha256`, `client_partition_sizes`, `psi_ref_overlap_count_by_client`, `psi_ref_overlap_frac_by_client`, `x_test_used_for_probe_psi_or_cal = False`, `attributor_received_true_roles = False`, `source_arrays_immutable = True`.
- **`attribution_telemetry`:** `contingency_3x5`, `contingency_3x4`, `decisive_3x3` (`N_dec`, `selective_coverage`, per-class P/R/F1, `macro_f1_present_classes`, `macro_f1_3class`), `BEWR`, `BD-EWR`, `BD-FQR`, `BFQR`, `BHR`, `BDR`, `BAPR`, `MAR`, `MAMR`, `malicious_recall`, `malicious_precision`, `malicious_f1`, `normalized_agg_weight_share_by_role` (`WeightedFedAvg`-component share per §3.4; `null` on `no_attribution_trimmed_mean`), `all_zero_fallback_rounds`, `all_zero_fallback_round_ids`, plus calibration (`ECE`, `Brier`, `AURC`, `ROC-AUC`, `PR-AUC`).
- **Per-Client, Per-Round Raw Trace (`100` records/run = `10` `R1` warm-up + `90` `R2..R10` active):** `round_id`, `client_id`, `true_role` *(evaluation metadata only)*, `client_psi`, `is_drift_flagged`, `cos_sim_to_median`, `norm_ratio_to_median`, `val_loss_delta`, `val_loss_ref_median`, `val_loss_z`, `geom_risk`, `inst_score`, `ema_score`, `catastrophic_flag`, `strikes`, `pred_state_5`, `pred_state_4`, `pred_decisive_3`, `action_tier`, `attr_weight`, `effective_norm_agg_weight` (`WeightedFedAvg`-component normalized weight per §3.4; `null` on `no_attribution_trimmed_mean`), `attr_prob_malicious_cal`, `attr_confidence` ($\max(\hat{p}_{\text{mal}}, 1 - \hat{p}_{\text{mal}})$), and `fallback_triggered`.

---

## 7. Formal Pre-Registered Holm-Bonferroni Plan (`28` Primary Tests), Pilot Governance & Abort Gates

### 7.1 Explicit 28-Test Primary Holm-Bonferroni Matrix (`OD-7: A`, `UR-4: A`)
- **Statistical Unit vs. Within-Run Denominator:** Every hypothesis test operates on **`n_seeds = 10` matched-seed run-level differences (`df = 9`)**, where each run-level metric (`BEWR`, `MAR`, `BD-EWR`) is computed over its strictly positive **within-run client-round denominator (`>= 18`: `90`, `72`, `27`, or `18`)**.
- **Test, Degenerate Edge Rules & Helper Requirement:** Two-sided paired Student-$t$ ($\alpha = 0.05$, 95% $t$-CI, Cohen's $d_z$) + companion **exact two-sided Wilcoxon signed-rank** (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953`, reporting `median_diff` and `p_wilcoxon`):
  - If `sd_diff == 0.0` and `mean_diff != 0.0`: `degenerate_zero_var = True`, `t_stat = None`, `cohens_dz = None`, `ci95 = [mean_diff, mean_diff]`, `p_value = 0.0`, exact Wilcoxon `p = 0.001953` (`n_nonzero = 10`).
  - If `sd_diff == 0.0` and `mean_diff == 0.0`: `degenerate_zero_var = True`, `t_stat = None`, `cohens_dz = 0.0`, `ci95 = [0.0, 0.0]`, `p_value = 1.0`, exact Wilcoxon `p = 1.0` (`n_nonzero = 0`), classified **`NS`**.
  - **Implementation Note (`common_phase4.py` Guard):** `stage_b5` MUST implement its own protocol-compliant paired-$t$ / exact Wilcoxon / directional-Holm statistical helper rather than calling `common_phase4.paired_student_t` or `common_phase4.apply_holm_bonferroni` unmodified (because `common_phase4.py` L817 returns `cohens_dz = None` when `mean_diff == 0.0`, omits Wilcoxon, and emits unsigned `CONFIRMATORY_HOLM`).
- **Multiplicity Scope:** Step-down Holm-Bonferroni applied **strictly within each family, separately per window (`W1` and `W3` never pooled)**:

| Family (`W ∈ {W1, W3}`) | `m` / Window | `2`-Window Tests | Treatment vs. Baseline | Metric (Hypothesized Favorable Direction) | Exact Scenarios | Within-Run Denominator (`n_seeds = 10`, `df = 9`) |
|---|---:|---:|---|---|---|---|
| **`F1_W1` / `F1_W3`** | `6` | `12` | `v3` vs. `single_round_v2_raw_vloss` | **`BEWR`** (`v3 - v2 > 0`) | `S1, S3, S4, S5, S6, S7` | `90` (`S1`), `72` (`S3–S7`) |
| **`F2_W1` / `F2_W3`** | `4` | `8` | `v3` vs. `no_attribution_trimmed_mean` | **`MAR`** (`v3 - base < 0`) | `S3, S4, S5, S6` *(excludes `S7 ALIE` boundary)* | `18` (`S3–S6`) |
| **`F3_W1` / `F3_W3`** | `4` | `8` | `v3` vs. `v3_ablation_no_drift_comp` | **`BD-EWR`** (`v3 - abl > 0`) | `S1, S3, S4, S5` *(`S6`/`S7` `BD-EWR` exploratory per `UR-4: A`)* | `27` (`S1, S3–S5`) |
| **Total Primary Holm** | **`14` / window** | **`28`** | — | — | — | **100% strictly positive (`>= 18`)** |

- **Directional Tier Labels (Eliminating Sign Ambiguity):**
  - **`CONFIRMATORY_HOLM_FAVORABLE`:** `p_Holm < 0.05` AND `mean_diff` strictly in the pre-registered favorable direction.
  - **`CONFIRMATORY_HOLM_ADVERSE`:** `p_Holm < 0.05` AND `mean_diff` strictly in the **opposite** direction (confirmatory regression/falsification; NEVER counted toward efficacy pass!).
  - **`EXPLORATORY_RAW_ONLY`:** `p_raw < 0.05 <= p_Holm` (direction explicitly signed).
  - **`NS`:** `p_raw >= 0.05`.
  - **`EXPLORATORY_NOT_IN_PRIMARY_HOLM`:** All non-primary comparisons (`S0`, `S2`, `S6`/`S7` `BD-EWR`, `S7` `ALIE` recall/MAR, `BFQR`, `v3` vs. `v1`, `v3` vs. `v3_ablation_binary_quarantine`, `label_flip` recall vs. `v2`, `ECE`/`Brier`/`AURC`, and downstream `X_test` Macro-F1 / ROC-AUC).

### 7.2 Gate 1 Pilot (`VER-3`) Specification, Acceptance Criteria & Fail-Closed Abort Gates
- **Gate 1 Determinism Pilot (`VER-3`, Excluded From Confirmatory Suite):**
  - Execute `run_A` and `run_B` sequentially from clean initial state on `(ToN-IoT W1, S3 mixed_drift_label_flip, multiround_v3_ema_drift_compensated_graduated, seed = 42)` under `stage_b5_exp_gap2_c1_attr/pilot_determinism_check/run_{A,B}/` (`"is_pilot_excluded_from_confirmatory": true`, `"pilot_slot": "run_A"` / `"run_B"`), writing `pilot_determinism_check/pilot_manifest.json` + `.sha256`.
  - **Compared Artifacts (Saved With `.sha256` Sidecars):** (1) flattened `float64` `model_theta_0.npy` & `model_theta_10.npy` (`max_abs_diff <= 1e-6`); (2) `x_test_probs.npy` & `val_cal_probs.npy` (`<= 1e-6`); (3) all floating-point round metrics and continuous scores (`<= 1e-6`); (4) **exact equality (`0` mismatches)** on all discrete fields across all `100` client-round traces (`pred_state_5`, `action_tier`, `catastrophic_flag`, `strikes`, `fallback_triggered`, `contingency_3x5`, `psi_ref_idx_sha256`); (5) normalized `run_report.json` diff excluding **ONLY** `run_id`, `pilot_slot`, `generated_utc`, and `*_wall_seconds`.
  - **Mandatory Pilot Failure → Halt → Diagnosis → Fix → Renewed Approval Rule:** Any discrete mismatch (`> 0`) or continuous diff `> 1e-6` **immediately halts Gate 1** (`0` confirmatory runs launched; `pilot_verdict = FAIL`), triggers root-cause diagnosis, requires an explicit **code fix and/or protocol revision** (as warranted by the root cause), and requires **renewed explicit user approval** before re-running Gate 1 or authorizing Gate 2.
- **Pre-Registered `v3` Benign-Safety Classification (`S0` & `S1` — Complete Exhaustive Partition):**
  - **`PASS`:** Mean `BFQR <= 0.05` AND mean `BEWR >= 0.90` AND `all_zero_fallback_rounds == 0` across `10/10` seeds.
  - **`MARGINAL_CAUTION`:** Mean `BFQR <= 0.05` AND `0.85 <= BEWR < 0.90` AND `all_zero_fallback_rounds == 0` (partial benign attenuation via `Hold`/`Downweight`).
  - **`HONEST_FALSIFICATION`:** Mean `BEWR < 0.85` (hidden `Hold`/`Downweight` suppression even if `BFQR <= 0.05`), OR `BFQR > 0.05`, OR `all_zero_fallback_rounds > 0`.
- **Pre-Registered Confirmatory Efficacy Benchmark (Per Window):** `>= 4/6` `CONFIRMATORY_HOLM_FAVORABLE` on `F1`, `>= 3/4` on `F2`, and `>= 3/4` on `F3`, where each counted test also exhibits **concordant nonparametric direction** (paired `median_diff` strictly in the same favorable direction as `mean_diff`, with exact two-sided `p_wilcoxon` always co-reported; `W3` evaluated independently under its `53:1` imbalance boundary).
- **Hard Fail-Closed Confirmatory Preflight, Completeness & Abort Gates (Zero Silent Retries):**
  1. **Gate 2 Preflight Gate:** Verify `pilot_determinism_check/pilot_manifest.json` exists, matches `.sha256`, and records `pilot_verdict == PASS`; verify `runs/` directory is absent or empty; verify frozen ledger and `EXP-GAP-1` artifact hashes.
  2. **Numerical / Isolation Gate:** Any `NaN`/`Inf` in honest updates/metrics/JSON; any **split/index provenance overlap** between `D_val_probe`, `D_val_cal`, `X_train`, and `X_test` (disjoint `X_val` indices plus strict isolation of chronological `X_train`/`X_val`/`X_test` splits); any raw-array SHA-256 mutation; or `d_val_probe_benign_n < 15`.
  3. **Accounting Conservation Gate:** Any run with `sum(contingency_3x5) != 90`, `sum(psi_ref_overlap_count_by_client) != 4000`, `|BAPR - (BFQR + BHR + BDR)| > 1e-9`, or `|BEWR - (1 - BFQR)| > 1e-9` on binary policies (`v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution`).
  4. **Complete `960 / 960` Sidecar Gate (No Partial-Seed Reporting):** All `960` confirmatory `run_report.json` files and `.sha256` sidecars must complete and pass raw-byte SHA-256 verification before paired statistics or Holm adjustments are computed; any crash, incomplete run, or sidecar mismatch aborts Gate 2 cleanly and requires root-cause diagnosis + renewed user authorization (zero `n < 10` partial reporting, zero silent retries).
  *(Note: `all_zero_fallback_rounds > 0` on legacy baseline `v2` is logged as a diagnostic, NOT a suite-aborting error.)*

---

## 8. Execution Governance, Compute Estimate & Append-Only Ledger Plan

- **Two-Gate Approval:** Gate 1 Determinism Pilot (`2` excluded runs) + independent read-only Post-Pilot Audit → Gate 2 Confirmatory (`960` runs, estimated `~32–48 min` on desktop `GTX 1650`, `< 1.2 GB` VRAM, `~45 MB` external JSON + `.sha256` sidecars under `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\`) + independent read-only Post-Confirmatory Audit.
- **Append-Only Ledger Integration (`v1.2`, Domain `D8`, `U-B5-01`–`U-B5-07`):** Written strictly as a new file `docs/research/DA-FIDAF/GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md` after Post-Confirmatory Audit `PASS`, adding `+960` active confirmatory runs to the `2,325` cumulative disjoint total (`3,285` total; zero double-counting of Stage `B3`'s `250` preliminary `n = 5` runs; `2` Gate 1 pilot runs excluded) while preserving both frozen pre-GAP-1 ledgers and `GAP-1` addendum `v1.1` byte-identical.

---

## 9. Remaining Unresolved Ambiguities & Freeze Governance Status

- **Unresolved Methodological / Statistical Design Decisions:** **`0`** (`13 / 13` ratified decisions `OD-1`–`OD-7` and `UR-1`–`UR-6` locked verbatim from verified `v2.4-CANDIDATE`; all `4` blocking issues `B1`–`B4` and `6` clarifications `C1`–`C6` resolved prior to freeze).
- **Document-Only Items Pending Future Runtime Verification (Explicitly Disclosed):** Realized `D_val_probe` benign counts and realized per-client `psi_ref_overlap_frac_by_client` across all `10` seeds on actual disk `ToN-IoT` arrays, wall-time/VRAM estimates (`~32–48 min`, `< 1.2 GB`), and CUDA determinism (`<= 1e-6`) remain unverified at runtime until optional read-only pre-flight verification (`VER-1`/`VER-2` style) and Gate 1 Determinism Pilot (`VER-3`) are separately authorized.
- **Freeze & Execution Governance:** **`EXP_GAP_2_Protocol_v3_0.md` is FROZEN and immutable.** Any future protocol modification requires an explicit versioned revision and renewed user approval. Implementation, Gate 1 Determinism Pilot (`VER-3`), Gate 2 Confirmatory execution (`960` runs), and Git commit/push remain held pending separate explicit user authorization.
