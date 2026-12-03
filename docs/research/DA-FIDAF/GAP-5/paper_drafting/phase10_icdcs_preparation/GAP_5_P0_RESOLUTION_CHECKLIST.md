# DA-FIDAF GAP-5 — P0 Blocker Resolution Checklist (Pre-ICDCS `v0.4`)

This checklist resolves the four P0 blockers identified in Phase 9 against authoritative repository sources **without running new experiments, altering empirical results, or fabricating equations/seeds**.

---

## P0-1: Missing Methodology Specifications

**Resolution Status:** **FULLY RESOLVABLE WITHOUT NEW EXPERIMENTS (0 BLOCKED)** — All four missing specifications were located verbatim in authoritative committed repository sources.

### 1. Authoritative `C1 v3` Anomaly-Score, Strike & Aggregation Equations
- **Authoritative Source:** Frozen [`../../../GAP-2/EXP_GAP_2_Protocol_v3_0.md`](../../../GAP-2/EXP_GAP_2_Protocol_v3_0.md) (§3.3, L90–L111) and frozen [`../../EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) (L29, L39, L187).
- **Per-Round Signals ($t \in \{1..10\}$, client $k \in \{0..9\}$):** Given client update $\Delta_{t,k} \in \mathbb{R}^P$:
  - Coordinate-wise cohort median: $\tilde{\Delta}_t = \operatorname{coord\_median}_k(\Delta_{t,k})$
  - Relative norm ratio: $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$
  - Cosine alignment: $c_{t,k} = \langle \Delta_{t,k}, \tilde{\Delta}_t \rangle / \big(\max(\|\Delta_{t,k}\|_2, 10^{-9}) \cdot \max(\|\tilde{\Delta}_t\|_2, 10^{-9})\big)$
  - Local drift indicator: $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$
  - Server clean-probe validation-loss delta (disjoint $D_{\text{val\_probe}}$, `1,200` stratified rows):
    $$\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$$
- **Drift-Stratified Validation-Loss $z$-Score ($m_t = \operatorname{median}_j \Delta\ell_{t,j}^{\text{val}}$):**
  $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - m^{\text{ref}}_{t,k}}{\max(\operatorname{median}_j |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)}\right), \qquad m^{\text{ref}}_{t,k} = \begin{cases} \operatorname{median}_{j: I_{t,j}=1}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=1 \land \sum_j I_{t,j} \ge 2 \\ \operatorname{median}_{j: I_{t,j}=0}(\Delta\ell_{t,j}^{\text{val}}), & I_{t,k}=0 \land \sum_j (1-I_{t,j}) \ge 2 \\ m_t, & \text{otherwise} \end{cases}$$
- **Geometry Risk & Drift-Cohort Alignment Dampening:**
  $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5))$$
  If $I_{t,k}=1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$, dampen benign-aligned drifted updates: $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$.
- **Instantaneous Score, EMA, Catastrophic Gate & Strikes:**
  $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{1,k}, & t = 1 \\ 0.60\,e_{t-1,k} + 0.40\,s^{\text{inst}}_{t,k}, & t > 1 \end{cases}$$
  $$\text{catastrophic}_{t,k} = \mathbb{I}\!\left[\neg\text{all\_finite}(\Delta_{t,k}) \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right]$$
  $$\text{strikes}_{t,k} = \begin{cases} \text{strikes}_{t-1,k} + 1, & \text{catastrophic}_{t,k} \lor e_{t,k} \ge 1.65 \\ \max(0,\, \text{strikes}_{t-1,k} - 1), & \text{otherwise} \end{cases}$$
- **4-Tier Action Weights (`C2`) & Threshold Interpretation:**
  - `Quarantine` ($w = 0.00$): $\text{catastrophic}_{t,k} \lor \text{strikes}_{t,k} \ge 2$
  - `Hold` ($w = 0.10$): else if $e_{t,k} \ge 1.15$ (includes single-strike $e_{t,k} \ge 1.65, \text{strikes}_{t,k} = 1$)
  - `Downweight` ($w = 0.35$): else if $e_{t,k} \ge 0.75$
  - `Accept` ($w = 1.00$): else ($e_{t,k} < 0.75$)
- **Hybrid Aggregation:** Kept clients ($w_{t,k}^{\text{attr}} > 0$) are weighted by $w_k^{\text{eff}} = w_{t,k}^{\text{attr}} \cdot |S_{t,k}|$ and aggregated via $0.5 \cdot \text{WeightedFedAvg} + 0.5 \cdot \text{TrimmedMean}(0.15)$ when $|\text{kept}| \ge 5$ (else `WeightedFedAvg`); fail-closed quorum veto holds $M_t = M_{t-1}$ (`0 B` downlink) if $|A_t^{\text{acc}}| < 3$.

### 2. Authoritative `PSI` Covariate-Shift Formula
- **Authoritative Source:** [`../../../../../../src/dafidaf/drift/core.py`](../../../../../../src/dafidaf/drift/core.py) (`FeatureDriftDetector`, L103–L178) + [`../../EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) (L39, L181).
- **Specification:** Fitted strictly on client-local row-disjoint reference split (`D_val_psi_ref[ref_parts[k]]`) with `n_bins = 5` quantile edges (`psi_threshold = 0.25`). For each feature $j$, smoothed bin probabilities $p_{j,b} = \frac{(c_{j,b}/N) + \epsilon}{\sum_{b'} ((c_{j,b'}/N) + \epsilon)}$ ($\epsilon = 10^{-6}$) yield:
  $$\text{PSI}_j = \sum_{b} \left(p_{j,b}^{\text{curr}} - p_{j,b}^{\text{ref}}\right) \ln\!\left(\frac{p_{j,b}^{\text{curr}}}{p_{j,b}^{\text{ref}}}\right), \qquad \text{PSI}_{t,k} = \max_j \text{PSI}_j \ge 0.25.$$

### 3. Authoritative `Page-Hinkley` Online Change-Detection Formula
- **Authoritative Source:** [`../../../../../../src/dafidaf/drift/core.py`](../../../../../../src/dafidaf/drift/core.py) (`PageHinkleyDetector`, L181–L206) + [`../../EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) (L39, L181).
- **Specification:** Applied per client to the online pre-adaptation binary cross-entropy stream $x_n = \text{local\_pre\_bce}_k(t)$ with $\delta = 0.005$, $\lambda = 0.10$ *(protocol-configured override of class default `0.2`)*, and `min_samples = 3`:
  $$\bar{x}_n = \bar{x}_{n-1} + \frac{x_n - \bar{x}_{n-1}}{n}, \qquad U_n = U_{n-1} + (x_n - \bar{x}_n - \delta), \qquad m_n = \min(m_{n-1}, U_n),$$
  triggering when $n \ge 3 \land (U_n - m_n) > 0.10$. Client drift proposal: $\text{drift\_vote}_{t,k} = (\text{PSI}_{t,k} \ge 0.25) \lor \text{PH}_{t,k}$.

### 4. Authoritative `SEEDS_10` List
- **Authoritative Source:** [`../../EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) (L37).
- **Exact Seed Tuple:** `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` ($n = 10$, $df = 9$, exact two-sided Wilcoxon floor $p_{\min} = 2/2^{10} = 0.001953$).

---

## P0-2: Internal Terminology Purification

**Resolution Status:** **FULLY RESOLVABLE WITHOUT NEW EXPERIMENTS.** Replace all project-internal tracking codes in `v0.3` with clean academic terminology (preserving exact experimental meaning while preventing double-blind de-anonymization):

| Internal Term in `v0.3` | Observed Count | Standard Academic Replacement for ICDCS `v0.4` |
|---|---|---|
| `GAP-5` / `EXP-GAP-5` | `7×` / `3×` | *"this pre-registered multi-corpus evaluation"* / *"our evaluation suite"* |
| `E6` (`E6-S0/S1/S2/S5`) | `100×` | *"closed-loop scenarios `S0` (Stationary), `S1` (Benign Drift), `S2` (Label-Flip), `S5` (Sign-Flip)"* |
| `ARM 0`–`ARM 10` | `38×` | Descriptive configuration names (e.g., `Static`, `Unprotected-Replay`, `TrimmedMean-0.20`, `Binary-C2`, `Full-System`, `MinAware-Replay`) |
| `7B` / `6A` | `13×` / `1×` | *"minority-aware balanced-replay variant"* / *"Non-DP closed-loop configuration"* |
| `Gate 1` / `Gate 2` | `7×` | *"determinism verification pilot"* / *"confirmatory execution suite"* |
| `B-PA-1` | `4×` | *"pre-confirmatory binary ECE calibration fix"* |
| `T1`–`T9` | `19×` | *"Limitations L1–L7"* (grouped cleanly) |
| `Q3`, `Q5`, `Ledger` | `2×`, `1×`, `1×` | *"aggregate-only reporting boundary"*, *"Supplementary Material"*, *"disjoint run registry"* |
| `VER-PSI` | `3×` | *"pre-registered PSI drift-detectability precheck"* |

---

## P0-3: Title & Contribution Alignment (Including `TrimmedMean` Near-Parity)

**Resolution Status:** **FULLY RESOLVABLE WITHOUT NEW EXPERIMENTS.**

- **Diagnosis of `v0.3` Title:** *"Multi-Dataset Generalization, Minority-Aware Replay Falsification, and Protocol-Shortcut Auditing for Drift-Aware Federated IoT Intrusion Detection"* over-promises "Multi-Dataset Generalization" (corpora are strictly separated, `E5` transfer is `HOLD`, and only `3/20` endpoints are confirmed favorable) and under-emphasizes the distributed-systems control loop needed for IEEE ICDCS 2027 Track 5.
- **Three Scientifically Defensible Alternative Titles (ICDCS Track 5 Aligned):**
  1. *(Recommended)* **"Auditing Closed-Loop Federated IoT Intrusion Detection: Pre-Registered Byzantine Defense, Replay Falsification, and Protocol-Shortcut Analysis"**
  2. **"Pre-Registered Empirical Auditing of Drift-Aware Federated IoT Intrusion Detection: Quorum-Gated Control, Falsified Replay Tuning, and Split Confounding"**
  3. **"When Federated Defenses Succeed and Fail: A Pre-Registered Multi-Corpus Systems Audit of Drift-Aware IoT Intrusion Detection"**
- **`TrimmedMean` Near-Parity Framing Rule:** Under `S5` sign-flipping on `CICIoT2023`, `Full-System` achieves `0.8040 ± 0.0346` (`+0.2129` over unprotected replay `0.5911 ± 0.1073`, $p_{\text{Holm}} = 0.000196$), while exploratory attribution-free `TrimmedMean(0.20)` achieves `0.7996 ± 0.0401` and binary `C2` achieves `0.8040 ± 0.0331`. The ICDCS manuscript **MUST** explicitly state that:
  - Confirmatory superiority is established **solely against unprotected continual replay**, **not** against attribution-free `TrimmedMean(0.20)`;
  - The added value of drift-aware closed-loop control lies in **stationary round suppression (`100.0%` compute/downlink savings under `S0`)**, **explicit benign-drift protection (`BEWR = 0.973–0.991`)**, and **per-client attribution telemetry**, rather than raw `S5` Macro-F1 superiority over `TrimmedMean`.

---

## P0-4: Reproducibility & Artifact Availability Audit

**Resolution Status:** **PARTIALLY RESOLVABLE — TEXTUAL HONESTY RESOLVABLE NOW; FULL EXTERNAL RUNNER RELEASE BLOCKED PENDING INSTITUTIONAL/IP APPROVAL.**

| Reproducibility Tier | Current Public Status | ICDCS `v0.4` Claim Allowed? |
|---|---|---|
| **1. Protocol Transparency** | **PUBLIC** (`EXP_GAP_5_Protocol_v2_0.md`, `EXP_GAP_2_Protocol_v3_0.md`) | **YES** (anonymized for double-blind review) |
| **2. Aggregate-Result & Visual Transparency** | **PUBLIC** (`GAP_5_FINAL_EXPERIMENT_REPORT.md`, `phase6_aggregate_visuals/`, `GAP_5_PUBLICATION_MANIFEST_v0_1.md`) | **YES** |
| **3. Core Library Implementation** | **PUBLIC** (`src/dafidaf/` drift, attribution, federated, preprocessing, `57` synthetic tests) | **YES** (note: core framework, not GAP-5 external runner) |
| **4. External Experiment Runners & Raw Run Outputs** | **BLOCKED** (withheld pending institutional/IP review; raw datasets hosted externally by original authors) | **NO** — Do **not** claim one-click end-to-end computational reproducibility |

- **Recommended Safe Wording for ICDCS `v0.4` (§VIII):**
  > *"Public datasets (`CICIoT2023`, `Edge-IIoTset`) are available from their original authors. Complete pre-registered protocols, exact mathematical specifications (`C1 v3`, `PSI`, `Page-Hinkley`, `SEEDS_10`), core framework modules, aggregate statistical tables, and figure-generation scripts are archived for provenance (anonymized for double-blind review; public link upon acceptance). External batch-execution runners and run-level experimental outputs remain subject to institutional and IP review and are not released with this submission; accordingly, we claim protocol and aggregate-evidence transparency rather than turnkey end-to-end re-execution."*
- **Safe to Release Post-IP Review:** External experiment runner script, unit test suite, and aggregate summary JSON/CSV files (excluding raw third-party datasets and any private workstation paths).
