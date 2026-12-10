# Phase 9 Audit 7 — Simulated Three-Reviewer Peer Review

**Date:** `2026-12-03`  
**Disclaimer:** These are **simulated independent peer-review assessments** of [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) designed to anticipate journal reviewer objections. They are **NOT** actual editorial decisions.

---

## Reviewer A — Federated Learning & IoT Security Specialist

- **Overall Assessment:** Refreshingly honest empirical study on `CICIoT2023` and `Edge-IIoTset`, with unusually strong leakage prevention (`BLAKE2b` zero-overlap grouping, `MAX_INVERSION_SPAN` buffer guards) and a valuable negative finding on minority-aware replay (`7B`). However, as a federated IDS *defense* paper, the technical contribution is narrow and key algorithmic/code details are missing.
- **Major Concerns:**
  1. **Missing `C1 v3` scoring formulation:** §3.1 gives thresholds (`0.75/1.15/1.65`) without defining how the anomaly score is computed from updates and `D_val_probe`. Without this equation, `C1` is a black box.
  2. **Exploratory `TrimmedMean` (`0.7996`) nearly matches `full_dafidaf` (`0.8040`) under `E6-S5`:** Combined with `E6-S2` `NS` (`3.57%` label-flip recall) and exclusion of adaptive attacks (`ALIE`, backdoor), the practical advantage of `C1 + C2` over simpler Byzantine-robust aggregation is weakly established.
  3. **No external SOTA baselines & Non-DP / desktop-only scope:** No head-to-head comparison against *Falcon* or *Carillo et al.*, and no embedded IoT latency/memory validation.
- **Minor Concerns:** Synthetic covariate shift breaks packet-aggregate identities; `Edge-IIoTset` has no closed-loop `E6` results.
- **Required Revisions:** Add exact `C1 v3` mathematical definition; reframe title/intro around empirical auditing & falsification rather than SOTA defense; clarify code/pseudocode availability.
- **Simulated Recommendation:** **Major Revision**

---

## Reviewer B — Machine Learning & Statistical Methodology Specialist

- **Overall Assessment:** Exemplary statistical discipline—corpus-separated Holm families, matched-seed paired $t$ + exact Wilcoxon, explicit separation of unadjusted `95%` CIs from `p_Holm`, and full reporting of `7` adverse and `9` non-significant outcomes. The `7B` falsification and `Edge` `Design B` vs. `A` protocol-shortcut audit are genuinely instructive.
- **Major Concerns:**
  1. **`Edge Design A` test-composition confound (`T3`):** Placing `DDoS_HTTP_Flood` in `Val` rather than `Test` weakens the `Design B` vs. `Design A` comparison (acknowledged, but remains a core methodological limitation).
  2. **Statistical power at `n = 10` (`F1`):** High `static` seed variance (`SD = 0.104`) leaves `F1` underpowered (`3/3 NS`), and aggregate-only reporting prevents inspecting whether 1–2 outlier seeds drive both `static` variance and `tau_val` instability (`SD = 0.19–0.26`).
  3. **Withheld code/artifacts:** A paper claiming reproducibility and two-gate auditing as Contribution #1 should release at least anonymized scripts/configs or pseudocode upon publication.
- **Minor Concerns:** Add `SEEDS_10` list, `PSI`/`Page-Hinkley` equations, and Table 4 footnote explaining `<1e-8` rounding and `9/10` exact ties (`p_Wilc = 1.0000`) in `F7`/`F8`.
- **Required Revisions:** Add mathematical definitions (`C1`, `PSI`, `Page-Hinkley`), list `SEEDS_10`, note Wilcoxon concordance on all `10` Holm-confirmed tests, and clarify artifact availability.
- **Simulated Recommendation:** **Major Revision** *(borderline Minor Revision if framed explicitly as an empirical audit & code/pseudocode is provided)*

---

## Reviewer C — General Computer Science Journal Editor (IEEE TNSM / Computer Networks)

- **Overall Assessment:** Solid, transparent empirical work that fits *IEEE TNSM* or *Computer Networks* well once editorial/presentation barriers are cleared. The manuscript currently reads partially like an internal technical report rather than a polished journal article.
- **Major Concerns:**
  1. **Internal project jargon throughout:** Undefined codes (`Q3`, `Q5`, `T1–T9`, `B-PA-1`, `Gate 1`/`Gate 2`, `7B`, `GAP-5`, `EXP-GAP-5`) will confuse readers and signal an unadapted internal document.
  2. **Title-to-evidence alignment:** Title promises *"Multi-Dataset Generalization..."* while the main contributions are pre-registered auditing, falsification, and benchmark-shortcut analysis.
  3. **Code/Data Availability:** *"Not released by this draft; pending IP approval"* is a desk-review friction point for journals requiring reproducible artifact plans.
- **Minor Concerns:** Abstract (`270` words) exceeds IEEE `250`-word limit; raw Markdown backticks in prose; `15/32` citations not locally full-text verified (authors must confirm full text of *Falcon*/*Carillo*/*G5* papers before submission).
- **Required Revisions:** Scrub all internal tracking codes (`Q3`, `Q5`, `T1–T9`, `B-PA-1`, `Gate 1/2`), tighten Abstract to `<= 245` words, tighten title to match audit/falsification thesis, include `C1 v3` equation, and finalize Data/Code Availability.
- **Simulated Recommendation:** **Major Revision**
