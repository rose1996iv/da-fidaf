# DA-FIDAF — Complete Repository Documentation & Source Availability Audit

- **Repository:** `rose1996iv/da-fidaf` (`branch: main`)
- **Audited Base Commit (`HEAD`):** `76ff3cf3da24473958e7dc670a9f8232173cceae`
- **Audit Scope:** All `245` tracked documentation, bibliography, manuscript, manifest, and configuration files (out of `319` total tracked repository files)
- **Companion Evidence Index:** [COMPLETE_DOCUMENTATION_SOURCE_INTEGRITY_EVIDENCE_INDEX.md](COMPLETE_DOCUMENTATION_SOURCE_INTEGRITY_EVIDENCE_INDEX.md)
- **Publication / Git State:** Unstaged, uncommitted, unpushed; no restricted Gate 2 raw JSON or per-seed/per-round outputs were accessed.

---

## 1. Scope Enumeration & Exclusions

| Category | Count | Disposition | Rationale |
| --- | ---: | --- | --- |
| Markdown (`.md`) | `227` | **In Scope** | Root docs, `docs/`, GAP-1–GAP-5 archives, Phase 1–15 reports, `.github/` Markdown templates |
| YAML / YML (`.yaml`, `.yml`) | `8` | **In Scope** | `mkdocs.yml`, `configs/paths.example.yaml`, `configs/experiments/*.yaml` |
| BibTeX (`.bib`) | `3` | **In Scope** | `docs/references/bibliography.bib`, `bibliography_GAP5_v0_2.bib`, `phase13_manuscript_v0_5/references.bib` |
| JSON Metadata (`.json`) | `3` | **In Scope** | `manifests/*.json` dataset provenance manifests |
| LaTeX (`.tex`) | `1` | **In Scope** | `docs/research/DA-FIDAF/GAP-5/paper_drafting/phase13_manuscript_v0_5/main.tex` |
| Citation / Config / Requirements (`.cff`, `.toml`, `.txt`) | `3` | **In Scope** | `CITATION.cff`, `pyproject.toml`, `requirements-docs.txt` |
| **Total In-Scope Tracked Files** | **`245`** | **Audited** | Full programmatic + targeted manual verification |
| Python source & tests (`src/`, `tests/`, root `.py`) | `45` | Excluded | Executable code, not documentation |
| Binary visuals & compiled PDFs (`.png`, `.pdf`) | `16` | Excluded | Rendered outputs verified by existence/path checks |
| Tooling dotfiles & lockfiles (`.lock`, `.gitignore`, etc.) | `7` | Excluded | VCS/environment tooling |
| GitHub Actions CI & issue-form YAML (`.github/*.yml`) | `6` | Excluded | CI workflow definitions (validated separately by GitHub Actions) |
| **Total Tracked Repository Files** | **`319`** | — | Exact match to `git ls-files` at `76ff3cf3...` (`+1` vs. prior `318` at `8537788` due to added `docs/repository/DOCUMENTATION_REMEDIATION_REPORT.md`) |

### 1.1 Scope Reconciliation Against Prior Audit (`252` at `8537788` vs. `245` at `76ff3cf3`)

| Delta Type | Count | Exact Tracked File(s) | Explanation |
| --- | ---: | --- | --- |
| Prior audit in-scope baseline (`8537788`) | `252` | `226` `.md`, `8` `.yaml`, `7` `.yml`, `3` `.bib`, `3` `.json`, `2` `.toml`, `1` `.cff`, `1` `.tex`, `1` `.txt` | Included CI workflows, issue-form YAMLs, and root lint/hook configs |
| Added tracked documentation (`76ff3cf3`) | `+1` | `docs/repository/DOCUMENTATION_REMEDIATION_REPORT.md` | Published in commit `76ff3cf3`; included in latest `245` scope |
| Excluded tooling/CI configs in latest scope | `-8` | `.gitleaks.toml`, `.pre-commit-config.yaml`, `.github/ISSUE_TEMPLATE/{bug_report,feature_request,research_question}.yml`, `.github/workflows/{ci-tests-and-lint,docs-build,secret-scan}.yml` | Operational CI/hook/scanner configs rather than repository documentation (`0` documentation files accidentally omitted) |
| **Latest audit in-scope total (`76ff3cf3`)** | **`245`** | `227` `.md`, `7` `.yaml`, `1` `.yml`, `3` `.bib`, `3` `.json`, `1` `.toml`, `1` `.cff`, `1` `.tex`, `1` `.txt` | **Exact reconciliation (`252 + 1 - 8 = 245`)** |

---

## 2. Internal Reference Integrity

| Reference Category | Checked | Valid (Pre-Fix) | Issues Found | Fixed | Remaining |
| --- | ---: | ---: | ---: | ---: | ---: |
| Relative Markdown links & images (case-sensitive filesystem check) | `766` | `766` | `0` | `0` | `0` |
| Hardcoded local `file:///I:/...` links (`BROKEN_PATH` for external readers) | `21` | `0` | `21` (`19` in-repo + `2` external local) | `21` | `0` |
| MkDocs `nav:` entries (`mkdocs.yml`) | `136` | `136` | `0` (`0` missing, `0` untracked, `0` dup) | `0` | `0` |
| LaTeX `main.tex` `\cite{...}` vs. `v0.5/references.bib` | `32` | `32` | `0` (`0` missing, `0` unused) | `0` | `0` |
| Tracked YAML & JSON syntax validation | `11` | `11` | `0` | `0` | `0` |

**Key Internal Remediation:** All `21` hardcoded `file:///I:/...` hyperlinks across `6` tracked Markdown files were resolved: `18` converted to exact relative in-docs Markdown paths, `1` root `README.md` reference converted to backticked `README.md` (avoiding out-of-`docs/` MkDocs warnings), and `2` external workstation file URIs converted to backticked `<EXTERNAL_RUNS_ROOT>` / `<EXTERNAL_DATA_ROOT>` provenance labels. Post-remediation, `0` broken relative links and `0` `file:///` links remain across all `245` tracked documentation files.

---

## 3. External Source & Citation Verification

All `13` unique external URLs (deduplicated from `16` raw strings including BibTeX trailing braces) and all `34` unique DOIs (deduplicated case-insensitively from `39` raw strings) were verified programmatically against live HTTP endpoints, Crossref API (`api.crossref.org/works/`), and `doi.org/api/handles/`.

### 3.1 External URLs (`13` Unique)

| Status | Count | Details |
| --- | ---: | --- |
| `VERIFIED` | `10` | HTTP `200 OK` on exact URL (`api.crossref.org`, `api.github.com`, `github.com/rose1996iv/da-fidaf`, `arxiv.org/abs/1811.11682`, `icdcs2027.icdcs.org`, `ieee-dataport.org` Edge-IIoTset, `research.unsw.edu.au` ToN-IoT, `jstor.org/stable/4615733`, `usenix.org` Arp presentation & PDF) |
| `REDIRECTED_VERIFIED` | `2` | Clean `200 OK` redirects (`arxiv.org/pdf/2004.07780.pdf` -> `.../2004.07780`; `github.com/rose1996iv/da-fidaf.git` -> `.../da-fidaf`) |
| `EXTERNAL_UNAVAILABLE` | `1` | `https://www.unb.ca/cic/datasets/iotdataset-2023.html` failed TLS certificate chain verification (`SSL: CERTIFICATE_VERIFY_FAILED`) on the remote UNB host — host-side TLS issue, not `NOT_FOUND`. |
| `NOT_FOUND` | `0` | None |

### 3.2 DOIs (`34` Unique)

| Status | Count | Details |
| --- | ---: | --- |
| `ACCESSIBLE_METADATA_ONLY` | `32` | Resolved cleanly via Crossref API with verified titles and publication years matching the repository bibliography. |
| `VERIFIED` | `1` | `10.5445/IR/1000139897` resolved via `doi.org/api/handles/` to `https://publikationen.bibliothek.kit.edu/1000139897`. |
| `NOT_FOUND` | `1` | `10.2307/4615733` (Holm 1979) returned `404` from Crossref and `doi.org` (JSTOR never minted a DOI for `4615733`). **Already excluded from `v0.5/references.bib`**, which uses the verified JSTOR URL `https://www.jstor.org/stable/4615733` (`200 OK`); the unminted string appears only in historical Phase 2/v0.2 citation audit records documenting why it was removed. |

---

## 4. Methodology Source Inventory Audit (`ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md`)

- **Unresolved Primary Sources (`3` `NOT LOCATED (MISSING)` entries):**
  1. Original Approved PhD Research Proposal / Synopsis (`.pdf` / `.docx` / `.tex`)
  2. Original Architecture Diagram / Mathematical Formulation Document
  3. Original Approved Experimental Design Specification (Pre-Phase 1)
- **Git History Investigation:** Full repository history search (`git log --all --diff-filter=D` and `--diff-filter=R`) returned **`0` deleted files** and **`0` renamed files**, confirming these three artifacts were never committed to or removed from this Git repository.
- **Provenance Preservation & Qualification:** All `3` unresolved entries remain explicitly marked `NOT LOCATED (MISSING)` with `INSUFFICIENT SOURCE EVIDENCE` preserved intact. Absence from this repository, its Git history, and the scanned local workspace does **not** imply that these primary proposal/design documents never existed externally (e.g., in institutional or supervisor archives outside this repository). Only the `3` broken `file:///I:/...` links in Section 2 (lines 25–27) were remediated to portable in-repo/provenance references.

---

## 5. Privacy, Consistency & Severity-Ranked Findings

**Finding Count Summary:** `1` resolved category (`SI-01`: `21` broken `file:///` links fixed across `6` files) and **`4` unresolved categories** comprising **`8` cataloged unresolved entries** (`7` discrete item-level findings across `SI-02`, `SI-03`, and `SI-04`, plus `1` aggregate archived-provenance category `SI-05`).

| ID | Severity | Category | Count | Location | Status | Summary |
| --- | --- | --- | ---: | --- | --- | --- |
| **SI-01** | **HIGH** | Broken Internal / Local `file:///` Links | `21` items | `6` tracked `.md` files (see Evidence Index) | **FIXED** | Converted `19` in-repo `file:///I:/Projects/da-fidaf/...` links to portable relative/root references and `2` external local `file:///` links to backticked `<EXTERNAL_*_ROOT>` provenance strings. |
| **SI-02** | **MEDIUM** | Unresolved Primary Methodology Sources | `3` items | `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` L13–L15 | **OPEN (Preserved)** | `3` pre-Phase-1 proposal/architecture/design documents remain `NOT LOCATED (MISSING)` in this repo and Git history (`0` deleted/renamed commits); does not imply non-existence outside this repo. |
| **SI-03** | **LOW** | Frozen Protocol Workstation Path | `3` items | `docs/research/DA-FIDAF/GAP-5/EXP_GAP_5_Protocol_{v1_0_DRAFT,v1_1_CANDIDATE,v2_0}.md` (L20, L367, L367) | **DEFERRED (Frozen)** | `3` occurrences of a `C:\Users\...` path in frozen protocol documents; intentionally untouched to preserve SHA-256 immutability. |
| **SI-04** | **LOW** | External Host TLS Failure | `1` item | `manifests/dataset_inventory.json` L19 (`www.unb.ca/.../iotdataset-2023.html`) | **OPEN (External)** | Official UNB CICIoT2023 URL returns `SSL: CERTIFICATE_VERIFY_FAILED`; canonical URL preserved pending remote TLS repair. |
| **SI-05** | **INFO** | Historical Non-Clickable Local Paths | `1` category | Archived Phase 1–3 audit reports (`I:\Projects\...`, `I:\IoT\...` in prose/code) | **OPEN (Preserved)** | Non-link historical provenance mentions across archived Phase 1–3 reports; `0` personal emails anywhere in tracked docs. |

**Consistency Verification:** Zero personal emails (`0` hits), zero invalid YAML/JSON files, zero false production/hardware-in-the-loop validation claims, `E5` cross-dataset transfer remains `HOLD` everywhere, and `59/59` unit tests pass (`README.md` synchronized; only `2` historical Stage 7 snapshot reports retain their contemporaneous `57 passed` record).

---

## 6. Frozen Protocol Integrity & Limitations

- **Frozen GAP-5 Protocol SHA-256 Checksums (Unchanged):**
  - `EXP_GAP_5_Protocol_v1_0_DRAFT.md`: `1216b2a539e3d1546f06e93d4f2e9b18af829f8bd19c42f4981b90b51ec32e4d`
  - `EXP_GAP_5_Protocol_v1_1_CANDIDATE.md`: `f3b80ad2ab5851218aa6aae2c4ae655178067884bb457a0c80c863f8acb14c94`
  - `EXP_GAP_5_Protocol_v2_0.md`: `4b59bed66e56b36b7342980cfcfc0ebc26a14ced662a902683b0408c4e870eed`
- **External Verification Limitations:** Publisher paywalls prevent automated full-text PDF verification for IEEE/Springer/Elsevier/Nature DOIs (`32` classified as `ACCESSIBLE_METADATA_ONLY` via Crossref API, complementing prior Phase 15 full-text/content verification). The UNB CICIoT2023 page could not be verified over strict TLS due to a remote certificate-chain error.
