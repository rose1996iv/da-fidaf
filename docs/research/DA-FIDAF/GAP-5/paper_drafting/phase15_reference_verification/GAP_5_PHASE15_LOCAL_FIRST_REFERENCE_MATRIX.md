# Phase 15 — Local-First Reference Verification Inventory & Evidence Matrix (GAP-5 v0.5)

- **Audit Mode:** Strictly READ-ONLY (zero modifications to `v0.5`, historical manuscripts, BibTeX files, or local research PDF collections).
- **Target Citation Keys (`5`):** `yang2026falcon`, `carillo2026federated`, `geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting`.
- **Headline Result:**
  - **Local Availability:** `0 / 5` target PDFs exist in the local project literature archive (`93` PDFs audited in `GAP_5_HISTORICAL_LITERATURE_INVENTORY_v0_2.md`), the repository (`docs/`), or adjacent local project/download folders. *(The `10` locally PDF-verified primary papers already integrated in `references.bib` were previously verified at page level in `GAP_5_REFERENCE_VERIFICATION_REPORT_v0_2.md`.)*
  - **External Legitimate Open-Access Full-Text Verification:** **`2 / 5` (`geirhos2020shortcut`, `arp2022dos`) — `VERIFIED FROM EXTERNAL FULL TEXT`** (exact pages, sections, and verbatim passages extracted and confirmed directly from official open-access PDFs). **No further author action required for these 2 references.**
  - **Remaining Author Action:** **`3 / 5` (`yang2026falcon`, `carillo2026federated`, `engelen2021troubleshooting`) — `METADATA VERIFIED ONLY` / `AUTHOR CONFIRMATION REQUIRED`** (IEEE Xplore paywalled articles with verified Crossref/publisher metadata and conservative v0.5 claims, but no accessible full-text PDF locally or via open access).

---

## 1. Local-First Resource Audit Summary

| Local Resource Audited (Read-Only) | Files Scanned | Matches for the `5` Target Keys | Notes |
|---|---:|---:|---|
| Historical literature PDF directory (`GAP_5_HISTORICAL_LITERATURE_INVENTORY_v0_2.md`) | `93` PDFs (`92` unique) | **`0`** | Contains `10` other locally verified FL-IDS papers already cited in `references.bib`, plus `82` other IoT/FL PDFs; none of the `5` target keys. |
| Repository (`docs/research/DA-FIDAF/GAP-5/`) | All `.pdf`, `.bib`, `.md` | **`0`** source PDFs | Contains only generated vector figure PDFs and compiled manuscript PDFs (`v0.4`, `v0.5`); `references.bib` holds verified metadata for all `32` keys. |
| Adjacent local project & download folders | Filename scan (`*.pdf`) | **`0`** | Confirmed absent prior to any external lookup. |

---

## 2. Five-Reference Verification Evidence Matrix

| Key | Local PDF Status | External Full-Text Source Inspected | Metadata & DOI | Exact v0.5 Manuscript Claim(s) | Exact Verified Page / Section Evidence | Verification Status | Further Author Action |
|---|---|---|---|---|---|---|---|
| **`geirhos2020shortcut`** | Not found locally | **YES** — Official arXiv full-text PDF (`https://arxiv.org/pdf/2004.07780.pdf`, `29` pp., `4,158,487 B`) | Geirhos et al., *Nature Machine Intelligence* 2(11):665–673, 2020; DOI `10.1038/s42256-020-00257-z` | §I, §II, §VI-A: shortcut learning where decision rules exploit dataset artifacts and fail to generalize out-of-distribution. | **§3 ("Shortcuts defined: a taxonomy of decision rules", pp. 4–6):** formally defines shortcuts as decision rules solving training and i.i.d. test sets while failing to generalize to o.o.d. test sets (**pp. 5–6**); **§7 (p. 16)** discusses o.o.d. generalization failure. **Claim directly supported.** | **`VERIFIED FROM EXTERNAL FULL TEXT`** | **None required** |
| **`arp2022dos`** | Not found locally | **YES** — Official USENIX Security 22 open-access proceedings PDF (`https://www.usenix.org/system/files/sec22-arp.pdf`, `19` pp., `1,055,756 B`) | Arp et al., *31st USENIX Security Symposium*, 2022; official USENIX proceedings URL | §I, §II, §VI-A: ML-for-security evaluation pitfalls (data snooping and spurious correlations creating shortcut patterns in IDS benchmarks). | **§2.2 (pp. 3–5):** defines **Pitfall P3 (Data Snooping, pp. 3–4)** and **Pitfall P4 (Spurious Correlations, p. 5)**: *"Artifacts unrelated to the security problem create shortcut patterns for separating classes"*, explicitly citing a **network intrusion detection** example on **p. 5**. **Claim directly supported.** | **`VERIFIED FROM EXTERNAL FULL TEXT`** | **None required** |
| **`engelen2021troubleshooting`** | Not found locally | **NO** — IEEE Xplore paywalled; DistriNet page returned HTTP 404; Lirias ID `635676` inspected and rejected as an unrelated thesis. | Engelen, Rimmer & Joosen, *IEEE SPW* 2021, pp. 7–12; DOI `10.1109/SPW53761.2021.00009` | §I, §II, §VI-A: documented network IDS dataset artifacts and security-benchmark validity concerns. | Publisher/Crossref metadata and abstract summaries align with v0.5's high-level citation, **but full-text PDF was not inspected**. | **`METADATA VERIFIED ONLY` / `AUTHOR CONFIRMATION REQUIRED`** | **Author full-text check via IEEE Xplore** |
| **`yang2026falcon`** | Not found locally | **NO** — IEEE Xplore subscription journal; no public arXiv full-text PDF found. | Yang et al., *IEEE Trans. Consumer Electronics* 72(3):7430–7443, 2026; DOI `10.1109/TCE.2026.3690484` | §II: targets federated incremental intrusion detection in heterogeneous consumer IoT under concept drift (narrowed in `v0.5`). | Publisher/Crossref metadata aligns with the narrowed v0.5 scope statement, **but full-text PDF was not inspected**. | **`METADATA VERIFIED ONLY` / `AUTHOR CONFIRMATION REQUIRED`** | **Author full-text check via IEEE Xplore** |
| **`carillo2026federated`** | Not found locally | **NO** — IEEE Xplore subscription journal; no public arXiv full-text PDF found. | Carillo et al., *IEEE Trans. Network and Service Management*, 2026; DOI `10.1109/TNSM.2026.3675031` | §II: examines federated class-incremental intrusion detection for emerging IoT threats. | Publisher/Crossref metadata aligns with v0.5's high-level statement, **but full-text PDF was not inspected**. | **`METADATA VERIFIED ONLY` / `AUTHOR CONFIRMATION REQUIRED`** | **Author full-text check via IEEE Xplore** |
