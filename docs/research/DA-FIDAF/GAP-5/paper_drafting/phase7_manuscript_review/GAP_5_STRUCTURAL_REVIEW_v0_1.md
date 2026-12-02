# DA-FIDAF `EXP-GAP-5` — Structural & Editorial Review (`v0.1`)

**Review Date:** `2026-12-03`  
**Reviewed Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_2.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_2.md) (`171` lines, `3,231` words; untouched)  
**Authoritative References:** [`EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md), [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md), [`GAP_5_CITATION_AUDIT_REPORT_v0_2.md`](../GAP_5_CITATION_AUDIT_REPORT_v0_2.md)

---

## 1. Overall Structural Assessment

**Strengths:**
- **Exceptional epistemic discipline:** Clear separation of the 4 statistical tiers (`3` favorable / `7` adverse / `1` exploratory raw-only / `9` NS), explicit non-first-mover positioning against *Falcon* (`yang2026falcon`) and *Carillo et al.* (`carillo2026federated`), and zero invented claims.
- **Complete citation integration (`v0.2`):** All `5` placeholder groups (`G1`–`G5`) resolved with `32/32` verified references (`0` orphans, `0` undefined keys).
- **Logical top-level flow:** Follows standard IEEE/Elsevier empirical systems paper structure (Abstract → Intro → Related Work → Framework → Methods → Results → Discussion → Limitations → Reproducibility → Conclusion).

**Critical Structural Gaps Requiring Revision (Before `v0.3`):**
1. **Underdeveloped Framework (§3, `200` words), Methods (§4, `404` words), and Discussion (§6, `213` words):** Too terse for peer review at *IEEE TNSM* (`10` pp.) or *Computer Networks*; reviewers cannot verify the exact `C1 v3` thresholds (`0.75/1.15/1.65`), `C2` `0.5/0.5` aggregation rule, `7B` `16/16` wrap-around + `clean_pw[k]=0.10` mechanics, `CompactMLP` backbone (`64->32->1`), or `Edge` `2%` `MAX_INVERSION_SPAN` buffer guard without reading the external protocol.
2. **Unexpanded Internal Project Jargon & Acronyms:** Internal program labels (`GAP-5`, `E5`, `E6`, `Base-FL`, `VER-PSI`, `B-PA-1`, `7B`, `Non-DP`) and metric acronyms (`BCE`, `ECE`, `BEWR`, `BFQR`, `MAR`, `ROC-AUC`, `PR-AUC`, `DA-FIDAF`) appear before definition (e.g., `E6` L12, `Non-DP` L16, `DA-FIDAF` L20, `BCE` L77, `ECE/BEWR/BFQR/MAR` L79, `B-PA-1` L143). External reviewers will flag these immediately.
3. **Visual Asymmetry in §5 Results:** §5.2 renders a Markdown table *only* for the `3` favorable results while leaving the `7` adverse, `1` exploratory, and `9` NS findings in prose. Replacing this with Phase 6 **Table 4** (`20/20` rows) + **Figure 3** (forest plot) removes any appearance of visual bias.
4. **Repetition of the Negative-Claim List:** Nearly identical non-claim lists repeat 4 times (Scope Notice L8, Abstract L16, §7 L145, §9 L157). Keep §7 as the exhaustive limitations ledger and tighten Abstract/Conclusion to concise high-level scope bounds.
5. **Internal Drafting Metadata Present:** Lines 3–8 (Draft status / Evidence boundary) and lines 159–171 (*Drafting Notes: Citation Status and Decision Register*) must be stripped in the submission build.

---

## 2. Section-by-Section Review (`v0.2`)

| Section (Lines / Words) | Assessment | Concrete Findings & Required Edits |
|---|---|---|
| **Title & Scope Notice** (L1–L9) | **Revise** | Clarify *"Multi-Dataset Generalization"* → *"Corpus-Separated Multi-Dataset Evaluation"* (or keep provisional title and retain a 1-sentence scope clarification in Abstract/Intro); remove block-quoted Scope Notice box in journal template. |
| **Abstract** (L10–L17, `248` w) | **Minor Polish** | Well-balanced (`3/7/1/9` tally upfront). Expand `E6`, `Base-FL`, `Non-DP` on first use; verify length against target venue abstract cap (IEEE TNSM typically `<= 250` words — currently `248` words, right at the limit). |
| **1. Introduction** (L18–L32, `277` w) | **Expand Slightly** | Strong citations and 6-point contribution list. Expand `DA-FIDAF` on first use (L20); add a brief transition explaining *why* `CICIoT2023` (`42.24:1` imbalance) and `Edge-IIoTset` (`MQTT`/`HTTP` protocol structure) were chosen as external stress tests. |
| **2. Related Work** (L33–L46, `372` w) | **Good / Polish** | Honest positioning vs. *Falcon* (`yang2026falcon`) and *Carillo et al.* (`carillo2026federated`). Add a 1-paragraph transition linking §2.2 (shortcuts & dataset artifacts) directly to §3's preregistered questions (`F7`/`F8`). |
| **3. Framework & RQs** (L47–L60, `200` w) | **Major Expansion Needed** | Add concise technical definitions of `C1 v3` (`0.75/1.15/1.65`), `C2` (`0.5·WeightedFedAvg + 0.5·TrimmedMean(0.15)` + quorum veto `|A_t^acc| < 3`), `C3` (`cap=500`, `32/32`), and `7B` (`<=250` minority storage + `16/16` wrap-around + unchanged `clean_pw[k]`), anchored to **Figure 1** (`fig1_e6_closed_loop_architecture`). |
| **4. Methods** (L61–L84, `404` w) | **Major Expansion Needed** | Integrate **Table 1** (splits), **Figure 2** (`Edge` `Design B` vs. `A`), **Table 2** (`17`-arm matrix & `380`/`410` accounting), and **Table 3** (`8` Holm families). Explicitly state `CompactMLP` (`64->32->1`), `2%` `MAX_INVERSION_SPAN` buffer guard, Policy B non-finite handling, and define `BCE`, `ECE`, `BEWR`, `BFQR`, `MAR`. |
| **5. Results** (L85–L128, `746` w) | **Restructure Around Table 4 & Fig. 3** | Replace the favorable-only 3-row table in §5.2 with full **Table 4** (`20/20` tests) + **Figure 3** (forest plot), **Figure 5** (`7B` falsification), **Table 5**, **Table 6**, and **Figure 7**. Add missing companion `p_Wilc` and `95% CI` references (see Statistical Review). |
| **6. Discussion** (L129–L136, `213` w) | **Major Expansion Needed** | Expand to cover `F1` static-variance power (`T1`), `F2 E6-S2` non-collapse (`T6`), `F3` both-improve BCE contrast, `7B` `~3.5:1` logit over-correction mechanism (`T7`), `Edge` `T3` implications, and practical takeaways (see Discussion Review). |
| **7. Limitations** (L137–L146, `247` w) | **Minor Polish** | Thorough and honest. Organize into bulleted subsections (*Experimental Scope*, *Statistical & Measurement Caveats `T1–T9`*, *Prohibited Claims*) and expand `B-PA-1` briefly rather than using internal ticket code alone. |
| **8. Reproducibility** (L147–L152, `98` w) | **Expand via Table 7** | Integrate **Table 7** to present Gate 1 (`0.000e+00` diff), `13/13` tests, `457/457` sidecars, `21/21` anchors, and `PASS 7/7` cleanly; keep pending IP/availability wording intact. |
| **9. Conclusion** (L153–L158, `108` w) | **Minor Polish** | Tighten repeated non-claim list; remove *"Venue/page-limit selection..."* drafting reminder (L157) before submission. |
