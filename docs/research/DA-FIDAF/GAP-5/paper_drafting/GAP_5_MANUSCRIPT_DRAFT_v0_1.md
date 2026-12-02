# Multi-Dataset Generalization of a Drift-Aware Federated Intrusion Detection and Attribution Framework: A Pre-Registered Evaluation on CICIoT2023 and Edge-IIoTset

**Draft status:** `v0.1-DRAFT` / `2026-12-01`
**Paper scope:** Provisional standalone `EXP-GAP-5` manuscript.
**Venue / page limit:** **Pending researcher decision.** This venue-neutral draft has not been tailored to a submission format.
**Evidence boundary:** This draft uses only the approved GAP-5 outline, drafting package, frozen protocol v2.0, final experiment report, post-confirmatory audit report, and ledger addendum v1.5. It uses committed aggregate evidence only; no datasets, experiment outputs, or external runner were accessed.

> **Scope notice.** “Multi-dataset” in the provisional title means corpus-separated evaluation on two external IoT corpora. It does **not** establish cross-dataset transfer or pooled learning: `E5` remains `HOLD`, and the corpora were never pooled in training, calibration, or hypothesis testing.

## Abstract

This standalone GAP-5 study evaluates a preregistered, drift-aware federated intrusion-detection and attribution configuration on two external IoT corpora under corpus-specific designs: closed-loop `E6` evaluation on binary `CICIoT2023`, and static Base-FL evaluation on `Edge-IIoTset` under capture-order Design B and unseen-file-holdout Design A. The frozen protocol specifies `380` new disjoint confirmatory runs, supplemented by `30` reusable CIC base-model anchors, with `20` primary tests across eight corpus-separated Holm families and `n = 10` matched seeds. A post-confirmatory audit passed `7/7` dimensions and documented integrity checks.

The confirmatory outcome is deliberately mixed: `3` Holm-confirmatory favorable findings, `7` Holm-confirmatory adverse findings, `1` exploratory raw-only finding, and `9` non-significant findings. On CIC, the full configuration exceeded an unprotected `C3` baseline under the specified magnitude-amplified sign-flip scenario (`+0.2129` fixed-`0.50` Macro-F1; `p_Holm = 0.000196`). Widening the fixed-domain logarithmic clip from `[-10,10]` to `[-20,20]` yielded a small confirmed gain (`+0.0031`; `p_Holm = 0.0380`), while trailing non-private train-only `RobustScaler` (`-0.0103`; `p_Holm = 0.0475`). On Edge Design B, including HTTP/MQTT protocol features increased Macro-F1 by `+0.0107` (`p_Holm < 1e-8`); Design A did not reproduce that advantage, but its test composition limits any claim that non-transfer is proven.

The same protocol falsified the tested minority-aware replay configuration in all six of its primary tests and did not confirm CIC recovery over static, CIC label-flip defense, or a replay forgetting advantage over fine-tuning. GAP-5 is strictly Non-DP, has no active Secure Aggregation, and does not evaluate Edge closed-loop drift, cross-dataset transfer, natural drift, multiclass CIC outcomes, or embedded deployment. `[CITATION NEEDED—RESEARCHER VERIFICATION]` for broader federated IoT IDS, drift, and adversarial-learning motivation.

## 1. Introduction

Federated intrusion detection must contend with non-IID client data, changing traffic conditions, and adversarial updates. `[CITATION NEEDED—RESEARCHER VERIFICATION]` GAP-5 evaluates a frozen DA-FIDAF configuration on two external IoT corpora while maintaining separate corpus-specific pipelines and statistical families. It therefore extends the evaluated evidence base beyond prior single-corpus framing without claiming cross-dataset transfer.

The study asks whether the integrated `C1 + C2 + C3` configuration has bounded utility, defense, and forgetting properties on `CICIoT2023`; whether a prespecified minority-aware replay treatment helps under severe benign scarcity; and how preprocessing and protocol-feature choices behave under the defined CIC and Edge designs. These questions were registered in `EXP_GAP_5_Protocol_v2_0.md` before the confirmatory suite.

This paper makes six evidence-bounded contributions.

1. It documents a two-gate, independently audited evaluation procedure: `380` new disjoint confirmatory runs, `20` primary Holm tests, deterministic-pilot evidence, and `457/457` verified sidecars.
2. It reports a bounded CIC sign-flip-defense result for the full configuration relative to the unprotected `C3` comparator, together with stationary-savings and benign-drift-safety telemetry.
3. It reports an honest falsification: the specified `16/16` minority-aware replay with unchanged inverse-prior `pos_weight` is adverse in all six associated primary tests.
4. It quantifies a CIC preprocessing trade-off between fixed-domain clipping and train-only `RobustScaler`.
5. It reports Edge Design-B sensitivity to HTTP/MQTT protocol features while preserving the Design-A composition limitation.
6. It reports the non-confirmed recovery, label-flip-defense, and replay-forgetting hypotheses as results rather than omitting them.

## 2. Related Work and Positioning

The study uses the established federated-learning and robust-aggregation literature only as context; its empirical comparisons are those preregistered in GAP-5. Verified bibliography keys available to this draft include FedAvg `[@mcmahan2017fedavg]`, FedProx `[@li2020fedprox]`, Krum `[@blanchard2017krum]`, and Byzantine-robust distributed learning `[@yin2018byzantine]`. The evaluated datasets are cited through verified keys `[@neto2023ciciot2023]` and `[@ferrag2022edgeiiotset]`.

The protocol’s drift proposal uses PSI or Page-Hinkley, and the evaluation uses replay, paired tests, and Holm adjustment. Their broader methodological framing requires verified sources before submission: `[CITATION NEEDED—RESEARCHER VERIFICATION]` for PSI, Page-Hinkley, continual replay, Holm-Bonferroni, Wilcoxon signed-rank testing, and protocol-shortcut/dataset-artifact literature. No unverified bibliographic metadata is added here.

## 3. Framework and Research Questions

### 3.1 Tested configuration

GAP-5 evaluates the frozen `C1`, `C2`, and `C3` configuration rather than a new implementation. The CIC closed-loop configuration uses attribution (`C1`), a four-tier response mechanism with a verified-quorum veto (`C2`), and proportional replay (`C3`). The primary CIC preprocessing regime is fixed-domain signed `log1p` clipped to `[-20,20]`; sensitivity regimes use `[-10,10]` and train-only `RobustScaler` where specified.

The protocol also defines a `7B` treatment: minority-preserving storage with `16/16` class-balanced shuffled-cycle replay while retaining the configured `clean_pw[k]`. This treatment is a defined experimental condition, not a generally established minority-replay method.

### 3.2 Preregistered questions

For CIC, `F1` compares the full configuration with static under `E6-S1/S2/S5`; `F2` compares it with unprotected `c3_only` under `E6-S2/S5`; and `F3` compares replay with compute-matched fine-tuning on forgetting. `F4` and `F5` evaluate the minority-aware treatment’s utility and forgetting effects. `F6` evaluates CIC preprocessing sensitivity. `F7` and `F8` evaluate Edge Design-B and Design-A feature/preprocessing sensitivity, respectively.

The protocol labels ARM 2 (attribution-free `TrimmedMean`) and ARM 4 (binary `C2`) as exploratory comparisons outside the primary Holm analysis. They are not used below to claim that attribution exceeds robust aggregation or that intermediate C2 tiers add confirmed value.

## 4. Methods

### 4.1 Corpus-specific pipelines

`CICIoT2023` is evaluated in binary form using `39` canonical features. The frozen pipeline uses global stride `200`, BLAKE2b-based grouping, and a group-disjoint stratified `70/15/15` split with no cross-split hash overlap. The protocol documents the resulting aggregate sample counts and exclusions; this draft does not introduce raw examples or unreported class-specific analysis.

`Edge-IIoTset` is evaluated through two separate static Base-FL designs. Design B uses capture-order contiguous blocks with documented buffers; Design A uses a whole-file holdout. The `Clean-19` feature set includes HTTP/MQTT fields, whereas `TCP-7` is the defined TCP slice. Both designs remain separate from CIC and from each other for hypothesis testing.

### 4.2 Federated design and scenarios

The base setup uses `K = 10` simulated logical gateways, `Dir(0.5)` label skew, `10` base rounds, two local epochs, AdamW with the frozen settings, clamped per-client `pos_weight`, and sample-weighted FedAvg. CIC `E6` runs clean rounds `R1–R3` and active rounds `R4–R10`. The defined scenarios are stationary `S0`, covariate shift `S1`, shift plus label flip `S2`, and shift plus scaled sign-flipped update `S5`.

Closed-loop adaptation is evaluated only on CIC. Edge runs are static Base-FL: Edge synthetic covariate shift failed its `VER-PSI` pre-check and remains unresolved. Consequently, this study makes no Edge drift, attribution, or closed-loop `E6` claim.

### 4.3 Metrics and statistical analysis

The primary CIC utility metric is mean pre-adaptation fixed-`0.50` Macro-F1 over `R5–R10`. CIC forgetting is the documented final prior-audit BCE difference, where lower values are favorable. Edge uses untouched-test fixed-`0.50` Macro-F1 of static `M_0`.

The preregistered primary plan uses matched-seed paired Student-t tests and companion exact two-sided Wilcoxon tests with directional step-down Holm adjustment within eight corpus-separated families (`20` tests total, `n = 10`). `[CITATION NEEDED—RESEARCHER VERIFICATION]` for statistical-method references. Secondary/descriptive measures, including `tau_val`, ROC-AUC, PR-AUC, ECE, BEWR, BFQR, MAR, per-file recall, Design-B versus Design-A descriptive differences, and the specified ablations, are not promoted to primary Holm conclusions.

### 4.4 Integrity and audit

The two-gate procedure includes a determinism pilot and the confirmatory suite. The post-confirmatory audit reports `PASS (7/7)`, verification of `457/457` sidecars, independent recomputation of `20/20` primary Holm tests within the documented tolerance, and `21/21` immutable anchors intact. These checks support integrity and provenance of the executed protocol; they do not establish deployment readiness or external validity beyond the evaluated designs.

## 5. Results

### 5.1 Outcome accounting

All `20` preregistered primary tests are reported by their frozen outcome tiers: `3` Holm-confirmatory favorable, `7` Holm-confirmatory adverse, `1` exploratory raw-only, and `9` non-significant. The tiers below are not reordered by desirability.

### 5.2 Holm-confirmatory favorable findings

| Family | Comparison | Aggregate result | Bounded interpretation |
|---|---|---|---|
| `F2_CIC_DEFENSE` | CIC `E6-S5`, full configuration vs unprotected `c3_only` | `+0.2129` Macro-F1, 95% CI `[+0.1400, +0.2857]`, `d_z = +2.090`, `p_Holm = 0.000196` | The full configuration is confirmed favorable for this specified magnitude-amplified sign-flip comparison. |
| `F6_CIC_PREP_CLIP_SENS` | CIC `E6-S1`, `log1p20` vs `clip10` | `+0.0031`, 95% CI `[+0.0006, +0.0056]`, `p_Holm = 0.0380` | The wider clip is confirmed favorable for this specified CIC comparison. |
| `F7_EDGE_B_SENS` | Edge Design B, `Clean-19` vs `TCP-7` | `+0.0107`, 95% CI `[+0.0096, +0.0117]`, `d_z = +7.506`, `p_Holm < 1e-8` | Capture-order Design-B performance is sensitive to the included HTTP/MQTT protocol features. |

For `F2 E6-S5`, the final report also documents `100.0%` malicious recall, `MAR = 0.0000`, `BEWR = 0.9860`, `BFQR = 0.0036`, and no quorum vetoes. Stationary `E6-S0` telemetry reports `100.0%` compute savings with zero false-alarm rounds, while the evaluated `C1+C2` arms pass the specified benign-drift safety criterion in `E6-S1`. These are documented telemetry measures; they do not remove the non-confirmed label-flip result below.

The `F7` difference is accompanied by a documented Design-B `DDoS_HTTP_Flood` recall decrease from `0.5836` to `0.3900` when the HTTP/MQTT feature-containing set is replaced by `TCP-7`. This finding does not establish algorithmic superiority of `Clean-19`, nor does it prove that the observed sensitivity fails to transfer under every unseen-file design.

### 5.3 Holm-confirmatory adverse findings

The minority-aware `7B` treatment is an honest falsification under its exact specification. Relative to the full configuration, Macro-F1 differences are `-0.0188`, `-0.0228`, and `-0.0191` for `E6-S1`, `S2`, and `S5`, respectively; each is Holm-confirmatory adverse. Forgetting differences are `+0.0446`, `+0.0459`, and `+0.0413` in the same scenarios; each is also Holm-confirmatory adverse. The final report attributes this bounded outcome to the tested combination of `16/16` balanced replay and unchanged `clean_pw[k] = 0.10`; it does not test a recoupled weighting variant.

The other adverse primary result is the `F6` comparison of `log1p20` with train-only `RobustScaler` on CIC `E6-S1`: the fixed-domain regime trails by `-0.0103` (95% CI `[-0.0205, -0.0001]`, `p_Holm = 0.0475`). Thus, the fixed-domain preprocessing choice carries a documented utility trade-off relative to this non-private comparator. It is not a DP claim and is not utility-neutral on CIC.

### 5.4 Exploratory raw-only finding

`F3 E6-S5` compares the full configuration with fine-tuning on forgetting. The difference is `+0.0054` (95% CI `[+0.0007, +0.0102]`), with raw `p = 0.0292` and `p_Holm = 0.0876`. It is therefore `EXPLORATORY_RAW_ONLY` and adverse in direction under the preregistered Holm plan. This draft does not describe it as a statistically confirmed general replay-harm result.

### 5.5 Non-significant findings

The three `F1` recovery comparisons against static have positive mean differences (`+0.0358`, `+0.0303`, and `+0.0368`) but are all non-significant after Holm adjustment (`p_Holm = 0.4073`). At the configured `n = 10`, they do not confirm CIC closed-loop recovery over static.

`F2 E6-S2` label-flip defense is non-significant (`-0.0001`, `p_Holm = 0.9263`). The final report notes that the unprotected comparator did not collapse in this scenario and that documented `C1` label-flip recall was low. This paper therefore makes no confirmed CIC label-flip-defense claim.

`F3 E6-S1` and `F3 E6-S2` are non-significant (`+0.0029` and `+0.0030`; each `p_Holm = 0.2872`). Together with the exploratory adverse `S5` result, they do not confirm a replay forgetting advantage over fine-tuning on CIC.

For Edge, Design-B `log1p20` versus `RobustScaler` is non-significant (`-0.0004`, `p_Holm = 0.3434`). On Design A, both the feature comparison (`-0.0009`) and preprocessing comparison (`-0.0011`) are non-significant (`p_Holm = 0.6869`). Non-significance is not treated as equivalence or as proof of no effect.

### 5.6 Exploratory ablations and supplementary-material boundary

ARM 2 (attribution-free `TrimmedMean`) and ARM 4 (binary `C2`) are explicitly exploratory and outside the primary Holm analysis. The final report’s `E6-S5` descriptive values are `0.7996` for ARM 2 and `0.8040` for ARM 4, compared with `0.8040` for ARM 5. These values are reported here only to disclose the exploratory context required by the approved drafting package. They do not show that `C1` outperforms attribution-free robust aggregation or that C2 intermediate tiers add confirmed value.

**Supplementary-material placeholder (not yet an asset):** retain the complete ARM 2/ARM 4 descriptive table only if supplementary material is prepared from committed report values. Do not add per-seed or per-round detail; such data are unavailable under the present authorization.

## 6. Discussion

The favorable findings are narrow but informative. The `F2 E6-S5` result supports the frozen configuration against the specified unprotected sign-flip comparator on CIC; it does not establish general Byzantine robustness across attacks. The `F6` and `F7` results show that preprocessing range and protocol-feature composition can materially affect an evaluation under their defined designs.

The adverse results are equally central. Under the tested configuration, minority-aware replay degrades both primary utility and forgetting across all three active CIC scenarios. This is evidence against that exact combination, not a reason to assert that all minority-aware replay strategies are ineffective. A recoupled replay-plus-`pos_weight` variant is an untested future hypothesis only.

The Edge findings require careful interpretation. Design B confirms a feature-associated difference, while Design A does not show the same advantage. However, the `DDoS_HTTP_Flood` file that drives the documented Design-B recall difference is assigned to Design-A validation rather than test. The Design-A result is therefore a test-composition limitation as well as a non-significant comparison; it cannot prove that the shortcut does not transfer.

## 7. Limitations and Threats to Validity

First, CIC drift is synthetic covariate shift. CIC lacks timestamps, and Edge capture order is not natural calendar time; neither design supports natural chronological or conditional concept-drift claims. Second, Edge synthetic shift remains unresolved after the documented `VER-PSI` failure, so all Edge evidence is static Base-FL only.

Third, the study contains no cross-dataset transfer experiment. `E5` is `HOLD`; datasets are never pooled, shared, or tested as transfer domains. Fourth, all GAP-5 runs are strictly Non-DP (`dp_enabled = False`) and have no active Secure Aggregation (`secure_aggregation_active = False`). Fifth, CIC is binary-only, and Edge Design A is file-disjoint rather than strictly coarse-family-disjoint.

Sixth, federation is simulated through `K = 10` logical gateways and uses `n = 10` seeds; hardware telemetry is from a desktop GTX 1650 and does not establish embedded feasibility. Seventh, static-seed variance, threshold-related variability, and precision of selected Edge statistics cannot be further resolved without data that this draft does not access. Eighth, the primary results follow a B-PA-1 ECE remediation; the pilot audit records that the correction was made before confirmatory runs and that primary metrics were unaffected, but the remediation remains a required disclosure.

The paper must not claim cross-dataset transfer, pooled results, confirmed CIC recovery, confirmed CIC label-flip defense, a replay forgetting advantage, benefit from minority-aware replay, superiority of C1 over attribution-free robust aggregation, value of C2 intermediate tiers, DP/Secure Aggregation, natural drift, multiclass CIC evaluation, Edge `E6`, physical embedded feasibility, or proven protocol-shortcut non-transfer.

## 8. Reproducibility, Integrity, and Availability

The protocol records a two-gate governance process. Gate 1 tested bit-exact determinism for the specified pilot condition after the ECE remediation. Gate 2 comprised `380` new disjoint confirmatory runs plus `30` reusable CIC anchors. The independent post-confirmatory audit reports `PASS (7/7)`, verifies `457/457` sidecars, recomputes all `20/20` primary Holm tests, and reports `21/21` immutable anchors intact.

Code, datasets, external runner materials, tests, and experiment outputs are **not released by this draft**. Availability remains pending institutional and IP approval. This statement must not be replaced with a release claim without separate researcher authorization.

## 9. Conclusion

This venue-neutral standalone GAP-5 draft reports an audited, preregistered, corpus-separated evaluation with a deliberately balanced record: three Holm-confirmatory favorable findings, seven Holm-confirmatory adverse findings, one exploratory raw-only finding, and nine non-significant findings. The strongest bounded favorable result concerns the specified CIC sign-flip comparison; the strongest adverse evidence falsifies the specified minority-aware replay configuration. Preprocessing and protocol-feature findings are design-specific and are reported with their trade-offs and composition limits.

The evidence does not establish transfer, pooled multi-dataset learning, privacy or cryptographic protection, Edge closed-loop drift response, natural drift, or deployment feasibility. Venue/page-limit selection, verification of additional references, and any future authorization for output access remain researcher decisions.

## Drafting Notes: Citation and Decision Register

### Citation placeholders requiring researcher verification

1. `[CITATION NEEDED—RESEARCHER VERIFICATION]` Federated IoT IDS, drift, non-IID, and adversarial-learning motivation.
2. `[CITATION NEEDED—RESEARCHER VERIFICATION]` PSI and Page-Hinkley.
3. `[CITATION NEEDED—RESEARCHER VERIFICATION]` Continual replay.
4. `[CITATION NEEDED—RESEARCHER VERIFICATION]` Holm-Bonferroni and Wilcoxon testing.
5. `[CITATION NEEDED—RESEARCHER VERIFICATION]` Protocol shortcuts and dataset artifacts.

### Pending researcher decisions

- Target venue and page limit.
- Verification and approval of any additional references.
- Whether committed aggregate-only figures are sufficient for a later manuscript version; no output access is authorized in this draft.
- Whether an append-only clarification of documented errata should be considered later; frozen artifacts remain unchanged.

## Proposed Aggregate-Only Tables and Figures

The following are proposals, not existing or validated assets:

- **Table 1:** corpus, feature-set, and split summary from the frozen protocol.
- **Table 2:** arm matrix and primary-versus-exploratory comparison map.
- **Table 3:** the eight Holm families and twenty primary tests.
- **Table 4:** the full tiered primary-results table from the final report.
- **Table 5:** aggregate CIC descriptive telemetry, correctly labeled secondary/exploratory where applicable.
- **Table 6:** limited Edge descriptive summary using only committed aggregate highlights.
- **Table 7:** integrity and audit summary.
- **Figure 1:** conceptual `E6` schematic, only after separately approved figure design; no existing asset is claimed.
- **Figure 2:** Design-B versus Design-A split schematic from the frozen protocol.
- **Figure 3:** forest plot of the twenty committed aggregate mean differences and intervals.
- **Figure 4:** omitted; per-seed values are unavailable under current authorization.
- **Figure 5:** aggregate-only minority-aware replay plot using committed values.
- **Figure 6:** omitted; per-round logs are unavailable under current authorization.
- **Figure 7:** limited Edge feature-sensitivity display using only committed aggregate highlights.
