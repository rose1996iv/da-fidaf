# DA-FIDAF `EXP-GAP-3` Protocol — `v1.0-DRAFT` (`C2` 4-Tier Graduated Response, Integrated `C1 + C2 + C3` Closed-Loop `E6` Ablation & Systems Overhead Telemetry)

**Document Version:** `v1.0-DRAFT` *(Initial pre-registration design draft; NOT frozen and NOT approved for execution)*  
**Date:** `2026-11-28`  
**Status:** **`DRAFT FOR DESIGN REVIEW — ZERO IMPLEMENTATION, PILOT, OR EXECUTION AUTHORIZED`** *(All open design decisions `OD3-1`–`OD3-6` require explicit user ratification before promotion to candidate/freeze)*  
**Repository & Immutable Provenance Anchors (All Verified Untouched):**
- Repository `HEAD`: `I:\Projects\da-fidaf` (`main`, commit `5a5f74e251acf1013cb2a7b3f3e91ef297f83780`)
- Closed `EXP-GAP-1` Anchors (`C3` Drift-Gated Replay, `320` runs, `PASS 7/7`):
  - [`EXP_GAP_1_Protocol_v5_0.md`](../GAP-1/EXP_GAP_1_Protocol_v5_0.md) (`SHA-256: 0ee5dbd15e2116ab0294bcd7d5f8a715837a97aa99cd761e024645f6e7899ad2`)
  - [`GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md`](../GAP-1/GAP_1_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_1.md) (`SHA-256: 8de56f836a24309cec7365c15a5eff087c097921dc0650b6afac56a91dc60fa0`)
- Closed `EXP-GAP-2` Anchors (`C1` Attribution Fidelity & Complete `v3` Telemetry, `960` runs, `PASS 7/7`):
  - [`EXP_GAP_2_Protocol_v3_0.md`](../GAP-2/EXP_GAP_2_Protocol_v3_0.md) (`SHA-256: 2b9c6b671ccfdc0b0db892245ab11f66e20ac7b36257dfb027a6b75f20984ac3`)
  - [`GAP_2_FINAL_EXPERIMENT_REPORT.md`](../GAP-2/GAP_2_FINAL_EXPERIMENT_REPORT.md) (`SHA-256: ca598d6952f6ec1c9717c3080dbce785260053d58a85d63902f78d60f74e5a9b`)
  - [`GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md`](../GAP-2/GAP_2_POST_CONFIRMATORY_AUDIT_REPORT.md) (`SHA-256: 66096660aa3526966087e6e8cc38e9fdfe4bac9f4227e2b74ddeb82ac5ff91a5`)
  - [`GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md`](../GAP-2/GAP_2_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_2.md) (`SHA-256: 48bbd7cc28f06ae85bc61b2e06e0b6f196361faabd591645092312dcc8985565`)
- Frozen Pre-GAP-1 Ledgers (Both Strictly Untouched):
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\unified_cross_stage_freeze\DA_FIDAF_Unified_Cross_Stage_Evidence_and_Claim_Ledger.md` (`f51eddcea12928c6ab465bd12a21e9c22f99b59a55d3a36a9cda210c09810d4f`)
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_a4_evidence_freeze\Stage_A4_Fix_Evidence_Freeze_and_Claim_Ledger.md` (`47f28614879b019f075cdfcc4e586998ad59588f584af11b6e6073bd5f6a7335`)
- **Methodology `v1.0` Source Disclosure (`GAP-01`):** Per [`DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md`](../../../methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md) and [`DA_FIDAF_METHOD_GAP_REGISTER.md`](../../../methodology/DA_FIDAF_METHOD_GAP_REGISTER.md), the original approved PhD proposal PDF/DOCX (`Methodology v1.0`) remains absent on disk (`GAP-01`). This draft anchors directly to the highest-authority on-disk architecture specs ([`risk_aware_aggregation.md`](../../../architecture/risk_aware_aggregation.md), [`attribution_engine.md`](../../../architecture/attribution_engine.md), [`DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md`](../../../architecture/DRIFT_AND_ATTACK_ATTRIBUTION_SPECIFICATION.md), [`EVALUATION_PROTOCOL.md`](../../../architecture/EVALUATION_PROTOCOL.md)), frozen `EXP-GAP-1`/`EXP-GAP-2` protocols and ledgers, and verified Phase 4 code (`common_phase4.py`, `compact_mlp_continual.py`, `stage_b5_exp_gap2_c1_attr.py`).

---

## 1. Motivation, Inherited Decisions & Research Hypotheses

### 1.1 Exact Gaps Addressed by `EXP-GAP-3` (Anchored to `U-B4-07`, `U-B5-05`, `U-B5-07`, `GAP-03`, `GAP-08`)
- **`EXP-GAP-1` (`320` runs, `U-B4-01`–`U-B4-07`)** validated `C3` drift-gated federated experience replay in isolation (`byzantine_clients = 0`), establishing Holm-confirmatory drift recovery (`F1_W1`: `3/3`), forgetting mitigation (`F2_W1`: `3/3`), and stationary compute savings (`F3_W1`/`F3_W3`: `98.1%–100%`), alongside a `W3` `53:1` minority-scarcity boundary.
- **`EXP-GAP-2` (`960` runs, `U-B5-01`–`U-B5-07`)** validated `C1` attribution fidelity in isolation (`C3` replay OFF), establishing `24/28` Holm-confirmatory comparative gains (`F1` `12/12` `BEWR` vs. `v2`, `F2` `8/8` `MAR` vs. `no_attribution`, `F3_W1` `4/4` causal `BD-EWR`), while **honestly falsifying** frozen `v3`'s absolute benign-safety target on `S0`/`S1` (`U-B5-05`: `BEWR = 0.831/0.836` `W1`, `0.699/0.750` `W3`, `BAPR = 19.4%–34.2%`) and revealing an `8–19` percentage-point `BEWR`-vs.-`MAR` trade-off between `v3`'s intermediate `Downweight (0.35)`/`Hold (0.10)` tiers and `v3_ablation_binary_quarantine`.
- **Three Unresolved Closed-Loop Questions Owned by `EXP-GAP-3`:**
  1. **Integrated Closed-Loop `E6` Causality (`C1 + C2 + C3`):** Under *simultaneous* benign covariate shift and adversarial poisoning/Byzantine attacks, does coupling `C1` attribution + `C2` 4-tier graduated response (including a `C2 -> C3` verified-quorum gate) with `C3` drift-gated replay preserve **both** drifted Macro-F1 recovery (`E2`) and prior-distribution forgetting protection (`D_prior_audit`) while blocking attackers from corrupting the continual-adaptation aggregate?
  2. **Honest Resolution of `U-B5-05` Inside the Closed Loop:** How do `C2`'s intermediate `Downweight (0.35)`/`Hold (0.10)` tiers compare against `C2`-ablated binary quarantine (`0.00`/`1.00`) — and optionally a **strictly validation-isolated, pre-registered recalibrated `C1_cal`** threshold arm (`OD3-1`) — when benign attenuation can also suppress legitimate `C3` adaptation votes?
  3. **Algorithmic Systems-Overhead Telemetry (`E6` / `GAP-08`):** What is the exact per-round wall time, communication payload, GPU VRAM, CPU RSS, and replay-reservoir memory overhead of `C1 + C2 + C3` relative to `C3-only`, `fine_tune`, and `static` on the desktop `GTX 1650` testbed (explicitly bounded against embedded IoT generalization)?

### 1.2 Inherited Ratified Decisions Reused Verbatim From `EXP-GAP-1` & `EXP-GAP-2`
To prevent protocol drift, `EXP-GAP-3` inherits the following locked decisions unless explicitly reopened in §6:
- **Window Separation (`OD-1: A`, `RD-4`):** Evaluate `ToN-IoT W1` (`89,269`, `d = 11`) and `ToN-IoT W3` (`191,738`, `d = 10`) strictly separately (`W1 ⊂ W3`, never pooled); exclude `train_test_network.csv`, `CICIoT2023`, and `Edge-IIoTset`; `E5` remains `HOLD`.
- **Model & Base FL Backbone (`common_phase4.CompactMLP`):** `Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)` (`3,073` params / `12,292 B` `W1`; `3,009` params / `12,036 B` `W3`), `K = 10` simulated gateways, pure `Dir(0.5)` base FL training on `D_fl_train` (`10` rounds, `2` local epochs/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`), `n_seeds = 10` (`SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)`, `df = 9`).
- **`C3` Replay Mechanics (`RD-1`, `RD-2`, `RD-3`, `RD-5`):** Frozen client-proportional stratified reservoirs `B_k` (`cap = 500`, `|B_k| >= 32`, single-class permitted without oversampling), shuffled-cycle CRN local adaptation sampler (`N_adapt_steps = 8`, `batch_size = 64`, `drop_last = False`, `32` curr + `32` rep for replay vs. `64` curr + `0` rep for compute-matched `fine_tune`, `AdamW(lr = 2e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`), simplex-floored `p_min = 0.06` stream partitioning, `q_min = 3`, `cooldown = 0`, `PageHinkley(delta = 0.005, threshold = 0.10, min_samples = 3)` reset strictly on participating accepted clients.
- **`C1`/`C2` Core Mechanics (`OD-2: 2A`, `OD-4: A`, `UR-2: A`, `UR-3: A`):** Zero-role-isolated 6-argument attributors, `3×5` / `3×4` / `decisive_3×3` non-interchangeable matrices, Option A descending-confidence tie-invariant `AURC`, `0.5 * WeightedFedAvg + 0.5 * TrimmedMean(trim_ratio = 0.15)` when `|kept| >= 5` else `WeightedFedAvg`, safe fallback `w_eff = n_k` when `|kept| < 3` (pre-fallback `w_attr` preserved in attribution telemetry), directional Holm tiers (`CONFIRMATORY_HOLM_FAVORABLE` / `CONFIRMATORY_HOLM_ADVERSE` / `EXPLORATORY_RAW_ONLY` / `NS`) + exact two-sided Wilcoxon companion.

### 1.3 Primary Research Question, Pre-Registered Hypotheses & Explicit Non-Claims
- **Primary Research Question (`RQ-GAP3`):** Under simultaneous controlled covariate shift and adversarial poisoning/Byzantine compromise (`f = 2/10` attackers, `n = 10` seeds, zero hidden role labels), does the integrated `C1 + C2 + C3` closed loop outperform component-ablated variants (`static`, `C3-only without C1/C2`, `C1+C2 without C3 replay`, and `C1+C3 without C2 graduated tiers`) on drifted Macro-F1 recovery, unseen prior-audit forgetting protection (`D_prior_audit`), and benign/malicious weight separation, and at what exact desktop algorithmic overhead?
- **Candidate Pre-Registered Directional Hypotheses (Tested Two-Sided at $\alpha = 0.05$ Separately on `W1` and `W3`; Subject to `OD3-6`):**
  - **`H1` (`F1_E6` — Closed-Loop Recovery Under Attack):** `full_dafidaf_c1_c2_c3` achieves higher `mean_r5_r10_pre_adapt_macro_f1` than `static_no_adapt` across mixed drift+attack scenarios `{E6-S2, E6-S3, E6-S4, E6-S5}`.
  - **`H2` (`F2_E6` — Adversarial Protection of `C3`):** `full_dafidaf_c1_c2_c3` achieves higher `mean_r5_r10_pre_adapt_macro_f1` than unprotected `c3_only_no_c1_c2` across `{E6-S2, E6-S3, E6-S4, E6-S5}`, proving `C1 + C2` causally defends `C3` continual adaptation against poisoning/Byzantine corruption.
  - **`H3` (`F3_E6` — Closed-Loop Forgetting Protection):** Compute-matched `full_dafidaf_c1_c2_c3` achieves lower `final_prior_audit_forgetting_delta` than `c1_c2_no_c3_finetune` across `{E6-S2, E6-S3, E6-S4, E6-S5}`, proving `C3` replay preserves prior knowledge even under concurrent attack.
  - **`H4` (`F4_E6` — `U-B5-05` `C2` Graduated-Tier / Recalibration Trade-Off):** Quantifies the exact closed-loop `BEWR` and `MAR` trade-off between `full_dafidaf_c1_c2_c3`, `c1_binary_c3_no_c2_tiers`, and (if ratified via `OD3-1`) validation-isolated `full_dafidaf_c1cal_c2_c3`.
- **Explicit Non-Claims & Scope Boundaries (Preserved Across All Manuscripts & Ledgers):**
  1. **`GAP-01`:** Original PhD proposal PDF/DOCX remains absent on disk; protocol anchors to verified repository specs and frozen `GAP-1`/`GAP-2` protocols.
  2. **`GAP-04`:** Non-DP baseline only (`dp_enabled = False`) and no active cryptographic Secure Aggregation (`secure_aggregation_active = False`).
  3. **`GAP-05`:** Evaluates `ToN-IoT W1` and `W3` strictly separately (`W1 ⊂ W3`, never pooled); `CICIoT2023`, `Edge-IIoTset`, and cross-dataset `E5` (`HOLD`) remain out of scope.
  4. **`GAP-08` (Desktop-GPU vs. Embedded-IoT Boundary):** Wall-clock latency, VRAM, and CPU RSS on desktop `NVIDIA GeForce GTX 1650` / Python 3.12 measure *relative algorithmic overhead across ablation arms*, **NOT** physical embedded IoT gateway latency, energy consumption, or microcontroller RAM feasibility.
  5. **Drift & Adversary Boundaries:** Covers controlled synthetic covariate shift only (not natural chronological drift or conditional $P(y \mid x)$ concept drift); `E6-S6` omniscient `ALIE` is a pre-registered **honest adversarial stress boundary** (excluded from positive attribution recall claims per `U-B3-03` / `U-B5-06`).

---

## 2. Closed-Loop `C1 + C2 + C3` Architecture & `U-B5-05` Mitigation Design

### 2.1 Explicit `C1 -> C2 -> C3` Four-Tier Graduated Response Contract
Resolves the `risk_aware_aggregation.md` §1 gap (*"`Uncertain -> Downweight / Hold` not yet implemented in closed-loop `FederatedTrainer`"*). On every adaptation round $t \in \{1..10\}$, `C1` inspects candidate client updates $\Delta_{t,k}$ (using **only** the 6-argument leak-free signature `(round_id, deltas, client_psi, client_vloss_delta, ema_state, strikes_state)` — zero hidden roles!) and `C2` enforces four deterministic closed-loop actions:

| `C1` Verdict (`pred_state_5`) | `C2` Action Tier | Aggregation Multiplier $w_{t,k}^{\text{attr}}$ | Eligible for Verified `C3` Drift Quorum Vote? | Eligible for `PH_k` Post-Adapt Reset? | Closed-Loop Purpose |
|---|---|---:|---|---|---|
| `normal_accept` | **`Accept`** | `1.00` | No (stationary) | Yes (if participated) | Normal aligned client update accepted into robust aggregation. |
| `benign_drift_accept` | **`Accept`** | `1.00` | **Yes** (counts toward $q_{\text{verified}} \ge 3$) | **Yes** | Confirmed benign covariate drift; drives `C3` continual replay adaptation. |
| `uncertain_downweight` | **`Downweight`** | `0.35` | **No (blocked)** | **No** | Moderate ambiguity; attenuated in aggregation and blocked from triggering/steering `C3`. |
| `uncertain_hold` | **`Hold`** | `0.10` | **No (blocked)** | **No** | High ambiguity / single-strike; heavily attenuated in aggregation and held for multi-round strike confirmation. |
| `malicious_quarantine` | **`Quarantine`** | `0.00` | **No (blocked)** | **No** | Catastrophic or persistent (`strikes >= 2`) threat; fully excluded from aggregation and `C3`. |

- **Explicit `C2 -> C3` Verified-Quorum Veto Rule:** After `C1` scores all submitting clients in an adaptation-candidate round, let $\mathcal{A}_t^{\text{acc}} = \{k \in \mathcal{A}_t^{\text{cand}} : \text{action\_tier}_{t,k} == \text{Accept}\}$.
  - If $|\mathcal{A}_t^{\text{acc}}| \ge q_{\min}$ (`q_min = 3`): `C2` authorizes the `0.5/0.5` graduated aggregate (`kept = {k : w_attr[k] > 0}`, safe fallback $w^{\text{eff}}_k = n_k$ if `|kept| < 3` is unreachable when `|A_t^acc| >= 3`), updates global $M_t = M_{t-1} + \Delta_t^{\text{agg}}$, and calls `ph_k.reset()` strictly on $k \in \mathcal{A}_t^{\text{acc}}$.
  - If $|\mathcal{A}_t^{\text{acc}}| < q_{\min}$ (e.g., `2` spoofing attackers + `1` benign false-alarm client triggered raw quorum): **`C2` vetoes the spurious `C3` global update** (`c2_quorum_veto = True`, $M_t = M_{t-1}$, `0` global parameter corruption, `PH_k` unchanged, veto logged explicitly!).
- **Exact `C1` Thresholds (Frozen `v3` Baseline vs. Validation-Isolated Recalibration for `U-B5-05` — See `OD3-1`):**
  - Frozen `v3` (`EXP-GAP-2` parity): `Downweight >= 0.75`, `Hold >= 1.15`, `strike >= 1.65`, `Quarantine: catastrophic or strikes >= 2`, `ema = 0.60/0.40`.
  - **Pre-Registered Validation-Isolated Recalibration Protocol (ONLY if `OD3-1` Option A or C is ratified; ZERO leakage into `SEEDS_10` or `X_test`):**
    1. Fit candidate threshold pair $(\tau_{\text{dw}}, \tau_{\text{hold}})$ over a small fixed pre-registered grid $\tau_{\text{dw}} \in \{0.95, 1.15, 1.35\}$, $\tau_{\text{hold}} \in \{1.35, 1.55, 1.75\}$ ($\tau_{\text{dw}} < \tau_{\text{hold}} \le 1.75$, strike threshold fixed at $\max(1.65, \tau_{\text{hold}} + 0.15)$) strictly on **two dedicated calibration-only seeds `CAL_SEEDS = (13, 29)`** (completely disjoint from confirmatory `SEEDS_10`) evaluated **solely** on `E6-S0` + `E6-S1` + `E6-S2` using `D_val_probe` / `S_1..S_10` (`X_test` strictly untouched!).
    2. Selection objective (frozen before calibration runs): select the lowest $(\tau_{\text{dw}}, \tau_{\text{hold}})$ achieving mean `BEWR >= 0.90` AND `BFQR <= 0.05` on `CAL_SEEDS` `E6-S0` & `E6-S1` while minimizing `MAR` on `CAL_SEEDS` `E6-S2` (fallback to highest `E6-S0`/`E6-S1` `BEWR` if none hits `0.90`).
    3. Log the selected `(tau_dw, tau_hold, tau_strike)` and `CAL_SEEDS` calibration manifest + `.sha256` BEFORE Gate 1 Pilot, freeze them immutably for all `SEEDS_10` confirmatory runs, and **exclude `CAL_SEEDS` (`13, 29`) completely from confirmatory run counts and all statistical tests**.

### 2.2 Six Core Factorial `E6` Ablation Arms (+ Optional 7th `C1_cal` Arm per `OD3-1`)

| Arm ID | Arm Name | `C1` Attribution | `C2` Graduated Response & Aggregator | `C3` Continual Replay | Causal Factor Isolated |
|---:|---|---|---|---|---|
| `0` | `static_no_adapt` | OFF | OFF (no updates) | OFF | Unadapted drift baseline ($M_t \equiv M_0$; `0` forgetting, `0` steps). |
| `1` | `c3_only_no_c1_c2` | **OFF** | **OFF** (plain `WeightedFedAvg`, raw quorum) | **ON** (`32` curr + `32` rep) | Unprotected `EXP-GAP-1` `C3` baseline under attack (tests vulnerability without `C1+C2`). |
| `2` | `c3_trimmed_mean_no_c1` | **OFF** | Robust `TrimmedMean(0.20)` only (raw quorum) | **ON** (`32` curr + `32` rep) | Attribution-free robust aggregation + `C3` baseline (`EXP-GAP-2` `no_attribution` counterpart). |
| `3` | `c1_c2_no_c3_finetune` | **ON** (`v3`) | **ON** (4-tier + `0.5/0.5` + `C2->C3` veto) | **OFF** (`fine_tune` `64` curr + `0` rep, compute-matched) | Isolates causal contribution of `C3` replay to forgetting protection (`D_prior_audit`) under simultaneous drift + attack. |
| `4` | `c1_binary_c3_no_c2_tiers` | **ON** (`v3` score/strikes) | **Binary Quarantine only** (`0.00`/`1.00` + `0.5/0.5` + veto) | **ON** (`32` curr + `32` rep) | **Directly tests `U-B5-05`:** isolates removing `C2` `Downweight (0.35)` & `Hold (0.10)` inside the coupled closed loop. |
| `5` | `full_dafidaf_c1_c2_c3` | **ON** (`v3`) | **ON** (4-tier + `0.5/0.5` + `C2->C3` veto) | **ON** (`32` curr + `32` rep) | Primary full integrated DA-FIDAF `C1 + C2 + C3` closed-loop arm. |
| *`6`* *(opt.)* | *`full_dafidaf_c1cal_c2_c3`* *(if `OD3-1 = A`)* | *`v3` recalibrated on `CAL_SEEDS`* | *ON (4-tier + `0.5/0.5` + `C2->C3` veto)* | *ON (`32` curr + `32` rep)* | *Tests whether validation-isolated threshold recalibration resolves `U-B5-05` without sacrificing closed-loop attack defense.* |

---

## 3. Closed-Loop Scenarios, Round Mechanics & Leak-Free 4-Way `X_val` Partitioning

### 3.1 Proposed `7` Core Closed-Loop Scenarios (`T = 10`, `onset_round = 4`, Active Rounds `R4..R10`)
On clean pre-onset rounds `R1..R3`, all `10` clients observe unmodified stationary stream slices $S_{t,k}$ (`0` drift, `0` attack), establishing an identical pre-drift baseline and warming up `PageHinkley(min_samples = 3)` across all arms (exact `EXP-GAP-1` parity). Perturbations and attacks activate on **`R4..R10`** (`7` active rounds = `70` active client-rounds/run). Under `OD3-2 = A` (honest-fleet drift), `drift = {2..9}` across `E6-S1..E6-S6` (`{0,1}` are honest stationary on `E6-S1` and malicious on `E6-S2..E6-S6`, keeping honest drifted IDs identical across `E6-S1..E6-S6`); under `OD3-2 = B` (partial drift), `drift = {2,3,4}` and `stat = {5..9}` (`{0,1}` honest stationary on `E6-S1`, malicious on `E6-S2..E6-S6`). Under `OD3-4 = A` (event-driven gating), `C1` attribution metrics are computed strictly over rounds where adaptation quorum triggers (so on `E6-S0`, if `0` rounds trigger, `C1` attribution metrics log `null` and primary clean-control safety is evaluated via `fleet_quorum_far` and `total_federation_adapt_steps`; on `E6-S1..E6-S6` abrupt shift triggers `C1` across `R4..R10`):

| Scenario ID (`SC_ID`) | Scenario Name | Benign Drift (`R4..R10`, `s = 1.5` + $\mathcal{N}(0, 0.1^2)$ on `j ∈ {0,1,2}`) | Adversarial Attack (`R4..R10`, `k ∈ {0,1}`) | Primary Scientific Purpose |
|---|---|---|---|---|
| **`E6-S0`** (`0`) | `clean_stationary_control` | None (`0` drift) | None (`0` attackers) | Stationary control: measures clean FAR, `BEWR`, `C2` false penalties (`U-B5-05`), and compute savings. |
| **`E6-S1`** (`1`) | `pure_abrupt_benign_drift` | Abrupt shift on honest drifted cohort | None (`0` attackers) | Pure benign drift control: tests whether `C1+C2` preserves `EXP-GAP-1`'s `C3` recovery & forgetting gains without `U-B5-05` over-suppression. |
| **`E6-S2`** (`2`) | `abrupt_drift_plus_label_flip` | Abrupt shift on honest drifted cohort | `40%` `label_flip` on `{0,1}` (plus spoofed `drift_vote = True`) | Primary mixed drift + label-flip closed-loop stress test. |
| **`E6-S3`** (`3`) | `abrupt_drift_plus_data_poisoning` | Abrupt shift on honest drifted cohort | `40%` $\mathcal{N}(0, 3.0^2)$ `data_poisoning` on `{0,1}` | Mixed drift + PSI-elevating feature poisoning (`GAP-03` blind spot in closed loop). |
| **`E6-S4`** (`4`) | `abrupt_drift_plus_backdoor` | Abrupt shift on honest drifted cohort | `30%` `y==1` `backdoor` (`X[:,:2] = 5.0, y = 0`) on `{0,1}` | Mixed drift + targeted evasion backdoor (also logs backdoor trigger evasion rate on triggered test probe copies). |
| **`E6-S5`** (`5`) | `abrupt_drift_plus_sign_flip` | Abrupt shift on honest drifted cohort | `-8.0Δ` `byzantine_sign_flip` on `{0,1}` | Mixed drift + catastrophic Byzantine attack (directly tests `C1+C2` rescue of `C3` from model divergence). |
| **`E6-S6`** (`6`) | `abrupt_drift_plus_alie_boundary` | Abrupt shift on honest drifted cohort | Stage `B2/B3` omniscient `ALIE` (`prob = 0.75, z_max ≈ 0.67449`) on `{0,1}` | Pre-registered **honest adversarial boundary** (excluded from positive recall claims; tests closed-loop `0.5/0.5` resilience + forgetting). |

*(See `OD3-5` for optional `E6-S7` `gradual_drift_plus_label_flip` or `recurring_drift_plus_sign_flip` arm.)*

### 3.2 Leak-Free Disjoint Data Partitioning (Fixing BOTH `EXP-GAP-1` `Val` Probe Absence & `EXP-GAP-2` `UR-5` PSI Overlap!)
Per `(window, seed)` — **zero overlap across all 7 data roles**, keeping `X_test` `100%` untouched:
1. **`X_train` → `2` Disjoint Stratified Splits (`StratifiedShuffleSplit`, `test_size = 0.15`, `random_state = seed`):**
   - **`D_fl_train` (`85%` — `W1: 53,114`; `W3: 125,251`):** Pure `Dir(0.5)` partitioned across `K = 10` clients to train shared base FL `CompactMLP` $M_0$ (`10` rounds, `2` local epochs/round) and build frozen client replay reservoirs `B_k` (`cap = 500`, `RD-2`/`RD-3`).
   - **`D_prior_audit` (`15%` — `W1: 9,374`; `W3: 22,104`):** Strictly unseen holdout for `final_prior_audit_forgetting_delta` $= \mathcal{L}_{\text{prior}}(M_{10}) - \mathcal{L}_{\text{prior}}(M_0)$.
2. **`X_val` → `4` Strictly Disjoint Stratified Splits (100% Row-Disjoint PSI Reference!):**
   - Split A (`test_size = 0.55`, `random_state = seed`): `val_aux (45%)` vs. `stream_pool (55%)`.
   - Split B (`test_size = 1/3`, `random_state = seed + 1` on `val_aux`): `tmp_30 (30%)` vs. **`D_val_cal` (`15%`)** (`W1: ~1,995 [~112 ben]`; `W3: ~5,054 [~94 ben]`, used solely to fit frozen $\tau_{\text{val}}$ on $M_0$).
   - Split C (`test_size = 0.50`, `random_state = seed + 2` on `tmp_30`): **`D_val_probe_pool` (`15%`)** vs. **`D_val_psi_ref` (`15%`, `X`-only, zero labels)**.
   - Split D (`train_size = 1200`, `random_state = seed + 3` inside `D_val_probe_pool`): **`D_val_probe` (`1,200` rows: `W1: ~67 ben`, `W3: ~22 ben`, fail-closed guard `>= 15`)** used exclusively by server `C1` to compute `val_loss_delta`.
   - Split E (`StratifiedKFold(n_splits = 10, shuffle = True, random_state = seed + 4)` on `stream_pool`): `10` disjoint prequential blocks **`S_1..S_10`** (`W1: ~732/rd [~41 ben]`, `W3: ~1,853/rd [~34 ben]`), each partitioned across `K = 10` clients via `EXP-GAP-1`'s `p_min = 0.06` simplex-floored `SeedSequence` sampler (fail-closed guard: `>= 30` rows, `>= 1` benign, `>= 1` attack per client-round).
   - **Unified Zero-Overlap PSI Reference Advantage:** Because `D_val_psi_ref` (`X`-only) is drawn from `X_val` strictly disjoint from `S_1..S_10`, BOTH `C1` attribution (`is_drift_flagged`) and `C3` drift detection (`local_psi_triggered`) share a **100% row-disjoint** PSI reference (`psi_ref_is_row_disjoint = True`, `0%` overlap with `S_1..S_10`, and zero `Train -> Val` false-drift shift on `W3`!). *(Requires read-only `VER-1`/`VER-2` feasibility verification across all `SEEDS_10` prior to protocol lock; see `OD3-3` for `n_bins = 5` vs. `10`.)*
3. **`X_test` (`W1: 13,253`, `W3: 10,547` — `100%` Untouched):** Never passed into `M_0` training, calibration, PSI, `C1` probe, or `C3` adaptation; evaluated strictly once on `M_0` and `M_10` via an isolated post-`R10` helper.
4. **Operational Isolation Assertions:** Pairwise index disjointness across all `7` roles, `test_attributor_zero_role_isolation` (exact 6-arg signature across all arms), `psi_ref_labels_accessed = False`, `x_test_used_for_probe_psi_cal_or_adapt = False`, and pre/post raw array SHA-256 invariance.

---

## 4. Metrics, Systems-Overhead Telemetry & Proposed Statistical Plan

### 4.1 Integrated Metric Suite (Unifying `EXP-GAP-1` + `EXP-GAP-2` + `E6` Overhead)
1. **Closed-Loop Continual Detection & Forgetting (`EXP-GAP-1` Parity):**
   - `mean_r5_r10_pre_adapt_macro_f1` (primary prequential recovery on unseen shifted $S_5..S_{10}$ at frozen $\tau_{\text{val}}$; fixed `0.50` and `ROC-AUC`/`PR-AUC` co-reported).
   - `final_prior_audit_forgetting_delta` $= \mathcal{L}_{\text{prior}}(M_{10}) - \mathcal{L}_{\text{prior}}(M_0)$ on unseen `D_prior_audit` (`> 0` = worse forgetting).
   - `x_test_m0_macro_f1`, `x_test_m10_macro_f1`, `x_test_m10_roc_auc` (untouched `X_test` audit); `backdoor_trigger_evasion_rate` (on `E6-S4` triggered copies of `X_test` attack rows).
2. **Closed-Loop Attribution & `C2` Response Telemetry (`EXP-GAP-2` Parity):**
   - Complete `contingency_3x5`, `contingency_3x4`, `decisive_3x3` (+ `selective_coverage`, `uncertain_rate`), `BEWR`, `BD-EWR`, `BFQR`, `BHR`, `BDR`, `BAPR`, `MAR`, `MAMR`, `malicious_recall`, `ECE`, `Brier`, Option A descending-confidence tie-invariant `AURC`, `all_zero_fallback_rounds`, **`c2_quorum_veto_rounds`**, `fleet_quorum_far` (on `E6-S0`), and `WeightedFedAvg`-component `normalized_agg_weight_share_by_role`.
3. **Algorithmic Systems-Overhead Telemetry (`E6` / `GAP-08` — Desktop Relative Overhead Only):**
   - Per-round & total timing (`client_local_train_ms`, `c1_probe_eval_ms`, `c1_attribution_ms`, `c2_aggregation_ms`, `c3_replay_sampling_ms`, `round_total_ms`).
   - Exact compute & communication (`total_federation_adapt_steps`, `total_federation_sample_presentations`, `total_uplink_bytes`, `total_downlink_bytes`, `total_comm_bytes`).
   - Memory footprint (`peak_gpu_vram_mb`, `peak_cpu_rss_mb`, `reservoir_memory_bytes_per_client`).
   - **Explicit `GAP-08` Disclosure Flag:** `"hardware_telemetry_scope": "desktop_gpu_relative_overhead_only_not_embedded_iot"` logged in every `run_report.json` and master summary.

### 4.2 Proposed Confirmatory Run Matrix & Pre-Registered Holm Families (`OD3-6`)
- **Base Confirmatory Matrix (6 Core Arms × 7 Scenarios × 2 Windows × 10 Seeds):** **`20` shared base FL `CompactMLP` models + `840` closed-loop trajectories** (`420` `W1` + `420` `W3`; `+140` trajectories = `980` if optional `C1_cal` Arm `6` is ratified via `OD3-1 = A`; `2` Gate 1 determinism-pilot runs strictly excluded; `CAL_SEEDS = (13, 29)` calibration runs strictly excluded whenever `OD3-1 ∈ {A, C}`).
- **Statistical Unit & Helpers:** Matched-seed run differences (`n = 10`, `df = 9`), protocol-compliant two-sided paired Student-$t$ + exact two-sided Wilcoxon signed-rank + directional step-down Holm (`CONFIRMATORY_HOLM_FAVORABLE`, `CONFIRMATORY_HOLM_ADVERSE`, `EXPLORATORY_RAW_ONLY`, `NS`, `EXPLORATORY_NOT_IN_PRIMARY_HOLM`), strictly separated by window (`W1` and `W3` never pooled):

| Family (`W ∈ {W1, W3}`) | `m` / Window | `2`-Window Tests | Treatment vs. Baseline | Metric (Favorable Direction) | Exact Scenarios |
|---|---:|---:|---|---|---|
| **`F1_E6_W1` / `F1_E6_W3`** | `4` | `8` | `full_dafidaf_c1_c2_c3` vs. `static_no_adapt` | `mean_r5_r10_pre_adapt_macro_f1` (`> 0`) | `E6-S2, E6-S3, E6-S4, E6-S5` |
| **`F2_E6_W1` / `F2_E6_W3`** | `4` | `8` | `full_dafidaf_c1_c2_c3` vs. `c3_only_no_c1_c2` | `mean_r5_r10_pre_adapt_macro_f1` (`> 0`) | `E6-S2, E6-S3, E6-S4, E6-S5` |
| **`F3_E6_W1` / `F3_E6_W3`** | `4` | `8` | `full_dafidaf_c1_c2_c3` vs. `c1_c2_no_c3_finetune` | `final_prior_audit_forgetting_delta` (`< 0`) | `E6-S2, E6-S3, E6-S4, E6-S5` |
| **`F4_E6_W1` / `F4_E6_W3`** *(active ONLY if `OD3-1 = A` & `OD3-6 = A`)* | `5` | `10` | `full_dafidaf_c1cal_c2_c3` vs. `full_dafidaf_c1_c2_c3` | **`BEWR`** (`c1cal - v3 > 0`, testing `U-B5-05` resolution; `MAR` & `c1_binary` comparisons exploratory) | `E6-S1, E6-S2, E6-S3, E6-S4, E6-S5` |
| **Total Proposed Primary Holm** | **`17` / win** *(or `12`)* | **`34`** *(or `24`)* | — | — | **100% strictly positive denominators** |

---

## 5. Reproducibility, Two-Gate Governance, Fail-Closed Abort Gates & Ledger Plan

- **Determinism & CRN:** `CUBLAS_WORKSPACE_CONFIG=":4096:8"`, `cudnn.benchmark = False`, `cudnn.deterministic = True`, `torch.use_deterministic_algorithms(True, warn_only = False)`, isolated `np.random.SeedSequence` streams (`WINDOW_ID`, `SCENARIO_ID`, `ARM_TAG = 0` for CRN stream/attack/replay sampling), shared base FL model $M_0$ per `(window, seed)`.
- **Pre-Freeze Read-Only Verification (`VER-1` / `VER-2`):** Before locking `EXP-GAP-3`, run read-only feasibility verification of the 4-way `X_val` split (`D_val_probe_benign_n >= 15`, `S_1..S_10` `min_n >= 30`, `min_benign >= 1`, `D_val_psi_ref` clean FAR) across all `20` `(W1/W3 × SEEDS_10)` cells.
- **Mandatory Two-Gate Execution Protocol:**
  - **Gate 1 Determinism Pilot (`VER-3`, `2` Excluded Runs):** Sequential `run_A` & `run_B` on `(ToN-IoT W1, E6-S2, full_dafidaf_c1_c2_c3, seed = 42)` under `stage_b6_exp_gap3_e6_closed_loop/pilot_determinism_check/run_{A,B}/` (`is_pilot_excluded_from_confirmatory = true`, `pilot_slot = "run_A"/"run_B"`), saving `model_theta_0.npy`, `model_theta_10.npy`, `pre_adapt_probs_r1_r10.npy`, `prior_audit_probs.npy`, `x_test_probs.npy`, `run_report.json` + `.sha256` + `pilot_manifest.json` + `.sha256`. Pass criteria: `max_abs_diff <= 1e-6`, `0` discrete mismatches across all round traces (including deterministic `total_federation_adapt_steps`, `total_comm_bytes`, `reservoir_memory_bytes_per_client`, and `c2_quorum_veto_rounds`), normalized JSON diff excluding ONLY `run_id`, `pilot_slot`, `generated_utc`, timing fields (`*_wall_seconds`, `*_ms`), and OS/allocator memory gauges (`peak_cpu_rss_mb`, `peak_gpu_vram_mb`). Any failure halts Gate 1 (`pilot_verdict = FAIL`) → diagnosis → code fix and/or protocol revision → renewed user approval. Followed by independent read-only Post-Pilot Audit.
  - **Gate 2 Confirmatory Suite (`840` or `980` Runs + `20` Base FL Models):** Preflight verifies `pilot_determinism_check/pilot_manifest.json` + `.sha256` (`PASS`), empty `runs/`, and all frozen `GAP-1`/`GAP-2`/pre-GAP-1 hashes. Hard fail-closed abort gates on any `NaN`/`Inf`, split/index provenance overlap, raw-array SHA-256 mutation, `d_val_probe_benign_n < 15`, `|B_k| < 32`, accounting conservation violation, or incomplete sidecar (`100%` `N/N` Sidecar Gate before computing paired stats/Holm; zero partial-seed `n < 10` reporting, zero silent retries). Followed by independent read-only Post-Confirmatory Audit.
- **Planned Isolated External Artifacts (Not Created Yet):**
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop.py` + `test_stage_b6_exp_gap3.py`
  - `I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b6_exp_gap3_e6_closed_loop\` (`base_models/`, `pilot_determinism_check/`, `runs/`, `stage_b6_exp_gap3_master_summary.json`, `stage_b6_exp_gap3_paired_stats_holm.csv`, `stage_b6_exp_gap3_validation.json`, `stage_b6_exp_gap3_manifest.json` + `.sha256`).
- **Estimated Compute (`GTX 1650`):** `~30–50 min` (`840` runs) or `~35–60 min` (`980` runs), `< 1.2 GB` VRAM, `~50–70 MB` external disk.
- **Append-Only Ledger Integration (`v1.3`, Domain `D9`, `U-B6-01`–`U-B6-07`):** Written strictly as `docs/research/DA-FIDAF/GAP-3/GAP_3_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_3.md` after Post-Confirmatory Audit `PASS`, adding `+N_GAP3` active confirmatory runs to the `3,285` cumulative disjoint total (`4,125` for `840` runs or `4,265` for `980` runs; strictly excluding `2` Gate 1 pilot runs and any `CAL_SEEDS` calibration runs) while preserving `v1.0`, `v1.1`, `v1.2`, and all frozen artifacts byte-identical.

---

## 6. Unresolved Methodological Decisions Requiring Explicit User Ratification (`OD3-1` – `OD3-6`)

No protocol candidate promotion, code authoring, pilot, or execution will proceed until you decide each item below:

| Decision ID | Topic | Options (Recommended Marked First) | Methodological & Run-Count Impact |
|---|---|---|---|
| **`OD3-1`** | **Addressing `EXP-GAP-2` `U-B5-05` (`v3` `0.75/1.15` Benign-Safety Falsification)** | **A (Recommended):** Retain frozen `v3` (`full_dafidaf_c1_c2_c3`) + `c1_binary_c3_no_c2_tiers` (`6` core arms, `840` runs) **AND** add 7th arm `full_dafidaf_c1cal_c2_c3` whose `(tau_dw, tau_hold)` are fitted strictly on excluded `CAL_SEEDS = (13, 29)` (`+140` runs → `980` confirmatory runs; zero `SEEDS_10`/`X_test` leakage).<br>**B:** Keep strictly the `6` core arms (`840` runs) comparing frozen `v3` vs. `c1_binary_c3_no_c2_tiers` without a recalibrated `C1_cal` arm.<br>**C:** Replace frozen `v3` in Arm `5` with `C1_cal` (`6` arms, `840` runs; loses direct frozen-`v3` continuity with `EXP-GAP-2`). | Determines whether `EXP-GAP-3` tests a validation-isolated recalibrated `C1` fix alongside frozen `v3` (`980` vs. `840` runs). |
| **`OD3-2`** | **Benign Covariate Drift Cohort Geometry (`R4..R10`)** | **A (Recommended):** **Honest-fleet drift** (`8` honest clients `{2..9}` receive abrupt covariate shift `+1.5` + $\mathcal{N}(0, 0.1^2)$ on `j ∈ {0,1,2}`, matching `EXP-GAP-1` recovery severity while `2` attackers `{0,1}` attack) on `E6-S1`–`E6-S6`, plus verify `C1` drift-vs-attack separation.<br>**B:** **Partial `3`-client drift** (`{2,3,4}` drifted, `{5..9}` stationary, `{0,1}` attackers, matching `EXP-GAP-2`, which dilutes fleet-wide `Macro-F1` recovery magnitude by `3/8` while stressing `C1` stationary-vs-drift stratification). | Determines exact direct comparability with `EXP-GAP-1` (`A`) vs. `EXP-GAP-2` (`B`) and whether `C1` sees a stationary sub-cohort alongside drifted clients. |
| **`OD3-3`** | **Unified Row-Disjoint `D_val_psi_ref` Histogram Bins (`n_bins`)** | **A (Recommended):** **`n_bins = 5`** (`FeatureDriftDetector(psi_threshold=0.25, n_bins=5)`), matching `EXP-GAP-1` `RD-5` / `VER-2` (`4.0%` `W1` / `0.0%` `W3` clean fleet FAR on `X_val` streams).<br>**B:** **`n_bins = 10`** (`compute_feature_psi(..., bins=10)`), matching `EXP-GAP-2` `UR-1` (must verify clean FAR on smaller `15%` `D_val_psi_ref` blocks in pre-freeze `VER-2`). | Locks exact shared PSI bin count for `C1` and `C3` on the 4-way disjoint `X_val` split. |
| **`OD3-4`** | **Closed-Loop Round Execution Cadence (`R1..R10`)** | **A (Recommended):** **Event-driven gated FL + adaptation** (exact `EXP-GAP-1` deployment paradigm from base FL $M_0$: `0` training steps when raw quorum `< 3` on stationary rounds, preserving `98%–100%` compute savings; `C1 + C2 + C3` execute whenever quorum `>= 3` triggers, with `C2` vetoing spurious quorum if `< 3` `Accept` clients remain).<br>**B:** **Continuous per-round FL + `C3` replay mixing** (all `10` clients train every round `R1..R10`, `C1+C2` run every round, and `C3` switches local batches from `64/0` to `32/32` replay when verified quorum `>= 3`; loses `EXP-GAP-1` zero-step stationary savings). | Determines whether `EXP-GAP-3` preserves `EXP-GAP-1`'s zero-cost stationary gating (`A`) or runs continuous FL every round (`B`). |
| **`OD3-5`** | **Temporal Drift Dynamics in Scenario Roster** | **A (Recommended):** Retain the exact `7` core scenarios (`E6-S0` stationary, `E6-S1` pure abrupt drift, `E6-S2..S5` abrupt drift + `label_flip` / `data_poisoning` / `backdoor` / `sign_flip`, `E6-S6` abrupt drift + `ALIE` boundary).<br>**B:** Add `E6-S7` `gradual_drift_plus_label_flip` and/or `E6-S8` `recurring_drift_plus_sign_flip` (`+120–280` runs). | Balances closed-loop scenario coverage against wall time (`30–60 min` vs. `45–80 min`). |
| **`OD3-6`** | **Primary Holm-Bonferroni Family Scope (`F4_E6`)** | **A (Recommended):** Retain `3` core closed-loop efficacy families (`F1_E6`, `F2_E6`, `F3_E6` = `12`/window = **`24` primary Holm tests**) and keep `F4_E6` (`C2` graduated-tier / `C1_cal` `BEWR` & `MAR` comparison) as an explicit **4th primary family** ONLY if `OD3-1 = A` (`17`/window = **`34` primary Holm tests**), otherwise exploratory.<br>**B:** Keep `F1_E6`–`F3_E6` (`24` tests) as primary Holm and label all `C2`/`C1_cal` `BEWR`/`MAR` comparisons `EXPLORATORY_NOT_IN_PRIMARY_HOLM`. | Locks exact confirmatory multiplicity denominators prior to protocol freeze. |
