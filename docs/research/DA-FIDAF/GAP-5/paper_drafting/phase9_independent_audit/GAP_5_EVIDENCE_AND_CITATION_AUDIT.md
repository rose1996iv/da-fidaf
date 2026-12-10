# Phase 9 Audit 4 — Evidence and Citation Integrity Assessment

**Audit Date:** `2026-12-03`  
**Audited Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) + [`bibliography_GAP5_v0_2.bib`](../bibliography_GAP5_v0_2.bib) (untouched)

---

## 1. Sampled Claim-to-Artifact & Citation Audit

| Manuscript Section & Sampled Claim | Cited Source(s) / Project Artifact | Integrity Verdict |
|---|---|---|
| **§1 L13:** Static trust-aware FL-IDS degrades under drift; sign-flip collapses FedAvg on `CICIoT2023`. | `alsamara2026xaifedids` (local PDF p. 1), `alhelou2026adaptive` (local PDF pp. 3–4), `nayak2026byzantine` (local PDF p. 1). | **PASS** — directly verified from local PDF text. |
| **§2.1 L33–35:** Positioning vs. *Falcon* (`yang2026falcon`) & *Carillo et al.* (`carillo2026federated`). | Crossref `HTTP 200` DOIs (`10.1109/TCE.2026.3690484`, `10.1109/TNSM.2026.3675031`). | **PASS WITH DISCLOSURE** — metadata/DOI verified via Crossref; full-text PDFs not stored locally (verify exact *Falcon* / *Carillo* details from full PDFs prior to camera-ready). |
| **§2.2 L39:** PSI (`yurdakul2020psi`, `alhelou2026adaptive`), Page-Hinkley (`page1954continuous`, `hinkley1971inference`), replay (`parisi2019continual`, `rolnick2019replay`), Holm (`holm1979simple`), Wilcoxon (`wilcoxon1945individual`), shortcuts (`geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting`). | Applied papers PDF-verified locally; foundational sources verified via Crossref (`HTTP 200`) or official JSTOR/USENIX/arXiv URLs (`HTTP 200`). | **PASS WITH DISCLOSURE** — applied vs. foundational references cleanly separated; `0` invalid DOIs; `15/32` foundational/comparator entries lack local PDF copies in `the local literature collection`. |
| **§5.1–§5.5:** All `20` primary Holm outcomes, `E6-S0` savings (`100%`), `E6-S1` safety (`PASS`), `E6-S5` attribution (`100%` recall, `MAR=0.0000`), `Edge-B` `DDoS_HTTP_Flood` (`-0.1936`). | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §1–§3.2 (`e3c08e1c...`), `GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md` §1 (`72692eaf...`). | **PASS** — `100%` verbatim match, `0` unsupported empirical claims. |
| **§6 L244–248:** Discussion of `7B` `~3.5:1` weighting, `X_test ECE` rise, and `Edge` `T3` confound. | `EXP_GAP_5_Protocol_v2_0.md` §3.2, §4.2; `wang2022logit` & `nwakanma2026calibration` (local PDFs). | **PASS** — strictly association-bounded; zero unsupported causal claims. |

## 2. Residual Citation Risk
- **Promotion Gap:** `v0.3` cites `32` verified keys from `bibliography_GAP5_v0_2.bib`, while the repo's main `docs/references/bibliography.bib` still holds only `7` entries. Before submission, `bibliography_GAP5_v0_2.bib` must be bundled with the LaTeX source (or promoted into `docs/references/bibliography.bib` with researcher approval).
- **Full-Text PDF Check:** Recommend confirming full-text PDFs of the `2` 2026 comparators (`yang2026falcon`, `carillo2026federated`) and `3` `G5` papers (`geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting`) before final submission.
