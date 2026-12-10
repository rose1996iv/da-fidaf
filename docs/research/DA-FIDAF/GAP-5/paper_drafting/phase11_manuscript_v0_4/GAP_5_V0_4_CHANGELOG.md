# DA-FIDAF GAP-5 — Manuscript v0.4 (IEEE ICDCS 2027) Changelog

- **Source Version:** `../GAP_5_MANUSCRIPT_DRAFT_v0_3.md` (untouched; `6,954` words, `270`-word abstract)
- **New Version:** `GAP_5_MANUSCRIPT_v0_4_ICDCS.md` + `main.tex` + `references.bib` + `GAP_5_MANUSCRIPT_v0_4_ICDCS.pdf` (`7` IEEE two-column pages total including references and Use of AI Disclosure; `228`-word abstract)
- **Target Venue:** 47th IEEE ICDCS 2027 — Track 5 (*Interplay of AI and Distributed Systems*)

---

## Summary of Structural, Methodological & Editorial Changes (`v0.3` → `v0.4`)

| Change Category | Resolution Applied in `v0.4` |
|---|---|
| **P0-1: Authoritative Methodology Equations & Discrepancy Reconciliation** | Added complete mathematical formulations for client-local `PSI` (`n_bins = 5`, `psi_threshold = 0.25`, $\epsilon = 10^{-6}$), sequential `Page-Hinkley` ($\delta = 0.005$, $\lambda = 0.10$ protocol override of `0.2` class default, `min_samples = 3`), server-side `C1 v3` anomaly scoring strictly over the active candidate cohort $C_t = \mathcal{A}_t^{\text{cand}}$ (`|C_t| >= 3`), persistent EMA initialized on client $k$'s first attributed round, non-finite $g_{t,k} = 6.0$ guard, `0.25/0.40` drift-cohort alignment dampening, `catastrophic` gate, `strikes`, `0.75/1.15/1.65` thresholds, hybrid `0.5 WeightedFedAvg + 0.5 TrimmedMean(0.15)` aggregator, and explicit `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)`. |
| **P0-2: Internal Terminology Purification & Double-Blind Anonymization** | Purged all project-internal tracking codes (`GAP-5`, `EXP-GAP-5`, `E6`, `ARM 0–10`, `7B`, `Gate 1/2`, `B-PA-1`, `T1–T9`, `Q3`, `Q5`, `Ledger`, `VER-PSI`), scrubbed identifying GitHub URLs and local paths, anonymized author block and PDF metadata (`pdfauthor={Anonymous}`), and referred to prior `ToN-IoT` evaluations neutrally. |
| **P0-3: Title, Track 5 Framing & `TrimmedMean` Near-Parity** | Reframed title to *"Auditing Closed-Loop Federated IoT Intrusion Detection: Pre-Registered Byzantine Defense, Replay Falsification, and Protocol-Shortcut Analysis"*. Elevated distributed-systems mechanics (`0 B` stationary downlink suppression, `19,460 B` parameter payloads, quorum gating, fail-closed quorum veto, `ε_preprocess = 0.0` local scaling). Explicitly framed exploratory `TrimmedMean(0.20)` (`0.7996`) vs. `Full-System` (`0.8040`) as non-confirmatory near-parity (neither equivalence nor superiority). |
| **P0-4: Four-Tier Reproducibility & Availability Statement** | Replaced brief §8 availability note with explicit four-tier separation: (1) Public Protocol Transparency, (2) Public Aggregate-Result Transparency, (3) Available Core Library Components, and (4) Restricted External Runners & Run-Level Outputs pending institutional/IP review. Explicitly claims protocol/aggregate transparency rather than turnkey end-to-end re-execution. |
| **P1: Abstract Length & Statistical Footnotes** | Trimmed Abstract from `270` words to **`228` words** (`<= 250`-word cap). Added Table II footnotes explaining nominal `95%` CIs, `<1e-8` reporting-floor rounding, `9/10` zero-difference seed ties (`p_Wilc = 1.0000` in `F7`/`F8`), and `p_Wilc <= 0.01367` rank-test concordance across all `10` Holm-confirmed verdicts. |
| **IEEE ICDCS 2027 Compliance** | Authored official unmodified `IEEEtran` conference LaTeX (`main.tex`), scrubbed `references.bib` (`32/32` verified entries), added mandatory **Use of AI Disclosure** within the page budget, and compiled `GAP_5_MANUSCRIPT_v0_4_ICDCS.pdf` (`7` pages total, strictly `<= 11`-page ceiling, `0` BibTeX/LaTeX errors). |
| **Empirical Preservation** | **Zero** empirical numbers, p-values, confidence intervals, effect sizes, or four-tier verdicts (`3` favorable, `7` adverse, `1` exploratory, `9` NS) were altered. |
