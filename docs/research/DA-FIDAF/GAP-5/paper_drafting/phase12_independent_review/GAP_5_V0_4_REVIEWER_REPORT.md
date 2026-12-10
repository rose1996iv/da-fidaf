# Phase 12A — Independent Scientific Review Report of GAP-5 Manuscript v0.4 (IEEE ICDCS 2027)

- **Reviewed Artifacts (Read-Only):** [`../phase11_manuscript_v0_4/GAP_5_MANUSCRIPT_v0_4_ICDCS.md`](../phase11_manuscript_v0_4/GAP_5_MANUSCRIPT_v0_4_ICDCS.md), [`../phase11_manuscript_v0_4/main.tex`](../phase11_manuscript_v0_4/main.tex), [`../phase11_manuscript_v0_4/references.bib`](../phase11_manuscript_v0_4/references.bib), [`../phase11_manuscript_v0_4/GAP_5_MANUSCRIPT_v0_4_ICDCS.pdf`](../phase11_manuscript_v0_4/GAP_5_MANUSCRIPT_v0_4_ICDCS.pdf) (`7` pages), and embedded Phase 6 figure sources ([`../phase6_aggregate_visuals/generate_gap5_aggregate_figures.py`](../phase6_aggregate_visuals/generate_gap5_aggregate_figures.py)).
- **Target Venue:** 47th IEEE ICDCS 2027 — Track 5 (*Interplay of AI and Distributed Systems*).
- **Overall Independent Verdict:** **CONDITIONALLY STRONG — `2` CRITICAL, `4` MAJOR, `3` MINOR ISSUES MUST BE FIXED BEFORE SUBMISSION.** Numerical accuracy (`20/20` Holm parity) and scientific honesty are exemplary, but embedded figure graphics currently leak double-blind identifying strings (`DA-FIDAF`, `GAP-5`) and internal project codes (`E6`, `7B`, `ARM`, `T3`), the mandatory Use of AI Disclosure contains an unresolved placeholder, and several key metric definitions (`BEWR`, `BFQR`, `MAR`, `Forgetting` formula, `F1@0.50` active-round window) were dropped during compression.

---

## Domain-by-Domain Independent Assessment (10 Review Dimensions)

### 1. Scientific Contribution and Novelty — **STRONG (Track 5 Viable)**
- The reframed Track 5 title and four contributions accurately position the paper as a **pre-registered distributed-systems empirical audit** rather than an overclaimed ML generalization paper.
- Framing `100.0%` stationary round suppression (`0 B` downlink), `19,460 B` update payloads, decentralized drift-quorum gating, fail-closed quorum veto, `6/6` minority-aware replay falsification, and `Edge-IIoTset` protocol-shortcut diagnosis establishes a genuine Track 5 contribution.
- **Residual Risk (Major — Issue #5):** At `7` pages (out of `11` allowed), the paper omits a compact Algorithm 1 pseudocode block and drops exact metric definitions for `Forgetting` and `F1@0.50` active-round averaging (`R5–R10`), which weakens self-contained systems presentation.

### 2. Mathematical Correctness and Protocol Consistency — **PASS (with 1 Major Omission)**
- All `5` core equations (`PSI` with `n_bins = 5`, `psi_threshold = 0.25`, $\epsilon = 10^{-6}$; `Page-Hinkley` with $\delta = 0.005$, $\lambda = 0.10$, `min_samples = 3`; `C1 v3` over active candidate cohort $C_t = \mathcal{A}_t^{\text{cand}}$, persistent EMA initialized on client $k$'s first attributed round, `0.25/0.40` alignment dampening, `catastrophic` gate, `strikes`, `0.75/1.15/1.65` thresholds, and `0.5 WeightedFedAvg + 0.5 TrimmedMean(0.15)` aggregator) match frozen `EXP_GAP_2_Protocol_v3_0.md`, `EXP_GAP_3_Protocol_v3_0.md`, `EXP_GAP_5_Protocol_v2_0.md`, and `src/dafidaf/drift/core.py` verbatim.
- **Missing Metric Formulas (Major — Issue #4):** §IV-B never states the exact formulas for primary CICIoT2023 utility (mean pre-adaptation fixed-`0.50` Macro-F1 across active rounds `R5–R10`) or primary Forgetting $\Delta$ ($\mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$, lower favorable). Without these, Table II's negative forgetting values (`-0.0162`) are ambiguous to readers.

### 3. All 20 Holm Statistical Results — **PASS (`20/20` Verbatim Parity)**
- Automated cell-by-cell audit of Table II (`20` rows) against [`../../GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) returned **`0` discrepancies** across all means, SDs, mean differences, `95%` nominal CIs, $d_z$, raw $p$, $p_{\text{Wilc}}$, $p_{\text{Holm}}$, and four-tier labels (`3` favorable, `7` adverse, `1` exploratory raw-only adverse, `9` NS).
- Exploratory `TrimmedMean(0.20)` (`0.7996 ± 0.0401`) and `Binary-C2` (`0.8040 ± 0.0331`) near-parity are transparently disclosed without overclaiming equivalence or superiority.
- **Minor Notation Collision (Minor — Issue #8):** `F1` denotes both Holm Family `F1` and `F1@0.50` Macro-F1. Renaming Holm families to `H1–H8` removes ambiguity.

### 4. Dataset and Experimental-Design Descriptions — **PASS**
- `CICIoT2023` (`stride = 200`, `BLAKE2b-128` hash grouping, `3` binary conflicts / `12` rows dropped, `225,085` kept, `42.24:1`, `0` cross-split hash overlap) and `Edge-IIoTset` (`19` files, `Clean-19` vs. `TCP-7`, `Design B` `2%` buffers with live `MAX_INVERSION_SPAN + 1` guard vs. `Design A` whole-file `9/5/5` split placing `DDoS_HTTP_Flood` in `Val`) are accurately described, along with `SEEDS_10` and the `380`-run / `30`-anchor accounting.

### 5. Citation Accuracy (`32` Entries & 5 Flagged Non-Local Comparators) — **PASS (with Author Sign-Off Required)**
- All `32/32` BibTeX entries resolve with `0` warnings and `0` fabricated DOIs.
- Claims regarding the `5` non-local entries (`yang2026falcon`, `carillo2026federated`, `geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting`) are appropriately restrained (no invented numbers or page claims), **but** full-text reading by the authors remains required prior to final submission (**Major — Issue #6**).

### 6. AI-Use Disclosure Completeness — **CRITICAL BLOCKER (Issue #2)**
- `main.tex` (§Use of AI Disclosure) and `GAP_5_MANUSCRIPT_v0_4_ICDCS.md` contain the unresolved placeholder `(exact tool names and versions to be confirmed by the authors prior to final submission)`. Under IEEE ICDCS 2027 rules, submitting a PDF containing an uncompleted AI disclosure placeholder risks desk rejection.

### 7. Embedded Figure Labels and Internal Terminology — **CRITICAL BLOCKER (Issue #1)**
- Forensic scan of `generate_gap5_aggregate_figures.py` (which produced the `5` PDF figures embedded directly into `GAP_5_MANUSCRIPT_v0_4_ICDCS.pdf`) detected **`DA-FIDAF` (`5×`)**, **`GAP-5` (`5×`)**, **`E6` (`22×`)**, **`7B` (`10×`)**, **`ARM` (`4×`)**, **`T3` (`4×`)**, **`minaware` (`4×`)**, and **`Gate` (`2×`)** inside the rendered figure titles, axis labels, and callouts.
- This creates **both** a **double-blind anonymity leak** (`DA-FIDAF` + `GAP-5` directly index the public GitHub repository) and a **text-vs-figure terminology mismatch** (`v0.4` prose purged those codes, leaving figure labels unexplained).

### 8. Reproducibility and Artifact Availability Claims — **PASS**
- §VII cleanly separates all four availability tiers (Protocol, Aggregate Results, Core Library, and IP-Restricted External Runners / Run-Level Outputs) without claiming turnkey end-to-end reproducibility.

### 9. Limitations and External-Validity Claims — **PASS**
- §VI-B honestly bounds `Non-DP`, no Secure Aggregation, desktop GPU (`GTX 1650`) simulated gateways, synthetic drift, `Edge-IIoTset` static-only scope, `Design A` test composition, `S2` non-collapse, and all explicit non-claims.

### 10. IEEE Presentation Quality & Double-Blind Compliance — **NEEDS POLISH (Issues #1, #3, #7, #9)**
- Compiled PDF is `7` pages (`<= 11`-page ceiling), unmodified `IEEEtran` template, `0` LaTeX/BibTeX errors, `0` overfull tables, and scrubbed PDF metadata (`pdfauthor={Anonymous}`).
- **Major Acronym/Code Gaps (Issue #3):** `BEWR`, `BFQR`, `MAR`, `ECE` are never expanded on first use; `C1 v3` (§VII) and `Binary-C2` (§IV-B, §V-B) appear without prior definition of `C1`/`C2`; `NS` is used in the Abstract before definition in §IV-B.
- **Minor Layout Polish (Issues #7, #9):** `4` minor overfull `\hbox` warnings (`2.42pt–6.38pt` at `main.tex` lines 77, 85, 108, 144–153); Table III omits `F1@tau_val` even though §VI-B discusses its `SD = 0.1872–0.2557` dispersion.
