# DA-FIDAF GAP-5 — Manuscript v0.5 (IEEE ICDCS 2027) Changelog

- **Source Baseline:** `../phase11_manuscript_v0_4/` (preserved byte-for-byte untouched)
- **New Version:** `phase13_manuscript_v0_5/` (`GAP_5_MANUSCRIPT_v0_5_ICDCS.md`, `main.tex`, `references.bib`, `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf`, `figures/generate_v0_5_icdcs_figures.py`, and `5` regenerated clean-label vector PDFs)
- **Compiled IEEE PDF:** **`8` pages TOTAL** (`535,851 B`, unmodified `IEEEtran` US Letter 10-pt template, `0` LaTeX errors, `0` BibTeX warnings, `234`-word abstract)

---

## Resolution of All Phase 12A Review Items (`C-1`, `C-2`, `M-1`–`M-4`, `m-1`–`m-3`)

| Phase 12A ID | Severity | Resolution Applied in `v0.5` |
|---|---|---|
| **C-1** | Critical | Regenerated all `5` vector PDF figures (`figures/fig1_closed_loop_architecture.pdf` through `fig5_edge_protocol_shortcut.pdf`) from approved aggregate values in `GAP_5_FINAL_EXPERIMENT_REPORT.md` (`20/20` programmatic parity verified). Removed all internal/identifying strings (`DA-FIDAF`, `GAP-5`, `E6`, `7B`, `ARM`, `T3`, `Gate`), updated family labels to `H1–H8`, and scrubbed PDF metadata (`Creator`, `Producer`, `Author`). Original Phase 6 figures remain untouched. |
| **C-2** | Critical | Replaced unresolved AI-disclosure placeholder with author-confirmed tools: **ChatGPT (OpenAI)**, **Codex (OpenAI)**, and **Gemini Neon (Google)**. Explicitly noted that exact model version identifiers could not be reliably established from retained records (flagged for final author confirmation) and clearly separated AI editing/documentation support from scientific decisions, experimental execution, and author responsibility. |
| **M-1** | Major | Expanded `NS` (non-significant), `CI` (confidence interval), `BEWR` (Benign Effective Weight Retention), `ECE` (Expected Calibration Error), `BCE` (binary cross-entropy), `BFQR` (Benign False-Quarantine Rate), `MAR` (Malicious Weight Acceptance Rate), and `SD` (standard deviation) on first use. Eliminated all stray `C1 v3` and `Binary-C2` shorthand (`role-isolated drift-aware attribution`, `Binary-Tier`). |
| **M-2** | Major | Restored exact primary Forgetting formula $\Delta_{\text{forget}} = \mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$ (Eq. 6) and exact primary CICIoT2023 utility definition (mean pre-adaptation `F1@0.50` across active rounds `R5–R10`) in §IV-B. |
| **M-3** | Major | Added compact single-column **Algorithm 1** (`Fig. 2` / ruled protocol box in §III) reflecting strictly the implemented 6-phase synchronous protocol and explicitly tagging evaluation-only steps (Phase 1, Post-R10) vs. algorithmic protocol actions (Phases 2–6). |
| **M-4** | Major | Narrowed §II description of `yang2026falcon` to strictly match verified publisher record; documented all `5` non-local references (`yang2026falcon`, `carillo2026federated`, `geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting`) honestly as `AUTHOR VERIFICATION REQUIRED` (full-text PDFs not inspected locally). |
| **m-1** | Minor | Eliminated `3/4` overfull `\hbox` warnings (including all overfull equations and tables; `1` benign `6.38pt` bullet line break remains without layout damage). |
| **m-2** | Minor | Renamed Holm family labels `F1–F8` → **`H1–H8`** across Abstract, §I, §IV-B, Table II, §V-B, §VI-B, and Figs. 3–5 to eliminate collision with `F1@0.50`. |
| **m-3** | Minor | Restored the secondary `F1@tau_val` column to **Table III** using exact approved values from `v0.3` Tables 5–6 to align directly with §VI-B dispersion discussion. |
