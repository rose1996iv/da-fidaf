# Phase 9 Audit 8 — Prioritized Revision Matrix (Pre-Submission Action Plan)

**Date:** `2026-12-03`  
**Overall Readiness Verdict:** **NOT YET SUBMISSION-READY** — Scientifically rigorous and numerically verified, but requires a targeted **`v0.4` Pre-Submission Polish** addressing `4` Critical/Major barriers identified across Audits 1–7.

| Priority | Barrier / Issue | Audit Source | Exact Action Required for `v0.4` (No New Experiments Needed) |
|---|---|---|---|
| **P0 — CRITICAL** | **Missing `C1 v3` anomaly-score formula** (black-box attribution) | Audit 5, Rev A, Rev B | Add the exact `C1 v3` score equation (and `PSI` / `Page-Hinkley` formulas + `SEEDS_10` list) from frozen Protocol `v2.0` / `GAP-3` into §3.1 and §4. |
| **P0 — CRITICAL** | **Project-internal jargon leakage** (`Q3`, `Q5`, `T1–T9`, `B-PA-1`, `Gate 1/2`, `7B`, `GAP-5`, `EXP-GAP-5`) | Audit 6, Rev C | Replace all internal tracking IDs with standard academic terminology throughout `v0.4`. |
| **P0 — CRITICAL** | **Title-to-contribution mismatch** (*"Generalization"* vs. empirical audit & falsification) | Audit 1, Rev A, Rev C | Reframe title & Intro thesis explicitly around **pre-registered multi-corpus empirical evaluation, falsification, and protocol-shortcut auditing**. |
| **P0 — CRITICAL** | **Code/Artifact availability tension** (Contribution #1 is reproducibility, yet code is withheld) | Audit 5, Rev A, Rev B, Rev C | Resolve institutional/IP clearance (`Q6`) or provide a clean algorithm/pseudocode appendix + controlled-access/review-only artifact plan. |
| **P1 — MAJOR** | **Abstract length (`270` words > IEEE `250`-word cap)** | Audit 6, Rev C | Trim Abstract to `<= 245` words. |
| **P1 — MAJOR** | **Full-text check on `2` 2026 comparators & `3` `G5` sources** | Audit 4, Rev C | Researcher verifies full text of `yang2026falcon`, `carillo2026federated`, `geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting` before final submission. |
| **P2 — MINOR** | **Statistical table footnotes & Wilcoxon concordance** | Audit 3, Rev B | Add Table 4 footnotes for `<1e-8` rounding & `9/10` ties (`p_Wilc = 1.0000` in `F7`/`F8`), and note `p_Wilc <= 0.01367` corroborates all `10` Holm-confirmed verdicts. |
| **P2 — MINOR** | **LaTeX / venue formatting & Supplementary Material** | Audit 6, Rev C | Strip Markdown backticks, convert to chosen venue template (*IEEE TNSM* or *Computer Networks*), and compile Supplementary Material (full `ARM 2`/`ARM 4` rows, `Clean-19`/`TCP-7` column list). |
