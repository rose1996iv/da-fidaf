# Phase 15 (Continuation) — Full-Text PDF Content-Level Search Report

- **Scope:** Full-text, metadata, and first-page content-level search across the entire local PDF literature collection (recursive) to determine whether any of the `3` remaining metadata-only references (`engelen2021troubleshooting`, `yang2026falcon`, `carillo2026federated`) exist under alternate or coded filenames.
- **Companion Report:** [`GAP_5_PHASE15_LOCAL_FIRST_REFERENCE_MATRIX.md`](GAP_5_PHASE15_LOCAL_FIRST_REFERENCE_MATRIX.md) (which already established `geirhos2020shortcut` and `arp2022dos` as `VERIFIED FROM EXTERNAL FULL TEXT`).
- **Active Manuscript Audited (Read-Only):** [`../phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.md`](../phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.md), [`../phase13_manuscript_v0_5/main.tex`](../phase13_manuscript_v0_5/main.tex), and [`../phase13_manuscript_v0_5/references.bib`](../phase13_manuscript_v0_5/references.bib).

---

## 1. PDF Content Extraction Coverage

| Metric | Count | Details |
|---|---:|---|
| **PDFs Discovered (Recursive)** | **`93`** | All PDF files in the local PDF collection (no subdirectories missed). |
| **Successfully Extracted (`pypdf`)** | **`93` (`100.0%`)** | Full text, first page, and PDF metadata dictionary extracted for every file. |
| **Low-Text / Scanned Requiring OCR** | **`0`** | Every PDF exceeded `100` extracted characters; OCR not required. |
| **Unreadable / Corrupted / Not Searchable** | **`0`** | Zero extraction errors across all `93` PDFs. |

---

## 2. Content-Level Search Results for the Three Target References

| Target Key | Exact / Possible PDF Matches (First Page or Metadata) | Body-Only Secondary Mentions | Distinction & Evidence | v0.5 Citation Locations (`main.tex` / `.md`) | Final Decision |
|---|---|---|---|---|---|
| **`engelen2021troubleshooting`**<br>*(DOI `10.1109/SPW53761.2021.00009`)* | **`0`** | **`1` true secondary citation** (`Fed-CLIDS ...pdf`, p. 7 & Ref. [26] p. 10) + `1` unrelated co-author hit (`FL-IDS ...pdf`, p. 11 Ref. [18] — Preuveneers et al. 2020) | `Fed-CLIDS ...pdf` (p. 7) cites Engelen et al. [26] as conducting *"a thorough analysis of the original [CICIDS2017] dataset and the CICFlowMeter feature extractor"*. This is a **secondary citation only**, not the full text of Engelen et al. (2021). | `main.tex`: L36 (§I), L61 (§II), L299 (§VI-A); `.md`: L17, L40, L201. | **Not found in the inspected collection** / **Bibliographic metadata verified only** → **`AUTHOR CONFIRMATION REQUIRED`** (verify full text via IEEE Xplore). |
| **`yang2026falcon`**<br>*(DOI `10.1109/TCE.2026.3690484`)* | **`0`** | **`0`** | Zero occurrences of DOI, title phrases, or author names anywhere across all `93` PDFs. | `main.tex`: L59 (§II); `.md`: L38 (§II). Claim already narrowed in `v0.5` to match publisher scope. | **Not found in the inspected collection** / **Bibliographic metadata verified only** → **`AUTHOR CONFIRMATION REQUIRED`** (verify full text via IEEE Xplore). |
| **`carillo2026federated`**<br>*(DOI `10.1109/TNSM.2026.3675031`)* | **`0`** | **`0` true mentions** (`1` unrelated co-author hit in `FedTrident ...pdf`, p. 14 Ref. [10] — Bovenzi et al. 2022) | Zero occurrences of Carillo et al. (2026) DOI, title, or citation anywhere across all `93` PDFs. | `main.tex`: L59 (§II); `.md`: L38 (§II). | **Not found in the inspected collection** / **Bibliographic metadata verified only** → **`AUTHOR CONFIRMATION REQUIRED`** (verify full text via IEEE Xplore). |

---

## 3. Limitations & Remaining Author Confirmation Requirements

- **Limitations:** Full-text verification was strictly limited to the `93` local PDFs in the local PDF collection. All three remaining target references are IEEE Xplore subscription publications (`IEEE SPW 2021`, `IEEE TCE 2026`, `IEEE TNSM 2026`) without an accessible local or open-access full-text PDF.
- **Citation Adequacy:** All three `references.bib` entries match official Crossref/IEEE metadata, and the `v0.5` manuscript claims at the exact lines listed above are high-level and conservative (no fabricated numbers or unsupported algorithmic comparisons).
- **Remaining Author Action:** Prior to HotCRP submission, the authors should confirm full-text reads of `engelen2021troubleshooting`, `yang2026falcon`, and `carillo2026federated` via institutional IEEE Xplore access (or remove/replace any citation they cannot verify in full text). No further verification is needed for `geirhos2020shortcut` or `arp2022dos` (already externally full-text verified).
