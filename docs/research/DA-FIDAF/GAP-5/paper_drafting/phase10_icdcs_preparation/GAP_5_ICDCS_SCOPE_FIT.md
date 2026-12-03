# DA-FIDAF GAP-5 — IEEE ICDCS 2027 Scope Fit & Track Selection Audit

- **Evaluated Manuscript:** [`../GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md)
- **Primary Candidate Track:** **Track 5 — Interplay of AI and Distributed Systems**
- **Secondary Candidate Track:** **Track 4 — Security and Privacy**
- **Overall Scope Verdict:** **CONDITIONAL FIT FOR TRACK 5 (PRIMARY) / TRACK 4 (SECONDARY)** — Scientifically viable for ICDCS 2027 *only* if reframed around distributed federated-control mechanics, quorum-based Byzantine resilience, communication/compute suppression, and rigorous distributed-evaluation auditing, while avoiding overstated ML-generalization or deployment claims.

---

## 1. Does GAP-5 Demonstrate a Meaningful Distributed-Systems Contribution?

**Honest Assessment:** In its current `v0.3` framing, GAP-5 reads primarily as an **empirical ML/IDS evaluation paper**, which carries real desk-rejection risk under ICDCS 2027's explicit rule against pure AI/ML papers lacking a substantive distributed-systems connection. However, the **underlying verified evidence** contains concrete distributed-systems mechanisms that *do* belong in Track 5 if properly elevated:

1. **Decentralized Closed-Loop Control & Quorum Gating:** Clients (`K = 10` simulated gateways) independently run local drift detectors (`PSI` + `Page-Hinkley`) and submit binary drift votes; server-side adaptation triggers only when a decentralized quorum (`q_min = 3`) is reached. Under stationary traffic (`E6-S0`), this protocol achieves **`100.0%` adaptation-round suppression** (`0` false alarms, `0 B` downlink update overhead), directly addressing distributed-system resource efficiency.
2. **Byzantine-Resilient Multi-Tier Aggregation & Verified Quorum Veto:** The server combines geometry/probe-loss anomaly scoring (`C1 v3`) with a 4-tier graduated aggregation policy (`Accept 1.00 / Downweight 0.35 / Hold 0.10 / Quarantine 0.00`), hybrid `0.5 WeightedFedAvg + 0.5 TrimmedMean(0.15)` aggregation, and a fail-closed quorum veto (`|A_t^acc| < 3` → hold previous model, `0 B` downlink). Under `E6-S5` sign-flipping (`20%` Byzantine clients), this delivers `+0.2129` Macro-F1 over unprotected federated replay (`p_Holm = 0.000196`, `100.0%` malicious recall, `MAR = 0.0000`, `0` vetoes) while preserving benign-drift safety (`BEWR = 0.973–0.991`, `BFQR <= 0.0036`).
3. **Distributed Data-Partitioning & Preprocessing Systems Trade-Offs:** Quantifies zero-communication, privacy-free client-local preprocessing (`fixed_domain_log1p`, `ε_preprocess = 0.0`, no cross-client statistics exchange) vs. centralized/train-only `RobustScaler` (`+0.0031` clip-width gain, `-0.0103` trade-off vs. `RobustScaler`), and exposes capture-order vs. unseen-file split confounding (`+0.0107`, `p_Holm < 1e-8` vanishing to `-0.0009 NS`) in federated IDS benchmarking.
4. **Honest Systems Falsification:** Demonstrates that a seemingly intuitive client-local mitigation (`16/16` minority-aware replay with fixed `clean_pw = 0.10`) systematically degrades global federated performance (`6/6` confirmed adverse) due to uncoupled local/global class-prior distortion.

---

## 2. Track Comparison: Track 5 vs. Track 4

| Evaluation Criterion | Track 5: Interplay of AI & Distributed Systems *(Recommended Primary)* | Track 4: Security and Privacy *(Secondary)* |
|---|---|---|
| **CFP Topic Alignment** | Directly matches *Federated and Decentralized Learning*, *AI for Network/Traffic Management & Control*, and *AI for Distributed Systems Observability and Diagnosis*. | Matches *ML security* and *intrusion detection*, but Track 4 reviewers heavily prioritize formal privacy (DP/SecAgg) and strong adaptive adversaries. |
| **Sensitivity to Non-DP Scope** | **Moderate** — Non-DP is acceptable if clearly scoped as a federated control/robustness study with `ε_preprocess = 0.0` local scaling. | **High Risk** — Track 4 reviewers routinely penalize FL-IDS papers that lack DP, Secure Aggregation, or adaptive Byzantine attacks (ALIE/Min-Max). |
| **Sensitivity to `TrimmedMean` Near-Parity** | **Manageable** — Track 5 values rigorous empirical systems auditing, honest negative results, and protocol-shortcut diagnosis. | **High Risk** — Track 4 security reviewers often expect a new defense that beats standard Byzantine aggregators (`TrimmedMean` `0.7996` vs. `0.8040`). |
| **Primary Risk** | Must prove substantive distributed-systems contribution beyond ML evaluation. | Non-DP scope + non-adaptive attacks (`label_flip`, `sign_flip` only) + no hardware security. |

**Recommendation:** Submit to **Track 5 (*Interplay of AI and Distributed Systems*)** as an **empirical systems & federated-control audit paper**, not Track 4.

---

## 3. Scope Strengths, Weaknesses & Desk-Rejection Risks

### Scope Strengths
- Pre-registered, corpus-separated evaluation (`380` disjoint confirmatory runs, `20` Holm-adjusted primary tests, `10` fixed seeds, independent `7/7` audit).
- Concrete distributed-systems control loop (client-local drift voting, quorum gating, 4-tier Byzantine response, fail-closed quorum veto, `100%` stationary round suppression).
- High scientific integrity: explicit four-tier reporting (`3` favorable, `7` adverse, `1` exploratory, `9` NS), honest falsification of minority-aware replay (`6/6` adverse), and explicit disclosure of `TrimmedMean` near-parity.

### Scope Weaknesses (Cannot Be Fixed Without New Experiments — Must Be Framed Honestly)
1. **Simulated Logical Gateways Only (`K = 10`):** No physical IoT/edge testbed, no real network latency/packet-loss emulation, and desktop GPU execution (`GTX 1650`, `67–84 MiB` VRAM).
2. **Non-DP & Non-Adaptive Threat Model:** Strictly `Non-DP`, no Secure Aggregation, and no adaptive Byzantine adversaries (`ALIE`, `Min-Max`, backdoor excluded in GAP-5).
3. **Only 3/20 Confirmatory Favorable Verdicts:** System does not demonstrate confirmed superiority over attribution-free `TrimmedMean` (`0.7996` vs. `0.8040` descriptive) or confirmed recovery over static models on `CICIoT2023` (`F1: 3/3 NS`).
4. **Code Release Pending Institutional/IP Review:** External execution runners are currently withheld, though core library modules (`src/dafidaf/`), frozen protocols, and aggregate visuals are public.

### Desk-Rejection Risks & Mitigations

| Desk-Rejection Risk | Severity | Required Mitigation in `v0.4` |
|---|---|---|
| **1. "Pure ML / IDS paper without distributed-systems contribution"** | **HIGH** | Reframe Title, Abstract, and §1 around **closed-loop federated control, decentralized drift-quorum gating, Byzantine-resilient aggregation, and distributed evaluation auditing**. Add explicit communication/compute accounting (`0 B` downlink on stationary/vetoed rounds, `4,865` params = `19,460 B` per update). |
| **2. Exceeding 11-page limit or template tampering** | **HIGH** | Strictly adhere to `<= 11` pages total (IEEE 2-column 10-pt US Letter, unmodified margins) including References and Use of AI Disclosure. |
| **3. Double-blind anonymity violation** | **HIGH** | Strip all internal project IDs (`GAP-5`, `EXP-GAP-5`, `B-PA-1`, `Gate 1/2`), omit author/repo URLs, and anonymize prior-stage citations. |
| **4. Missing or incomplete Use of AI Disclosure** | **HIGH** | Include the verified `Use of AI Disclosure` subsection within the 11-page budget (from [`GAP_5_AI_DISCLOSURE_INVENTORY.md`](GAP_5_AI_DISCLOSURE_INVENTORY.md)). |
| **5. Black-box methodology (missing equations)** | **MEDIUM** | Insert exact `C1 v3`, `PSI`, `Page-Hinkley` equations and `SEEDS_10` list from frozen repo protocols (P0-1). |
