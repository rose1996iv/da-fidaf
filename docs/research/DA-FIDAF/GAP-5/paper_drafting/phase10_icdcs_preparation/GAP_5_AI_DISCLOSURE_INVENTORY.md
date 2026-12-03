# DA-FIDAF GAP-5 — Use of AI Disclosure Inventory (IEEE ICDCS 2027)

- **Policy Authority:** IEEE ICDCS 2027 Call for Research Papers — mandatory **Use of AI Disclosure** within the 11-page submission limit, specifying **tool**, **purpose**, **extent of contribution**, and **human verification/validation performed**.
- **Integrity Rule:** This inventory records **only** AI-assisted activities verifiably evidenced in the DA-FIDAF GAP-5 repository history and documented workflow phases. Any external tool/model name or manual validation step not directly logged in the repository is flagged **[RESEARCHER CONFIRMATION REQUIRED]** so nothing is fabricated.

---

## 1. Verified AI-Assisted Activities Inventory

| Workflow Stage | Verified Activity | AI Tool(s) / System(s) | Extent of AI Contribution | Human / Automated Verification Performed |
|---|---|---|---|---|
| **Protocol Drafting & Pre-Registration Reviews** | Structuring protocol documents (`EXP_GAP_5_Protocol_v1_0_DRAFT.md` → `v2_0.md`), pre-execution checklist verification, and consistency auditing. | AI coding/research assistants *(Antigravity / Gemini; Codex — [RESEARCHER CONFIRMATION REQUIRED: confirm exact versions/models])* | Assisted in drafting structured protocol text, checking cross-stage consistency, and running deterministic preflight/audit scripts. | Researcher ratified all consolidated design decisions (`D1`–`D6`), froze `EXP_GAP_5_Protocol_v2_0.md`, and verified `21/21` immutable anchors. |
| **Experiment Execution & Statistical Analysis Scripts** | Assisting with execution-harness development, unit tests (`13/13` passing), and automated Holm-Bonferroni / Wilcoxon / SHA-256 verification scripts. | AI coding assistants *(Codex / Antigravity — [RESEARCHER CONFIRMATION REQUIRED: confirm exact roles])* | Assisted in writing and debugging test/audit scripts and aggregate plotting code (`generate_gap5_aggregate_figures.py`). **Zero fabricated data or synthetic results.** | All `380` confirmatory runs + `30` $M_0$ anchors executed on real `CICIoT2023` & `Edge-IIoTset` data; Gate 1 bit-exact determinism (`0.000e+00` diff); independent `7/7` Post-Confirmatory Audit (`457/457` `.sha256` sidecars, `20/20` independent Holm recomputations `<= 5.0e-7`). |
| **Literature Organization & Citation Verification** | Auditing local PDF metadata, Crossref/DOI lookup scripts, and citation-to-claim mapping (`GAP_5_REFERENCE_VERIFICATION_REPORT_v0_2.md`, `bibliography_GAP5_v0_2.bib`). | AI research assistant *(Antigravity / Gemini)* | Assisted in bibliographic metadata extraction, DOI verification via Crossref/JSTOR/USENIX, and BibTeX formatting. **Zero fabricated citations.** | `10` primary local PDFs verified directly against full-text PDFs with page numbers; `22` foundational/existing entries verified against official publisher/Crossref/JSTOR records (`32/32` verified; Holm 1979 DOI error caught and corrected). *[RESEARCHER CONFIRMATION REQUIRED: complete full-text read of 5 non-local comparators before submission.]* |
| **Aggregate Figure & Table Generation** | Writing `generate_gap5_aggregate_figures.py` and formatting aggregate Markdown tables (`phase6_aggregate_visuals/`). | AI coding assistant *(Antigravity / Gemini)* | Generated Matplotlib figure-rendering script and aggregate tables strictly from committed aggregate reports. | Automated `20/20` verbatim numerical parity check against `GAP_5_FINAL_EXPERIMENT_REPORT.md` + SHA-256 manifest + `dafidaf.repo_guard` (`PASS`). |
| **Manuscript Drafting, Structural Review & Pre-Submission Audits** | Drafting and iteratively revising `v0.1` → `v0.3`, structural/statistical/editorial reviews (`phase7`, `phase8`, `phase9`), and ICDCS preparation (`phase10`). | AI writing/review assistant *(Antigravity / Gemini; [RESEARCHER CONFIRMATION REQUIRED: list any additional ChatGPT/LLM sessions used])* | Assisted with prose drafting, structural organization, acronym/claim traceability matrices, and simulated pre-submission critique. | Researcher retains full responsibility for scientific claims; automated claim-traceability and statistical-consistency audits verified `20/20` endpoint parity and preserved all `7` adverse and `9` non-significant verdicts without cherry-picking. |

---

## 2. Draft "Use of AI Disclosure" Paragraph for IEEE ICDCS 2027 (`~115` Words)

*(Insert verbatim after researcher confirms bracketed tool names, within the 11-page limit)*:

> **Use of AI Disclosure.** Generative AI coding and writing assistants (*[confirm exact tool names, e.g., OpenAI Codex and Google Gemini/Antigravity]*) were used to support software-engineering tasks (unit tests, automated statistical verification, and Matplotlib figure generation), bibliographic metadata checks, structural manuscript editing, and pre-submission auditing. AI tools were **not** used to generate, alter, or fabricate experimental data, statistical results, or bibliographic references. All experimental runs were executed deterministically on public benchmark corpora; all `20` Holm-adjusted primary tests and `457` artifact checksums were independently recomputed and verified; all `32` references were verified against official publisher or PDF records; and the authors reviewed, validated, and take full responsibility for all code, analyses, and text in this manuscript.

---

## 3. Pre-Submission Researcher Sign-Off Items

Before submitting to IEEE ICDCS 2027, the researcher must manually confirm:
1. Exact names/versions of all AI tools used across the entire GAP-5 lifecycle (including any external ChatGPT/Codex sessions not logged in Git).
2. Confirmation that no undisclosed AI-generated text remains outside the disclosed scope.
3. Final human inspection of every equation, table, figure, and reference in the compiled `<= 11`-page IEEE PDF.
