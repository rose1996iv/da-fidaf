# DA-FIDAF `EXP-GAP-5` — Multi-Dataset Generalization & Preprocessing Audit (`GAP-05`) Index

**Status:** **`COMPLETE & INDEPENDENTLY AUDITED (PASS 7/7)`**  
**Confirmatory Corpus:** `380` new disjoint confirmatory ledger runs (`320` `CICIoT2023` `E6` trajectories + `60` standalone `Edge-IIoTset` static Base-FL runs: `30` `Design B` + `30` `Design A`) + `30` reusable shared `CICIoT2023` Base-FL $M_0$ anchors (`410` total Gate 2 executed jobs; `2` Gate 1 determinism-pilot runs strictly excluded; `2,353.344 s` / `39.22 min` on `NVIDIA GeForce GTX 1650` CUDA; `457/457` `.sha256` sidecars verified; strictly Non-DP; `E5: HOLD`; `Edge-IIoTset` synthetic covariate shift unresolved per `VER-PSI`).  
**Headline Scientific Outcome (`20` Primary Corpus-Separated Holm Tests, `8` Families `F1`–`F8`):** **`3` `CONFIRMATORY_HOLM_FAVORABLE`** | **`7` `CONFIRMATORY_HOLM_ADVERSE`** | **`1` `EXPLORATORY_RAW_ONLY`** *(adverse direction)* | **`9` `NS`**. Specifically: confirmed `CICIoT2023` `E6-S5` Byzantine `sign_flip` defense (`+0.2129` `F1@0.50`, $p_{\text{Holm}} = 0.000196$, `100.0%` malicious recall, `MAR = 0.0000`), `100.0%` stationary compute savings (`E6-S0`) and `PASS` benign-drift safety (`E6-S1`, `BEWR = 0.973–0.991`, `BFQR <= 0.0035`), non-significant `CIC` closed-loop recovery (`F1: 3/3 NS`), `E6-S2` `label_flip` (`F2: NS`), and replay forgetting advantage (`F3: 0/3` favorable), decisive **honest falsification** of `c3_minority_aware` (`7B`: `F4`/`F5` `6/6` confirmed adverse under `16/16` balanced replay + `clean_pw = 0.10`), confirmed `CIC` `log1p [-20,20]` clip-width gain (`+0.0031`, $p_{\text{Holm}} = 0.0380$) alongside a modest `-0.0103` trade-off vs. non-private `RobustScaler` ($p_{\text{Holm}} = 0.0475$), and confirmed `Edge-IIoTset` `MQTT`/`HTTP` protocol-shortcut inflation on capture-order `Design B` (`F7`: `+0.0107`, $p_{\text{Holm}} < 10^{-8}$, `DDoS_HTTP_Flood` `-0.1936` recall drop) that completely vanishes on unseen-file holdout `Design A` (`F8`: `-0.0009 NS`).

---

## Publication Status Notice

The [manuscript archive](paper_drafting/README.md) links to the current draft, earlier versions, review findings, and outstanding submission checks.

This repository contains research protocols, aggregate experimental evidence, audit reports, and evolving manuscript drafts for the GAP-5 research study. Selected public-safe GAP-5 drafting, citation-verification, aggregate-visual, review, and revision artifacts have been published to this repository as documented in [`paper_drafting/GAP_5_PUBLICATION_MANIFEST_v0_1.md`](paper_drafting/GAP_5_PUBLICATION_MANIFEST_v0_1.md).

- **Repository Publication vs. Academic Publication:** Archiving and publishing research artifacts in this repository is strictly for versioned research transparency and provenance; it does **not** constitute peer-reviewed academic publication, journal/conference acceptance, or a claim of submission readiness.
- **Manuscript Status:** The GAP-5 manuscript (`v0.1`–`v0.5`, latest working draft in [`paper_drafting/phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf`](paper_drafting/phase13_manuscript_v0_5/GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf) with readiness audit [`paper_drafting/phase13_manuscript_v0_5/GAP_5_V0_5_FINAL_SUBMISSION_READINESS_AUDIT.md`](paper_drafting/phase13_manuscript_v0_5/GAP_5_V0_5_FINAL_SUBMISSION_READINESS_AUDIT.md)) is an evolving work-in-progress under revision and has **not** yet been accepted or published by any conference or journal.
- **Excluded Restricted Material:** Restricted experimental artifacts (including restricted run-level experimental outputs and raw research data) and implementation components subject to institutional review are not included in this repository.

---

## Authoritative Deliverables

| Document | Role | Verified Status & Exact `SHA-256` |
|---|---|---|
| [`EXP_GAP_5_Protocol_v2_0.md`](EXP_GAP_5_Protocol_v2_0.md) | Frozen pre-registration protocol (`D1`–`D6` & `E1`–`E5`, `B1`–`B5`/`M1`–`M6`/`m1`–`m5`/`N-m1`–`N-m3` resolved, `380` ledger runs / `410` jobs, `20` Holm tests) | **FROZEN** (`4b59bed66e56b36b7342980cfcfc0ebc26a14ced662a902683b0408c4e870eed`) |
| [`GAP_5_POST_PILOT_AUDIT_REPORT.md`](GAP_5_POST_PILOT_AUDIT_REPORT.md) | Independent Gate 1 Determinism Post-Pilot Audit (`B-PA-1` ECE remediation + `13/13` unit tests, `0.000e+00` bit-exact diff across `5/5` `.npy` & JSON, `13/13` sidecars) | **PASS** (`6a854f9a77dfc9678fe76eb490f7a129a1e35884322356d69907155ff19e129c`) |
| [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](GAP_5_FINAL_EXPERIMENT_REPORT.md) | Complete Gate 2 Confirmatory Report (`20` Holm tests, `CICIoT2023` `E6` & `Edge-IIoTset` `Design B`/`A` descriptive tables, per-file recall, honest falsifications & non-claims) | **COMPLETE** (`e3c08e1cd31499787cc893054fc3cf238a0d09a76a28b5fea8195f17501baad6`) |
| [`GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md`](GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md) | Independent Gate 2 Post-Confirmatory Audit (`457/457` sidecars, `20/20` independent Holm recomputations `<= 5.0e-7`, `21/21` immutable anchors, `380/380` guard checks) | **PASS (`7/7`)** (`72692eaf94b4c2dcea9d2e82720bd7ec3ff57e9a16e86553de5cd766e1af9910`) |
| [`GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md`](GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md) | Append-only cross-stage ledger addendum (`Domain D11`, `U-B8-01`–`U-B8-07`, **`6,045` cumulative disjoint runs**; preserves `v1.0`–`v1.4` untouched) | **COMPLETE** (`0be567020ccf49e23d1de778144b03dbeae035de4d6b54dd512ce4706429ddb5`) |

---

## Preserved Pre-Freeze Protocol Snapshots (All `2` Untouched)

- [`EXP_GAP_5_Protocol_v1_0_DRAFT.md`](EXP_GAP_5_Protocol_v1_0_DRAFT.md) (`1216b2a539e3d1546f06e93d4f2e9b18af829f8bd19c42f4981b90b51ec32e4d`)
- [`EXP_GAP_5_Protocol_v1_1_CANDIDATE.md`](EXP_GAP_5_Protocol_v1_1_CANDIDATE.md) (`f3b80ad2ab5851218aa6aae2c4ae655178067884bb457a0c80c863f8acb14c94`)

---

## External Runtime Artifacts (`I:\Projects\da-fidaf-runs\phase4_phd_execution\stage_b8_exp_gap5_multidataset\`)

- `stage_b8_master_summary.json` + `.sha256` (`edf2f2684044246428f11cc4f5e15c3c4d4aa53e40dd3ed8c99345dbbd7d471c`)
- `stage_b8_paired_stats_holm.csv` + `.sha256` (`01ab25ab9fcd7ecc65becd7204d43777427420cd70eaef331895c11eea123154`)
- `stage_b8_validation.json` + `.sha256` (`f782aa28b0f297de771482236dd2b58c5dd5142a09f6cf0edf74280e19e7d865`)
- `stage_b8_manifest.json` + `.sha256` (`7d24ef91f02e62e81b92e43d623a1c34b6f45a5529ab7dcf2aa71128f89e2c9a`)
- `shared_m0/` (`30` reusable shared `CICIoT2023` Base-FL `*_theta0.npy` + `30` `*_meta.json`, `60/60` sidecars)
- `runs/` (`380` confirmatory `.json`: `320` `CICIoT2023` `E6` + `60` `Edge-IIoTset` static, `380/380` sidecars)
- `pilot_determinism_check/` (`2` excluded Gate 1 pilot runs + `pilot_manifest.json` `8ee1cf2ffc268e0dbfc36fecfc0a4dfcca03b6ccbd9f3b9549af159b5fee7aa4`, `13/13` sidecars)
- Runner & tests: `../stage_b8_exp_gap5_multidataset.py` (`983dc0cab90b38977be16a3275c08e2c033f909baa6c28fc8fd4ef6f5368146a`), `../test_stage_b8_exp_gap5.py` (`f27116e194c91e86abce0576a96df935b9236bb15b88a02e9ab7043978ff126f`)
