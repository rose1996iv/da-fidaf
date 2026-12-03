# GAP-5 v0.5 — Final Citation Integrity, Scientific Accuracy & Submission Readiness Audit

## 1. Executive Decision

**Overall Outcome:** **`CONDITIONALLY SUBMISSION-READY`**

The v0.5 IEEE ICDCS 2027 (Track 5) manuscript (`GAP_5_MANUSCRIPT_v0_5_ICDCS.md`, `main.tex`, `references.bib`, and compiled 8-page `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf`) is **technically, statistically, methodologically, and visually complete** with zero critical scientific, double-blind, or formatting blockers. It is rated **`CONDITIONALLY SUBMISSION-READY`** (rather than unconditionally `SUBMISSION-READY`) strictly because two transparent author confirmations remain prior to HotCRP upload:
1. Final confirmation of transparent non-retention wording for historical **ChatGPT (OpenAI)** and **Codex (OpenAI)** version identifiers (**Google** model confirmed via screenshot as `Gemini 4 Neon (Medium; as displayed in the author's model selector)`); and
2. Institutional IEEE Xplore full-text confirmation by the authors for the `3` metadata-only IEEE references (`engelen2021troubleshooting`, `yang2026falcon`, `carillo2026federated`), whose manuscript claims have been narrowed strictly to match verified bibliographic scope.

---

## 2. Exact Files Inspected

- `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase15_reference_verification/GAP_5_PHASE15_LOCAL_FIRST_REFERENCE_MATRIX.md`
- `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase15_reference_verification/GAP_5_PHASE15_CONTENT_LEVEL_SEARCH_REPORT.md`
- `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.md`
- `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/main.tex`
- `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/references.bib`
- `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf`
- Retained Phase 9, Phase 10, Phase 11, and Phase 14 audit records; frozen `EXP_GAP_5_Protocol_v2_0.md` and `GAP_5_FINAL_EXPERIMENT_REPORT.md` (read-only).

---

## 3. Citation-Claim Audit for the Three Metadata-Only References

*(Note: `geirhos2020shortcut` and `arp2022dos` retain their established `VERIFIED FROM EXTERNAL FULL TEXT` status from Phase 15; `93/93` local PDFs in the local PDF collection were already content-searched in Phase 15 with `0/3` standalone PDF matches.)*

| Citation Key & DOI | Pre-Edit Occurrence(s) | Audit Classification | Editorial Action Taken in `v0.5` | Post-Edit Status |
|---|---|---|---|---|
| **`engelen2021troubleshooting`**<br>`10.1109/SPW53761.2021.00009` | §I (`main.tex` L36), §II (L61), §VI-A (L299) | §I and §VI-A attributed federated preprocessing/protocol shortcuts where `geirhos2020shortcut` + `arp2022dos` (full-text verified) carry the claim directly; §II IDS dataset-troubleshooting scope is **supported by verified metadata**. | Removed over-broad placements in §I and §VI-A (retaining the two full-text-verified sources); retained strictly in §II with narrowed wording (*"IDS dataset-troubleshooting concerns"*). | Retained in §II (`Metadata verified only`; author full-text check recommended). |
| **`yang2026falcon`**<br>`10.1109/TCE.2026.3690484` | §II (`main.tex` L59, `.md` L38) | Prior phrase *"under concept drift"* was not explicit in the verified title (*Falcon: Federated Incremental Learning Framework for Intrusion Detection in Heterogeneous Consumer-Centric Internet of Things*). | Narrowed to *"targets federated incremental intrusion detection in heterogeneous consumer-centric IoT"* — 100% aligned with verified bibliographic metadata. | Retained in §II (`Metadata verified only`; author full-text check recommended). |
| **`carillo2026federated`**<br>`10.1109/TNSM.2026.3675031` | §II (`main.tex` L59, `.md` L38) | Prior phrase *"class-incremental"* was more specific than the verified title (*A Federated and Incremental Network Intrusion Detection System for IoT Emerging Threats*). | Narrowed to *"examine federated incremental network intrusion detection for emerging IoT threats"* — 100% aligned with verified bibliographic metadata. | Retained in §II (`Metadata verified only`; author full-text check recommended). |

---

## 4. Exact Changes Made to `v0.5` (`GAP_5_MANUSCRIPT_v0_5_ICDCS.md` & `main.tex`)

1. **Citation-Claim Narrowing (§I, §II, §VI-A):**
   - §I: Removed `engelen2021troubleshooting` from the federated shortcut/leakage sentence, retaining full-text-verified `geirhos2020shortcut` and `arp2022dos`.
   - §II: Narrowed `yang2026falcon` and `carillo2026federated` to match verified titles verbatim; updated `engelen2021troubleshooting` clause to *"shortcut-learning, ML-security evaluation, and IDS dataset-troubleshooting concerns"*.
   - §VI-A: Anchored the `Edge-IIoTset` protocol-shortcut sentence on full-text-verified `geirhos2020shortcut` and `arp2022dos`.
2. **Algorithm 1 Float Separation (`main.tex`):** Replaced `\begin{figure}[!t]` around Algorithm 1 with a dedicated `float` environment (`\newfloat{protocol}{t}{lop}\floatname{protocol}{Algorithm}`), restoring clean sequential `Algorithm 1` + `Fig. 1–4` numbering in the compiled PDF.
3. **First-Use Acronym Ordering (`main.tex` & `.md`):** Expanded `Exponential Moving Average (EMA)` in §III-D item 4 heading and added `SD = standard deviation` to Table II's footnote.

*Zero changes were made to `references.bib`, `v0.1`–`v0.4`, empirical numbers, statistical results, or frozen protocols.*

---

## 5. Scientific Consistency & Experimental Integrity Confirmation

- **Experimental Context Preserved Verbatim:** `380` disjoint confirmatory runs (`320` CICIoT2023 closed-loop trajectories + `60` Edge-IIoTset static runs + `30` reusable shared CICIoT2023 $M_0$ checkpoints), `20` primary Holm tests (`H1`–`H8`, $n=10$, $df=9$), and four-tier outcome distribution (`3` favorable, `7` adverse, `1` exploratory raw-only adverse, `9` NS) remain byte-faithful to `GAP_5_FINAL_EXPERIMENT_REPORT.md`.
- **Methodology Consistency Verified:** Active candidate cohort $|C_t| \ge 3$, first-attributed-round persistent EMA, $g_{t,k} = 6.0$ non-finite guard, `PSI` `n_bins = 5`, `Page-Hinkley` $\lambda = 0.10$, `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)`, primary `Forgetting` Eq. 6, and primary `F1@0.50` (`R5–R10` mean) all match frozen Protocol v2.0.
- **No Overclaiming:** Exploratory `TrimmedMean(0.20)` (`0.7996`) near-parity, `Non-DP` scope, simulated `K = 10` desktop-GPU execution, two-dataset boundary, and institutional/IP restriction on external runners (§VII) are all accurately bounded.

---

## 6. Bibliography, Double-Blind & AI Disclosure Validation

- **Bibliography (`references.bib`):** `32` entries, `0` duplicate keys, `0` duplicate DOIs, `0` missing keys, `0` unused entries, `100%` MD-vs-LaTeX citation parity.
- **Double-Blind:** Direct `pypdf` inspection of `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf` confirmed `Author='Anonymous'`, `Creator=''`, `Producer=''`, and **`0`** occurrences of `DA-FIDAF`, `GAP-5`, `EXP-GAP-5`, `E6`, `7B`, `ARM`, `T3`, `B-PA-1`, or identifying handles across all `8` pages (including all `5` embedded vector figures).
- **AI Disclosure:** Accurately names author-confirmed **ChatGPT (OpenAI)**, **Codex (OpenAI)**, and **Gemini 4 Neon (Medium; as displayed in the author's model selector)** (Google), separates AI editing/documentation support from scientific decisions/execution/responsibility, and transparently notes that exact historical ChatGPT/Codex version identifiers were not retained in available project records.

---

## 7. LaTeX Compilation & Direct PDF Inspection Results

- **Toolchain:** MiKTeX `pdflatex` + `bibtex` (`IEEEtran.cls` conference template, US Letter, 10-pt, unmodified margins) — `PDFLATEX1=0`, `BIBTEX=0`, `PDFLATEX2=0`, `PDFLATEX3=0`.
- **Warnings:** `0` LaTeX errors, `0` BibTeX warnings, `0` undefined citations/references, `0` overfull equations/tables (`1` benign `6.38pt` line break in §IV-A).
- **Direct `pypdf` Inspection:** **`8` pages TOTAL** (`535,961 B`, strictly within the `11`-page ICDCS 2027 ceiling), sequential `Algorithm 1`, `Fig. 1–4`, `TABLE I–III`, `REFERENCES` (p. 7–8), `USE OF AI DISCLOSURE` (p. 7), `UNRESOLVED_QMARK_CITES = 0`, `FORBIDDEN_IN_PDF_TEXT = []`.

---

## 8. Final 12-Category Readiness Evaluation

| Category | Decision | Basis |
|---|---|---|
| Research problem and contribution | **PASS** | Track 5 distributed-systems framing aligned with actual empirical audit. |
| Scientific accuracy | **PASS** | Balanced `3/7/1/9` reporting; cautious exploratory `TrimmedMean` framing. |
| Citation integrity | **PASS** | `29/32` verified (local/official/external full-text); `3` metadata-only claims narrowed strictly to verified titles (author full-text check noted). |
| Methodology consistency | **PASS** | All GAP-5 authoritative parameters and equations verified verbatim. |
| Experimental result integrity | **PASS** | `20/20` Holm rows + `8/8` Table III rows match final report verbatim. |
| Bibliography integrity | **PASS** | `32/32` entries clean; `0` duplicates, `0` missing, `0` unused. |
| Reproducibility transparency | **PASS** | Four-tier §VII statement honestly separates public protocols/aggregates from IP-restricted runners. |
| Double-blind compliance | **PASS** | Zero identifying strings in text, figures, or PDF metadata. |
| AI disclosure | **AUTHOR CONFIRMATION** | Confirmed tools named & scoped; exact model version identifiers unavailable in retained records. |
| IEEEtran formatting | **PASS** | Unmodified `IEEEtran` US Letter 10-pt; clean `Algorithm 1` + `Fig. 1–4` + `TABLE I–III`. |
| Page limit | **PASS** | **`8` pages TOTAL** (`<= 11`-page ICDCS 2027 maximum including references & AI disclosure). |
| Final PDF build | **PASS** | Clean build (`0` errors, `0` BibTeX warnings) verified directly via `pypdf`. |

---

## 9. Remaining Author Confirmations & Final Paths

1. **AI Model Version Metadata:** Google model is confirmed via screenshot as `Gemini 4 Neon (Medium; as displayed in the author's model selector)`. For **ChatGPT (OpenAI)** and **Codex (OpenAI)**, exact historical version identifiers were not retained in project records; authors may optionally insert them if present in personal logs, or ratify the current transparent disclosure.
2. **Optional Full-Text Confirmation (`3` IEEE Papers):** Confirm full-text reads via institutional IEEE Xplore access for `engelen2021troubleshooting`, `yang2026falcon`, and `carillo2026federated`.
3. **Final Artifact Paths:**
   - `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.md`
   - `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/main.tex`
   - `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/references.bib`
   - `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf`
   - `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/GAP_5_V0_5_FINAL_SUBMISSION_READINESS_AUDIT.md`
