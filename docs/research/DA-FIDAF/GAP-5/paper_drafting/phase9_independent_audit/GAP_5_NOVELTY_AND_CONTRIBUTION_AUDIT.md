# Phase 9 Audit 1 — Novelty and Contribution Assessment

**Audit Date:** `2026-12-03`  
**Audited Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) (`6,954` words; untouched)  
**Role:** Independent Critical Reviewer (FL / IoT Security / Empirical Methodology)

---

## 1. Verified Facts vs. Reviewer Concerns

### Verified Facts
- `v0.3` accurately disclaims first-mover status relative to *Falcon* (`yang2026falcon`) and *Carillo et al.* (`carillo2026federated`) in §2.1.
- All `6` claimed contributions in §1 map directly to Ledger `v1.5` (`U-B8-01`–`U-B8-07`) with `0` fabricated claims.
- Only `3 / 20` primary Holm tests are favorable (`F2 E6-S5`, `F6 clip10`, `F7 Edge-B`), while `7 / 20` are adverse (`F4`/`F5` `7B` `6/6`, `F6 RobustScaler`) and `9 / 20` are `NS`.

### Critical Reviewer Concerns
1. **Title-to-Contribution Mismatch (Major):** The title (*"Multi-Dataset Generalization of a Drift-Aware Federated Intrusion Detection and Attribution Framework..."*) still frames the paper as a *system generalization* paper. In reality, the empirical evidence does **not** confirm closed-loop recovery (`F1: 3/3 NS`), label-flip defense (`F2 S2: NS`), or replay forgetting advantage (`F3: 0/3`) on `CICIoT2023`, and does **not** run closed-loop `E6` on `Edge-IIoTset`. The paper's genuine, high-value novelty is **pre-registered empirical auditing, honest falsification (`7B`), and protocol-shortcut quantification (`Edge-IIoTset`)**.
2. **Narrow Value-Add of `C1 + C2` Over Simple Robust Aggregation (Major):** Under `E6-S5` (the sole confirmed defense gain), exploratory `ARM 2` (attribution-free `TrimmedMean(0.20)`) reaches `0.7996` vs. `ARM 5`'s `0.8040`, and binary `C2` (`ARM 4`) reaches `0.8040`. Without a confirmed advantage over `TrimmedMean` or confirmed defense against subtle poisoning (`E6-S2`: `NS`, `3.57%` recall), reviewers will question whether the added complexity of `C1 v3` + `D_val_probe` + 4-tier `C2` is justified by GAP-5 alone.
3. **Coherence Risk ("Collection of Mechanisms" vs. Unified Story):** Combining `CICIoT2023` closed-loop `E6` with `Edge-IIoTset` static `Base-FL` feels asymmetric unless explicitly unified around a single thesis: *why naive multi-corpus FL-IDS benchmarks fail under class imbalance, preprocessing clipping, and protocol shortcuts*.
4. **No Head-to-Head External SOTA Comparison:** *Falcon*, *Carillo et al.*, `Fed-CLIDS`, `XAI-FedIDS`, and `FedTrident` are cited contextually but not benchmarked empirically (acceptable for a pre-registered internal audit, but must be stated upfront as an explicit design scope).

## 2. Recommendations
- **Reframe Title & Intro Thesis:** Position the paper explicitly as a **pre-registered multi-corpus empirical audit and falsification study** rather than a SOTA defense generalization claim.
- **Elevate the Positive Operational Differentiator:** Highlight that `C1 + C2` provides explicit per-client malicious attribution (`100%` recall, `MAR = 0.0000`) and `100%` stationary compute savings (`E6-S0`)—capabilities `TrimmedMean` lacks—while keeping utility comparisons vs. `ARM 2` strictly exploratory.
