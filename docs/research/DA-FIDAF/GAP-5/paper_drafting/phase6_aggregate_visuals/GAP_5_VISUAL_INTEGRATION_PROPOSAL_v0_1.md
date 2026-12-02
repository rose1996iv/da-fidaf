# DA-FIDAF `EXP-GAP-5` — Manuscript Visual Integration Proposal (`v0.1`)

**Proposal Date:** `2026-12-03`  
**Target Manuscript (NOT Modified in Phase 6):** [`GAP_5_MANUSCRIPT_DRAFT_v0_2.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_2.md)  
**Scope:** Exact placement, numbering, captions, and paragraph cross-references for integrating Tables 1–7 ([`GAP_5_TABLES_v0_1.md`](GAP_5_TABLES_v0_1.md)) and Figures 1, 2, 3, 5, and 7 ([`GAP_5_FIGURE_CATALOG_v0_1.md`](GAP_5_FIGURE_CATALOG_v0_1.md)) into a future `v0.3` / venue-formatted manuscript.

---

## 1. Proposed Insertion Map into `GAP_5_MANUSCRIPT_DRAFT_v0_2.md`

| Proposed Number | Source Asset | Exact Insertion Location in `v0.2` | Referring Manuscript Paragraph(s) | Venue-Budget Note (IEEE TNSM 10 pp. vs. IoT-J 8 pp. vs. Computer Networks) |
|---|---|---|---|---|
| **Figure 1** | `fig1_e6_closed_loop_architecture.pdf` | End of §3.1 (*Tested configuration*) | §3.1 para 1 ("The CIC closed-loop configuration uses attribution (`C1`)...") | Main body in all venues. |
| **Table 1** | `GAP_5_TABLES_v0_1.md` → Table 1 | End of §4.1 (*Corpus-specific pipelines*) | §4.1 paras 1–2 (`CICIoT2023` & `Edge-IIoTset` split counts) | Main body in all venues. |
| **Figure 2** | `fig2_edge_split_designs.pdf` | Immediately after Table 1 in §4.1 | §4.1 para 2 (`Design B` vs. `Design A`); cross-referenced in §6 para 3 (`T3`) | Main body in TNSM / Computer Networks; optional Supplementary in IoT-J 8-page budget. |
| **Table 2** | `GAP_5_TABLES_v0_1.md` → Table 2 | End of §4.2 (*Federated design and scenarios*) | §3.2 (`F1`–`F8` & exploratory `ARM 2`/`ARM 4`); §4.2 (`380` ledger runs / `410` jobs) | Main body in TNSM / Computer Networks; condense or move to Supplementary in IoT-J. |
| **Table 3** | `GAP_5_TABLES_v0_1.md` → Table 3 | End of §4.3 (*Metrics and statistical analysis*) | §4.3 para 2 (`8` corpus-separated families, `20` primary tests) | Can be merged with Table 4 in tight 8-page IEEE IoT-J layouts. |
| **Table 4** | `GAP_5_TABLES_v0_1.md` → Table 4 | §5.1–§5.2 (replaces the compact 3-row favorable-only table in `v0.2` §5.2 with the complete 20-row tiered table) | §5.1 (outcome accounting), §5.2 (`F2`, `F6`, `F7`), §5.3 (`F4`, `F5`, `F6`), §5.4 (`F3`), §5.5 (`F1`, `F2 S2`, `F3`, `F7`, `F8`) | **Mandatory Main Body** in every venue (core empirical contribution). |
| **Figure 3** | `fig3_holm_forest_plot.pdf` | Immediately after Table 4 in §5.1/§5.2 | §5.1 ("All `20` preregistered primary tests are reported by their frozen outcome tiers...") | **Mandatory Main Body** in every venue (single-glance summary of all 20 tests). |
| **Figure 5** | `fig5_minaware_falsification.pdf` | End of §5.3 (*Holm-confirmatory adverse findings*) | §5.3 para 1 (`7B` honest falsification across `E6-S1/S2/S5`); §6 para 2 | Main body in all venues. |
| **Table 5** | `GAP_5_TABLES_v0_1.md` → Table 5 | §5.2 / §5.6 (or Supplementary if page-capped) | §5.2 para 2 (`E6-S0` savings, `E6-S1` benign safety, `E6-S5` attribution); §5.6 (exploratory `ARM 2`/`ARM 4`) | Main body in Computer Networks; Supplementary in IEEE IoT-J (retain key telemetry in prose). |
| **Table 6** | `GAP_5_TABLES_v0_1.md` → Table 6 | End of §5.5 (*Non-significant findings*) | §5.2 para 3 (`DDoS_HTTP_Flood` `-0.1936`); §5.5 para 4 (`Edge` `Design B` vs. `A`) | Main body in TNSM / Computer Networks; Supplementary in IoT-J. |
| **Figure 7** | `fig7_edge_protocol_shortcut.pdf` | §5.2 / §6 (Discussion of Edge protocol shortcut & `T3`) | §5.2 para 3 & §6 para 3 | Main body in Computer Networks / TNSM; optional in IoT-J. |
| **Table 7** | `GAP_5_TABLES_v0_1.md` → Table 7 | End of §8 (*Reproducibility, Integrity, and Availability*) | §4.4, §7 (Limitations), §8 (`PASS 7/7`, `B-PA-1`, `457/457` sidecars) | Main body in all venues (compact governance proof). |

---

## 2. Evidence Gaps Preventing Additional Visuals (Transparent Disclosure)
1. **No Per-Seed Visuals (`Fig-4` omitted):** Per-seed `F1@0.50` distributions and paired-seed trajectories are not stored in committed aggregate reports (`Q3` prohibits Gate 2 JSON access).
2. **No Per-Round Learning Curves (`Fig-6` omitted):** Round-by-round `R1–R10` trajectories require restricted `round_logs` (`Q3`).
3. **No Full `19`-File `Edge-IIoTset` Recall Matrix:** Committed Final Report §3.2 documents aggregate arm metrics plus key per-file recall highlights (`DDoS_HTTP_Flood`, `OS_Fingerprinting`, `Ransomware`, `XSS`, Normal TNR); remaining per-file rows are omitted rather than inferred.
4. **Sequential Numbering Note for Final Manuscript:** Because `Fig-4` and `Fig-6` are omitted, renumber Figures `1, 2, 3, 5, 7` sequentially to **`Figures 1–5`** during `v0.3` / LaTeX compilation (keeping internal catalog IDs `fig1, fig2, fig3, fig5, fig7` mapped clearly in the build log).
