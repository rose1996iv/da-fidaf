# DA-FIDAF `EXP-GAP-5` — Table & Figure Integration Map (`v0.1`)

**Review Date:** `2026-12-03`  
**Target Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_2.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_2.md) *(untouched)*  
**Phase 6 Source Assets:** [`phase6_aggregate_visuals/`](../phase6_aggregate_visuals/) *(filenames preserved untouched)*

---

## 1. Final Sequential Figure Mapping (`Figures 1–5`)

> **Numbering Policy:** Phase 6 generated `5` aggregate-only figures retaining internal catalog IDs `fig1`, `fig2`, `fig3`, `fig5`, and `fig7` (because `fig4` per-seed and `fig6` per-round are omitted under `Q3`). In the manuscript, **renumber them sequentially as `Figure 1` through `Figure 5`** without renaming the underlying Phase 6 source files. **Conceptual schematics (`Fig. 1`, `Fig. 2`) are strictly labeled as methodology/design schematics—never as empirical results.**

| Final Seq. # | Existing Phase 6 Filename (Untouched) | Type (Conceptual vs. Empirical) | Exact Insertion Section (`v0.2`) | Supporting Paragraph(s) | Main Paper vs. Supplementary | Evidence Provenance |
|---|---|---|---|---|---|---|
| **Figure 1** | `fig1_e6_closed_loop_architecture.pdf` | **Conceptual Schematic** *(Methodology)* | §3.1 (*Tested configuration*) | §3.1 para 1 (`C1`, `C2`, `C3` vs. `7B` round flow) | **Main Paper** (all venues) | `EXP_GAP_5_Protocol_v2_0.md` §4.1–§4.2 (`4b59bed6...`) |
| **Figure 2** | `fig2_edge_split_designs.pdf` | **Conceptual / Split-Design Schematic** *(Methodology)* | §4.1 (*Corpus-specific pipelines*) | §4.1 para 2 (`Edge Design B` vs. `A`); cross-ref §6 para 3 (`T3`) | **Main Paper** (*IEEE TNSM* / *Computer Networks*); **Supplementary** if 8-page *IoT-J* | `EXP_GAP_5_Protocol_v2_0.md` §3.2 (`4b59bed6...`) |
| **Figure 3** | `fig3_holm_forest_plot.pdf` | **Empirical Result** *(Confirmatory Holm)* | §5.1 (*Outcome accounting*) | §5.1 para 1 (`20` primary tests across `4` tiers) | **Main Paper — Mandatory** (all venues) | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2 (`e3c08e1c...`) |
| **Figure 4** *(was `fig5`)* | `fig5_minaware_falsification.pdf` | **Empirical Result** *(Honest Falsification)* | §5.3 (*Holm-confirmatory adverse findings*) | §5.3 para 1 (`6/6` adverse `7B` replay); §6 para 2 | **Main Paper** (all venues) | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2–§3.1 (`e3c08e1c...`) |
| **Figure 5** *(was `fig7`)* | `fig7_edge_protocol_shortcut.pdf` | **Empirical Result** *(Protocol Sensitivity)* | §5.2 / §6 (`F7`/`F8` & `DDoS_HTTP_Flood`) | §5.2 para 3 (`-0.1936` recall drop); §6 para 3 (`T3`) | **Main Paper** (*Computer Networks* / *TNSM*); **Supplementary** in 8-page *IoT-J* | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §3.2 (`e3c08e1c...`) |

---

## 2. Final Sequential Table Mapping (`Tables 1–7`)

| Final Seq. # | Source in `GAP_5_TABLES_v0_1.md` | Exact Insertion Section (`v0.2`) | Supporting Paragraph(s) | Main Paper vs. Supplementary | Evidence Provenance |
|---|---|---|---|---|---|
| **Table 1** | Table 1 (Corpora & Splits) | §4.1 (*Corpus-specific pipelines*) | §4.1 paras 1–2 (`CICIoT2023`, `Edge B`, `Edge A`) | **Main Paper** (all venues) | `EXP_GAP_5_Protocol_v2_0.md` §1.3, §3.1–§3.2 |
| **Table 2** | Table 2 (17-Arm Matrix & Run Accounting) | §4.2 (*Federated design and scenarios*) | §3.2 (`F1`–`F8`), §4.2 (`380` ledger / `410` jobs) | **Main Paper** (*TNSM* / *Computer Networks*); **Supplementary** in *IoT-J* | `EXP_GAP_5_Protocol_v2_0.md` §5.1–§5.3; Ledger `v1.5` §2 |
| **Table 3** | Table 3 (8 Holm Families) | §4.3 (*Metrics and statistical analysis*) | §4.3 para 2 (`20` primary tests) | **Main Paper** (*Computer Networks*); **Merge with Table 4** in *TNSM* / *IoT-J* | `EXP_GAP_5_Protocol_v2_0.md` §6.2 |
| **Table 4** | Table 4 (Master `20/20` Holm Results) | §5.1–§5.2 *(replaces `v0.2`'s 3-row favorable-only table)* | §5.1–§5.5 (all 4 tiers) | **Main Paper — Mandatory** (all venues) | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2; Audit §1 |
| **Table 5** | Table 5 (`CICIoT2023` Descriptive Telemetry) | §5.2 / §5.6 | §5.2 para 2 (`E6-S0`/`S1`/`S5` telemetry); §5.6 (`ARM 2`/`ARM 4`) | **Main Paper** (*Computer Networks*); **Supplementary** in *TNSM* / *IoT-J* (keep key numbers in prose; full `ARM 2`/`ARM 4` rows strictly Supplementary per `Q5`) | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §3.1 |
| **Table 6** | Table 6 (`Edge-IIoTset` Static & Recall Highlights) | §5.5 (*Non-significant findings*) | §5.2 para 3 & §5.5 para 4 (`F7` vs. `F8`) | **Main Paper** (*TNSM* / *Computer Networks*); **Supplementary** in *IoT-J* | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §3.2 |
| **Table 7** | Table 7 (Reproducibility & Governance Summary) | §8 (*Reproducibility, Integrity, and Availability*) | §4.4, §7, §8 (`PASS 7/7`, `B-PA-1`, `457/457` sidecars) | **Main Paper** (all venues) | Post-Pilot §2–§3; Post-Confirmatory Audit §1; Final §3.3, §4 |

*(Proposed captions for all 5 figures are locked verbatim in [`GAP_5_FIGURE_CATALOG_v0_1.md`](../phase6_aggregate_visuals/GAP_5_FIGURE_CATALOG_v0_1.md) §1, updating `Fig. 5 -> Fig. 4` and `Fig. 7 -> Fig. 5` upon integration.)*
