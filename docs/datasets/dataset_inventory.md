# Dataset Inventory

All raw and processed IoT datasets remain **permanently outside this Git repository** under the read-only external directory configured via `DAFIDAF_DATA_ROOT`. Only verified lightweight metadata manifests (`manifests/*.json`) and Phase 1 / Phase 3 audit reports are version-controlled.

---

## 1. Audited Dataset Families

| Dataset Family | Experimental Status in DA-FIDAF | Key Findings from Phase 1 / Phase 3 Audits | Primary Audit Report |
| --- | --- | --- | --- |
| **ToN-IoT (Network)** | **Primary Evaluated Dataset** (Phase 3A, 3B, 3B.2) | `23` shards in `Processed_Network_dataset`; Shards `15` and `16` are exact duplicates (excluded); strong chronological campaign-day confounding across Apr 24–29, 2019. | [Phase 3A.1 Consolidation](../dataset/phase3/PHASE_3A_1_DATASET_CONSOLIDATION.md) |
| **CICIoT2023** | Evaluated in **GAP-5** (`320` corpus-separated closed-loop trajectories; `E5` cross-dataset transfer on `HOLD`) | `MERGED_CSV` lacks true wall-clock timestamps (`Time_To_Live` is IP TTL, not timestamp); evaluated strictly corpus-separated under synthetic drift in [GAP-5](../research/DA-FIDAF/GAP-5/README.md) rather than real chronological drift. | [Phase 1 Report 05](../dataset/phase1/05_TEMPORAL_PROVENANCE_AND_DRIFT_FEASIBILITY.md) |
| **Edge-IIoTset** | Evaluated in **GAP-5** (`60` corpus-separated static Base-FL runs; `E5` cross-dataset transfer on `HOLD`) | Multi-class tabular IoT/IIoT traffic evaluated strictly corpus-separated in [GAP-5](../research/DA-FIDAF/GAP-5/README.md); cross-dataset alignment with ToN-IoT and CICIoT2023 remains on `HOLD` pending ontology validation. | [Phase 1 Report 04](../dataset/phase1/04_LABEL_SEMANTICS_AND_MAPPING.md) |

---

## 2. Evaluated ToN-IoT Windows (Phase 3B & Phase 3B.2)

| Window ID | Shards Included | Total Evaluated Rows | Overlap Relationship | Embargo Checks |
| --- | --- | ---: | --- | --- |
| **W1** | Shards `22 + 23` | `89,269` | **Strict subset of W3 ($\text{W1} \subset \text{W3}$)** | `300s` & `900s` verified |
| **W3** | Shards `8–23` (excluding duplicate shard `16`) | `191,738` | **Superset containing W1** | `300s` & `900s` verified |

!!! danger "Non-Independence Rule"
    **W1 and W3 overlap.** They must **never** be pooled or presented as independent datasets or independent validation sets.

See [Phase 3B Dataset Selection and Split Plan](../dataset/phase3/PHASE_3B_DATASET_SELECTION_AND_SPLIT_PLAN.md) and the 24 Phase 1 reports under `docs/dataset/phase1/`.
