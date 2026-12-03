# DA-FIDAF — Complete Documentation & Source Integrity Evidence Index

- **Base Commit (`HEAD`):** `76ff3cf3da24473958e7dc670a9f8232173cceae`
- **Companion Audit Report:** [COMPLETE_DOCUMENTATION_SOURCE_INTEGRITY_AUDIT.md](COMPLETE_DOCUMENTATION_SOURCE_INTEGRITY_AUDIT.md)

---

## 1. Internal `file:///` Link Remediations (`SI-01` — `21` Entries Fixed)

| # | File | Line(s) | Original Classification | Remediation Applied | Post-Fix Verification |
| ---: | --- | --- | --- | --- | --- |
| 1 | `docs/architecture/PHASE_2_1_REMEDIATION_PLAN.md` | L3 | `BROKEN_PATH` (`file:///I:/...`) | Replaced with `../security/PHASE_2_1_INDEPENDENT_TECHNICAL_AUDIT.md` | `VALID` (exact file match) |
| 2–9 | `docs/experiments/phase3/PHASE_3B_1_INDEPENDENT_AUDIT_REPORT.md` | L39–L46 | `BROKEN_PATH` (`file:///I:/...`, 8 links) | Replaced with relative `PHASE_3B_1_*.md` sibling paths | `VALID` (`8/8` exact matches) |
| 10–14 | `docs/experiments/phase3/PHASE_3B_EXECUTION_REPORT.md` | L12–L15, L17 | `BROKEN_PATH` (`file:///I:/...`, 5 links) | Replaced with relative `PHASE_3B_E{1,2,3,4,6}_RESULTS.md` | `VALID` (`5/5` exact matches) |
| 15 | `docs/experiments/phase3/PHASE_3B_EXECUTION_REPORT.md` | L32 | `BROKEN_PATH` (external local `file:///I:/...`) | Converted to backticked provenance label `<EXTERNAL_RUNS_ROOT>/figures/phase3b/plot_phase3b_ieee_figures.py` | `VALID` (non-clickable provenance) |
| 16 | `docs/experiments/phase3/PHASE_3B_EXECUTION_REPORT.md` | L48 | `BROKEN_PATH` (`file:///I:/...`) | Replaced with `../../security/PHASE_3B_NON_DP_SCOPE_AND_LIMITATIONS.md` | `VALID` (exact file match) |
| 17 | `docs/methodology/DA_FIDAF_ORIGINAL_METHODOLOGY_SPECIFICATION.md` | L4 | `BROKEN_PATH` (`file:///I:/...`) | Replaced with `ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | `VALID` (exact file match) |
| 18 | `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | L25 | `BROKEN_PATH` (`file:///I:/...`) | Replaced with backticked `` `README.md` (repository root) `` | `VALID` (`0` MkDocs warnings) |
| 19 | `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | L26 | `BROKEN_PATH` (external local `file:///I:/...`) | Converted to backticked provenance label `<EXTERNAL_DATA_ROOT>/_dataset_audit/06_DAFIDAF_EXPERIMENT_SUITABILITY.md` | `VALID` (non-clickable provenance) |
| 20 | `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | L27 | `BROKEN_PATH` (`file:///I:/...`) | Replaced with `../architecture/PHASE_2_IMPLEMENTATION_BLUEPRINT.md` | `VALID` (exact file match) |
| 21 | `docs/security/PHASE_2_1_INDEPENDENT_TECHNICAL_AUDIT.md` | L230 | `BROKEN_PATH` (`file:///I:/...`) | Replaced with `../architecture/PHASE_2_1_REMEDIATION_PLAN.md` | `VALID` (exact file match) |

---

## 2. External URL Verification Matrix (`13` Unique URLs)

| # | URL | Sample Location | Method | HTTP / Outcome | Status |
| ---: | --- | --- | --- | --- | --- |
| 1 | `https://api.crossref.org/works/` | `GAP_5_REFERENCE_VERIFICATION_REPORT_v0_2.md:12` | HTTP GET | `200 OK` | `VERIFIED` |
| 2 | `https://api.github.com/repos/rose1996iv/da-fidaf` | `PRE_COMMIT_READINESS_REPORT.md:36` | HTTP GET | `200 OK` | `VERIFIED` |
| 3 | `https://arxiv.org/abs/1811.11682` | `bibliography_GAP5_v0_2.bib:242` | HTTP GET | `200 OK` | `VERIFIED` |
| 4 | `https://arxiv.org/pdf/2004.07780.pdf` | `GAP_5_PHASE15_LOCAL_FIRST_REFERENCE_MATRIX.md:26` | HTTP GET | `200 OK` -> `.../2004.07780` | `REDIRECTED_VERIFIED` |
| 5 | `https://github.com/rose1996iv/da-fidaf` | `README.md:4` | HTTP GET | `200 OK` | `VERIFIED` |
| 6 | `https://github.com/rose1996iv/da-fidaf.git` | `PRE_COMMIT_READINESS_REPORT.md:35` | HTTP GET | `200 OK` -> `.../da-fidaf` | `REDIRECTED_VERIFIED` |
| 7 | `https://icdcs2027.icdcs.org/` | `FINAL_REPOSITORY_PROFESSIONAL_QUALITY_AUDIT.md:44` | HTTP GET | `200 OK` | `VERIFIED` |
| 8 | `https://ieee-dataport.org/documents/edge-iiotset-new-comprehensive-realistic-cyber-security-dataset-iot-and-iiot-applications` | `manifests/dataset_inventory.json:76` | HTTP GET | `200 OK` | `VERIFIED` |
| 9 | `https://research.unsw.edu.au/projects/toniot-datasets` | `manifests/dataset_inventory.json:42` | HTTP GET | `200 OK` | `VERIFIED` |
| 10 | `https://www.jstor.org/stable/4615733` | `phase13_manuscript_v0_5/references.bib` | HTTP GET | `200 OK` | `VERIFIED` |
| 11 | `https://www.unb.ca/cic/datasets/iotdataset-2023.html` | `manifests/dataset_inventory.json:19` | HTTP GET | `SSL: CERTIFICATE_VERIFY_FAILED` | `EXTERNAL_UNAVAILABLE` |
| 12 | `https://www.usenix.org/conference/usenixsecurity22/presentation/arp` | `bibliography_GAP5_v0_2.bib:283` | HTTP GET | `200 OK` | `VERIFIED` |
| 13 | `https://www.usenix.org/system/files/sec22-arp.pdf` | `GAP_5_PHASE15_LOCAL_FIRST_REFERENCE_MATRIX.md:27` | HTTP GET | `200 OK` | `VERIFIED` |

---

## 3. DOI Verification Matrix (`34` Unique DOIs)

| # | DOI | Year | Verified Title / Target (Crossref / Handle API) | Status |
| ---: | --- | --- | --- | --- |
| 1 | `10.1002/9781119201731` | 2012 | Credit Risk Scorecards | `ACCESSIBLE_METADATA_ONLY` |
| 2 | `10.1007/s44163-026-02405-7` | 2026 | Byzantine-resilient federated edge intrusion detection for heterogeneous... | `ACCESSIBLE_METADATA_ONLY` |
| 3 | `10.1016/j.neunet.2019.01.012` | 2019 | Continual lifelong learning with neural networks: A review | `ACCESSIBLE_METADATA_ONLY` |
| 4 | `10.1016/j.scs.2021.102994` | 2021 | A new distributed architecture for evaluating AI-based security systems... | `ACCESSIBLE_METADATA_ONLY` |
| 5 | `10.1038/s41598-025-32567-w` | 2026 | Dataset-centric evaluation of federated intrusion detection models... | `ACCESSIBLE_METADATA_ONLY` |
| 6 | `10.1038/s42256-020-00257-z` | 2020 | Shortcut learning in deep neural networks | `ACCESSIBLE_METADATA_ONLY` |
| 7 | `10.1093/biomet/41.1-2.100` | 1954 | CONTINUOUS INSPECTION SCHEMES | `ACCESSIBLE_METADATA_ONLY` |
| 8 | `10.1093/biomet/58.3.509` | 1971 | Inference about the change-point from cumulative sum tests | `ACCESSIBLE_METADATA_ONLY` |
| 9 | `10.1109/ACCESS.2022.3165809` | 2022 | Edge-IIoTset: A New Comprehensive Realistic Cyber Security Dataset... | `ACCESSIBLE_METADATA_ONLY` |
| 10 | `10.1109/ACCESS.2025.3574672` | 2025 | Systematic Analysis of Federated Learning Approaches for Intrusion Detection | `ACCESSIBLE_METADATA_ONLY` |
| 11 | `10.1109/ACCESS.2026.3750801` | 2026 | XAI-FedIDS: Drift-Aware Federated Intrusion Detection for IoT... | `ACCESSIBLE_METADATA_ONLY` |
| 12 | `10.1109/BigData62323.2024.10826139` | 2024 | Drift Detection and Adaptation for Federated Learning in IoT... | `ACCESSIBLE_METADATA_ONLY` |
| 13 | `10.1109/BIGDATA66926.2025.11402532` | 2025 | Federated Continual Learning Using Concept Matching | `ACCESSIBLE_METADATA_ONLY` |
| 14 | `10.1109/ICAIIC68212.2026.11454339` | 2026 | Energy-Aware Client Participation for Federated Intrusion Detection... | `ACCESSIBLE_METADATA_ONLY` |
| 15 | `10.1109/ICC52391.2025.11161279` | 2025 | A Robust and Scalable Federated Continual Learning Framework... | `ACCESSIBLE_METADATA_ONLY` |
| 16 | `10.1109/ICDCS.2019.00080` | 2019 | DÏoT: A Federated Self-learning Anomaly Detection System for IoT | `ACCESSIBLE_METADATA_ONLY` |
| 17 | `10.1109/ICMIC70587.2026.11708610` | 2026 | Calibration Collapse in Federated Industrial IoT Intrusion Detection... | `ACCESSIBLE_METADATA_ONLY` |
| 18 | `10.1109/ICPCSN68523.2026.11543526` | 2026 | FedGuard: Federated Network Intrusion Detection with Differential Privacy | `ACCESSIBLE_METADATA_ONLY` |
| 19 | `10.1109/IJCNN64981.2025.11228189` | 2025 | Fed-CLIDS: Network intrusion detection system based on federated meta-... | `ACCESSIBLE_METADATA_ONLY` |
| 20 | `10.1109/ISCAS66217.2026.11562686` | 2026 | Adaptive Federated Learning Defense Against Byzantine Attacks... | `ACCESSIBLE_METADATA_ONLY` |
| 21 | `10.1109/ISPA-BDCloud-SocialCom-SustainCom57177.2022.00105` | 2022 | Logit Calibration for Non-IID and Long-Tailed Data in Federated Learning | `ACCESSIBLE_METADATA_ONLY` |
| 22 | `10.1109/JIOT.2026.3664516` | 2026 | Joint Optimization of Federated Continual Learning and Inference in IoT | `ACCESSIBLE_METADATA_ONLY` |
| 23 | `10.1109/SPW53761.2021.00009` | 2021 | Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study | `ACCESSIBLE_METADATA_ONLY` |
| 24 | `10.1109/TCC.2026.3753585` | 2026 | FedTrident: Personalized per-Class Reconstruction and Federated Thresholding | `ACCESSIBLE_METADATA_ONLY` |
| 25 | `10.1109/TCE.2026.3690484` | 2026 | Falcon: Federated Incremental Learning Framework for Intrusion Detection | `ACCESSIBLE_METADATA_ONLY` |
| 26 | `10.1109/TNSM.2026.3675031` | 2026 | A Federated and Incremental Network Intrusion Detection System for IoT | `ACCESSIBLE_METADATA_ONLY` |
| 27 | `10.1145/2523813` | 2014 | A survey on concept drift adaptation | `ACCESSIBLE_METADATA_ONLY` |
| 28 | `10.1561/2200000083` | 2021 | Advances and Open Problems in Federated Learning | `ACCESSIBLE_METADATA_ONLY` |
| 29 | `10.21314/JRMV.2020.227` | 2020 | Statistical properties of the population stability index | `ACCESSIBLE_METADATA_ONLY` |
| 30 | `10.2307/3001968` | 1945 | Individual Comparisons by Ranking Methods | `ACCESSIBLE_METADATA_ONLY` |
| 31 | `10.2307/4615733` | N/A | Unminted JSTOR DOI (appears only in historical v0.2 citation audit explaining removal; `v0.5/references.bib` uses verified `jstor.org/stable/4615733`) | `NOT_FOUND` |
| 32 | `10.3390/s23135941` | 2023 | CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks... | `ACCESSIBLE_METADATA_ONLY` |
| 33 | `10.36227/techrxiv.18857336.v1` | 2022 | Edge-IIoTset: A New Comprehensive Realistic Cyber Security Dataset... | `ACCESSIBLE_METADATA_ONLY` |
| 34 | `10.5445/IR/1000139897` | — | Handle resolves to `https://publikationen.bibliothek.kit.edu/1000139897` | `VERIFIED` |

---

## 4. Methodology Source Inventory Unresolved Entries (`SI-02` — `3` Discrete Items)

*Qualification:* Absence from this repository, its Git history (`0` deleted or renamed files), and the scanned workspace confirms only that these artifacts are not stored here; it does **not** imply they never existed externally (e.g., in institutional or supervisor archives).

| File | Line | Artifact | Git History Check (`--diff-filter=D/R`) | Outcome |
| --- | --- | --- | --- | --- |
| `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | L13 | Original Approved PhD Research Proposal / Synopsis (`.pdf` / `.docx` / `.tex`) | `0` deleted / `0` renamed files in Git history | `MISSING_FILE` (Preserved as `NOT LOCATED` in repo/workspace) |
| `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | L14 | Original Architecture Diagram / Mathematical Formulation Document | `0` deleted / `0` renamed files in Git history | `MISSING_FILE` (Preserved as `NOT LOCATED` in repo/workspace) |
| `docs/methodology/ORIGINAL_METHODOLOGY_SOURCE_INVENTORY.md` | L15 | Original Approved Experimental Design Specification (Pre-Phase 1) | `0` deleted / `0` renamed files in Git history | `MISSING_FILE` (Preserved as `NOT LOCATED` in repo/workspace) |
