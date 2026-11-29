# DA-FIDAF `EXP-GAP-2` Protocol — `v2.1-CANDIDATE` (`C1` Drift-vs-Attack Attribution Fidelity, Complete `v3` Telemetry & Closed-Loop Interface)

**Document Version:** `v2.1-CANDIDATE` *(Supersedes [`EXP_GAP_2_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_0_CANDIDATE.md) and [`EXP_GAP_2_Protocol_v1_0_DRAFT.md`](EXP_GAP_2_Protocol_v1_0_DRAFT.md) for review; both prior snapshots preserved untouched)*  
**Date:** `2026-11-28`  
**Status:** **`PROTOCOL CANDIDATE — NOT FROZEN / NOT APPROVED FOR EXECUTION`** *(Implementation, determinism pilot, confirmatory execution, and Git commit/push remain blocked pending review of `UR-5`/`UR-6` and explicit freeze authorization)*  
**Repository & Immutable Provenance Anchors:**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780`)
- Preserved `GAP-2` Draft/Candidate Snapshots (untouched):
  - [`EXP_GAP_2_Protocol_v1_0_DRAFT.md`](EXP_GAP_2_Protocol_v1_0_DRAFT.md) (`SHA-256: f82b5e6b2704768e9e106b877432ee1b04a9d7a30a6e70357dbd730b5aa92913`)
  - [`EXP_GAP_2_Protocol_v2_0_CANDIDATE.md`](EXP_GAP_2_Protocol_v2_0_CANDIDATE.md) (`SHA-256: 4168e36c7b6e37c1df7ab5f8c9249edcff3cdf1474451e079704f38e6e59c41f`)
- Closed `EXP-GAP-1` Anchors (untouched): [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`0ee5dbd1...`), [`GAP_1_FINAL_EXPERIMENT_REPORT.md`](../GAP-1/GAP_1_FINAL_EXPERIMENT_REPORT.md) (`5ecd6123...`), [`GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-1/GAP_1_POST_CONFIRMATORY_AUDIT_REPORT.md) (`625b0489...`), [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`8de56f83...`)
- Frozen Pre-GAP-1 Ledgers (both strictly untouched):
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and `I:\Projects\da-fidaf-runs\METHODOLOGY_SCOPE_AND_INTEGRITY_REVIEW.md` §B.1, the original PhD proposal PDF/DOCX (`Methodology v1.0`) is not located on disk. This protocol candidate anchors directly to the highest-authority on-disk specifications (`docs/architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`, `attribution_engine.md`, `risk_aware_aggregation.md`, `EVALUATION_PROTOCOL.md`, `docs/methodology/DA_FIDAF_METHOD_GAP_REGISTER.md`), implemented code (`src/dafidaf/attribution/engine.py`, `src/dafidaf/evaluation/metrics.py`, `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` `f673a143...`), and `B3_Holm_Evidence_Audit.md`.

---

## 1. Complete Ratified Decision Log (`OD-1`–`OD-7` & `UR-1`–`UR-4`)

| Decision ID | Ratified Choice | Authoritative Specification Locked Into `v2.1-CANDIDATE` |
|---|---|---|
| **`OD-1`** | **`A`** | Evaluate `ToN-IoT W1` (`89,269`) and `ToN-IoT W3` (`191,738`) strictly separately (`W1 ⊂ W3`, never pooled); exclude `train_test_network.csv`. |
| **`OD-2`** | **`2A`** | Dual non-interchangeable matrix reporting: exact `3×5` and `3×4` true-role × predicted-state contingency matrices + selective P/R/F1/`coverage`/`uncertain_rate` + collapsed decisive `3×3` confusion matrix over `{benign_stationary, benign_drift, malicious}` ↔ `{normal_accept, benign_drift_accept, malicious_quarantine}`. Zero synthetic `"uncertain"` ground-truth cohort. |
| **`OD-3`** | **`A`** | Stage `B3`-comparable `+1.25` covariate drift on first `min(4, d)` features (labels untouched) + strictly disjoint `StratifiedShuffleSplit` `D_val_probe` (`1,200` rows) and `D_val_cal` (`W1: 6,652`, `W3: 16,847`) from `X_val` (`X_test` `100%` untouched). |
| **`OD-4`** | **`A`** | Freeze Stage `B3`'s exact `v3` thresholds (`Downweight >= 0.75`, `Hold >= 1.15`, `strike >= 1.65`, `Quarantine: catastrophic or strikes >= 2`, `ema = 0.60/0.40`) and fixed monotonic calibration link $\hat{p}_{\text{mal}} = \sigma(e_{t,k} - 1.15)$; zero confirmatory tuning. |
| **`OD-5`** | **`A`** | Retain exact `8` scenarios `S0–S7` (`S0` clean stationary control, `S1` pure benign drift control, `S2` pure `label_flip`, `S3–S6` mixed drift + `label_flip`/`data_poisoning`/`backdoor`/`byzantine_sign_flip`, `S7` omniscient `ALIE` honest stress boundary); no `S8`. |
| **`OD-6`** | **`A`** | Keep `C3` continual replay adaptation **OFF** throughout `EXP-GAP-2` to isolate `C1` attribution and `v3` telemetry cleanly; reserve coupled `C1 + C2 + C3` closed-loop `E6` ablation for `EXP-GAP-3`. |
| **`OD-7`** | **`A`** | Retain `3` pre-registered per-window Holm-Bonferroni families (`F1`, `F2`, `F3`) totaling `28` primary Holm tests (`14` on `W1`, `14` on `W3`; never pooled). |
| **`UR-1`** | **`A`** | Use Stage `B3`'s seeded `4,000`-row global `X_train` PSI reference with `10` quantile bins (`min_edges >= 3`, `eps = 1e-5`, `X`-only, zero labels, never self-referential client-partition PSI). Exact sampling seed, construction, and raw-row overlap boundary documented in §4.2 and §9 (`UR-5`, `UR-6`). |
| **`UR-2`** | **`A`** | `v3_ablation_binary_quarantine` retains `v3`'s exact quarantine trigger (`catastrophic or strikes >= 2 -> w = 0.00`, else `w = 1.00`) and identical `0.5/0.5` aggregator, isolating the exact removal of intermediate `Downweight (0.35)` and `Hold (0.10)` tiers (§3.3). |
| **`UR-3`** | **`A`** | Match Stage `B3`'s exact executed `0.5 / 0.5` aggregation code (`0.5 * weighted_fedavg + 0.5 * trimmed_mean(trim_ratio=0.15)` when `|kept| >= 5`, else `weighted_fedavg`) and document the stale inline `70/30` comment in `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L416 as a source-code inconsistency without modifying that file. |
| **`UR-4`** | **`A`** | Retain `F3` (`v3` vs. `v3_ablation_no_drift_comp` on `BD-EWR`) at `m = 4` over `{S1, S3, S4, S5}` separately per `W1` and `W3`; keep `S6` and `S7` `BD-EWR` comparisons strictly exploratory (`EXPLORATORY_NOT_IN_PRIMARY_HOLM`). |

---

## 2. Research Question, Hypotheses, Scope & Explicit Non-Claims

### 2.1 Research Question & Pre-Registered Hypotheses
- **Primary Research Question (`RQ-GAP2`):** Under Non-IID federated `CompactMLP` training (`Dirichlet alpha = 0.5`, `K = 10` simulated gateways, `n = 10` seeds) with **zero hidden client role labels**, does frozen multi-round EMA drift-compensated attribution (`v3`) reliably separate benign covariate drift from poisoning/Byzantine attacks — preserving **both** hard-quarantine safety (`BFQR`) and **total effective benign weight retention** (`BEWR`, accounting for `Downweight = 0.35` and `Hold = 0.10`) — while suppressing malicious update weight (`MAR`) and maintaining downstream untouched-`X_test` `CompactMLP` utility?
- **Pre-Registered Directional Hypotheses (Tested Two-Sided at $\alpha = 0.05$ Separately on `W1` and `W3`; `W1 ⊂ W3` Never Pooled):**
  - **`H1` (`F1`, `m = 6`/window):** `v3` achieves higher **`BEWR`** than single-round `v2` (`single_round_v2_raw_vloss`) across `{S1, S3, S4, S5, S6, S7}`, confirming benign preservation without hidden `Hold`/`Downweight` suppression.
  - **`H2` (`F2`, `m = 4`/window):** `v3` achieves lower **`MAR`** than `no_attribution_trimmed_mean` across all four non-omniscient mixed attacks `{S3, S4, S5, S6}`.
  - **`H3` (`F3`, `m = 4`/window):** `v3` achieves higher **`BD-EWR`** than `v3_ablation_no_drift_comp` across `{S1, S3, S4, S5}`, isolating the causal effect of drift-stratified validation referencing and cohort-alignment dampening.

### 2.2 Explicit Non-Claims & Scope Boundaries
`EXP-GAP-2` **cannot** support — and explicitly disclaims:
1. Full **`C1 + C2 + C3` closed-loop (`E6`)** validation or coupled `C3` replay under simultaneous attack (`C3` is OFF per `OD-6`; owned by `EXP-GAP-3`).
2. `C2` 4-tier graduated response orchestration latency/overhead benchmarking on physical IoT edge hardware (owned by `EXP-GAP-3`).
3. Positive malicious recall on omniscient in-distribution `ALIE` (`S7` is a pre-registered **honest adversarial stress boundary**, excluded from `F2`, per `U-B3-03`).
4. Formal differential privacy (`dp_enabled = False`), active cryptographic Secure Aggregation (`secure_aggregation_active = False`), natural chronological/conditional concept drift, or `E5` cross-dataset transfer (`HOLD`).

---

## 3. Exact Non-Interchangeable Label Schema, Matrix Semantics & `v3` Equations

### 3.1 Three-Layer Label & Action Taxonomy (Never Conflated)
1. **Layer 1 — Ground-Truth Client Role (`true_role`, post-hoc evaluation only, never visible to attributor):**
   - `benign_stationary`, `benign_drift`, `malicious` (strictly `3` roles; zero synthetic `"uncertain"` ground-truth role per `OD-2: 2A`).
2. **Layer 2 — Implemented Action Tier (`action_tier` & exact weight $w_{t,k}^{\text{attr}}$):**
   - `Accept` (`1.00`), `Downweight` (`0.35`), `Hold` (`0.10`), `Quarantine` (`0.00`).
3. **Layer 3 — Exact Predicted States (`pred_state_5`, `pred_state_4`, `pred_decisive_3`):**

| `pred_state_5` (`3×5` Col) | `pred_state_4` (`3×4` Col) | `pred_decisive_3` (`3×3` Col) | `action_tier` ($w$) | Exact Trigger in `v3` (`OD-4: A`) | Mapping in Other `5` Policies |
|---|---|---|---|---|---|
| `normal_accept` | `normal_accept` | `normal_accept` | `Accept` (`1.00`) | `not catastrophic`, `strikes < 2`, `ema < 0.75`, `client_psi < 0.25` | `not flagged` and `client_psi < 0.25` (`v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution`; maps to `engine.py` `normal_aligned_update`) |
| `benign_drift_accept` | `benign_drift_accept` | `benign_drift_accept` | `Accept` (`1.00`) | `not catastrophic`, `strikes < 2`, `ema < 0.75`, `client_psi >= 0.25` | `not flagged` and `client_psi >= 0.25` (maps to `engine.py` `benign_distribution_drift`) |
| `uncertain_downweight` | `uncertain` | `None` *(abstained)* | `Downweight` (`0.35`) | `not catastrophic`, `strikes < 2`, `0.75 <= ema < 1.15` | Emitted ONLY by `v3` and `v3_ablation_no_drift_comp`; strictly `0` in `v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution` |
| `uncertain_hold` | `uncertain` | `None` *(abstained)* | `Hold` (`0.10`) | `not catastrophic`, `strikes < 2`, `ema >= 1.15` *(incl. single-strike `ema >= 1.65, strikes == 1`)* | Emitted ONLY by `v3` and `v3_ablation_no_drift_comp`; strictly `0` in `v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution` |
| `malicious_quarantine` | `malicious_quarantine` | `malicious_quarantine` | `Quarantine` (`0.00`) | `catastrophic == True` **OR** `strikes >= 2` | `flagged == True` (`v1`, `v2`, `v3_ablation_binary_quarantine`; maps to `engine.py` `malicious_*`); strictly `0` in `no_attribution` |

### 3.2 Exact Dimensions, Semantics & Non-Interchangeability of the Three Matrices
The three matrices serve distinct analytical functions and are **NOT interchangeable**:

| Matrix Name | Exact Dimensions | Row Semantics (True Role) | Column Semantics (Predicted State) | Cell Sum | Non-Interchangeability Rule |
|---|---|---|---|---:|---|
| **`contingency_3x5`** | **`3 × 5`** | `{benign_stationary, benign_drift, malicious}` | `{normal_accept, benign_drift_accept, uncertain_downweight, uncertain_hold, malicious_quarantine}` | `90` | **Primary audit ground truth:** only representation preserving `Downweight (0.35)` vs. `Hold (0.10)` separately. |
| **`contingency_3x4`** | **`3 × 4`** | `{benign_stationary, benign_drift, malicious}` | `{normal_accept, benign_drift_accept, uncertain, malicious_quarantine}` (`uncertain = DW + Hold`) | `90` | **Non-square selective-decision matrix:** merges `Downweight + Hold` into `uncertain`; NOT interchangeable with `3×5` (loses `DW` vs. `Hold` split) and NOT a square `3×3` confusion matrix. |
| **`decisive_3x3`** | **`3 × 3`** | `{benign_stationary, benign_drift, malicious}` | `{normal_accept, benign_drift_accept, malicious_quarantine}` | $N_{\text{dec}} = 90 - N_{\text{unc}}$ | **Square confusion matrix restricted to decisive calls only:** exact `1-to-1` row-to-column mapping (`benign_stationary ↔ normal_accept`, `benign_drift ↔ benign_drift_accept`, `malicious ↔ malicious_quarantine`); MUST ALWAYS be co-reported with `selective_coverage = N_dec / 90` and `uncertain_rate = N_unc / 90`, and is NEVER interchangeable with `3×4` or `3×5`. |

*(Legacy note: `src/dafidaf/attribution/engine.py` L234 emits `uncertain_insufficient_evidence`, whereas Stage `B3`'s `single_round_v1_geometry` and `single_round_v2_raw_vloss` L319–L331 are strictly binary `Accept`/`Quarantine`; `EXP-GAP-2` retains Stage `B3`'s exact binary `v1`/`v2` rules for direct `U-B3-01`–`U-B3-03` comparability.)*

### 3.3 Exact `v3` Equations, Ablation Isolation (`UR-2: A`) & Aggregator Source Note (`UR-3: A`)
Frozen verbatim from `stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` L337–L379 & L407–L422:
1. Cohort median $\tilde{\Delta}_t = \operatorname{coord\_median}_k(\Delta_{t,k})$, $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, $c_{t,k} = \cos(\Delta_{t,k}, \tilde{\Delta}_t)$, $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, $\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$.
2. Drift-stratified validation-loss $z$-score:
   $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - m^{\text{ref}}_{t,k}}{\max(\operatorname{median}_j |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)}\right), \qquad m^{\text{ref}}_{t,k} = \begin{cases} \operatorname{median}_{j: I_{t,j}=1}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=1 \land \sum_j I_{t,j} \ge 2 \\ \operatorname{median}_{j: I_{t,j}=0}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=0 \land \sum_j (1-I_{t,j}) \ge 2 \\ m_t, & \text{otherwise} \end{cases}$$
3. Geometry risk & drift-cohort alignment dampening:
   $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5))$$
   If $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$: $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$.
4. Instantaneous score, EMA, strikes & monotonic link (`OD-4: A`):
   $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{1,k}, & t = 1 \\ 0.60\,e_{t-1,k} + 0.40\,s^{\text{inst}}_{t,k}, & t > 1 \end{cases}$$
   $$\text{catastrophic}_{t,k} = \mathbb{I}\!\left[\neg\text{all\_finite}(\Delta_{t,k}) \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right]$$
   $$\text{strikes}_{t,k} = \begin{cases} \text{strikes}_{t-1,k} + 1, & \text{catastrophic}_{t,k} \lor e_{t,k} \ge 1.65 \\ \max(0,\, \text{strikes}_{t-1,k} - 1), & \text{otherwise} \end{cases}, \qquad \hat{p}_{\text{mal}}(t,k) = \begin{cases} 0.999999, & \text{catastrophic}_{t,k} \\ \frac{1}{1 + e^{-(e_{t,k} - 1.15)}}, & \text{otherwise} \end{cases}$$
5. **Exact Mechanistic Ablation Definitions (`UR-2: A`):**
   - **`v3_ablation_no_drift_comp`:** Removes *solely* drift-stratified referencing ($m^{\text{ref}}_{t,k} \equiv m_t$) and drift-cohort dampening (`0.25/0.40` disabled), keeping EMA, strikes, `Downweight`/`Hold`/`Quarantine` weights, and the `0.5/0.5` aggregator identical to `v3`.
   - **`v3_ablation_binary_quarantine`:** Retains `v3`'s **exact** drift-compensated EMA score $e_{t,k}$, **exact** strike update, **exact** quarantine trigger (`catastrophic or strikes >= 2 -> w = 0.00`; otherwise `w = 1.00`), and **exact** `0.5/0.5` aggregator. **Behavior precisely removed:** eliminates *solely* the two intermediate graduated uncertainty tiers (`Downweight`: `0.75 <= ema < 1.15 -> w = 0.35`, and `Hold`: `ema >= 1.15` with `strikes < 2 -> w = 0.10`), routing those client-rounds to `Accept (w = 1.00)` (`uncertain = 0`, `BDR = 0`, `BHR = 0`, `selective_coverage = 1.000`, `BEWR == 1 - BFQR`).
6. **Aggregation Rule & Documented Stage `B3` Source-Code Inconsistency (`UR-3: A`):**
   - For `v3`, `v3_ablation_no_drift_comp`, and `v3_ablation_binary_quarantine`: let `kept = [k for k in 0..9 if w_attr[k] > 0.0]` (fallback `kept = [0..9]` if `len(kept) < 3`, logging `fallback_triggered = True`), `w_eff = [w_attr[k] * n_k for k in kept]`, `d_eff = [deltas[k] for k in kept]`. When `len(kept) >= 5`, compute:
     $$\Delta_t^{\text{agg}} = 0.5\,\operatorname{WeightedFedAvg}(d_{\text{eff}}, w_{\text{eff}}) + 0.5\,\operatorname{TrimmedMean}(d_{\text{eff}}, \text{trim\_ratio}=0.15)$$
     else $\operatorname{WeightedFedAvg}(d_{\text{eff}}, w_{\text{eff}})$.
   - **Documented Source-Code Inconsistency (Do Not Modify Stage `B3` File):** `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b2_b3_adaptive_byzantine_and_v3_attribution.py` line `416` contains the stale inline comment `# Blend weighted mean (70%) + coordinate median of kept (30%)`, whereas actual executed lines `417–419` execute the exact `0.5 * weighted_fedavg + 0.5 * trimmed_mean(0.15)` formula above. `EXP-GAP-2` matches the executed `0.5 / 0.5` code verbatim.

---

## 4. Disjoint Probe/Calibration Split, PSI Reference Construction & Verified 960-Run Matrix

### 4.1 Disjoint `X_val` Probe / Calibration Split (`OD-3: A`)
Per `(window, seed)`, fixing Stage `B3`'s `Val` overlap defect (`L211` vs. `L430`):
1. **`D_val_probe_pool` vs. `D_val_cal`:** `StratifiedShuffleSplit(n_splits=1, test_size=0.50, random_state=seed)` on `X_val`:
   - `W1` (`13,303`: `747` ben / `12,556` atk): `D_val_probe_pool = 6,651` (`373` ben), `D_val_cal = 6,652` (`374` ben).
   - `W3` (`33,693`: `625` ben / `33,068` atk): `D_val_probe_pool = 16,846` (`312` ben), `D_val_cal = 16,847` (`313` ben).
2. **`D_val_probe` (`1,200` rows):** `StratifiedShuffleSplit(n_splits=1, train_size=1200, random_state=seed + 1)` strictly inside `D_val_probe_pool`:
   - `W1 D_val_probe`: `1,200` rows (`67` ben / `1,133` atk).
   - `W3 D_val_probe`: `1,200` rows (`22` ben / `1,178` atk; fail-closed guard: `n_benign >= 15`).
3. **Role Lock & `X_test` Isolation:** Server `client_vloss_delta` uses **only** `D_val_probe`; post-`R10` threshold $\tau_{\text{val}}$ calibration uses **only** `D_val_cal`; `X_test` (`W1: 13,253`, `W3: 10,547`) is **`100%` untouched** during `R1..R10`, PSI, probing, and calibration. Runtime assertions enforce `set(idx_val_probe).isdisjoint(set(idx_val_cal))`, `x_test_used_for_probe_psi_or_cal == False`, `attributor_received_true_roles == False`, and pre/post raw-array SHA-256 invariance.

### 4.2 PSI Reference Construction & Raw-Row Independence Audit (`UR-1: A` & Open Item `UR-5` / `UR-6`)
- **Formula (Exact Match to `stage_b2_b3` L166–L179):** `compute_feature_psi(ref_X, Xk, bins=10)` computes per-feature `10`-bin empirical quantile edges `np.unique(np.quantile(ref_X[:, j], np.linspace(0, 1, 11)))` (skipping features with `< 3` unique edges), clips normalized bin proportions to `[1e-5, 1.0]`, computes $\text{PSI}_j = \sum_b (p_b^{\text{cur}} - p_b^{\text{ref}})\ln(p_b^{\text{cur}} / p_b^{\text{ref}})$, and returns $\max_j \text{PSI}_j$. `X`-only (zero label access); quantile bin edges frozen once before `R1` across all `10` clients. **Self-referential client-partition PSI (`ref_X = X_train[parts[k]]`) is strictly prohibited.**
- **Sampling Seed & Construction:** Drawn without replacement (`size = min(4000, len(X_train))`) from unperturbed `X_train` prior to `R1`, using a dedicated deterministic RNG stream `np.random.default_rng(np.random.SeedSequence([seed, WINDOW_ID, 301]))` (proposed under **`UR-6`**, decoupled from `D_val_probe`; vs. Stage `B3`'s coupled `np.random.default_rng(seed + 999)` second draw after `val_slice_idx`).
- **Critical Row-Independence Audit Finding (Surfaced Honestly as `UR-5`):**
  - Under exact Stage `B3` execution (`parts[0..9]` covers `100%` of `X_train` and `ref_X` draws `4,000` global rows from `X_train`), `ref_X` is **independent of client IDs and independent of all injected drift/poisoning perturbations** (non-self-referential global baseline), **but is NOT strictly row-disjoint from each client's unperturbed `X_train[parts[k]]`**: on average, `4,000 / 62,488 = 6.40%` (`W1`) and `4,000 / 147,355 = 2.71%` (`W3`) of each client's raw rows appear inside global `ref_X`.
  - If **strict `0%` raw-row disjointness** between `ref_X` and every client's evaluated `X_train[parts[k]]` is required, `4,000` stratified rows must be held out as `D_train_psi_ref` *before* partitioning the remaining `D_fl_train = X_train \ D_train_psi_ref` (`W1: 58,488`, `W3: 143,355`). This choice is surfaced transparently as **`UR-5`** in §9 rather than silently hidden.

### 4.3 Explicit 960-Run Confirmatory Matrix (`2 × 8 × 6 × 10 = 960`)

| Dimension | Count | Exact Specification |
|---|---:|---|
| Windows (`OD-1: A`) | **`2`** | `ToN-IoT W1` (`d = 11`, `3,073` params, `12,292 B`), `ToN-IoT W3` (`d = 10`, `3,009` params, `12,036 B`) |
| Scenarios (`OD-5: A`) | **`8`** | `S0` (`clean_stationary_control`, `90/0/0`), `S1` (`pure_benign_drift_control`, `63/27/0`), `S2` (`pure_attack_label_flip`, `72/0/18`), `S3` (`mixed_drift_label_flip`, `45/27/18`), `S4` (`mixed_drift_data_poisoning`, `45/27/18`), `S5` (`mixed_drift_backdoor`, `45/27/18`), `S6` (`mixed_drift_byzantine_sign_flip`, `45/27/18`), `S7` (`mixed_drift_alie_boundary`, `45/27/18`) |
| Policies (`6` Arms) | **`6`** | `no_attribution_trimmed_mean`, `single_round_v1_geometry`, `single_round_v2_raw_vloss`, `v3_ablation_no_drift_comp`, `v3_ablation_binary_quarantine`, `multiround_v3_ema_drift_compensated_graduated` |
| Seeds (`n = 10, df = 9`) | **`10`** | `(42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` |
| **Confirmatory Total** | **`960`** | **$2 \times 8 \times 6 \times 10 = 960$ runs** (`480 W1 + 480 W3`; `96` `(window, scenario, policy)` cells × `10` seeds; `90` active client-rounds/run = `86,400` active client-rounds) |
| **Excluded Gate 1 Pilot** | **`2`** | `run_A` & `run_B` (`ToN-IoT W1`, `S3 mixed_drift_label_flip`, `v3`, `seed = 42`), strictly excluded from `960` confirmatory runs |

*(Model/local training: `CompactMLP(in_dim, 2)`, `1` epoch/round, `batch_size = 1024`, `AdamW(lr = 5e-3)`, clamped client-local `pos_weight ∈ [0.1, 10.0]` (`1.0` single-class fallback), `T = 10` rounds (`R1` clean warm-up, `R2..R10` active), `C3` replay OFF per `OD-6: A`.)*

---

## 5. Mathematical Estimability & Zero-Denominator Map Across All `8` Scenarios

Every run evaluates `R2..R10` (`90` active client-rounds) and obeys strict `null` (`None`) guards — never silently imputing `0.0` for undefined `0/0` ratios:

| Metric | Denominator | `S0` (`90/0/0`) | `S1` (`63/27/0`) | `S2` (`72/0/18`) | `S3–S7` (`45/27/18`) | Exact Degenerate / Zero-Denominator Rule |
|---|---|---|---|---|---|---|
| **`BEWR`** | `90` (`S0–S1`), `72` (`S2–S7`) | Defined | **Defined (`F1`)** | Defined | **Defined (`F1`)** | Strictly $\ge 72$; always estimable. |
| `BFQR`, `BHR`, `BDR`, `BAPR` | `90` (`S0–S1`), `72` (`S2–S7`) | Defined | Defined | Defined | Defined | Identity `BAPR == BFQR + BHR + BDR` asserted (`<= 1e-9`). |
| **`BD-EWR`**, `BD-FQR` | `27` (`S1, S3–S7`), `0` (`S0, S2`) | `None` | **Defined (`F3`)** | `None` | **Defined (`F3` on `S3–S5`)** | Logged `null` on `S0`/`S2`. |
| **`MAR`**, `MAMR`, `malicious_recall` | `18` (`S2–S7`), `0` (`S0–S1`) | `None` | `None` | Defined | **Defined (`F2` on `S3–S6`)** | Logged `null` on `S0`/`S1`. |
| `malicious_precision` | `TP_mal + FP_mal` | `None` | `None` | If pred `> 0`, else `None` | If pred `> 0`, else `None` | Log `null` + `precision_undefined = True` if `TP_mal + FP_mal == 0`. |
| `malicious_f1` | `2*TP + FP + FN` | `None` | `None` | Defined | Defined | Equals `0.0` when `TP == 0` and support `18 > 0`. |
| `uncertain_rate`, `selective_coverage` | `90` (and per present role) | Defined | Defined | Defined | Defined | `selective_coverage = 1 - uncertain_rate`; per-role rates `None` if support `0`. |
| **`decisive_3x3` Class P/R/F1 & `Macro-F1_3class`** | $N_{\text{dec}}$ per present role | `stat` only (`3class = None`) | `stat` + `drift` (`2`-class Macro-F1; `3class = None`) | `stat` + `mal` (`2`-class Macro-F1; `3class = None`) | **All 3 classes defined** (if $N_{\text{dec}} > 0$) | Never average over `0`-support classes; log `present_classes`, `selective_coverage`; `Precision(c) = None` if column sum `0`; all decisive metrics `None` if $N_{\text{dec}} == 0$. |
| `MCC`, `Balanced_Accuracy` | `72` benign + `18` mal | `None` | `None` | Defined | Defined | If `TP+FP == 0` or `TN+FN == 0`, `MCC = 0.0` with `mcc_degenerate_zero_pred = True`. |
| `ROC-AUC`, `PR-AUC`, `ECE`, `AURC` (`ema_score` / $\hat{p}_{\text{mal}}$) | `72` benign + `18` mal (`S2–S7`) | `None` (`Brier` vs `y=0` defined) | `None` (`Brier` vs `y=0` defined) | Defined | Defined | Continuous-score policies (`v3`, `v3_ablation_*`) only; binary `v1`/`v2` log step-score `Brier` and `auc_continuous = None`. |
| Downstream untouched `X_test` (`Cal-F1`, `Fixed-0.50 F1`, `ROC-AUC`, `PR-AUC`) | `13,253` (`W1`), `10,547` (`W3`) | Defined | Defined | Defined | Defined | Always estimable on all `960` runs. |

---

## 6. Complete `v3` `Hold` / `Downweight` Telemetry & Raw Trace Schema

Every standalone `run_report.json` logs:
- **Run-Level `attribution_telemetry`:** `contingency_3x5`, `contingency_3x4`, `decisive_3x3` (`N_dec`, `selective_coverage`, per-class P/R/F1, `macro_f1_present_classes`, `macro_f1_3class`), `BEWR`, `BD-EWR`, `BFQR`, `BHR`, `BDR`, `BAPR`, `MAR`, `MAMR`, `normalized_agg_weight_share_by_role`, `all_zero_fallback_rounds`, `all_zero_fallback_round_ids`, plus calibration (`ECE`, `Brier`, `AURC`, `ROC-AUC`, `PR-AUC`).
- **Per-Client, Per-Round Raw Trace (`100` records/run = `R1` warm-up + `R2..R10` active):** `round_id`, `client_id`, `true_role` *(evaluation metadata only)*, `client_psi`, `is_drift_flagged`, `cos_sim_to_median`, `norm_ratio_to_median`, `val_loss_delta`, `val_loss_ref_median`, `val_loss_z`, `geom_risk`, `inst_score`, `ema_score`, `catastrophic_flag`, `strikes`, `pred_state_5`, `pred_state_4`, `pred_decisive_3`, `action_tier`, `attr_weight`, `effective_norm_agg_weight`, `attr_prob_malicious_cal`, and `fallback_triggered`.

---

## 7. Formal Pre-Registered Holm-Bonferroni Plan (`28` Primary Tests), Acceptance & Abort Gates

### 7.1 Explicit 28-Test Primary Holm-Bonferroni Matrix (`OD-7: A` & `UR-4: A`)
Matched-seed run-level paired Student-$t$ (`n = 10`, `df = 9`, two-sided $\alpha = 0.05$, 95% $t$-CI, Cohen's $d_z$) + companion **exact two-sided Wilcoxon signed-rank** (`zero_method="wilcox"`, `method="exact"`, `p_min = 0.001953`). Degenerate constant nonzero paired differences (`sd_diff == 0, mean_diff != 0`) log `degenerate_zero_var = True`, `t_stat = None`, `cohens_dz = None`, `p_value = 0.0`. Step-down Holm-Bonferroni is applied **strictly within each family separately per window (`W1` and `W3` never pooled)**:

| Family (`W ∈ {W1, W3}`) | `m` / Window | `2`-Window Tests | Treatment vs. Baseline | Metric (Expected Direction) | Exact Scenarios | Denominator Verified |
|---|---:|---:|---|---|---|---|
| **`F1_W1` / `F1_W3`** | `6` | `12` | `v3` vs. `single_round_v2_raw_vloss` | **`BEWR`** (`v3 - v2 > 0`) | `S1, S3, S4, S5, S6, S7` | `90` (`S1`), `72` (`S3–S7`) |
| **`F2_W1` / `F2_W3`** | `4` | `8` | `v3` vs. `no_attribution_trimmed_mean` | **`MAR`** (`v3 - base < 0`) | `S3, S4, S5, S6` *(excludes `S7 ALIE` boundary)* | `18` (`S3–S6`) |
| **`F3_W1` / `F3_W3`** | `4` | `8` | `v3` vs. `v3_ablation_no_drift_comp` | **`BD-EWR`** (`v3 - abl > 0`) | `S1, S3, S4, S5` *(`S6`/`S7` `BD-EWR` exploratory per `UR-4: A`)* | `27` (`S1, S3–S5`) |
| **Total Primary Holm** | **`14` / window** | **`28`** | — | — | — | **100% strictly positive** |

- **Result Tiers:** `CONFIRMATORY_HOLM` (`p_Holm < 0.05`), `EXPLORATORY_RAW_ONLY` (`p_raw < 0.05 <= p_Holm`), `NS` (`p_raw >= 0.05`), and `EXPLORATORY_NOT_IN_PRIMARY_HOLM` (all non-primary comparisons: `S0`, `S2`, `S6`/`S7` `BD-EWR`, `S7` `ALIE` recall/MAR, `BFQR`, `v3` vs. `v1`, `v3` vs. `v3_ablation_binary_quarantine`, `label_flip` recall vs. `v2`, calibration `ECE`/`Brier`/`AURC`, and downstream `X_test` Macro-F1 / ROC-AUC).

### 7.2 Pre-Registered Acceptance, Honest-Falsification & Technical Abort Rules
- **Pre-Registered `v3` Benign-Safety Acceptance (`S0` & `S1`):** Mean `BFQR <= 0.05`, mean `BEWR >= 0.90`, and `all_zero_fallback_rounds == 0` across `10/10` seeds. **Honest Falsification Rule:** If `v3` meets `BFQR <= 0.05` but `BEWR < 0.85` on `S0` or `S1`, explicitly classify `v3` as exhibiting **hidden `Hold`/`Downweight` benign suppression**.
- **Pre-Registered Confirmatory Efficacy Benchmark (Per Window):** `>= 4/6` `CONFIRMATORY_HOLM` on `F1`, `>= 3/4` on `F2`, and `>= 3/4` on `F3` with concordant Wilcoxon direction (`W3` evaluated independently under its `53:1` imbalance boundary).
- **Hard Fail-Closed Technical Abort Gates (Zero Retries):**
  1. Gate 1 Determinism Pilot (`VER-3`) diff `> 1e-6` on $\theta_{10}$ / probabilities / continuous scores, OR `> 0` discrete mismatches on `100` client-round actions/tiers/strikes.
  2. Any `NaN`/`Inf` in honest updates/metrics/JSON; any overlap between `D_val_probe`, `D_val_cal`, `X_train`, `X_test`; any raw-array SHA-256 mutation; or `D_val_probe` benign count `< 15`.
  3. Any accounting violation (`sum(contingency_3x5) != 90`, `|BAPR - (BFQR + BHR + BDR)| > 1e-9`, or `|BEWR - (1 - BFQR)| > 1e-9` on binary policies `v1`, `v2`, `v3_ablation_binary_quarantine`, `no_attribution`).
  4. Any preflight SHA-256 mismatch on frozen ledgers or frozen `EXP-GAP-1` artifacts.
  *(Note: `all_zero_fallback_rounds > 0` on legacy baseline `v2` is logged as a diagnostic, NOT a suite-aborting error.)*

---

## 8. Execution Governance, Compute Estimate & Append-Only Ledger Plan

- **Two-Gate Approval:** Gate 1 Determinism Pilot (`2` excluded runs) + independent read-only Post-Pilot Audit → Gate 2 Confirmatory (`960` runs, `~32–48 min` on desktop `GTX 1650`, `< 1.2 GB` VRAM, `~45 MB` external JSON + `.sha256` sidecars under `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b5_exp_gap2_c1_attr\`) + independent read-only Post-Confirmatory Audit.
- **Append-Only Ledger Integration (`v1.2`, Domain `D8`, `U-B5-01`–`U-B5-07`):** Written strictly as a new file `docs/research/DA-FIDAF/GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md` after Post-Confirmatory Audit `PASS`, adding `+960` active confirmatory runs to the `2,325` cumulative disjoint total (`3,285` total; zero double-counting of Stage `B3`'s `250` preliminary `n = 5` runs; `2` Gate 1 pilot runs excluded) while preserving both frozen pre-GAP-1 ledgers and `GAP-1` addendum `v1.1` byte-identical.

---

## 9. Remaining Minor Unresolved Items Surfaced by Consistency Audit (`UR-5` – `UR-6`)

Zero major design gaps remain (`OD-1`–`OD-7` and `UR-1`–`UR-4` are all ratified). Only **two tightly scoped PSI-sampling implementation details** surfaced during the `UR-1: A` row-independence check require explicit confirmation before freezing `EXP_GAP_2_Protocol_v2_1.md`:

| ID | Technical Detail | Options (Recommended First) | Exact Trade-Off |
|---|---|---|---|
| **`UR-5`** | **Raw-Row Overlap Between `4,000`-Row `X_train` PSI Reference & Client Partitions** | **A (Recommended — Exact Stage `B3` Parity):** Partition `100%` of `X_train` across `K = 10` clients (`W1: 62,488`, `W3: 147,355`) and draw the `4,000`-row global `X_train` reference from `X_train` (`X`-only, independent of client IDs and perturbations, non-self-referential), **explicitly disclosing** the `~6.40%` (`W1`) / `~2.71%` (`W3`) expected raw-row overlap with unperturbed `X_train[parts[k]]`.<br>**B (Strict `0%` Raw-Row Disjointness):** Hold out a strictly disjoint stratified `4,000`-row `D_train_psi_ref` (`X`-only) from `X_train` *before* running `partition_clients_np` on the remaining `D_fl_train` (`W1: 58,488`, `W3: 143,355`; runtime `assert` verifies `0` shared rows). | `A` preserves `100%` identical client shard sizes to Stage `B3` with small disclosed raw-row overlap; `B` enforces strict `0%` raw-row overlap at the cost of `-6.4%` (`W1`) / `-2.7%` (`W3`) fewer training rows per client. |
| **`UR-6`** | **RNG Stream for the `4,000`-Row `X_train` PSI Sample** | **A (Recommended):** Dedicated independent `np.random.default_rng(np.random.SeedSequence([seed, WINDOW_ID, 301]))` (decoupled from `D_val_probe` RNG; matches `EXP-GAP-1` `SeedSequence` discipline).<br>**B:** Legacy Stage `B3` `np.random.default_rng(seed + 999)` drawn directly without coupling to `val_slice_idx` (note: Stage `B3`'s `val_slice_idx` draw is replaced by `StratifiedShuffleSplit` under `OD-3: A`). | `A` provides collision-free hierarchical `SeedSequence` provenance consistent with `EXP-GAP-1`. |
