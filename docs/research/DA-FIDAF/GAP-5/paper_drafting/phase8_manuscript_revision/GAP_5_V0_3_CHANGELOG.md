# DA-FIDAF `EXP-GAP-5` — Manuscript `v0.3` Revision Changelog

**Date:** `2026-12-03`  
**Baseline:** [`GAP_5_MANUSCRIPT_DRAFT_v0_2.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_2.md) (`3,231` words; preserved untouched)  
**Revised Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) (all Phase 7 Priority 1 & Priority 2 recommendations implemented)

---

## Summary of Revisions (`v0.2` → `v0.3`)

1. **Framework Expansion (§3, `200` → `672` words):** Added full protocol-grounded specifications for `CompactMLP` (`64->32->1`), 6-phase closed-loop `E6` round loop, frozen `C1 v3` thresholds (`0.75 / 1.15 / 1.65`), `C2` `0.5·WeightedFedAvg + 0.5·TrimmedMean(0.15)` aggregation + verified-quorum veto (`|A_t^acc| < 3`), and `7B` minority-aware replay (`<= 250` unique minority storage, `16/16` shuffled-cycle wrap-around, unchanged `clean_pw[k] = 0.10`), anchored to **Figure 1** (`fig1_e6_closed_loop_architecture.pdf`).
2. **Methodology Expansion (§4, `404` → `1,693` words):** Integrated **Table 1** (corpora & splits), **Figure 2** (`fig2_edge_split_designs.pdf`, `Edge` `2%` `MAX_INVERSION_SPAN` buffer guard vs. `Design A`), **Table 2** (`17`-arm matrix & `380`/`410` disjoint run accounting), and **Table 3** (`8` Holm families). Added explicit `df = 9`, exact Wilcoxon floor `p_min = 0.001953`, and explicit distinction between unadjusted `95%` Student-$t$ CIs and Holm-adjusted `p_Holm < 0.05`.
3. **Results Expansion (§5, `746` → `2,249` words):** Replaced `v0.2` §5.2's favorable-only 3-row table with complete **Table 4** (`20/20` tests across all 4 tiers, including `95% CIs`, $d_z$, raw $p$, `p_Wilc`, and `p_Holm`) + **Figure 3** (`fig3_holm_forest_plot.pdf`), **Figure 4** (`fig5_minaware_falsification.pdf`), **Table 5**, **Table 6**, and **Figure 5** (`fig7_edge_protocol_shortcut.pdf`). Preserved all `3 / 7 / 1 / 9` verdicts and excluded `Fig-4`/`Fig-6` per `Q3`.
4. **Discussion Expansion (§6, `213` → ~`680` words):** Expanded strictly within association/observed-difference bounds to cover `F1` static-variance power (`T1`), `F2 E6-S2` non-collapse (`T6`), `F3` both-improve `BCE`, `7B` `~3.5:1` effective weighting + `X_test ECE` rise (`T7`), `Edge` `T3`, aggregate-only limits (`T1`/`T4`/`T5`), corpus dependence vs. `ToN-IoT`, and three practitioner takeaways.
5. **Acronym Expansion & Editorial Cleanup:** Expanded all `13` required acronyms/shorthand at first use (`GAP_5_V0_3_ACRONYM_AUDIT.md`), removed internal drafting headers (L3–L8) and *Drafting Notes* (L159–L171), consolidated repeated negative-claim boilerplate into §7, and integrated **Table 7** into §8.
