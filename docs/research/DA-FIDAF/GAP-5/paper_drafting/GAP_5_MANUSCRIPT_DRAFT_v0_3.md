# Multi-Dataset Generalization of a Drift-Aware Federated Intrusion Detection and Attribution Framework: A Pre-Registered Evaluation on CICIoT2023 and Edge-IIoTset

## Abstract

We present a pre-registered, independently audited, corpus-separated evaluation of the Drift-Aware Federated Intrusion Detection and Attribution Framework (DA-FIDAF) across two external Internet of Things (IoT) intrusion corpora: binary `CICIoT2023` under the closed-loop drift-adaptation and attribution protocol (`E6`), and `Edge-IIoTset` under standalone base federated learning (`Base-FL`) using both capture-order (`Design B`) and whole-file holdout (`Design A`) splits. In accordance with our frozen pre-registration protocol (`EXP-GAP-5 v2.0`, corresponding to program gap `GAP-5`), we executed `380` new disjoint confirmatory runs (`320` `CICIoT2023` closed-loop trajectories and `60` standalone `Edge-IIoTset` static runs), supplemented by `30` reusable `CICIoT2023` base-model checkpoints, and evaluated `20` primary hypotheses across eight strictly corpus-separated Holm-Bonferroni families (`n = 10` matched seeds, `df = 9`). An independent post-confirmatory audit passed all `7/7` verification dimensions.

The confirmatory record is intentionally mixed: `3` Holm-confirmatory favorable findings, `7` Holm-confirmatory adverse findings, `1` exploratory raw-only adverse finding, and `9` non-significant findings. On `CICIoT2023`, the full configuration outperformed an unprotected continual-replay baseline under magnitude-amplified sign-flipping (`+0.2129` fixed-`0.50` Macro-F1; `95% CI [+0.1400, +0.2857]`; `p_Holm = 0.000196`). Widening zero-data-dependent signed logarithmic clipping from `[-10, 10]` to `[-20, 20]` yielded a confirmed `+0.0031` gain (`p_Holm = 0.0380`) while trailing non-private train-only `RobustScaler` (`-0.0103`; `p_Holm = 0.0475`). On `Edge-IIoTset` `Design B`, including HTTP/MQTT protocol features increased Macro-F1 by `+0.0107` (`p_Holm < 1e-8`), whereas `Design A` showed no confirmed advantage (`-0.0009`, non-significant) subject to a test-composition limitation. Conversely, the tested minority-aware balanced-replay treatment was falsified in all `6/6` primary tests, and `CICIoT2023` recovery over static, label-flip defense, and replay forgetting advantage were not confirmed. All runs are strictly non-differentially private (`Non-DP`), without Secure Aggregation, cross-dataset transfer (`E5: HOLD`), or embedded-hardware benchmarking.

---

## 1. Introduction

Federated intrusion detection in Internet of Things (IoT) networks must contend with non-identically distributed (non-IID) client traffic, non-stationary concept drift, and adversarial model updates `[@nguyen2019diot; @kairouz2021advances; @gama2014survey]`. Recent empirical studies show that static trust-aware federated intrusion detection systems (FL-IDS) degrade under evolving traffic `[@alsamara2026xaifedids; @alhelou2026adaptive]`, while Byzantine sign-flipping adversaries can collapse unprotected federated averaging under heterogeneous IoT distributions `[@nayak2026byzantine]`. Prior stages of the Drift-Aware Federated Intrusion Detection and Attribution Framework (DA-FIDAF) evaluated `ToN-IoT` `[@moustafa2021toniot]` exclusively, leaving external multi-corpus behavior unverified.

To address this multi-dataset generalization gap (`GAP-5`), we evaluate the frozen DA-FIDAF configuration on two independent external IoT corpora—`CICIoT2023` `[@neto2023ciciot2023]` and `Edge-IIoTset` `[@ferrag2022edgeiiotset]`—chosen because they stress complementary failure modes: severe `42.24:1` attack-to-benign class imbalance and heavy-tailed feature scales in `CICIoT2023`, and protocol-specific (`MQTT`/`HTTP`) feature confounding in `Edge-IIoTset`. Throughout this study, "multi-dataset" denotes strictly corpus-separated evaluation: the corpora are never pooled in training, calibration, or hypothesis testing, and cross-dataset transfer (`E5`) remains on `HOLD`.

Before executing the confirmatory suite, we froze `EXP-GAP-5` Protocol `v2.0` to test three research questions: (1) on `CICIoT2023`, whether integrated attribution, tiered aggregation, and continual replay (`C1 + C2 + C3`) confirm fixed-`0.50` Macro-F1 recovery over a static model (`F1`), Byzantine/poisoning defense over unprotected replay (`F2`), and prior-audit forgetting protection over compute-matched fine-tuning (`F3`); (2) whether a pre-specified minority-aware replay variant (protocol option `7B`) improves utility (`F4`) or forgetting (`F5`) under `42.24:1` benign scarcity; and (3) how zero-data-dependent preprocessing (`F6`) and protocol-feature schemas (`F7`, `F8`) affect generalization across `CICIoT2023` and `Edge-IIoTset`.

This paper makes six evidence-bounded contributions:
1. A two-gate, independently audited, corpus-separated evaluation procedure (`380` new disjoint confirmatory runs, `20` primary Holm tests, bit-exact determinism pilot, and `457/457` verified `.sha256` sidecars).
2. Confirmation of bounded `CICIoT2023` sign-flip defense for `C1 + C2 + C3` relative to unprotected `C3`, accompanied by `100.0%` stationary compute savings and passing benign-drift safety telemetry.
3. An honest, pre-registered falsification demonstrating that `16/16` minority-aware balanced replay paired with unchanged inverse-prior class weighting (`clean_pw = 0.10`) degrades both Macro-F1 and forgetting across all `6/6` primary tests.
4. Quantification of a `CICIoT2023` preprocessing trade-off between fixed-domain logarithmic clipping (`[-20, 20]` vs. `[-10, 10]`) and non-private train-only `RobustScaler`.
5. Confirmation of capture-order `Edge-IIoTset` `Design B` sensitivity to HTTP/MQTT protocol features (`+0.0107` Macro-F1, `-0.1936` `DDoS_HTTP_Flood` recall drop), paired with transparent disclosure of `Design A`'s test-composition limitation.
6. Transparent reporting of non-confirmed hypotheses—`CICIoT2023` recovery over static (`F1`), label-flip defense (`F2`), and replay forgetting advantage (`F3`)—as bounded negative results.

---

## 2. Related Work and Positioning

Foundational federated optimization and Byzantine-robust aggregation methods include Federated Averaging (`FedAvg`) `[@mcmahan2017fedavg]`, `FedProx` `[@li2020fedprox]`, `Krum` `[@blanchard2017krum]`, and coordinate-wise trimmed-mean and median aggregation `[@yin2018byzantine]`. The external IoT corpora evaluated here are `CICIoT2023` `[@neto2023ciciot2023]` and `Edge-IIoTset` `[@ferrag2022edgeiiotset]`, extending prior single-corpus `ToN-IoT` `[@moustafa2021toniot]` baselines.

### 2.1 Federated Drift-Aware and Continual IoT Intrusion Detection

Recent federated IoT IDS frameworks explicitly address non-stationary traffic, continual adaptation, and heterogeneous clients. *Falcon* `[@yang2026falcon]` combines a CNN–BiLSTM–Attention backbone, Kullback–Leibler drift triggering, hybrid class balancing, and memory replay for consumer-centric IoT, while Carillo et al. `[@carillo2026federated]` formulate federated class-incremental network intrusion detection separating binary misuse detection from multi-class attack classification across multiple IoT corpora. Additional applied federated continual and drift-aware IoT IDS studies include `Fed-CLIDS` `[@yang2025fedclids]`, concept-matching federated continual learning `[@jiang2025concept]`, adaptive federated DDoS continual learning `[@benameur2025fcl]`, drift-adaptive device management `[@zhou2024driftadaptfl]`, `XAI-FedIDS` `[@alsamara2026xaifedids]`, and `FedTrident` `[@singh2026fedtrident]`. Simultaneous Byzantine attacks and concept drift in Industrial IoT (IIoT) federated learning have been examined via statistical drift checks and robust weighting `[@alhelou2026adaptive]`, alongside Byzantine-resilient edge IDS evaluation on `CICIoT2023` and `Edge-IIoTset` `[@nayak2026byzantine]`.

DA-FIDAF `GAP-5` does **not** claim to be the first federated continual or incremental IoT IDS. Instead, it differentiates itself through (i) closed-loop drift-versus-Byzantine attribution (`C1 + C2`) under simultaneous covariate shift and adversarial updates, (ii) pre-registered falsification of uncoupled minority-aware replay under `42.24:1` class imbalance, and (iii) leakage-free multi-corpus preprocessing and protocol-shortcut auditing.

### 2.2 Drift Detection, Continual Replay, Statistical Testing, and Shortcut Artifacts

Methodologically, our closed-loop drift trigger combines the Population Stability Index (PSI)—whose statistical properties are formalized by Yurdakul and Naranjo `[@yurdakul2020psi]` and applied to IIoT federated drift monitoring by Alhelou et al. `[@alhelou2026adaptive]`—with the Page-Hinkley cumulative-sum change-point test founded by Page `[@page1954continuous]` and Hinkley `[@hinkley1971inference]`. Continual rehearsal draws on foundational continual-learning and experience-replay literature `[@parisi2019continual; @rolnick2019replay]`. For multi-hypothesis statistical control, we apply the original step-down Holm procedure `[@holm1979simple]` and exact Wilcoxon signed-rank test `[@wilcoxon1945individual]`, complementing matched-seed Holm and Wilcoxon practices in recent FL-IDS evaluations `[@nayak2026byzantine; @alsamara2026xaifedids]`. Finally, our `Edge-IIoTset` `Clean-19` versus `TCP-7` sensitivity audit is motivated by shortcut learning `[@geirhos2020shortcut]`, machine-learning-for-security evaluation pitfalls `[@arp2022dos]`, and documented network IDS dataset artifacts `[@engelen2021troubleshooting]`, which directly motivate pre-registered families `F7` and `F8` below.

---

## 3. Framework and Research Questions

### 3.1 Tested DA-FIDAF Configuration

`EXP-GAP-5` evaluates the frozen `C1 + C2 + C3` DA-FIDAF configuration without introducing ad hoc tuning. All corpora share the lightweight `CompactMLP` backbone: `Linear(in_dim, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)`, yielding `4,865` parameters (`19,460 B`) for `CICIoT2023` (`in_dim = 39`), `3,585` parameters (`14,340 B`) for `Edge-IIoTset Clean-19` (`in_dim = 19`), and `2,817` parameters (`11,268 B`) for `Edge-IIoTset TCP-7` (`in_dim = 7`).

On `CICIoT2023`, closed-loop adaptation (`E6`) executes a six-phase round loop (Figure 1, conceptual schematic):
1. **Benign Prequential Evaluation (Phase 1):** Before adaptation in round $t$, the server evaluates global model $M_{t-1}$ across all `K = 10` clients on unmodified benign environment streams $S_{t,k}$, logging fleet fixed-`0.50` Macro-F1 and per-client unweighted Binary Cross-Entropy (`BCE`).
2. **Local Drift Proposals (Phase 2):** Each honest client computes feature-wise `PSI` (`psi_threshold = 0.25`, `5` bins fitted on row-disjoint client-local validation reference data) and updates a `Page-Hinkley` detector (`delta = 0.005`, `threshold = 0.10`, `min_samples = 3`) on its pre-adaptation `BCE`, proposing adaptation if either triggers. Attackers (`k ∈ {0, 1}` in `E6-S2`/`E6-S5`) submit adversarial drift votes while keeping Phase 1 ground truth uncontaminated.
3. **Raw Quorum Gate (Phase 3):** If fewer than `q_min = 3` clients propose adaptation, `0` clients train (`0` steps, `0 B` payload, $M_t = M_{t-1}$), preserving stationary efficiency.
4. **Local `C3` Continual Adaptation (Phase 4):** When $|\mathcal{A}_t^{\text{cand}}| \ge 3$, participating clients run `N_adapt_steps = 8` local `AdamW` steps (`lr = 2e-3`, `weight_decay = 1e-4`, `clip_grad_norm_(5.0)`, `batch_size = 64`, `512` sample presentations per client-round). The primary configuration (`ARM 5`) uses proportional experience replay (`32` current + `32` replay samples per step from a frozen local reservoir `B_k`, `cap = 500`) `[@parisi2019continual; @rolnick2019replay]`; the compute-matched fine-tuning comparator (`ARM 3`) uses `64` current / `0` replay samples.
5. **Frozen `C1 v3` Attribution & `C2` Four-Tier Aggregation (Phase 5):** The frozen zero-role-isolated `C1 v3` attributor evaluates submitted client updates against a disjoint validation probe (`D_val_probe = 1,200` rows) using locked score thresholds **`0.75 / 1.15 / 1.65`**, assigning each client to one of four `C2` response tiers: `Quarantine` (weight `0.00`, triggered by catastrophic score or `strikes >= 2` at `>= 1.65`), `Hold` (`0.10`, score `>= 1.15`), `Downweight` (`0.35`, score `>= 0.75`), or `Accept` (`1.00`). If fewer than `3` clients receive `Accept` (`|A_t^acc| < 3`), **`C2` triggers a verified-quorum veto** ($M_t = M_{t-1}$, `0 B` downlink). Otherwise, kept updates are weighted by $w_k^{\text{eff}} = w_{t,k}^{\text{attr}} \cdot |S_{t,k}|$ and aggregated via **`0.5 · WeightedFedAvg + 0.5 · TrimmedMean(0.15)`** when `|kept| >= 5` (else `WeightedFedAvg`).
6. **Commit & Selective Reset (Phase 6):** On committed rounds, $M_t$ is broadcast and `Page-Hinkley` detectors reset strictly for accepted clients.

![Fig. 1. Six-phase closed-loop E6 adaptation round architecture on CICIoT2023.](phase6_aggregate_visuals/fig1_e6_closed_loop_architecture.pdf)

*Figure 1 (Conceptual Schematic).* Six-phase closed-loop `E6` adaptation round on `CICIoT2023` (`K = 10`, `R1–R3` clean, `R4–R10` active). Source asset: `fig1_e6_closed_loop_architecture.pdf` (Protocol `v2.0` §4.1–§4.2).

**Minority-Aware Replay Variant (`7B`, `ARM 6`):** To test whether minority-preserving rehearsal mitigates `CICIoT2023`'s `42.24:1` benign scarcity, protocol option `7B` (`c3_minority_aware`) constructs `B_k` without replacement by allocating up to `<= 250` unique minority rows and filling the remainder up to `500` with majority rows. During Phase 4, two-class reservoirs draw fixed **`16/16` class-balanced shuffled-cycle replay half-batches** (explicitly permitting within-step wrap-around when `1 <= |B_{k,c}| < 16`, tracked via `n_small_class_pools_lt16`), while retaining the unchanged `clean_pw[k]` class-weighting rule (`clean_pw[k] = min(10.0, max(0.1, n_neg / n_pos))`, clamped at `0.10` for `42:1` attack-heavy clients) for single-factor attribution against `ARM 5`.

### 3.2 Pre-Registered Research Questions and Exploratory Ablations

Eight strictly corpus-separated Holm families map directly to our research questions: `F1` (`full_dafidaf` vs. `static` on `E6-S1/S2/S5`), `F2` (`full_dafidaf` vs. unprotected `c3_only` on `E6-S2/S5`), `F3` (`full_dafidaf` vs. `fine_tune` on forgetting), `F4`/`F5` (`7B` minority-aware vs. `full_dafidaf` on utility and forgetting), `F6` (`CICIoT2023` preprocessing clip and scaler sensitivity on `E6-S1`), and `F7`/`F8` (`Edge-IIoTset` `Design B` and `Design A` feature/scaler sensitivity). Arms `ARM 2` (attribution-free `TrimmedMean(0.20)` `[@yin2018byzantine]`) and `ARM 4` (binary `0/1` `C2` without intermediate tiers) are pre-registered strictly as exploratory ablations outside primary Holm inference.

---

## 4. Methods

### 4.1 Corpora and Deterministic Leakage-Free Pipelines

All corpus partitions, feature schemas, and integrity guards are locked in Table 1.

**`CICIoT2023` (`PARTITION_ID = 51`):** Across `63` merged CSV shards (`45,019,234` valid rows, `9` malformed rows skipped), uniform global striding (`stride = 200`, no tail truncation) yields `225,097` rows across `39` canonical IEEE-754 little-endian `<f8` features. Grouping by `BLAKE2b-128` 39-feature hashes drops `3` binary-conflict groups (`12` rows), retaining `225,085` binary rows (`189,779` groups; `5,206` Benign / `219,879` Attack; `42.24:1`; `6,540` intra-Attack raw-34 conflict groups retained under binary consensus). Greedy stratified group-disjoint splitting (`70/15/15`) followed by ascending index sorting produces `Train = 157,559`, `Val = 33,763`, and `Test = 33,763` with **`0` cross-split feature-hash overlap**. Each seed splits `Train` (`85/15`) into `D_fl_train = 133,925` and `D_prior_audit = 23,634`, and partitions `Val` into `D_val_cal = 5,065`, `D_val_psi_ref = 5,064`, `D_val_probe = 1,200`, and `10` round streams `S_1..S_10` (`~1,857` rows/round). `X_test` (`33,763`) remains `100%` untouched during training, calibration, PSI, probing, and adaptation.

**`Edge-IIoTset` (`Design B` `52` & `Design A` `54`):** From `24` raw CSVs, `19` integrity-verified files (`8` Normal sensor + `11` Attack) are retained (`4` integrity-failed CSVs and all-zero `DDoS_ICMP_Flood` excluded). Two feature schemas isolate protocol confounding: `Clean-19` (`d = 19`, including `ARP`, `HTTP`, `TCP`, and `MQTT` fields with `0x` hex parsing) and `TCP-7` (`d = 7`, pure `TCP` slice `[4..10]`). Two strictly separated split designs are evaluated (Figure 2, split-design schematic):
- **`Design B` (Capture-Order Contiguous Blocks):** Each file is split `70/15/15` in capture order after discarding **`buf = int(0.02 * N_raw)`** rows at each internal boundary (`Train | 2% buf | Val | 2% buf | Test`), guarded by a live fail-closed assertion **`buf >= max_timestamp_inversion_span(file) + 1`** verified on all `19/19` files (minimum safety margin `+19` rows on `OS_Fingerprinting`). Proportional `25k/15k` per-file caps via deterministic `np.linspace` yield `346,450` rows (`242,514 / 51,967 / 51,969`).
- **`Design A` (Whole-File Disjoint Holdout):** Assigns `9` files to `Train` (`175,000`), `5` files to `Val` (`95,000`, notably containing `DDoS_HTTP_Flood_attack.csv`), and `5` unseen files to `Test` (`76,926`: `Heart_Rate`, `Sound_Sensor`, `OS_Fingerprinting`, `Ransomware`, `XSS`).

| Corpus (`ID`) | Evaluation Mode & Split Design | Feature Schema (`Params`) | Train (B / A) | Val (B / A) | Test (B / A) | Total Kept & Ratio | Integrity Guard |
|---|---|---|---:|---:|---:|---|---|
| **`CICIoT2023`** (`51`) | Closed-loop `E6` (binary); `stride=200`; `BLAKE2b-128` hash-grouped `70/15/15` | Canonical `39` (`4,865`) | `157,559` (`3,644` / `153,915`) | `33,763` (`781` / `32,982`) | `33,763` (`781` / `32,982`) | **`225,085`** (`42.24:1`) | `0` cross-split hash overlap; `3` binary conflicts dropped; `X_test` untouched |
| **`Edge Design B`** (`52`) | Static `Base-FL`; `19` files; capture-order `70/15/15` + `2%` buffers; `np.linspace` caps | `Clean-19` (`3,585`) vs. `TCP-7` (`2,817`) | `242,514` (`140,000` / `102,514`) | `51,967` (`30,000` / `21,967`) | `51,969` (`30,000` / `21,969`) | **`346,450`** (`1.37:1`) | Live `buf >= MAX_INVERSION_SPAN + 1` on `19/19` (min margin `+19`) |
| **`Edge Design A`** (`54`) | Static `Base-FL`; `19` files; whole-file disjoint (`9 / 5 / 5`); `np.linspace` caps | `Clean-19` (`3,585`) vs. `TCP-7` (`2,817`) | `175,000` (`100,000` / `75,000`) | `95,000` (`50,000` / `45,000`) | `76,926` (`50,000` / `26,926`) | **`346,926`** (Test `1.86:1`) | `0` file overlap; `Design A` & `B` strictly separated (never pooled) |

*Table 1.* Corpus, feature-set, and deterministic split configuration (Protocol `v2.0` §1.3, §3.1–§3.2).

![Fig. 2. Edge-IIoTset Design B capture-order buffered split versus Design A whole-file disjoint holdout.](phase6_aggregate_visuals/fig2_edge_split_designs.pdf)

*Figure 2 (Split-Design Schematic).* `Edge-IIoTset` `Design B` (`2%` boundary buffers guarded by `MAX_INVERSION_SPAN`) versus `Design A` (whole-file holdout placing `DDoS_HTTP_Flood` in `Val`, limitation `T3`). Source asset: `fig2_edge_split_designs.pdf` (Protocol `v2.0` §3.2).

### 4.2 Preprocessing, Federated Configuration, Scenarios, and Run Accounting

Primary preprocessing applies zero-data-dependent signed logarithmic scaling (`fixed_domain_log1p`, $\epsilon_{\text{preprocess}} = 0.0$) with Policy B non-finite handling (`NaN -> 0.0`, `±Inf -> ±clip`) clipped to `[-20.0, 20.0]`. Sensitivity arms test `[-10.0, 10.0]` on `CICIoT2023` (which pre-clips `43.78%` of `Rate` values) and non-private train-only `RobustScaler` (`clip = 20.0`, fitted strictly on `X_train`) across all three corpora. All preprocessing regimes within a corpus share identical sample membership and client partitions.

Base federated learning (`Base-FL`) runs `T_base = 10` rounds across `K = 10` simulated logical gateways partitioned via `Dir(0.5)` label skew (`2` local epochs/round, `batch_size = 1024`, `AdamW(lr = 5e-3, weight_decay = 1e-4)`, `clip_grad_norm_(5.0)`, per-client clamped `clean_pw[k]`, sample-weighted `FedAvg` `[@mcmahan2017fedavg]`). On `CICIoT2023`, `E6` runs `R1–R3` clean and `R4–R10` active across four scenarios: `E6-S0` (stationary control), `E6-S1` (synthetic covariate shift `+1.5 + N(0, 0.1^2)` in transformed space on verified `[Rate, Tot sum, Max]` for clients `k ∈ {2..9}`), `E6-S2` (`E6-S1` + `40%` label-flip on `k ∈ {0, 1}` with recomputed clamped `pos_weight`), and `E6-S5` (`E6-S1` + `-8.0×` scaled sign-flipped updates on `k ∈ {0, 1}`). Closed-loop `E6` is evaluated **only** on `CICIoT2023`: `Edge-IIoTset` synthetic covariate shift failed its Population Stability Index pre-check verification (`VER-PSI`: `0.00%` fleet recall on `tcp.len`-only shift) and remains unresolved; hence all `Edge-IIoTset` runs are strictly static `Base-FL`.

Table 2 details all `17` experimental arms (`11` `CICIoT2023` arms + `6` `Edge-IIoTset` static arms) across `n = 10` matched seeds (`SEEDS_10`), totaling **`380` new disjoint confirmatory ledger runs** (`320` `CIC` `E6` + `60` `Edge` static) plus `30` reusable shared `CIC` $M_0$ anchors (`410` total Gate 2 executed jobs; `2` Gate 1 determinism pilot runs strictly excluded).

| `ARM_ID` | Arm Name | Corpus | Preprocessing | Configuration (`C1` / `C2` / `C3`) | Scenarios (`n=10`) | Runs | Role |
|---:|---|---|---|---|---|---:|---|
| `0` | `static_no_adapt` | `CICIoT2023` | `log1p [-20,20]` | Static $M_t \equiv M_0$ | `E6-S0, S1, S2, S5` | `40` | `F1` baseline |
| `1` | `c3_only_no_c1_c2` | `CICIoT2023` | `log1p [-20,20]` | `C1` OFF, `WeightedFedAvg`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | `F2` baseline |
| `2` | `c3_trimmed_mean_no_c1` | `CICIoT2023` | `log1p [-20,20]` | `C1` OFF, `TrimmedMean(0.20)`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | Exploratory |
| `3` | `c1_c2_no_c3_finetune` | `CICIoT2023` | `log1p [-20,20]` | Frozen `v3` `C1+C2`, `fine_tune` (`64/0`) | `E6-S0, S1, S2, S5` | `40` | `F3` baseline |
| `4` | `c1_binary_c3_no_c2_tiers` | `CICIoT2023` | `log1p [-20,20]` | Frozen `v3` binary `0/1` `C2`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | Exploratory |
| `5` | `full_dafidaf_c1_c2_c3` | `CICIoT2023` | `log1p [-20,20]` | Frozen `v3` 4-tier `C1+C2`, prop. `C3` | `E6-S0, S1, S2, S5` | `40` | Primary (`F1–F3, F6`; `F4–F5` base) |
| `6` | `full_dafidaf_c1_c2_c3_minaware` | `CICIoT2023` | `log1p [-20,20]` | Frozen `v3` 4-tier `C1+C2`, `7B` `16/16` | `E6-S0, S1, S2, S5` | `40` | `F4` & `F5` treatment |
| `7–8` | `sens_clip10_{static, full}` | `CICIoT2023` | `log1p [-10,10]` | Static (`7`) / Full DA-FIDAF (`8`) | `E6-S1` | `20` | Exploratory (`7`) / `F6` (`8`) |
| `9–10` | `sens_robust_{static, full}` | `CICIoT2023` | `RobustScaler` | Static (`9`) / Full DA-FIDAF (`10`) | `E6-S1` | `20` | Exploratory (`9`) / `F6` (`10`) |
| `11–13` | `edge_b_{clean19_lp20, tcp7_lp20, rob}` | `Edge Design B` | `lp20, lp20, rob` | Standalone static `Base-FL` ($M_0$) | `static_base_fl` | `30` | `F7` comparisons |
| `14–16` | `edge_a_{clean19_lp20, tcp7_lp20, rob}` | `Edge Design A` | `lp20, lp20, rob` | Standalone static `Base-FL` ($M_0$) | `static_base_fl` | `30` | `F8` comparisons |
| **Total** | **`17` Arms (`3` Corpora)** | — | — | **Excludes `30` shared `CIC` $M_0$ & `2` pilot runs** | **`410` Gate 2 jobs** | **`380`** | **Disjoint ledger total: `6,045`** |

*Table 2.* Experimental arm matrix, preprocessing regimes, and disjoint run accounting (Protocol `v2.0` §5.1–§5.3; Ledger `v1.5` §2).

### 4.3 Metrics and Pre-Registered Statistical Analysis Plan

The experimental unit is one matched random seed (`n = 10`, `df = 9`). Primary metrics are: (i) `CICIoT2023` utility, defined as mean pre-adaptation fixed-`0.50` Macro-F1 across active rounds `R5–R10` (higher favorable, `> 0`); (ii) `CICIoT2023` forgetting delta, defined as $\mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$ (lower favorable, `< 0`); and (iii) `Edge-IIoTset` static generalization, defined as untouched `X_test` fixed-`0.50` Macro-F1 of $M_0$. Mandatory secondary and diagnostic metrics logged outside primary inference include validation-calibrated threshold Macro-F1 (`F1@tau_val`), Receiver Operating Characteristic Area Under the Curve (`ROC-AUC`), Precision-Recall Area Under the Curve (`PR-AUC`), binary positive-class Expected Calibration Error (`ECE`), Benign Effective Weight Retention (`BEWR`), Benign False-Quarantine Rate (`BFQR`), Malicious Weight Acceptance Rate (`MAR`), malicious quarantine recall, `E6-S0` stationary compute savings, and committed `Edge-IIoTset` per-file recall highlights.

Each of the `20` pre-registered hypotheses across `8` strictly corpus-separated families (Table 3) is evaluated via a matched-seed paired Student-$t$ test (`n = 10`, `df = 9`), a companion exact two-sided Wilcoxon signed-rank test `[@wilcoxon1945individual]` (exact minimum attainable $p$-value `p_min = 0.001953` at `n = 10`), and directional step-down Holm-Bonferroni adjustment `[@holm1979simple]` within each family, aligning with matched-seed multiple-testing practices in recent FL-IDS studies `[@nayak2026byzantine; @alsamara2026xaifedids]`. **Crucially, `95%` Student-$t$ confidence intervals are unadjusted per-test nominal intervals (`alpha = 0.05`, `df = 9`), whereas confirmatory significance requires family-wise `p_Holm < 0.05`.** Accordingly, outcomes are classified into four non-interchangeable tiers: `CONFIRMATORY_HOLM_FAVORABLE` (`p_Holm < 0.05` in the favorable direction), `CONFIRMATORY_HOLM_ADVERSE` (`p_Holm < 0.05` in the adverse direction), `EXPLORATORY_RAW_ONLY` (raw $p < 0.05$ with `p_Holm >= 0.05`—an unadjusted `95% CI` excluding zero does **not** confer confirmatory significance), and `NS` (raw $p \ge 0.05$).

| Corpus | Family ID | `m` | Primary Metric (Fav. Dir.) | Pre-Registered Matched-Seed Pairs `(Treatment vs. Baseline, Scenario)` |
|---|---|---:|---|---|
| `CICIoT2023` | `F1_CIC_RECOVERY` | `3` | `F1@0.50` (`> 0`) | `(full_dafidaf, static_no_adapt)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F2_CIC_DEFENSE` | `2` | `F1@0.50` (`> 0`) | `(full_dafidaf, c3_only_no_c1_c2)` on `{E6-S2, E6-S5}` |
| `CICIoT2023` | `F3_CIC_FORGET` | `3` | `Forgetting BCE` (`< 0`) | `(full_dafidaf, c1_c2_no_c3_finetune)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` | `3` | `F1@0.50` (`> 0`) | `(full_minaware, full_dafidaf)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` | `3` | `Forgetting BCE` (`< 0`) | `(full_minaware, full_dafidaf)` on `{E6-S1, E6-S2, E6-S5}` |
| `CICIoT2023` | `F6_CIC_PREP_CLIP_SENS` | `2` | `F1@0.50` (`> 0`) | `(log1p20, sens_clip10)` & `(log1p20, sens_robust)` on `E6-S1` |
| `Edge Design B` | `F7_EDGE_B_SENS` | `2` | `X_test F1@0.50` (`> 0`) | `(clean19_log1p20, tcp7_log1p20)` & `(clean19_log1p20, clean19_robust)` |
| `Edge Design A` | `F8_EDGE_A_SENS` | `2` | `X_test F1@0.50` (`> 0`) | `(clean19_log1p20, tcp7_log1p20)` & `(clean19_log1p20, clean19_robust)` |

*Table 3.* Pre-registered corpus-separated Holm-Bonferroni statistical plan (`8` families, `20` primary tests; Protocol `v2.0` §6.2).

---

## 5. Results

### 5.1 Outcome Accounting Across All Twenty Primary Tests

Table 4 and Figure 3 present all `20` pre-registered primary Holm-Bonferroni comparisons (`n = 10`, `df = 9`), spanning `3` `CONFIRMATORY_HOLM_FAVORABLE`, `7` `CONFIRMATORY_HOLM_ADVERSE`, `1` `EXPLORATORY_RAW_ONLY` *(adverse)*, and `9` `NS` outcomes. All four tiers are reported together without reordering by desirability.

| Corpus | Family (`m`) | Scenario | Treatment vs. Baseline | Metric (Fav.) | Treat Mean ± SD | Base Mean ± SD | Mean Diff (`95% CI`) | $d_z$ | Raw $p$ ($p_{\text{Wilc}}$) | $p_{\text{Holm}}$ | Tier |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `CICIoT2023` | `F1_CIC_RECOVERY` (`3`) | `E6-S1` | `full_dafidaf` vs `static_no_adapt` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.7673 ± 0.1035` | `+0.0358` (`[-0.0136, +0.0853]`) | `+0.518` | `0.1358` (`0.4316`) | `0.4073` | `NS` |
| `CICIoT2023` | `F1_CIC_RECOVERY` (`3`) | `E6-S2` | `full_dafidaf` vs `static_no_adapt` | `F1@0.50` (`>0`) | `0.7969 ± 0.0260` | `0.7667 ± 0.1042` | `+0.0303` (`[-0.0287, +0.0893]`) | `+0.367` | `0.2757` (`1.0000`) | `0.4073` | `NS` |
| `CICIoT2023` | `F1_CIC_RECOVERY` (`3`) | `E6-S5` | `full_dafidaf` vs `static_no_adapt` | `F1@0.50` (`>0`) | `0.8040 ± 0.0346` | `0.7672 ± 0.1042` | `+0.0368` (`[-0.0161, +0.0897]`) | `+0.497` | `0.1503` (`0.6953`) | `0.4073` | `NS` |
| `CICIoT2023` | `F2_CIC_DEFENSE` (`2`) | `E6-S2` | `full_dafidaf` vs `c3_only_no_c1_c2` | `F1@0.50` (`>0`) | `0.7969 ± 0.0260` | `0.7970 ± 0.0248` | `-0.0001` (`[-0.0031, +0.0029]`) | `-0.030` | `0.9263` (`0.9219`) | `0.9263` | `NS` |
| `CICIoT2023` | `F2_CIC_DEFENSE` (`2`) | `E6-S5` | `full_dafidaf` vs `c3_only_no_c1_c2` | `F1@0.50` (`>0`) | `0.8040 ± 0.0346` | `0.5911 ± 0.1073` | **`+0.2129`** (`[+0.1400, +0.2857]`) | **`+2.090`** | `9.82e-5` (`0.00391`) | **`0.000196`** | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `CICIoT2023` | `F3_CIC_FORGET` (`3`) | `E6-S1` | `full_dafidaf` vs `c1_c2_no_c3_finetune` | `Forgetting` (`<0`) | `-0.0162 ± 0.0941` | `-0.0191 ± 0.0916` | `+0.0029` (`[-0.0013, +0.0070]`) | `+0.494` | `0.1526` (`0.2754`) | `0.2872` | `NS` |
| `CICIoT2023` | `F3_CIC_FORGET` (`3`) | `E6-S2` | `full_dafidaf` vs `c1_c2_no_c3_finetune` | `Forgetting` (`<0`) | `-0.0143 ± 0.0910` | `-0.0173 ± 0.0868` | `+0.0030` (`[-0.0012, +0.0073]`) | `+0.507` | `0.1436` (`0.1602`) | `0.2872` | `NS` |
| `CICIoT2023` | `F3_CIC_FORGET` (`3`) | `E6-S5` | `full_dafidaf` vs `c1_c2_no_c3_finetune` | `Forgetting` (`<0`) | `-0.0142 ± 0.0915` | `-0.0196 ± 0.0926` | `+0.0054` (`[+0.0007, +0.0102]`) | `+0.819` | `0.0292` (`0.0371`) | `0.0876` | `EXPLORATORY_RAW_ONLY` *(adv.)* |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` (`3`) | `E6-S1` | `full_minaware` vs `full_dafidaf` | `F1@0.50` (`>0`) | `0.7844 ± 0.0329` | `0.8032 ± 0.0386` | **`-0.0188`** (`[-0.0245, -0.0131]`) | **`-2.372`** | `3.70e-5` (`0.00195`) | **`6.56e-5`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` (`3`) | `E6-S2` | `full_minaware` vs `full_dafidaf` | `F1@0.50` (`>0`) | `0.7741 ± 0.0340` | `0.7969 ± 0.0260` | **`-0.0228`** (`[-0.0296, -0.0160]`) | **`-2.408`** | `3.28e-5` (`0.00195`) | **`6.56e-5`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F4_CIC_MINAWARE_F1` (`3`) | `E6-S5` | `full_minaware` vs `full_dafidaf` | `F1@0.50` (`>0`) | `0.7849 ± 0.0316` | `0.8040 ± 0.0346` | **`-0.0191`** (`[-0.0237, -0.0145]`) | **`-2.966`** | `6.08e-6` (`0.00195`) | **`1.82e-5`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` (`3`) | `E6-S1` | `full_minaware` vs `full_dafidaf` | `Forgetting` (`<0`) | `+0.0283 ± 0.0980` | `-0.0162 ± 0.0941` | **`+0.0446`** (`[+0.0405, +0.0486]`) | **`+7.817`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` (`3`) | `E6-S2` | `full_minaware` vs `full_dafidaf` | `Forgetting` (`<0`) | `+0.0316 ± 0.0919` | `-0.0143 ± 0.0910` | **`+0.0459`** (`[+0.0421, +0.0497]`) | **`+8.564`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F5_CIC_MINAWARE_FORGET` (`3`) | `E6-S5` | `full_minaware` vs `full_dafidaf` | `Forgetting` (`<0`) | `+0.0272 ± 0.0981` | `-0.0142 ± 0.0915` | **`+0.0413`** (`[+0.0354, +0.0472]`) | **`+5.038`** | `7.0e-8` (`0.00195`) | **`7.0e-8`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `CICIoT2023` | `F6_CIC_PREP_CLIP_SENS` (`2`) | `E6-S1` | `log1p20` vs `sens_clip10` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.8000 ± 0.0412` | **`+0.0031`** (`[+0.0006, +0.0056]`) | **`+0.902`** | `0.0190` (`0.00977`) | **`0.0380`** | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `CICIoT2023` | `F6_CIC_PREP_CLIP_SENS` (`2`) | `E6-S1` | `log1p20` vs `sens_robust` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.8135 ± 0.0266` | **`-0.0103`** (`[-0.0205, -0.0001]`) | **`-0.725`** | `0.0475` (`0.01367`) | **`0.0475`** | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `Edge Design B` | `F7_EDGE_B_SENS` (`2`) | `static` | `clean19_log1p20` vs `tcp7_log1p20` | `X_test F1@0.50` (`>0`) | `0.7741 ± 0.0016` | `0.7634 ± 0.0020` | **`+0.0107`** (`[+0.0096, +0.0117]`) | **`+7.506`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `Edge Design B` | `F7_EDGE_B_SENS` (`2`) | `static` | `clean19_log1p20` vs `clean19_robust` | `X_test F1@0.50` (`>0`) | `0.7741 ± 0.0016` | `0.7744 ± 0.0018` | `-0.0004` (`[-0.0012, +0.0005]`) | `-0.316` | `0.3434` (`1.0000`) | `0.3434` | `NS` |
| `Edge Design A` | `F8_EDGE_A_SENS` (`2`) | `static` | `clean19_log1p20` vs `tcp7_log1p20` | `X_test F1@0.50` (`>0`) | `0.7056 ± 0.0059` | `0.7065 ± 0.0058` | `-0.0009` (`[-0.0035, +0.0016]`) | `-0.255` | `0.4407` (`0.0840`) | `0.6869` | `NS` |
| `Edge Design A` | `F8_EDGE_A_SENS` (`2`) | `static` | `clean19_log1p20` vs `clean19_robust` | `X_test F1@0.50` (`>0`) | `0.7056 ± 0.0059` | `0.7067 ± 0.0058` | `-0.0011` (`[-0.0037, +0.0014]`) | `-0.316` | `0.3434` (`1.0000`) | `0.6869` | `NS` |

*Table 4.* Master confirmatory Holm-Bonferroni results (`20/20` tests, `n = 10`, `df = 9`; `95% CIs` are unadjusted nominal intervals; Final Report §2).

![Fig. 3. Forest plot of all 20 primary Holm-Bonferroni mean differences and 95% confidence intervals.](phase6_aggregate_visuals/fig3_holm_forest_plot.pdf)

*Figure 3.* Forest plot of all `20` pre-registered primary Holm-Bonferroni comparisons (`n = 10`, `df = 9`) across `8` corpus-separated families. Source asset: `fig3_holm_forest_plot.pdf` (Final Report §2).

### 5.2 Holm-Confirmatory Favorable Findings (`3 / 20`)

1. **`CICIoT2023` Byzantine Sign-Flip Defense (`F2_CIC_DEFENSE`, `E6-S5`):** `full_dafidaf_c1_c2_c3` achieved `+0.2129` Macro-F1 over unprotected `c3_only_no_c1_c2` (`0.8040 ± 0.0346` vs. `0.5911 ± 0.1073`, `95% CI [+0.1400, +0.2857]`, `d_z = +2.090`, `p_Holm = 0.000196`, `p_Wilc = 0.00391`). Secondary telemetry (Table 5) confirms `100.0%` malicious quarantine recall, `MAR = 0.0000`, `BEWR = 0.9860`, `BFQR = 0.0036`, and `0` quorum vetoes. Under stationary `E6-S0`, compute savings reached `100.0%` (`0` false alarms), and all four evaluated `C1 + C2` arms passed the `E6-S1` benign-safety criterion (`BEWR = 0.9725–0.9905`, `BFQR <= 0.0035`, `0` vetoes).
2. **`CICIoT2023` Clip-Bound Sensitivity (`F6_CIC_PREP_CLIP_SENS`, `E6-S1`):** Widening `fixed_domain_log1p` from `[-10, 10]` to `[-20, 20]` produced a small confirmed improvement (`+0.0031`, `95% CI [+0.0006, +0.0056]`, `p_Holm = 0.0380`, `p_Wilc = 0.00977`).
3. **`Edge-IIoTset` Capture-Order Protocol Sensitivity (`F7_EDGE_B_SENS`):** On `Design B`, `Clean-19` exceeded `TCP-7` by `+0.0107` Macro-F1 (`0.7741 ± 0.0016` vs. `0.7634 ± 0.0020`, `95% CI [+0.0096, +0.0117]`, `d_z = +7.506`, `p_Holm < 1e-8`, `p_Wilc = 0.00195`), accompanied by a `-0.1936` recall drop on `DDoS_HTTP_Flood` (`0.5836` → `0.3900`; Table 6, Figure 5).

### 5.3 Holm-Confirmatory Adverse Findings (`7 / 20`)

1. **Honest Falsification of `7B` Minority-Aware Replay (`F4` & `F5`, `6 / 6` Adverse):** Relative to proportional `C3` replay (`ARM 5`), `7B` (`ARM 6`) degraded fixed-`0.50` Macro-F1 across all three active scenarios (`E6-S1`: `-0.0188`, `E6-S2`: `-0.0228`, `E6-S5`: `-0.0191`, all `p_Holm <= 6.56e-5`, `p_Wilc = 0.00195`) and worsened prior-audit forgetting `BCE` (`+0.0446`, `+0.0459`, `+0.0413`, all `p_Holm <= 7.0e-8`, `p_Wilc = 0.00195`), turning negative forgetting deltas (`-0.0162` to `-0.0142`) into positive degradation (`+0.0272` to `+0.0316`) while elevating `X_test ECE` from `0.0204–0.0243` to `0.0306–0.0373` (Figure 4, Table 5).
2. **`CICIoT2023` Zero-Fit vs. `RobustScaler` Trade-Off (`F6_CIC_PREP_CLIP_SENS`, `E6-S1`):** `fixed_domain_log1p [-20, 20]` (`0.8032`) trailed non-private train-only `RobustScaler` (`0.8135`) by `-0.0103` (`95% CI [-0.0205, -0.0001]`, `p_Holm = 0.0475`, `p_Wilc = 0.01367`).

![Fig. 4. Honest falsification of 7B minority-aware replay across E6-S1, E6-S2, and E6-S5.](phase6_aggregate_visuals/fig5_minaware_falsification.pdf)

*Figure 4.* Honest falsification of `7B` minority-aware `16/16` replay (`ARM 6`) versus proportional `C3` replay (`ARM 5`) across `E6-S1/S2/S5` (`n = 10`, Mean ± SD; `6/6` Holm-confirmatory adverse). Source asset: `fig5_minaware_falsification.pdf` (Final Report §2–§3.1).

### 5.4 Exploratory Raw-Only (`1 / 20`) and Non-Significant Findings (`9 / 20`)

- **`F3_CIC_FORGET` (`E6-S5` — `EXPLORATORY_RAW_ONLY`, Adverse Direction):** `full_dafidaf` vs. `fine_tune` yielded `+0.0054` (`95% CI [+0.0007, +0.0102]`, raw $p = 0.0292$, `p_Wilc = 0.0371`), but did **not** survive Holm adjustment (`p_Holm = 0.0876`). Together with `E6-S1` (`+0.0029`, `p_Holm = 0.2872`) and `E6-S2` (`+0.0030`, `p_Holm = 0.2872`), replay conferred no confirmed forgetting advantage over fine-tuning on `CICIoT2023`.
- **`F1_CIC_RECOVERY` (`3 / 3 NS`):** Positive mean gains (`+0.0358`, `+0.0303`, `+0.0368`) failed Holm confirmation (`p_Holm = 0.4073` for all three; `static` `SD = 0.1035–0.1042`).
- **`F2_CIC_DEFENSE` (`E6-S2` — `NS`):** `-0.0001` (`p_Holm = 0.9263`); unprotected `c3_only` did not collapse (`0.7970` vs. `0.7969`), and frozen `C1 v3` label-flip recall was `3.57%` (`MAR = 0.7671`).
- **`Edge-IIoTset` Preprocessor & `Design A` Contrasts (`3 / 3 NS`):** `Design B` `log1p20` vs. `RobustScaler` (`-0.0004`, `p_Holm = 0.3434`), `Design A` `Clean-19` vs. `TCP-7` (`-0.0009`, `p_Holm = 0.6869`), and `Design A` `log1p20` vs. `RobustScaler` (`-0.0011`, `p_Holm = 0.6869`) were non-significant (Table 6, Figure 5). Non-significance is not interpreted as equivalence.

### 5.5 Aggregate Descriptive Telemetry and Exploratory Ablations

Tables 5 and 6 summarize secondary/exploratory telemetry on `CICIoT2023` and `Edge-IIoTset`. Exploratory ablations `ARM 2` (attribution-free `TrimmedMean`: `E6-S5 F1@0.50 = 0.7996 ± 0.0401`) and `ARM 4` (binary `C2`: `E6-S5 F1@0.50 = 0.8040 ± 0.0331`) lie outside primary Holm inference; full descriptive rows for `ARM 2` and `ARM 4` are reserved for Supplementary Material (`Q5`). Accordingly, these results do not establish that `C1` outperforms attribution-free robust aggregation or that intermediate `C2` tiers add confirmed value under `E6-S5`.

| Scenario | Arm (`ID`) & Prep | `F1@0.50` (Prim.) | `F1@tau_val` (Sec.) | Forgetting $\Delta$ (Prim.) | `X_test F1` (Sec.) | `X_test ECE` (Sec.) | Secondary Attribution / Safety Telemetry |
|---|---|---:|---:|---:|---:|---:|---|
| `E6-S0` | Arms `0–6` (`log1p20`) | `0.7855 ± 0.1033` | `0.7491 ± 0.2553` | `+0.0000` | `0.7892` | `0.0132` | Savings = `1.0000 ± 0.0000` (`0` false alarms) |
| `E6-S1` | `ARM 0` `static` (`log1p20`) | `0.7673 ± 0.1035` | `0.7358 ± 0.2514` | `+0.0000` | `0.7892` | `0.0132` | Static baseline |
| `E6-S1` | `ARM 3` `fine_tune` (`log1p20`) | `0.8089 ± 0.0370` | `0.7437 ± 0.2536` | `-0.0191 ± 0.0916` | `0.8167` | `0.0192` | `BEWR=0.9618`, `BFQR=0.0000`, `0` vetoes |
| `E6-S1` | `ARM 5` `full_dafidaf` (`log1p20`) | `0.8032 ± 0.0386` | `0.7400 ± 0.2523` | `-0.0162 ± 0.0941` | `0.8127` | `0.0204` | `PASS` (`BEWR=0.9774`, `BFQR=0.0017`, `0` vetoes) |
| `E6-S1` | `ARM 6` `minaware` (`log1p20`) | `0.7844 ± 0.0329` | `0.7194 ± 0.2450` | `+0.0283 ± 0.0980` | `0.7917` | `0.0310` | `PASS` (`BEWR=0.9905`, `BFQR=0.0000`, `pools<16∈{0..3}`) |
| `E6-S1` | `ARM 8` `clip10_full` (`log1p10`) | `0.8000 ± 0.0412` | `0.7394 ± 0.2520` | `-0.0166 ± 0.0935` | `0.8111` | `0.0205` | `PASS` (`BEWR=0.9725`, `BFQR=0.0035`, `0` vetoes) |
| `E6-S1` | `ARM 10` `robust_full` (`robust`) | `0.8135 ± 0.0266` | `0.7497 ± 0.2557` | `-0.0180 ± 0.0933` | `0.8178` | `0.0188` | `PASS` (`BEWR=0.9896`, `BFQR=0.0000`, `0` vetoes) |
| `E6-S2` | `ARM 1` `c3_only` (`log1p20`) | `0.7970 ± 0.0248` | `0.7331 ± 0.2500` | `-0.0135 ± 0.0891` | `0.7970` | `0.0258` | `MAR=1.0000` (did not collapse) |
| `E6-S2` | `ARM 5` `full_dafidaf` (`log1p20`) | `0.7969 ± 0.0260` | `0.7342 ± 0.2503` | `-0.0143 ± 0.0910` | `0.8007` | `0.0243` | `MAR=0.7671`, `mal_recall=0.0357`, `BEWR=0.9847` |
| `E6-S2` | `ARM 6` `minaware` (`log1p20`) | `0.7741 ± 0.0340` | `0.7112 ± 0.2422` | `+0.0316 ± 0.0919` | `0.7793` | `0.0373` | `MAR=0.8704`, `mal_recall=0.0000`, `BEWR=0.9956` |
| `E6-S5` | `ARM 1` `c3_only` (`log1p20`) | `0.5911 ± 0.1073` | `0.5080 ± 0.1872` | `+0.2187 ± 0.2261` | `0.5131` | `0.0649` | `MAR=1.0000` (collapses under `sign_flip`) |
| `E6-S5` | `ARM 3` `fine_tune` (`log1p20`) | `0.8095 ± 0.0346` | `0.7440 ± 0.2537` | `-0.0196 ± 0.0926` | `0.8165` | `0.0186` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9830` |
| `E6-S5` | `ARM 5` `full_dafidaf` (`log1p20`) | `0.8040 ± 0.0346` | `0.7409 ± 0.2526` | `-0.0142 ± 0.0915` | `0.8084` | `0.0223` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9860`, `BFQR=0.0036` |
| `E6-S5` | `ARM 6` `minaware` (`log1p20`) | `0.7849 ± 0.0316` | `0.7192 ± 0.2449` | `+0.0272 ± 0.0981` | `0.7916` | `0.0306` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9863` |

*Table 5.* `CICIoT2023` `E6` aggregate descriptive telemetry (`n = 10`; high `F1@tau_val` SD reflects threshold instability `T4`; Final Report §3.1).

| Corpus | Arm (`ID`) & Prep | `X_test F1@0.50` (Prim.) | `X_test F1@tau_val` (Sec.) | `X_test ROC-AUC` (Sec.) | `X_test ECE` (Sec.) | Committed Per-File Recall Highlights (`fixed050`) |
|---|---|---:|---:|---:|---:|---|
| `Edge Design B` | `ARM 11` `clean19_log1p20` | `0.7741 ± 0.0016` | `0.7771 ± 0.0000` | `0.8619 ± 0.0000` | `0.0314 ± 0.0146` | `DDoS_HTTP_Flood = 0.5836`; Normal TNR `0.923–0.931` |
| `Edge Design B` | `ARM 12` `tcp7_log1p20` | `0.7634 ± 0.0020` | `0.7661 ± 0.0020` | `0.8449 ± 0.0043` | `0.0355 ± 0.0190` | `DDoS_HTTP_Flood = 0.3900` (`-0.1936`); Normal TNR `0.916–0.924` |
| `Edge Design B` | `ARM 13` `clean19_robust` | `0.7744 ± 0.0018` | `0.7771 ± 0.0000` | `0.8619 ± 0.0000` | `0.0320 ± 0.0162` | `DDoS_HTTP_Flood = 0.5918`; Normal TNR `0.916–0.926` |
| `Edge Design A` | `ARM 14` `clean19_log1p20` | `0.7056 ± 0.0059` | `0.7074 ± 0.0052` | `0.8111 ± 0.0021` | `0.0380 ± 0.0229` | `OS_Fing = 0.8651`; `Ransom = 0.5597`; `XSS = 0.2814`; Normal `0.968` |
| `Edge Design A` | `ARM 15` `tcp7_log1p20` | `0.7065 ± 0.0058` | `0.6919 ± 0.0392` | `0.8111 ± 0.0019` | `0.0460 ± 0.0264` | `OS_Fing = 0.8651`; `Ransom = 0.5597`; `XSS = 0.2955`; Normal `0.962` |
| `Edge Design A` | `ARM 16` `clean19_robust` | `0.7067 ± 0.0058` | `0.7085 ± 0.0045` | `0.8119 ± 0.0014` | `0.0408 ± 0.0250` | `OS_Fing = 0.8651`; `Ransom = 0.5597`; `XSS = 0.2961`; Normal `0.962` |

*Table 6.* `Edge-IIoTset` static `Base-FL` aggregate results and committed per-file recall highlights (`n = 10`; `SD = 0.0000` reflects 4-dp rounding `T5`; Final Report §3.2).

![Fig. 5. Edge-IIoTset Clean-19 vs TCP-7 sensitivity and Design B DDoS_HTTP_Flood recall drop.](phase6_aggregate_visuals/fig7_edge_protocol_shortcut.pdf)

*Figure 5.* `Edge-IIoTset` protocol-feature sensitivity (`n = 10`, Mean ± SD) and committed `Design B` `DDoS_HTTP_Flood` recall drop (`-0.1936`). Source asset: `fig7_edge_protocol_shortcut.pdf` (Final Report §3.2).

---

## 6. Discussion

Evaluating DA-FIDAF on two independent external corpora without pooling exposes empirical nuances that single-corpus benchmarks obscure. The strongest confirmed favorable outcome—`F2 E6-S5` (`+0.2129` Macro-F1, `100.0%` malicious recall, `MAR = 0.0000`)—aligns with recent observations that unprotected federated averaging collapses under sign-flipping on `CICIoT2023` `[@nayak2026byzantine]`. At the same time, the exploratory `ARM 2` (`TrimmedMean`: `0.7996`) and `ARM 4` (binary `C2`: `0.8040`) baselines achieved similar `E6-S5` descriptive utility, underscoring that our confirmatory gain is established specifically against unprotected `c3_only` rather than against attribution-free robust aggregators.

Equally informative are the non-significant outcomes, which reflect three distinct empirical conditions rather than absent data. First, in `F1_CIC_RECOVERY`, adaptive arms achieved positive mean differences (`+0.0303` to `+0.0368`) alongside markedly lower across-seed dispersion (`SD = 0.0260–0.0386`) than `static_no_adapt` (`SD = 0.1035–0.1042`). This high static baseline variance limits paired statistical power at `n = 10` (`T1`), so non-significance reflects insufficient power to confirm a modest mean gain rather than proof of zero adaptation benefit. Second, in `F2 E6-S2`, `40%` label-flipping on `2/10` clients did not collapse unprotected `c3_only` (`0.7970` vs. `0.7969`), while frozen `C1 v3` exhibited `3.57%` label-flip recall (`MAR = 0.7671`), indicating that subtle label poisoning under extreme class imbalance remains difficult to separate from benign drift (`T6`). Third, in `F3_CIC_FORGET`, both proportional replay (`-0.0162` to `-0.0142`) and compute-matched fine-tuning (`-0.0196` to `-0.0173`) reduced prior-audit `BCE` on `CICIoT2023`, demonstrating that continual replay's forgetting advantage observed on `ToN-IoT` does not automatically transfer across corpora.

The pre-registered falsification of `7B` minority-aware replay (`F4` & `F5`: `6/6` adverse) highlights a concrete interaction between class-balanced sampling and class-weighted losses. As disclosed in Protocol `v2.0` §4.2, combining `16/16` class-balanced replay with unchanged `clean_pw[k] = 0.10` induces an effective `~3.5:1` benign-over-attack batch weighting against `CICIoT2023`'s `42.24:1` attack-to-benign prior. Empirically, this configuration is associated with both lower fixed-`0.50` Macro-F1 (`-0.0188` to `-0.0228`) and higher `X_test ECE` (`0.0204–0.0243` → `0.0306–0.0373`), consistent with broader evidence of logit bias and calibration degradation in Non-IID, long-tailed federated IoT learning `[@wang2022logit; @nwakanma2026calibration]`. Because a recoupled variant that adjusts `pos_weight` alongside balanced replay was not tested, this finding falsifies only the uncoupled `7B` specification (`T7`).

On `Edge-IIoTset`, our preprocessing and feature-schema comparisons reinforce ML-for-security benchmark-validity concerns `[@geirhos2020shortcut; @arp2022dos; @engelen2021troubleshooting]`. `Design B` confirms a `+0.0107` Macro-F1 difference favoring `Clean-19` over `TCP-7`, accompanied by a `-0.1936` `DDoS_HTTP_Flood` recall drop when HTTP/MQTT features are removed, whereas `Design A` shows no confirmed advantage (`-0.0009`, `NS`). However, because `DDoS_HTTP_Flood_attack.csv` is assigned to `Design A` `Val` rather than `Test` (Figure 2, `T3`), `Design A`'s non-significance reflects test-file composition as well as potential non-transfer and therefore cannot prove that the shortcut fails to transfer. Meanwhile, `F6` on `CICIoT2023` quantifies a ~1.0-point trade-off (`-0.0103`) for zero-data-dependent `fixed_domain_log1p [-20, 20]` relative to non-private `RobustScaler`, whereas both scalers were indistinguishable (`NS`) on `Edge-IIoTset`.

Finally, our findings illustrate both the value and the limits of strictly aggregate-only reporting (`Q3`). While aggregate confirmatory tables and forest plots are sufficient to establish all `20` primary Holm verdicts without exposing raw outputs, they cannot resolve per-seed diagnostic questions—specifically which seeds drive `static_no_adapt`'s high `SD = 0.104` (`T1`), why `F1@tau_val` exhibits elevated across-seed dispersion (`SD = 0.1872–0.2557`, `T4`), or whether `Edge Design B` `Clean-19`'s `SD = 0.0000` on `F1@tau_val` and `ROC-AUC` reflects near-invariance or 4-decimal rounding (`T5`). Likewise, comparing `GAP-5` against prior `ToN-IoT` stages demonstrates that conclusions regarding continual replay, preprocessing trade-offs, and drift-recovery power are strongly corpus-dependent: mechanisms that confirm on one IoT corpus can become non-significant or adverse on another without cross-corpus transfer.

External validity therefore remains bounded by synthetic covariate shift on binary `CICIoT2023`, static evaluation on `Edge-IIoTset`, `K = 10` simulated gateways, `Non-DP` execution, and desktop `GTX 1650` telemetry. Within these bounds, three practical takeaways emerge for federated IoT IDS practitioners: (1) do not stack class-balanced replay onto inverse-prior class weighting without recalibrating loss weights and auditing `ECE`; (2) pair full-protocol feature schemas (`Clean-19`) with transport-layer ablations (`TCP-7`) and file-disjoint splits before trusting capture-order IDS benchmarks; and (3) report stationary compute savings (`100.0%`), benign-safety telemetry (`BEWR`/`BFQR`), and attribution-free robust baselines alongside defense gains so operational trade-offs remain transparent.

---

## 7. Limitations and Threats to Validity

- **Experimental Scope Boundaries:** `CICIoT2023` drift is controlled synthetic covariate shift (lacking timestamps and breaking exact packet-aggregate identities); `Edge-IIoTset` synthetic shift failed `VER-PSI` and remains unresolved (static `Base-FL` only). Neither corpus supports natural chronological or conditional concept-drift claims. Cross-dataset transfer (`E5`) remains `HOLD` (zero pooling). All `380` runs are strictly `Non-DP` (`dp_enabled = False`, `secure_aggregation_active = False`). `CICIoT2023` is binary-only, and `Edge Design A` is file-disjoint rather than strictly coarse-family-disjoint.
- **Measurement & Aggregate-Only Caveats (`T1`–`T9`):** Federation is simulated (`K = 10`, `n = 10`) on a desktop `GTX 1650` (relative overhead only; not embedded IoT feasibility). Because this manuscript uses committed aggregate evidence only (`Q3`), per-seed diagnostics behind `static` variance (`T1`), `tau_val` calibration instability (`SD = 0.1872–0.2557`, `T4`), and 4-dp rounding of `Edge Design B` `Clean-19` `SD = 0.0000` (`T5`) cannot be further decomposed here. Exploratory `ARM 2`/`ARM 4` contrasts (`T2`), `Design A` test composition (`T3`), `E6-S2` non-collapse (`T6`), and untested recoupled `7B` weighting (`T7`) bound all interpretations. Prior to Gate 2, Post-Pilot Audit Blocking Finding 1 (`B-PA-1`) corrected the secondary binary positive-class `ECE` formula and passed a fresh determinism re-audit; primary metrics were unaffected.
- **Explicit Prohibited Claims:** This study does not support claims of cross-dataset transfer, pooled multi-dataset learning, confirmed `CICIoT2023` recovery or label-flip defense, replay forgetting advantage, benefit from `7B` minority-aware replay, superiority of `C1` over `TrimmedMean`, confirmed value of intermediate `C2` tiers, differential privacy or Secure Aggregation, natural drift, multiclass `CICIoT2023` accuracy, `Edge-IIoTset` closed-loop `E6`, embedded feasibility, or proven protocol-shortcut non-transfer.

---

## 8. Reproducibility, Integrity, and Availability

Table 7 summarizes our two-gate governance record. Gate 1 verified bit-exact CUDA determinism (`0.000e+00` diff across `5/5` array pairs and normalized JSON) after `B-PA-1` remediation and `13/13` passing unit tests. Gate 2 completed `410` jobs (`380` confirmatory runs + `30` shared `CIC` $M_0$ anchors) in `2,353.344 s` (`39.22 min`), passing an independent `7/7` Post-Confirmatory Audit (`457/457` `.sha256` sidecars, `20/20` independent Holm recomputations `<= 5.0e-7`, `21/21` immutable anchors intact).

| Governance Dimension | Verified Evidence | Scope Disclosure |
|---|---|---|
| **Pre-Execution Tests & Fix** | `13/13` unit tests `PASS` (including `B-PA-1` binary positive-class `ECE` regression test) | `B-PA-1` affected secondary `ECE` only; fixed prior to Gate 2 |
| **Gate 1 Determinism Pilot** | `2` excluded runs (`CIC / E6-S2 / ARM 6 / seed 42`): `0.000e+00` bit-exact diff; `13/13` sidecars | Strictly excluded from `380`-run confirmatory ledger |
| **Gate 2 Independent Audit** | **`PASS (7/7)`**: `457/457` sidecars; `20/20` Holm recomputations (`<= 5.0e-7`, `0` tier mismatches); `21/21` anchors; `0` guard violations | `39.22 min` on desktop `GTX 1650` (RSS `2,001–4,082 MiB`, VRAM `67–84 MiB`; not embedded IoT) |

*Table 7.* Two-gate reproducibility and audit governance summary (Post-Pilot Audit §2–§3; Post-Confirmatory Audit §1).

**Data and Code Availability:** Raw datasets (`CICIoT2023`, `Edge-IIoTset`) are publicly available from their original authors `[@neto2023ciciot2023; @ferrag2022edgeiiotset]`. External execution runners, test suites, and raw Gate 2 outputs are **not released by this draft**; availability remains pending institutional and intellectual-property approval.

---

## 9. Conclusion

This pre-registered, independently audited, corpus-separated evaluation of DA-FIDAF across `CICIoT2023` and `Edge-IIoTset` (`380` disjoint confirmatory runs, `20` primary Holm tests) yields a deliberately balanced record: `3` confirmatory favorable findings, `7` confirmatory adverse findings, `1` exploratory raw-only adverse finding, and `9` non-significant outcomes. The primary confirmed favorable result is bounded Byzantine sign-flip defense on `CICIoT2023` relative to unprotected continual replay (`+0.2129`, `p_Holm = 0.000196`), paired with `100.0%` stationary compute savings and passing benign-drift safety; the primary adverse result decisively falsifies uncoupled `16/16` minority-aware replay with unchanged `clean_pw = 0.10` (`6/6` adverse). Together with quantified preprocessing trade-offs and capture-order protocol-feature sensitivity on `Edge-IIoTset`, these findings demonstrate the value of pre-registered multi-corpus auditing without overclaiming transfer, privacy, or deployment readiness.
