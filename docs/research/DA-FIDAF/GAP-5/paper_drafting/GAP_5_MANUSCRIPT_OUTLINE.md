# DA-FIDAF `EXP-GAP-5` — Evidence-Bounded Standalone Manuscript Outline

**Outline status:** `v0.1-OUTLINE` / `2026-12-01`
**Purpose:** Preparation only; this is an outline, not a manuscript draft.
**Provisional title:** *Multi-Dataset Generalization of a Drift-Aware Federated Intrusion Detection and Attribution Framework: A Pre-Registered Evaluation on CICIoT2023 and Edge-IIoTset*
**Provisional scope:** Standalone `EXP-GAP-5` paper. The scope and title are researcher-approved drafting decisions, not experimental findings.
**Venue / page limit:** **Pending researcher decision.** Keep this outline venue-neutral until a target is selected.
**Evidence boundary:** Use only the committed aggregate documentation named below. Do not access datasets, experiment outputs, or any external runner. A fact not established by these sources is marked **`[MISSING]`**, and a future research idea is not a result.

## 1. Permitted Sources and Claim Boundary

| Source | Permitted use in this outline |
|---|---|
| `GAP_5_PAPER_DRAFTING_PACKAGE.md` | Researcher decisions, contribution mapping, presentation plan, limitations, prohibited claims, and citation constraints. |
| `EXP_GAP_5_Protocol_v2_0.md` | Frozen methods, deterministic data-pipeline specifications, arm matrix, metrics, preregistered Holm plan, and explicit non-claims. |
| `GAP_5_FINAL_EXPERIMENT_REPORT.md` | Aggregate execution results, 20 primary-test results, descriptive telemetry, and mandatory scope guardrails. |
| `GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md` | Independent post-confirmatory audit verdict and integrity/recomputation evidence. |
| `GAP_5_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_5.md` | Manuscript-safe claim status and cumulative/disjoint run accounting. |

**Global manuscript guardrails:**

- Describe `CICIoT2023`, Edge `Design B`, and Edge `Design A` as corpus-separated evaluations; do not describe them as cross-dataset transfer (`E5: HOLD`) or pooled evaluation.
- State that GAP-5 is Non-DP (`dp_enabled = False`) and has no active Secure Aggregation.
- Describe Edge evidence as static Base-FL only; no Edge closed-loop `E6`, synthetic-drift, attribution, or drift-recovery claim is permitted.
- Preserve the four result tiers throughout: Holm-confirmatory favorable, Holm-confirmatory adverse, exploratory-only, and non-significant.
- Retain verified citation keys only. Add `[CITATION NEEDED — researcher verification required]` where literature support is needed but no verified source is available in the package.

## 2. Manuscript Hierarchy

### Abstract

**Purpose**

- State the evaluation question, corpus-separated design, preregistration, and balanced confirmatory outcome without presenting a one-sided success narrative.

**Evidence to include**

- `380` new disjoint confirmatory runs, `20` corpus-separated primary Holm tests, `n = 10`, and the `3` favorable / `7` adverse / `1` exploratory-only / `9` non-significant tally (Final §1; Protocol §6.2; Ledger §1–§3).
- The bounded favorable findings: `F2` `E6-S5` sign-flip defense, `F6` clip-width comparison, and `F7` Edge Design-B feature sensitivity (Final §1–§2).
- The mandatory counterweight: minority-aware replay is adverse in `6/6` primary tests; `F1`, `F2 E6-S2`, and `F3` are not Holm-confirmed (Final §1–§2).

**Permitted claims**

- A preregistered, audited, corpus-separated evaluation found bounded favorable, adverse, exploratory, and non-significant results.
- Do not claim general transfer across datasets, general Byzantine robustness, label-flip defense, or a confirmed recovery/forgetting advantage beyond the tested contrasts.

**Citation placeholders**

- `[CITATION NEEDED — researcher verification required]` for broad motivation concerning federated IoT intrusion detection, drift, and adversarial clients.

### 1. Introduction

#### 1.1 Problem and evaluation gap

**Purpose:** Motivate a controlled, audited evaluation of closed-loop federated IDS beyond prior single-corpus evidence, without implying cross-dataset transfer.

**Evidence to include:** Protocol §2.1 research questions; Package §1.2 C1–C6; Ledger `U-B8-01`–`U-B8-07`.

**Permitted claims:** GAP-5 evaluates separate external corpora under predefined corpus-specific designs. `E5` remains `HOLD`.

**Citation placeholders:** `[CITATION NEEDED — researcher verification required]` for drift in IoT IDS, Non-IID FL, and Byzantine/adversarial FL motivation.

#### 1.2 Contributions and evidence status

**Purpose:** Present the contribution list as an evidence-status map, not as universal system claims.

**Evidence to include:**

- C1 / `U-B8-01`: two-gate, independently audited protocol and integrity evidence.
- C2 / `U-B8-02`: bounded `E6-S5` sign-flip result and safety/savings evidence.
- C3 / `U-B8-04`: honest falsification of the specified minority-aware configuration.
- C4 / `U-B8-05`: preprocessing trade-off.
- C5 / `U-B8-06`: Design-B protocol-feature sensitivity and Design-A non-significance, with the T3 limitation.
- C6 / `U-B8-03`: bounded non-confirmations.

**Permitted claims:** Use the ledger’s manuscript-safe wording and mandatory disclosures. Identify non-confirmed hypotheses as negative results, not as absent data.

### 2. Related Work and Positioning

#### 2.1 Federated optimization and adversarial aggregation

**Purpose:** Position the framework at a high level without asserting unverified comparisons to prior methods.

**Evidence to include:** Existing verified bibliography keys for FedAvg, FedProx, Krum, and Byzantine-robust distributed learning, as listed in the drafting package §2.

**Permitted claims:** Only contextual descriptions supported by verified references; the paper’s direct experiments remain the frozen GAP-5 comparisons.

#### 2.2 IoT corpus and evaluation-design context

**Purpose:** Identify the two external corpora and why capture-order versus unseen-file evaluation matters.

**Evidence to include:** Verified `neto2023ciciot2023` and `ferrag2022edgeiiotset` keys; Protocol §3.1–§3.2.

**Permitted claims:** The paper uses the specified binary CIC and Edge split designs; it does not establish a general dataset-artifact taxonomy.

**Citation placeholders:** `[CITATION NEEDED — researcher verification required]` for protocol-shortcut/dataset-artifact literature.

#### 2.3 Drift detection, replay, and statistical confirmation

**Purpose:** Explain terminology needed to interpret the protocol and result tiers.

**Evidence to include:** Protocol §4, §6.1–§6.2; package §§2–3.

**Citation placeholders:** `[CITATION NEEDED — researcher verification required]` for PSI, Page-Hinkley, continual replay, Holm adjustment, and Wilcoxon testing.

### 3. Framework and Research Questions

#### 3.1 DA-FIDAF components tested in GAP-5

**Purpose:** Define only the tested components and ablations needed to interpret comparisons.

**Evidence to include:** Protocol §1.3, §4.1–§4.2, §5.1. Summarize frozen `C1`, four-tier `C2`, proportional `C3`, and the specified `7B` minority-aware replay treatment.

**Permitted claims:** Describe the configured algorithm and comparisons. Do not claim a component is independently superior when its relevant contrast is exploratory or untested.

#### 3.2 Preregistered research questions and hypotheses

**Purpose:** Map RQ5-1, RQ5-2, and the preprocessing/feature-sensitivity questions to `F1`–`F8`.

**Evidence to include:** Protocol §2.1 and §6.2.

**Permitted claims:** The tests were preregistered in the frozen protocol. Report family-specific results without reclassifying exploratory comparisons as primary.

### 4. Methods

#### 4.1 Corpora and deterministic partitions

**Purpose:** Provide the reproducible aggregate description needed to interpret scope.

**Evidence to include:**

- CIC: `39` features, binary labels, stride `200`, BLAKE2b grouping, group-disjoint `70/15/15` split, and no hash overlap (Protocol §3.1).
- Edge: `19` integrity-verified files after documented exclusions; Design B capture-order blocks and Design A whole-file holdout, with documented aggregate counts (Protocol §3.2).

**Permitted claims:** Dataset processing follows the frozen specifications. Do not present raw data examples, unreported per-file details, rare-class results, or natural chronological-drift conclusions.

#### 4.2 Preprocessing and model/training configuration

**Purpose:** Describe the tested preprocessing regimes and federated setup sufficiently for methodological interpretation.

**Evidence to include:** Protocol §3.3, §4.1, §5.1–§5.2; package §3.2–§3.3.

**Permitted claims:** `fixed_domain_log1p [-20,20]` has no data-dependent fit in this protocol. Do not call it differentially private or claim it is utility-free relative to `RobustScaler`.

#### 4.3 Closed-loop scenarios, arms, and run accounting

**Purpose:** Specify CIC `E6-S0/S1/S2/S5`, primary arms, ablations, and the Edge static arms.

**Evidence to include:** Protocol §4.1, §5.1–§5.3; Ledger §1–§2.

**Permitted claims:** `380` new disjoint confirmatory runs plus `30` reusable shared CIC anchors were executed in Gate 2; the `2` pilot runs are excluded from confirmatory accounting.

#### 4.4 Metrics and statistical plan

**Purpose:** Establish primary outcomes and the rule that governs result labels.

**Evidence to include:** Protocol §6.1–§6.2: fixed-`0.50` Macro-F1, forgetting delta, `n = 10` matched seeds, paired t and exact Wilcoxon, eight directional/two-sided corpus-separated Holm families, and twenty primary tests.

**Permitted claims:** Report the primary tier assigned by the Holm plan. Treat `tau_val`, ROC-AUC, PR-AUC, BEWR/MAR, E6-S0 savings, Design-B vs Design-A descriptive difference, ARM 2, and ARM 4 as exploratory where specified by Protocol §6.2.

**Citation placeholders:** `[CITATION NEEDED — researcher verification required]` for Holm-Bonferroni and Wilcoxon methodological citations.

#### 4.5 Reproducibility and independent audit

**Purpose:** Present governance and audit evidence separately from scientific efficacy.

**Evidence to include:** Protocol §7; Post-Confirmatory Audit §1–§3; Ledger `U-B8-01`. Include Gate 1 determinism, Gate 2 audit `7/7`, `457/457` sidecars, `20/20` recomputations, and `21/21` immutable anchors as documented.

**Permitted claims:** The execution passed the specified integrity audit. Do not use audit passage as proof of external validity or deployment readiness.

### 5. Results

#### 5.1 Results-reading convention

**Purpose:** Explain that all twenty primary tests are reported once, by outcome tier, with direction and comparison preserved.

**Evidence to include:** Final §1–§2; package §4; Protocol §6.2.

**Permitted claims:** No family is omitted because its result is adverse or non-significant.

#### 5.2 Holm-confirmatory favorable findings (`3`)

| Finding | Evidence to report | Permitted wording |
|---|---|---|
| `F2_CIC_DEFENSE`, `E6-S5` | `full_dafidaf` vs unprotected `c3_only`: `+0.2129` fixed-`0.50` Macro-F1, `p_Holm = 0.000196`; documented recall/safety quantities. | A bounded confirmation against the specified magnitude-amplified sign-flip comparison on CIC. Co-report `E6-S2` is NS. |
| `F6_CIC_PREP_CLIP_SENS` | `log1p20` vs `clip10`: `+0.0031`, `p_Holm = 0.0380`. | Widening this clip range improves this specified CIC `E6-S1` comparison. |
| `F7_EDGE_B_SENS` | Design B `Clean-19` vs `TCP-7`: `+0.0107`, `p_Holm < 1e-8`; documented `DDoS_HTTP_Flood` recall difference. | Capture-order Design-B performance is sensitive to the included HTTP/MQTT protocol features. Do not claim algorithmic superiority or proven non-transfer. |

**Evidence source:** Final §1–§2; Ledger `U-B8-02`, `U-B8-05`, `U-B8-06`.

#### 5.3 Holm-confirmatory adverse findings (`7`)

**Purpose:** Present the falsification and preprocessing trade-off with equal prominence to favorable results.

**Evidence to include:**

- `F4`: minority-aware replay reduces Macro-F1 in `E6-S1/S2/S5` (`-0.0188`, `-0.0228`, `-0.0191`; Holm-confirmatory adverse).
- `F5`: the same configuration worsens forgetting in all three scenarios (`+0.0446`, `+0.0459`, `+0.0413`; Holm-confirmatory adverse).
- `F6`: `log1p20` trails non-private train-only `RobustScaler` by `-0.0103` on the specified `E6-S1` comparison.

**Permitted claims:** The exact tested `16/16` minority-aware replay combined with unchanged `clean_pw` is falsified under the specified configuration. The preprocessing result quantifies a bounded trade-off; it is not a privacy guarantee.

**Prohibited extension:** Do not claim all minority-aware replay designs fail. A recoupled `pos_weight` variant is only a possible future hypothesis.

**Evidence source:** Final §1–§2; Ledger `U-B8-04`, `U-B8-05`; package §5.2 T7.

#### 5.4 Exploratory-only finding (`1`)

**Purpose:** Preserve the raw-only outcome without promoting it to a confirmatory conclusion.

**Evidence to include:** `F3 E6-S5`, `full_dafidaf` vs `fine_tune`, forgetting difference `+0.0054`, raw `p = 0.0292`, `p_Holm = 0.0876`, adverse direction (Final §2).

**Permitted claims:** The result is exploratory/raw-only and adverse in direction under the preregistered Holm plan.

**Prohibited claim:** Do not describe it as statistically confirmed evidence that replay worsens forgetting generally.

#### 5.5 Non-significant findings (`9`)

**Purpose:** Report every non-confirmation alongside point estimates and the applicable Holm values.

**Evidence to include:**

- `F1`: CIC recovery vs static, `E6-S1/S2/S5`, all NS (`p_Holm = 0.4073`).
- `F2 E6-S2`: label-flip defense, `-0.0001`, NS (`p_Holm = 0.9263`).
- `F3 E6-S1/S2`: forgetting vs fine-tune, both NS (`p_Holm = 0.2872`).
- `F7` log1p20 vs RobustScaler on Design B, NS.
- `F8` feature and preprocessing comparisons on Design A, both NS (`p_Holm = 0.6869`).

**Permitted claims:** These comparisons were not Holm-confirmed at the configured `n = 10`; do not equate NS with equivalence or absence of any effect.

#### 5.6 Exploratory ablations and descriptive telemetry

**Purpose:** Transparently contextualize, but not elevate, ARM 2 and ARM 4.

**Evidence to include:** Final §3.1 and Protocol §6.2. Main text: briefly state ARM 2 and ARM 4 are exploratory and outside primary Holm. Supplementary material: numerical details, labeled exploratory.

**Permitted claims:** ARM 2 and ARM 4 values may be reported descriptively with their non-confirmatory status.

**Prohibited claims:** Do not use these ablations to claim `C1` exceeds attribution-free robust aggregation or intermediate C2 tiers add value.

### 6. Discussion

#### 6.1 What the supported findings establish

**Purpose:** Integrate the three favorable results, seven adverse results, and audit evidence without broadening scope.

**Evidence to include:** Ledger §3 manuscript-safe wording for `U-B8-01` through `U-B8-06`.

**Permitted claims:** The results support the specific comparisons, corpus designs, metric definitions, and threat configurations in the frozen protocol.

#### 6.2 What the non-confirmations and falsification establish

**Purpose:** Interpret negative evidence as a substantive result.

**Evidence to include:** Final §1–§2 and Ledger `U-B8-03`/`U-B8-04`.

**Permitted claims:** The specified minority-aware configuration is adverse; recovery, label-flip defense, and forgetting hypotheses have bounded non-confirmations in this study.

#### 6.3 Design-B protocol-feature sensitivity and Design-A limitation

**Purpose:** Explain the Edge result with its approved limitation framing.

**Evidence to include:** Final §3.2; Package §5.2 T3; Protocol §3.2 split assignment.

**Permitted claims:** Design-B feature sensitivity is confirmed. The Design-A test composition limits interpretation because `DDoS_HTTP_Flood` is not in its test split.

**Prohibited claim:** Do not say that shortcut non-transfer has been proven.

#### 6.4 Future hypothesis boundary

**Purpose:** State only bounded follow-up questions.

**Evidence to include:** Package §8 Q9 and §5.2 T7.

**Permitted claims:** Recoupled minority-aware replay is an untested possible future hypothesis.

### 7. Limitations and Threats to Validity

**Purpose:** Collect limitations before the conclusion, with no mitigation claim unsupported by evidence.

**Required content:**

1. Synthetic CIC covariate shift; no natural chronological/concept-drift conclusion (Protocol §2.2; Final §4).
2. Edge is static Base-FL only; Edge synthetic shift is unresolved (`VER-PSI` failure) (Protocol §2.2; Final §4).
3. No cross-dataset transfer or pooling (`E5: HOLD`) (Protocol §2.2; Final §4).
4. Non-DP, no Secure Aggregation (Protocol §2.2; Final §4).
5. Binary CIC labels and the defined limitations of Edge Design A (Protocol §2.2).
6. Desktop GTX 1650 telemetry, simulated logical gateways, and `n = 10`; no embedded feasibility claim (Package §5.1; Final §4).
7. T1–T9 from the package §5.2, including high static variance, exploratory-ablation limits, the T3 composition confound, unavailable per-seed details, and the ECE remediation disclosure.

**Claims explicitly not to make:**

- Cross-dataset transfer/generalization, pooling, or a universal multi-corpus effect.
- Confirmed CIC closed-loop recovery, CIC label-flip defense, or C3 replay forgetting advantage.
- Benefit of minority-aware replay under class imbalance.
- Superiority of C1 over attribution-free robust aggregation or of C2 intermediate tiers.
- DP, Secure Aggregation, physical embedded-hardware, natural-drift, multiclass-CIC, or Edge `E6` claims.
- A claim that Design-B shortcut non-transfer is proven.

### 8. Reproducibility, Integrity, and Availability Statement

#### 8.1 Reproducibility and integrity

**Purpose:** State documented integrity results without claiming open reproducibility materials.

**Evidence to include:** Post-Confirmatory Audit §1–§3; Protocol §7; Ledger `U-B8-01`.

**Permitted claims:** Report the audit’s `PASS (7/7)` verdict and documented verification checks.

#### 8.2 Code/data availability

**Purpose:** Supply a controlled, accurate availability statement.

**Evidence to include:** Package §8 Q6 decision.

**Permitted wording:** Availability is pending institutional and IP approval. Do not state that code, datasets, runner, tests, or outputs are released.

### 9. Conclusion

**Purpose:** Restate only the evidence-bounded standalone contribution.

**Evidence to include:** The tiered result tally; ledger-supported claims `U-B8-01` through `U-B8-06`; mandatory residual boundaries in `U-B8-07`.

**Permitted claims:** The study supplies audited, preregistered, corpus-separated evidence with favorable, adverse, exploratory, and non-significant outcomes.

**Prohibited claim:** Do not convert the scope-bounded findings into a deployment, transfer, privacy, or universal-effect conclusion.

## 3. Results Presentation Plan

| Tier | Primary tests | Main-text treatment | Claim rule |
|---|---|---|---|
| Holm-confirmatory favorable | `F2 E6-S5`, `F6 log1p20 vs clip10`, `F7 Design-B Clean-19 vs TCP-7` | Report estimates, intervals, effect sizes where available, `p_Holm`, and comparison scope. | State only the specified comparison is confirmed. |
| Holm-confirmatory adverse | `F4` × 3, `F5` × 3, `F6 log1p20 vs RobustScaler` | Give equal prominence to the six replay-falsification results and preprocessing trade-off. | State the tested configuration is adverse; do not generalize to untested configurations. |
| Exploratory-only | `F3 E6-S5` | Label as raw-only/adverse direction; do not foreground as a confirmatory conclusion. | No Holm-confirmed efficacy or harm claim. |
| Non-significant | `F1` × 3, `F2 E6-S2`, `F3 E6-S1/S2`, `F7` preprocessing, `F8` × 2 | Include all nine in master table and narrative counterbalance. | Say not Holm-confirmed; do not claim equivalence or no effect. |

## 4. Proposed Tables and Figures

### 4.1 Buildable from committed aggregate evidence

| ID | Asset | Committed source basis | Constraint |
|---|---|---|---|
| Table 1 | Corpus, feature-set, and split summary | Protocol §3.1–§3.2 | Use only documented aggregate counts and split definitions. |
| Table 2 | Arm matrix and test-family map | Protocol §5.1–§5.2 and §6.2 | Identify primary versus exploratory arms. |
| Table 3 | Primary statistical analysis plan | Protocol §6.1–§6.2 | Keep corpus-separated Holm families intact. |
| Table 4 | Master 20-test tiered results table | Final §2 | Include all tiers and no reclassification. |
| Table 5 | Aggregate CIC descriptive telemetry | Final §3.1 | Label secondary/exploratory metrics correctly. |
| Table 6 | Limited Edge descriptive summary | Final §3.2 | Restrict to committed per-file highlights; do not reconstruct a full per-file table. |
| Table 7 | Integrity and audit summary | Protocol §7; Audit §1–§3 | Separate integrity evidence from efficacy claims. |
| Figure 1 | Conceptual E6/C1-C2-C3 schematic | Protocol §4.1 | Diagram asset is `[MISSING]`; draw only after researcher-approved design work. |
| Figure 2 | Edge Design-B versus Design-A split schematic | Protocol §3.2 | Use documented split mechanics only. |
| Figure 3 | Forest plot of 20 mean differences and CIs | Final §2 | Build only from committed aggregate values. |
| Figure 5 | Aggregate minority-aware falsification plot | Final §2–§3.1 | No per-seed depiction or implied per-run distribution. |
| Figure 7 | Limited Edge feature-sensitivity plot | Final §3.2 | Include only aggregate highlights in the committed report. |

### 4.2 Not buildable under current authorization

| Asset | Missing input / authorization boundary | Required status |
|---|---|---|
| Per-seed paired `F2 E6-S5` plot | Per-seed values are not in committed documentation. | Omit. No experiment-output access authorized. |
| Per-round `R1–R10` performance plot | `round_logs` are not in committed documentation. | Omit. No experiment-output access authorized. |
| Full per-file Edge table/plot | Full per-file values are not in committed documentation. | Omit or use only the limited committed highlights. |
| Any dataset sample, raw-feature, or output-derived visualization | Datasets and experiment outputs are outside the approved evidence boundary. | Do not access or create. |

## 5. Citation and Missing-Information Register

| Topic | Status | Required action before manuscript drafting/submission |
|---|---|---|
| CICIoT2023, Edge-IIoTset, FedAvg, FedProx, Krum, Byzantine robust aggregation | Existing verified bibliography keys identified by the package. | Retain and cite only as applicable. |
| Drift detection / PSI / Page-Hinkley | `[CITATION NEEDED]` | Researcher verifies source and supplies bibliographic entry. |
| Continual replay | `[CITATION NEEDED]` | Researcher verifies source and supplies bibliographic entry. |
| Holm-Bonferroni and Wilcoxon | `[CITATION NEEDED]` | Researcher verifies source and supplies bibliographic entry. |
| Protocol shortcuts / dataset artifacts | `[CITATION NEEDED]` | Researcher verifies source and supplies bibliographic entry. |
| Per-seed, per-round, and full per-file values | `[MISSING]` from committed documents | Do not obtain under current authorization; omit dependent assets. |
| Venue/page limit | `[MISSING]` | Researcher decision required. |
| Release policy | Pending institutional/IP approval | No release statement beyond controlled/pending status. |

## 6. Open Researcher Decisions

1. **Venue and page limit:** pending; preserve venue-neutral structure.
2. **Future append-only clarification:** may be considered for documented errata only with separate authorization; do not alter frozen artifacts now.
3. **Future recoupled replay study:** may be scoped as a new hypothesis only; it has no established efficacy in GAP-5.
4. **Future access to outputs:** not authorized for this outline. Any future access must be separately approved and read-only.
5. **Verified literature additions:** researcher verification is required before adding any citation beyond the existing verified keys.

## 7. Outline Completion Criteria Before Full Drafting

- A venue/page-limit decision or an explicit venue-neutral drafting instruction.
- Researcher-verified references for all `[CITATION NEEDED]` placeholders that will be used.
- A decision on whether committed aggregate-only figures are sufficient; absent new authorization, retain the omissions listed in §4.2.
- Continued use of the frozen protocol, reports, audit, ledger, and package as the only GAP-5 evidence basis.
