# DA-FIDAF — Comprehensive Documentation Quality & Evidence Audit

> Historical snapshot at `8537788`. The [source integrity audit](COMPLETE_DOCUMENTATION_SOURCE_INTEGRITY_AUDIT.md) records the subsequent documentation review. File references and findings below describe the audited snapshot.

## 1. Executive Summary

A strictly read-only, evidence-based audit was conducted across all **`252` tracked documentation and configuration files** (out of **`318` total tracked files**) in `rose1996iv/da-fidaf` on branch `main` at commit `85377888e82914bcc44c5bbe8ce7d35589aa7444`.

**Overall Score:** **`4.1 / 5.0` (Strong — Professionally Credible with Targeted Maintenance & Privacy Follow-Ups)**

**Overall Readiness Status:** **STRONG ACADEMIC ARCHIVE — NOT YET FULLY POLISHED FOR UNATTENDED PUBLIC ONBOARDING** (`0` Blocker, `3` Major, `3` Minor, `2` Observation findings).

The repository demonstrates exceptional **academic and scientific rigor (`4.8/5`)** and **evidence provenance (`4.7/5`)**: all `20` primary Holm-Bonferroni tests (`3` favorable, `7` adverse, `1` exploratory, `9` NS), `380` disjoint confirmatory runs, frozen protocols (`EXP_GAP_5_Protocol_v2_0.md`), and `v0.5` ICDCS manuscript artifacts are transparently reconciled with zero broken relative Markdown links (`0`) and `59/59` passing unit tests. However, three **Major** documentation-level gaps prevent an unqualified 5/5 score: (1) a historical pre-commit readiness report exposes a personal workstation `.gitconfig` path and email address (`F-01`); (2) `mkdocs.yml` navigation omits all `GAP-1`–`GAP-5` research stages and the `v0.5` manuscript (`F-02`); and (3) three secondary docs (`docs/datasets/dataset_inventory.md`, `docs/PROJECT_STATUS.md`, `CODE_OF_CONDUCT.md`) still carry outdated "private repo" or "CICIoT2023/Edge-IIoTset not yet executed" wording (`F-03`).

---

## 2. Repository Snapshot and Git State

- **Repository:** `https://github.com/rose1996iv/da-fidaf`
- **Branch:** `main` (synchronized with `origin/main`)
- **Audited `HEAD`:** `85377888e82914bcc44c5bbe8ce7d35589aa7444` (matches expected starting HEAD)
- **Tracked Modifications / Staged Files:** `0` modified, `0` staged
- **Pre-Existing Untracked Local Work (Excluded from Tracked Audit, Preserved Untouched):** `docs/repository/PUBLICATION_COMPLETION_REPORT.md`, `docs/repository/proposed_staged_updates/`, `GAP_5_CITATION_EVIDENCE_MATRIX_v0_1.md`, `GAP_5_HISTORICAL_LITERATURE_INVENTORY_v0_2.md`, `phase9_independent_audit/`, `phase11_manuscript_v0_4/`, `phase12_independent_review/`, `phase14_independent_final_audit/`, and non-allowlisted `phase13_manuscript_v0_5/` support files.

---

## 3. Scope and File Inventory

All **`318`** tracked files were discovered via `git ls-files`; **`252`** documentation/configuration files fell in audit scope (`100%` inspected; `0` unreadable). The remaining `66` tracked files are Python source/test files (`src/`: `34`, `tests/`: `10`), binary vector/raster figures and compiled PDFs (`docs/`: `16`), and dotfiles/lockfiles (`6`).

| Directory | In-Scope Docs | Primary Extensions | Purpose |
|---|---:|---|---|
| `(root)` | `11` | `.md` (4), `.cff` (1), `.yml` (2), `.toml` (2), `.txt` (1) | Root `README`, `SECURITY`, `CONTRIBUTING`, `CODE_OF_CONDUCT`, `CITATION.cff`, `mkdocs.yml`, `pyproject.toml`, `.gitleaks.toml`, `requirements-docs.txt` |
| `.github/` | `7` | `.yml` (3), `.md` (4) | CI workflows (`ci-tests-and-lint`, `docs-build`, `secret-scan`), issue/PR templates |
| `configs/` | `7` | `.yaml` (7) | Experiment & path configuration templates |
| `docs/` | `224` | `.md` (218), `.bib` (3), `.tex` (1), `.yaml` (1), `.yml` (1) | Architecture, methodology alignment, Phase 1–3B.2 reports, `GAP-1`–`GAP-5` archives, `v0.1`–`v0.5` manuscripts, Phase 10/15 audits, repository governance |
| `manifests/` | `3` | `.json` (3) | Lightweight dataset metadata manifests (no raw data) |
| **Total** | **`252`** | `.md`: 226, `.yaml`: 8, `.yml`: 7, `.bib`: 3, `.json`: 3, `.toml`: 2, `.cff`: 1, `.tex`: 1, `.txt`: 1 | **100% discovered and reviewed** |

---

## 4. Audit Methodology

1. **Automated Structural & Forensic Scanning:** Programmatic enumeration via `git ls-files`, YAML parsing of `mkdocs.yml` (`99` nav entries) and `CITATION.cff`, full-repo relative Markdown link resolution across all `226` tracked `.md` files, and regex probes for placeholders, outdated status terms, and personal workstation paths (`C:\Users\...`).
2. **Cross-Document Consistency Cross-Check:** Direct comparison of root governance docs against `docs/index.md`, `docs/PROJECT_STATUS.md`, `docs/datasets/dataset_inventory.md`, `docs/results/results_overview.md`, `EXP_GAP_5_Protocol_v2_0.md`, `GAP_5_FINAL_EXPERIMENT_REPORT.md`, and `phase13_manuscript_v0_5/`.
3. **Reuse of Verified Prior Audits:** Incorporated verified test execution (`pytest`: `59 passed`, `ruff`: `0` issues), `dafidaf.repo_guard` (`PASS`), Phase 15 reference verification (`geirhos2020shortcut` & `arp2022dos` full-text verified; `3` IEEE Xplore references metadata-only), and direct `pypdf` inspection of `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf` (`8` pages, `0` unresolved cites).

---

## 5. Overall Quality Scorecard (`0–5` Scale)

| Category | Score | Justification & Primary Evidence |
|---|---:|---|
| **Academic & Scientific Rigor** | **4.8 / 5** | Pre-registered `EXP_GAP_5_Protocol_v2_0.md`, `20/20` Holm-Bonferroni parity (`3` fav / `7` adv / `1` expl / `9` NS), honest falsification of `16/16` minority-aware replay (`6/6` adverse), cautious exploratory `TrimmedMean` framing, explicit Non-DP & simulated boundaries. |
| **Evidence & Provenance** | **4.7 / 5** | SHA-256 checksums across protocols, reports, manifests (`GAP_5_PUBLICATION_MANIFEST_v0_1.md`), and `457/457` sidecar audit trails; historical snapshots preserved untouched. |
| **Technical Accuracy** | **4.3 / 5** | Core installation/test commands, protocol equations (`|C_t|>=3`, first-round EMA, $g_{t,k}=6.0$, `PSI n_bins=5`, `PH` $\lambda=0.10$, `SEEDS_10`), and YAML configs are accurate; minor drift in `README.md` test count (`57` documented vs. `59` actual passing tests, `F-04`). |
| **Reproducibility** | **4.0 / 5** | Exemplary four-tier transparency (§VII of `v0.5`, public core library `src/dafidaf/`, frozen protocols, aggregate plotting scripts); score bounded at 4.0 because external batch runners and run-level outputs remain withheld pending institutional/IP review. |
| **Citation Quality** | **4.2 / 5** | `32/32` BibTeX entries in `phase13_manuscript_v0_5/references.bib` have `0` duplicate keys/DOIs and `0` missing citations; `2` external open-access full texts verified (`geirhos2020shortcut`, `arp2022dos`); bounded by `3` metadata-only IEEE Xplore entries and `3` parallel `.bib` files (`F-05`). |
| **Cross-Document Consistency** | **3.5 / 5** | Root `README.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CITATION.cff`, and `GAP-5/README.md` are now aligned, but secondary docs (`docs/datasets/dataset_inventory.md`, `docs/PROJECT_STATUS.md`, `CODE_OF_CONDUCT.md`) still carry outdated Phase 3B/private-repo status (`F-03`). |
| **Security & Privacy** | **3.8 / 5** | Zero API keys/tokens/passwords and zero raw datasets or Gate 2 JSONs; however, historical `docs/repository/PRE_COMMIT_READINESS_REPORT.md` L24–L25 exposes a personal `.gitconfig` path and email address (`F-01`), and `3` frozen GAP-5 protocol files list a `C:\Users\...` draft path. |
| **Professional Presentation** | **4.3 / 5** | Clean formal academic prose, consistent Markdown tables, `0` broken relative links across `226` `.md` files, and clean 8-page double-blind `v0.5` IEEE PDF. |
| **Navigation & Maintainability** | **3.4 / 5** | `mkdocs.yml` (`99` nav items, `0` broken) completely omits `GAP-1`–`GAP-5` and `v0.5` manuscript documentation (`F-02`); root `LICENSE` still pending institutional confirmation (`F-06`). |
| **Weighted Average** | **4.1 / 5** | **Strong academic archive; targeted `F-01`–`F-04` fixes recommended before wide public promotion.** |

---

## 6. Findings by Severity

| ID | Severity | File & Line / Heading | Issue & Why It Matters | Recommended Correction | Author Confirmation |
|---|---|---|---|---|---|
| **F-01** | **MAJOR** | `docs/repository/PRE_COMMIT_READINESS_REPORT.md` L24–L25; `EXP_GAP_5_Protocol_{v1_0_DRAFT,v1_1_CANDIDATE,v2_0}.md` L20/L367 | Personal workstation user-profile path (`C:/Users/.../.gitconfig`) and personal email string appear in a tracked public report (L24–L25); `C:\Users\...\Downloads\DA_FIDAF_Research_Draft.pdf` appears in frozen GAP-5 protocol anchor tables. Exposes personal workstation identity in a public repo. | Redact L24–L25 email/user path in `PRE_COMMIT_READINESS_REPORT.md` with `<USER_GITCONFIG>` / `<REDACTED_EMAIL>` (or archive privately). Leave frozen `EXP_GAP_5_Protocol_v2_0.md` untouched (or add a governance note) to preserve protocol SHA-256 immutability. | **Yes** |
| **F-02** | **MAJOR** | `mkdocs.yml` L72–L197 (`nav:`) | `mkdocs.yml` indexes `99` Phase 1–3B.2 docs (`0` broken) but omits **all** `GAP-1`–`GAP-5` research archives, `v0.5` manuscript, Phase 10 ICDCS prep, and Phase 15 reference audits. MkDocs site readers miss the repository's primary recent research. | Add a `GAP-1 to GAP-5 Research` section to `mkdocs.yml` `nav:` linking `GAP-5/README.md`, `GAP_5_FINAL_EXPERIMENT_REPORT.md`, and `phase13_manuscript_v0_5/GAP_5_V0_5_FINAL_SUBMISSION_READINESS_AUDIT.md`. | No |
| **F-03** | **MAJOR** | `docs/datasets/dataset_inventory.md` L12–L13; `docs/PROJECT_STATUS.md` L17; `CODE_OF_CONDUCT.md` L12 | Secondary docs contradict root `README.md`: `dataset_inventory.md` still says `CICIoT2023` & `Edge-IIoTset` are *"Not Yet Executed"*; `CODE_OF_CONDUCT.md` L12 says *"private repository governance contacts"*; `PROJECT_STATUS.md` L17 lists Stage 7 as *"Not started"*. | Update `CODE_OF_CONDUCT.md` L12 and `dataset_inventory.md` L12–L13 to match `README.md`; add a clear historical-snapshot banner to `docs/PROJECT_STATUS.md` (preserving its Stage 2–6 baseline record). | No |
| **F-04** | **MINOR** | `README.md` L79, L111, L174 | Documents `57` unit/integration tests (`57/57`), whereas `pytest -q tests` currently runs and passes **`59`** tests. Minor technical accuracy drift. | Update `57` → `59` in `README.md` L79, L111, L174 (after re-verifying `pytest` count). | No |
| **F-05** | **MINOR** | `docs/references/bibliography.bib`; `bibliography_GAP5_v0_2.bib` L3, L71; `phase13_manuscript_v0_5/references.bib` | Three separate tracked `.bib` files exist; `bibliography_GAP5_v0_2.bib` retains a local-path comment; `3` IEEE Xplore references (`engelen2021troubleshooting`, `yang2026falcon`, `carillo2026federated`) remain metadata-verified only. | Document `phase13_manuscript_v0_5/references.bib` as canonical for GAP-5; author completes optional IEEE Xplore full-text confirmation for the `3` metadata-only entries prior to HotCRP submission. | **Yes** |
| **F-06** | **MINOR** | Repository root (`LICENSE` absent); `CITATION.cff` L10–L11 | No root `LICENSE` file; `CITATION.cff` lists only `given-names: "Joseph"` without surname/ORCID. Limits formal open-source/academic reuse until finalized. | Add institutional-approved `LICENSE` and complete `CITATION.cff` author metadata once institutional IP/ownership review concludes. | **Yes** |
| **F-07** | **OBSERVATION** | `~100` historical Phase 1–3B.2 & GAP-1–GAP-5 archive docs | Contain external workstation path strings (`<external-run-root>\...`) from historical experiment execution; zero secrets or raw data. | Preserve untouched as historical provenance records (do not rewrite archived reports). | No |
| **F-08** | **OBSERVATION** | `phase13_manuscript_v0_5/main.tex` §Use of AI Disclosure & §VII | Historical ChatGPT/Codex version IDs were not retained (Google model confirmed as `Gemini 4 Neon (Medium)`); external batch runners remain IP-restricted. | Retain transparent disclosures unless personal logs or institutional IP clearance change prior to submission. | **Yes** |

---

## 7. File-by-File Review Matrix (Grouped by Subsystem)

| Subsystem / Representative Files | Count | Quality Status | Key Audit Finding |
|---|---:|---|---|
| Root governance (`README.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CITATION.cff`, `CODE_OF_CONDUCT.md`) | `11` | **Strong (2 minor/major drifts)** | Recently synced to Public + GAP-5 (`8537788`); `README.md` test count `57` vs `59` (`F-04`), `CODE_OF_CONDUCT.md` L12 *"private"* (`F-03`), no `LICENSE` (`F-06`). |
| `.github/` workflows & templates | `7` | **Strong** | Clean CI workflows (`ci-tests-and-lint`, `docs-build`, `secret-scan`) and issue/PR templates; `0` secrets. |
| `configs/` & `manifests/` | `10` | **Strong** | Valid YAML/JSON; lightweight dataset metadata only; zero raw data. |
| `docs/index.md`, `PROJECT_STATUS.md`, `datasets/`, `results/` | `48` | **Mixed (outdated Phase 3B scope)** | `dataset_inventory.md` L12–L13 and `PROJECT_STATUS.md` L17 predate GAP-5 completion (`F-03`). |
| `docs/architecture/`, `methodology/`, `experiments/phase3/` | `82` | **Strong (Historical Archive)** | Consistent Phase 1–3B.2 evidence; historical `<external-run-root>` provenance paths (`F-07`). |
| `docs/research/DA-FIDAF/GAP-1`–`GAP-5` (protocols, reports, `v0.1`–`v0.5`, Phase 10/15) | `67` | **Excellent** | `20/20` Holm parity, `380` runs, `8`-page double-blind `v0.5` PDF, `0` broken links; `3` frozen GAP-5 protocol files cite a `C:\Users\...` draft anchor (`F-01`). |
| `docs/repository/` governance & audit reports | `27` | **Strong (1 privacy leak)** | `PRE_COMMIT_READINESS_REPORT.md` L24–L25 exposes `.gitconfig` user path and email (`F-01`); `GITHUB_PUBLICATION_CHECKLIST.md` is historical Stage 7 provenance. |

---

## 8. Research Evidence & Integrity Review

- **Verified Intact:** Frozen `EXP_GAP_5_Protocol_v2_0.md` (`|C_t|>=3`, first-round EMA, $g_{t,k}=6.0$, `PSI n_bins=5`, `PH` $\lambda=0.10$, `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)`), `380` disjoint confirmatory runs (`320` CICIoT2023 closed-loop + `60` Edge-IIoTset static Base-FL + `30` shared $M_0$), `20` primary Holm tests (`3` favorable, `7` adverse, `1` exploratory raw-only adverse, `9` NS), honest falsification of `16/16` minority-aware replay (`6/6` adverse), cautious exploratory `TrimmedMean(0.20)` framing, and strict Non-DP/simulated boundaries. Zero empirical results or historical records were altered.

## 9. Technical Accuracy Review

- **Verified Working Commands:** `pytest -q -p no:cacheprovider tests` (`59 passed`), `ruff check src tests --no-cache` (`All checks passed!`), `dafidaf.repo_guard check-files` (`PASS`).
- **Static Inspection / Environment-Dependent:** MkDocs build commands (`.venv-docs\Scripts\mkdocs.exe`) and external data-root commands (`DAFIDAF_DATA_ROOT`) were verified statically; `README.md` test count (`57` vs `59`) flagged under `F-04`.

## 10. Citation & Reference Review

- Reuses verified Phase 15 evidence: `32/32` BibTeX entries in `phase13_manuscript_v0_5/references.bib` resolve with `0` duplicates and `0` missing keys; `geirhos2020shortcut` and `arp2022dos` are `VERIFIED FROM EXTERNAL FULL TEXT`; `engelen2021troubleshooting`, `yang2026falcon`, and `carillo2026federated` remain honestly labeled `METADATA VERIFIED ONLY` with narrowed claims strictly matching verified titles.

## 11. Cross-Document Consistency Matrix

| Topic | Authoritative Source | Current State Across Docs | Conflict? |
|---|---|---|---|
| **Repo Visibility** | Live GitHub (`rose1996iv/da-fidaf`) & `README.md` L4 | `Public` in `README`/`SECURITY`/`CONTRIBUTING`; `private` in `CODE_OF_CONDUCT.md` L12 & `PROJECT_STATUS.md` L17 | **Yes (`F-03`)** |
| **CICIoT2023 & Edge-IIoTset Status** | `EXP_GAP_5_Protocol_v2_0.md` & `GAP_5_FINAL_EXPERIMENT_REPORT.md` | Executed (`380` runs) in `README.md`/`CITATION.cff`/`GAP-5`; *"Not Yet Executed"* in `docs/datasets/dataset_inventory.md` L12–L13 | **Yes (`F-03`)** |
| **Automated Test Count** | `pytest` (`59 passed`) | `57` in `README.md` L79, L111, L174 | **Yes (`F-04`)** |
| **GAP-5 Run/Holm Counts** | `GAP_5_FINAL_EXPERIMENT_REPORT.md` | `380` runs, `20` Holm tests (`3/7/1/9`) consistent across `README`, `GAP-5/README`, `v0.5` | **No (Consistent)** |
| **Manuscript Status** | `GAP-5/README.md` L14 & `README.md` L22 | Working draft `v0.5` under revision; not accepted or published | **No (Consistent)** |

## 12. Security & Privacy Review

- **Secrets / Credentials / Raw Data:** `0` API keys, tokens, passwords, raw datasets, or Gate 2 raw JSONs across all `318` tracked files.
- **Personal Info / Local Paths:** `F-01` (`docs/repository/PRE_COMMIT_READINESS_REPORT.md` L24–L25 exposes personal `.gitconfig` path and email address — category: PII/personal workstation metadata, severity: `MAJOR`; raw values intentionally omitted from this report). Historical `<external-run-root>` paths in archived reports (`F-07`) pose low provenance risk only.

## 13. Broken Links & Navigation Review

- **Broken Relative Markdown Links:** **`0`** across all `226` tracked `.md` files.
- **MkDocs Navigation:** All `99` nav entries in `mkdocs.yml` resolve (`0` missing), but `GAP-1`–`GAP-5` and `v0.5` are not yet linked in `mkdocs.yml` (`F-02`).

## 14. Prioritized Recommended Improvements

1. **[P1 — Major, Privacy]** Redact personal `.gitconfig` path and email in `docs/repository/PRE_COMMIT_READINESS_REPORT.md` L24–L25 (`F-01`).
2. **[P1 — Major, Navigation]** Add `GAP-1`–`GAP-5` and `v0.5` manuscript links to `mkdocs.yml` `nav:` (`F-02`).
3. **[P1 — Major, Consistency]** Update `docs/datasets/dataset_inventory.md` L12–L13 and `CODE_OF_CONDUCT.md` L12, and add a historical-snapshot header to `docs/PROJECT_STATUS.md` (`F-03`).
4. **[P2 — Minor, Accuracy]** Update `57` → `59` test counts in `README.md` L79, L111, L174 (`F-04`).

## 15. Unresolved Author Decisions

1. Whether to redact `PRE_COMMIT_READINESS_REPORT.md` L24–L25 (`F-01`).
2. Optional institutional IEEE Xplore full-text confirmation for `engelen2021troubleshooting`, `yang2026falcon`, and `carillo2026federated` (`F-05`).
3. Formal `LICENSE` selection, `CITATION.cff` surname/ORCID, and institutional/IP clearance for external batch-execution runners (`F-06`, `F-08`).
4. Historical ChatGPT/Codex version ratification for ICDCS 2027 submission (`F-08`).

## 16. Final Readiness Assessment

**Verdict:** **STRONG ACADEMIC RESEARCH ARCHIVE (`4.1 / 5.0`) — RECOMMENDED TO RESOLVE `F-01`–`F-04` BEFORE WIDE PUBLIC PROMOTION.** The core scientific, statistical, and `v0.5` manuscript documentation is rigorous, traceable, and honest; resolving the single historical PII line (`F-01`), adding GAP-5 to `mkdocs.yml` (`F-02`), and syncing the `3` remaining secondary docs (`F-03`, `F-04`) will bring the repository to full publication-grade polish.
