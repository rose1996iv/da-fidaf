# DA-FIDAF `EXP-GAP-5` — Phase 6 Aggregate Visuals Quality Assurance Report (`v0.1`)

**QA Date:** `2026-12-03`  
**QA Verdict:** **`PASS (6 / 6)`**  
**Directory Audited:** `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase6_aggregate_visuals/`

---

## 1. Six-Point Quality Assurance Matrix (`6 / 6 PASS`)

| # | QA Check | Verified Result | Verdict |
|---|---|---|---|
| **1** | **Aggregate-Source Provenance Verification** | All tables and figures derive strictly from committed repository docs: `EXP_GAP_5_Protocol_v2_0.md` (`4b59bed6...`), `GAP_5_FINAL_EXPERIMENT_REPORT.md` (`e3c08e1c...`), `GAP_5_POST_PILOT_AUDIT_REPORT.md` (`6a854f9a...`), `GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md` (`72692eaf...`), and `GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md` (`0be56702...`). **Zero** Gate 2 raw JSONs or external datasets were accessed. | **PASS** |
| **2** | **Numerical Consistency vs. Frozen Results** | Automated verification confirmed **`20 / 20`** primary Holm mean differences and `95%` CIs in both `GAP_5_TABLES_v0_1.md` (Table 4) and `generate_gap5_aggregate_figures.py` (`HOLM_20` → `fig3_holm_forest_plot`) match `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2 verbatim (`0` discrepancies). | **PASS** |
| **3** | **Completeness & Aggregate-Only Boundaries** | Generated `7` publication-ready tables (`Tables 1–7`) and `5` aggregate-only figures (`10` files: vector `.pdf` + `300 DPI` `.png`). Explicitly omitted per-seed (`Fig-4`), per-round (`Fig-6`), and full 19-file recall heatmap due to `Q3` boundary (zero fabricated intervals or inferred values). | **PASS** |
| **4** | **Repository Guard (`dafidaf.repo_guard`)** | `python -m dafidaf.repo_guard check-files --max-bytes 10485760` passed with **`exit 0`** across all Phase 6 deliverables (markdown, Python script, PDFs, PNGs). | **PASS** |
| **5** | **Protected-File Immutability** | Verified byte-identical SHA-256 digests for `EXP_GAP_5_Protocol_v2_0.md` (`4b59bed6...`), `GAP_5_FINAL_EXPERIMENT_REPORT.md` (`e3c08e1c...`), `GAP_5_MANUSCRIPT_DRAFT_v0_1.md` (`c12e9af0...`), `GAP_5_MANUSCRIPT_DRAFT_v0_2.md` (`7fb48047...`), and `docs/references/bibliography.bib` (`67b7a17d...`). | **PASS** |
| **6** | **Git Safety & Clean Boundary** | Zero Git staging, commits, pushes, rebases, or history mutations; `0` tracked modifications; all pre-existing working-tree files preserved untouched. | **PASS** |

---

## 2. Verified Phase 6 Deliverable SHA-256 Registry

| File (`phase6_aggregate_visuals/`) | Size | Verified `SHA-256` |
|---|---:|---|
| `GAP_5_TABLES_v0_1.md` | `22,353 B` | `6df90ab31a8d4147c6e28467ecf6163d82f21c9b843f27b66e6305b1e65f4df6` |
| `GAP_5_FIGURE_CATALOG_v0_1.md` | `5,001 B` | `3ab9d83c90688da97334f655f87b9d302899373e7eb5dcde80be7a7f24386ee5` |
| `GAP_5_VISUAL_INTEGRATION_PROPOSAL_v0_1.md` | `4,833 B` | `6ebd948badedca71f1e8a67e333cbf131f1023dbcc12e6be1a9bddb183ac29a0` |
| `generate_gap5_aggregate_figures.py` | `18,177 B` | `c827544aa3d676b60999287ec87ab8346d5eaf3a5f10e7c009ef377e4d9a4138` |
| `fig1_e6_closed_loop_architecture.pdf` | `32,714 B` | `5dbf8f2ae7a1f65e373717e1e4e11e5bcc276feb47d702e25708905f0e9b2a5b` |
| `fig1_e6_closed_loop_architecture.png` | `265,922 B` | `a21cd534a68a5b5bd535d7ded23307331affd46f6adc8ba342bdfc6128a77cac` |
| `fig2_edge_split_designs.pdf` | `27,199 B` | `6ab29110d3cdb8cae21f7314890468d494bf04c7d7474113526b73336500b3f3` |
| `fig2_edge_split_designs.png` | `252,991 B` | `c97fc079fb28909b71ffddf7b1780e0c5d0fc1b6d381277bc39f1c249763cb41` |
| `fig3_holm_forest_plot.pdf` | `33,477 B` | `2fb0757cfabe149d094ebac5e3e3213c49f1dba109580e4ca1524a84982423fb` |
| `fig3_holm_forest_plot.png` | `498,244 B` | `5e2de4606df4bc261ffa4db8e32d4042b8d78352283a7f9099c16ee3b64b06f4` |
| `fig5_minaware_falsification.pdf` | `29,033 B` | `0943d20d6a8ffe494f81e8c021a77119350dff164f19aab544ba39845ef63dba` |
| `fig5_minaware_falsification.png` | `224,326 B` | `f0ed7ab1436b812d67b8cf873b827ebb5e60043cbd6b4e5478026ccaaaffc9e3` |
| `fig7_edge_protocol_shortcut.pdf` | `28,763 B` | `bd895ef534eca6615ee32a4d8b673e384370ca20855fd205c610522a65f6bf4b` |
| `fig7_edge_protocol_shortcut.png` | `225,789 B` | `bc45c886b02a6deb023130cb3fda3c872969f31e2707931db8fa79e4632855f2` |
