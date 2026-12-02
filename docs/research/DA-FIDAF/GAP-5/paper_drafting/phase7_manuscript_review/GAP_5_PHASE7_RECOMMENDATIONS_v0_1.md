# DA-FIDAF `EXP-GAP-5` — Prioritized Phase 7 Revision Recommendations (`v0.1`)

**Date:** `2026-12-03`  
**Target Next Milestone:** `GAP_5_MANUSCRIPT_DRAFT_v0_3.md` *(not yet created — requires researcher venue selection and authorization)*

---

## Priority 1 — Critical (Must Fix Before Any Journal Submission)

1. **Integrate Table 4 (`20/20` Primary Holm Results) and Figure 3 (`fig3_holm_forest_plot`) into §5**, replacing `v0.2` §5.2's favorable-only 3-row table. This resolves both the visual asymmetry and the missing `95% CIs`, $d_z$, and companion `p_Wilc` values in `v0.2` §5.
2. **Add explicit unadjusted-CI vs. Holm-adjusted-$p$ explanation in §4.3** (specifically addressing `F3 E6-S5`, where the unadjusted `95% CI` `[+0.0007, +0.0102]` excludes `0` while $p_{\text{Holm}} = 0.0876$ is `EXPLORATORY_RAW_ONLY`), and state `df = 9` and exact Wilcoxon floor `p_min = 0.001953`.
3. **Expand §3 (Framework) and §4 (Methods) using Figure 1, Table 1, Figure 2, Table 2, and Table 3** so the manuscript is self-contained without requiring readers to open `EXP_GAP_5_Protocol_v2_0.md` (include `C1 v3` thresholds `0.75/1.15/1.65`, `C2` `0.5/0.5` + quorum veto `< 3`, `7B` `16/16` + `clean_pw = 0.10`, `CompactMLP` `64->32->1`, and `Edge` `2%` `MAX_INVERSION_SPAN` guard).
4. **Expand §6 (Discussion) from `213` words to ~`650–800` words** covering why `F1`/`F2 S2`/`F3` were `NS` (`T1`, `T6`, both-improve BCE), the `7B` `~3.5:1` logit over-correction association (`T7`), `Edge` `T3` implications, and 3 evidence-bounded practitioner takeaways.
5. **Define every acronym and remove internal program jargon on first use:** expand `DA-FIDAF`, `BCE`, `ECE`, `BEWR`, `BFQR`, `MAR`, `ROC-AUC`, `PR-AUC`, `Non-DP`, and replace or define internal shorthand (`GAP-5`, `E5`, `E6`, `Base-FL`, `VER-PSI`, `B-PA-1`, `7B`).

## Priority 2 — High (Structural Polish & Venue Fit)

6. **Integrate Figure 4 (`fig5_minaware_falsification`), Figure 5 (`fig7_edge_protocol_shortcut`), Table 5, Table 6, and Table 7** per [`GAP_5_TABLE_FIGURE_INTEGRATION_MAP_v0_1.md`](GAP_5_TABLE_FIGURE_INTEGRATION_MAP_v0_1.md), renumbering figures sequentially `1–5` without altering Phase 6 source filenames.
7. **De-duplicate the negative-claim list** across Scope Notice, Abstract, §7, and §9 (keep §7 as the structured limitations ledger; make Abstract/Conclusion concise), and remove lines 3–8 and 159–171 (*Drafting Notes*) in the submission build.
8. **Tailor to the chosen target venue** (*IEEE TNSM* 10-page Transactions LaTeX [best fit] or *Computer Networks* Elsevier LaTeX [realistic alternative] or *IEEE IoT-J* 8-page [ambitious target, moving Tables 2, 5, 6 and Fig. 2, 5 to Supplementary]).

## Priority 3 — Governance & Pre-Submission Sign-Off

9. **Finalize Data/Code Availability, License, CRediT, and Competing Interests statements** (`Q6`, pending institutional/IP approval).
10. **Verify live publisher portal rules & official MJL/Scopus indexing** for the chosen venue, and decide whether to promote `bibliography_GAP5_v0_2.bib` into `docs/references/bibliography.bib`.
