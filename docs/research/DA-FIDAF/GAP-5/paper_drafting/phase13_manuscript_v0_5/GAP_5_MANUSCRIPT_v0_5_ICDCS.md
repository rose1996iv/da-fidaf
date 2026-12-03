# Auditing Closed-Loop Federated IoT Intrusion Detection: Pre-Registered Byzantine Defense, Replay Falsification, and Protocol-Shortcut Analysis

*Anonymous Author(s) — Double-Blind Submission (IEEE ICDCS 2027, Track 5: Interplay of AI and Distributed Systems)*

---

## Abstract

Federated intrusion detection systems (FL-IDS) for Internet of Things (IoT) networks must coordinate decentralized clients under non-identically distributed (non-IID) traffic, concept drift, and Byzantine updates without centralizing raw packets. We present a pre-registered, independently audited, corpus-separated empirical systems study of a drift-aware closed-loop federated intrusion detection framework across two external IoT corpora: binary CICIoT2023 under closed-loop drift-quorum coordination and Byzantine attribution, and Edge-IIoTset under static federated learning comparing capture-order buffered splits against whole-file holdouts. Following a frozen pre-registration protocol across ten fixed random seeds (`380` disjoint confirmatory runs plus `30` shared base checkpoints), we evaluate `20` primary hypotheses across eight strictly corpus-separated Holm-Bonferroni families (`H1`–`H8`).

The confirmatory record is deliberately balanced: `3` favorable, `7` adverse, `1` exploratory raw-only adverse, and `9` non-significant (NS) outcomes. On CICIoT2023, closed-loop attribution and tiered aggregation confirm Byzantine sign-flip defense over unprotected continual replay (`+0.2129` Macro-F1; `95%` confidence interval (CI) `[+0.1400, +0.2857]`; $p_{\text{Holm}} = 0.000196$), `100.0%` stationary round suppression (`0 B` downlink), and Benign Effective Weight Retention (BEWR) of `0.973–0.991`, while exploratory attribution-free trimmed-mean aggregation achieves similar sign-flip utility (`0.7996` vs. `0.8040`). Conversely, uncoupled `16/16` minority-aware balanced replay is falsified in `6/6` primary tests, and recovery over static models, label-flip defense, and replay forgetting gains are not confirmed. On Edge-IIoTset, HTTP/MQTT protocol features inflate capture-order Macro-F1 (`+0.0107`, $p_{\text{Holm}} < 10^{-8}$) but show no confirmed gain under unseen-file holdout (`-0.0009`, NS). All runs are non-differentially private, simulated, and strictly corpus-separated.

---

## I. Introduction

Federated intrusion detection in Internet of Things (IoT) deployments poses a coupled distributed-systems and machine-learning coordination problem: heterogeneous edge gateways must collaboratively detect evolving network attacks without centralizing raw traffic, while contending with statistical non-IID skew, temporal covariate shift, and Byzantine model poisoning `[@nguyen2019diot; @kairouz2021advances; @gama2014survey]`. In practical federated control planes, three systems tensions arise simultaneously. First, unconditional retraining wastes edge compute and network bandwidth during stationary operation, whereas static federated models can degrade once traffic shifts `[@alsamara2026xaifedids; @alhelou2026adaptive]`. Second, Byzantine sign-flipping clients can collapse unprotected federated averaging under heterogeneous IoT distributions `[@nayak2026byzantine]`, whereas overly aggressive outlier filters risk quarantining honest clients experiencing legitimate benign drift. Third, federated IDS benchmarks frequently suffer from preprocessing leakage, uncoupled class-rebalancing interactions, and capture-order protocol shortcuts that inflate reported accuracy without transferring across unseen files `[@geirhos2020shortcut; @arp2022dos]`.

Prior evaluations of drift-aware federated intrusion detection have largely focused on single-corpus benchmarks such as ToN-IoT `[@moustafa2021toniot]` or reported only favorable configurations without pre-registered family-wise error control. To evaluate how closed-loop federated control behaves across distinct operational failure modes without cross-corpus pooling, we conduct a pre-registered, independently audited, strictly corpus-separated empirical study on two external IoT corpora: **CICIoT2023** `[@neto2023ciciot2023]` (high-dimensional, `42.24:1` attack-to-benign imbalance, heavy-tailed flow scales) and **Edge-IIoTset** `[@ferrag2022edgeiiotset]` (multi-file captures prone to HTTP/MQTT protocol-feature shortcuts). Throughout this paper, the two corpora are never pooled in training, calibration, or statistical inference, and cross-dataset transfer remains outside scope.

We pre-registered three research questions prior to confirmatory execution:
- **RQ1 (Closed-Loop Federated Control on CICIoT2023):** Under non-IID partitioning and controlled covariate shift, does quorum-gated drift adaptation coupled with four-tier Byzantine attribution and proportional experience replay confirm fixed-`0.50` Macro-F1 recovery over a static model (`H1`), Byzantine/poisoning defense over unprotected continual replay (`H2`), and prior-distribution forgetting protection over compute-matched fine-tuning (`H3`)?
- **RQ2 (Minority-Aware Replay Under Class Scarcity):** Under CICIoT2023's `42.24:1` benign scarcity, does replacing proportional local replay with a minority-preserving reservoir (`<= 250` unique benign rows) and fixed `16/16` class-balanced replay—while holding inverse-prior loss weights fixed for single-factor attribution—improve drifted utility (`H4`) or forgetting (`H5`)?
- **RQ3 (Distributed Preprocessing & Protocol-Shortcut Sensitivity):** How do zero-communication client-local logarithmic scaling ($\varepsilon_{\text{preprocess}} = 0.0$) versus train-only `RobustScaler` (`H6`) and full-protocol (`Clean-19`) versus transport-only (`TCP-7`) feature schemas under capture-order versus whole-file holdouts (`H7`, `H8`) affect federated IDS generalization?

This paper makes four bounded distributed-systems and empirical-auditing contributions:
1. **Closed-Loop Federated Control Audit:** We specify and evaluate a six-phase decentralized drift-quorum and four-tier Byzantine-attribution protocol (`380` disjoint confirmatory runs, `20` Holm-adjusted primary tests across `10` fixed seeds), confirming bounded sign-flip defense over unprotected replay (`+0.2129` Macro-F1, $p_{\text{Holm}} = 0.000196$, `100.0%` malicious recall), `100.0%` stationary round suppression (`0 B` downlink), and benign-drift retention (`BEWR = 0.973–0.991`), while transparently reporting exploratory near-parity with attribution-free trimmed-mean aggregation (`0.7996` vs. `0.8040`).
2. **Pre-Registered Falsification of Uncoupled Minority-Aware Replay:** We demonstrate that stacking `16/16` class-balanced replay onto unchanged inverse-prior class weighting (`clean_pw = 0.10`) degrades both Macro-F1 and forgetting across all `6/6` confirmatory tests ($p_{\text{Holm}} \le 6.56 \times 10^{-5}$) and worsens probability calibration, measured via Expected Calibration Error (ECE).
3. **Distributed Preprocessing & Protocol-Shortcut Diagnosis:** We quantify a `-0.0103` Macro-F1 trade-off ($p_{\text{Holm}} = 0.0475$) for zero-communication logarithmic scaling relative to non-private `RobustScaler` on CICIoT2023 (`+0.0031` for `[-20, 20]` vs. `[-10, 10]` clipping, $p_{\text{Holm}} = 0.0380$), and confirm capture-order HTTP/MQTT shortcut inflation on Edge-IIoTset (`+0.0107`, $p_{\text{Holm}} < 10^{-8}$, `-0.1936` `DDoS_HTTP_Flood` recall drop) that vanishes under whole-file holdout (`-0.0009`, NS) subject to a disclosed test-composition boundary.
4. **Transparent Negative & Non-Significant Reporting:** We document non-confirmed recovery over static models (`H1`: `3/3` NS), non-confirmed label-flip defense (`H2`: NS, `3.57%` malicious recall), and absent replay forgetting advantage (`H3`: `0/3` favorable) as explicit empirical boundaries.

---

## II. Related Work

Foundational federated optimization and Byzantine-robust aggregation methods include Federated Averaging (`FedAvg`) `[@mcmahan2017fedavg]`, proximal heterogeneity regularization (`FedProx`) `[@li2020fedprox]`, distance-based filtering (`Krum`) `[@blanchard2017krum]`, and coordinate-wise trimmed-mean and median aggregation `[@yin2018byzantine]`. Early federated IoT anomaly detection (`DÏoT`) `[@nguyen2019diot]` demonstrated decentralized gateway training without raw traffic sharing, while benchmark corpora such as ToN-IoT `[@moustafa2021toniot]`, CICIoT2023 `[@neto2023ciciot2023]`, and Edge-IIoTset `[@ferrag2022edgeiiotset]` enabled multi-attack evaluation.

Recent federated IoT IDS proposals address non-stationary traffic, continual learning, and heterogeneous edge clients. *Falcon* `[@yang2026falcon]` targets federated incremental intrusion detection in heterogeneous consumer-centric IoT, and Carillo et al. `[@carillo2026federated]` examine federated incremental network intrusion detection for emerging IoT threats. Related continual and drift-adaptive FL-IDS architectures include `Fed-CLIDS` `[@yang2025fedclids]`, concept-matching federated continual learning `[@jiang2025concept]`, adaptive federated DDoS continual learning `[@benameur2025fcl]`, drift-adaptive IoT device management `[@zhou2024driftadaptfl]`, `XAI-FedIDS` `[@alsamara2026xaifedids]`, and `FedTrident` `[@singh2026fedtrident]`. Simultaneous concept drift and Byzantine attacks in Industrial IoT have been studied via statistical drift checks and robust weighting `[@alhelou2026adaptive]`, alongside Byzantine-resilient edge IDS evaluation on CICIoT2023 and Edge-IIoTset `[@nayak2026byzantine]`. Calibration collapse and logit bias under non-IID, long-tailed federated IoT data have also been documented `[@wang2022logit; @nwakanma2026calibration]`.

Methodologically, our client-side drift monitors build on the Population Stability Index (PSI) `[@yurdakul2020psi; @alhelou2026adaptive]` and the sequential Page-Hinkley test `[@page1954continuous; @hinkley1971inference]`, while continual adaptation draws on experience replay `[@parisi2019continual; @rolnick2019replay]`. Statistical inference uses step-down Holm-Bonferroni correction `[@holm1979simple]` and exact Wilcoxon signed-rank tests `[@wilcoxon1945individual]`, complementing matched-seed testing in recent FL-IDS work `[@nayak2026byzantine; @alsamara2026xaifedids]`. Finally, our Edge-IIoTset feature-schema audit operationalizes shortcut-learning, ML-security evaluation, and IDS dataset-troubleshooting concerns `[@geirhos2020shortcut; @arp2022dos; @engelen2021troubleshooting]`. Unlike prior work claiming universal superiority across pooled datasets, we provide a pre-registered systems audit that isolates where closed-loop attribution succeeds, where it matches attribution-free trimmed-mean aggregation, and where local replay or split shortcuts fail.

---

## III. System Model and Closed-Loop Federated Protocol

### A. Distributed Topology, Model Footprint, and Local Preprocessing
We model a synchronous federated IDS comprising a central aggregation server and $K = 10$ simulated logical IoT gateways ($k \in \{0,\dots,9\}$) holding non-IID local traffic streams. All corpora share a compact multilayer perceptron backbone (`CompactMLP`): `Linear(d, 64) -> LayerNorm(64) -> GELU -> Dropout(0.10) -> Linear(64, 32) -> LayerNorm(32) -> GELU -> Linear(32, 1)`. Per-round update payloads are `4,865` float32 parameters (`19,460 B`) on CICIoT2023 ($d = 39$), `3,585` parameters (`14,340 B`) on Edge-IIoTset `Clean-19` ($d = 19$), and `2,817` parameters (`11,268 B`) on `TCP-7` ($d = 7$).

To avoid exchanging feature statistics across gateways, primary preprocessing applies zero-communication client-local signed logarithmic scaling (`fixed_domain_log1p`, $\varepsilon_{\text{preprocess}} = 0.0$): non-finite values map via `NaN -> 0.0` and $\pm\infty \to \pm c$, followed by $\operatorname{sign}(x)\ln(1 + |x|)$ clipped to $[-20.0, 20.0]$ in `float32`. Sensitivity arms compare `[-10.0, 10.0]` clipping on CICIoT2023 (pre-clipping `43.78%` of `Rate` values) and non-private train-only `RobustScaler` (`clip = 20.0`, fitted strictly on $X_{\text{train}}$).

### B. Client-Side Drift Monitoring and Quorum Gating
In each closed-loop round $t \in \{1,\dots,10\}$ on CICIoT2023 (Figure 1, Algorithm 1), gateways execute two local detectors before requesting federated adaptation:
1. **Population Stability Index (PSI):** Client $k$ fits `n_bins = 5` empirical quantile bin edges strictly on its row-disjoint local validation reference split ($D_{\text{val\_psi\_ref},k}$). With Laplace-smoothed bin probabilities $p_{j,b} = ((c_{j,b}/N) + \epsilon) / \sum_{b'}((c_{j,b'}/N) + \epsilon)$ ($\epsilon = 10^{-6}$), client $k$ computes:
   $$\text{PSI}_j = \sum_{b} \left(p_{j,b}^{\text{curr}} - p_{j,b}^{\text{ref}}\right)\ln\!\left(\frac{p_{j,b}^{\text{curr}}}{p_{j,b}^{\text{ref}}}\right), \qquad \text{PSI}_{t,k} = \max_j \text{PSI}_j,$$
   flagging covariate shift when $\text{PSI}_{t,k} \ge 0.25$.
2. **Page-Hinkley Change Detector:** On its pre-adaptation unweighted binary cross-entropy (BCE) stream $x_n = \mathcal{L}_{\text{BCE}}(M_{t-1}; S_{t,k})$, client $k$ updates running statistics ($\delta = 0.005$, $\lambda = 0.10$, `min_samples = 3`):
   $$\bar{x}_n = \bar{x}_{n-1} + \frac{x_n - \bar{x}_{n-1}}{n}, \quad U_n = U_{n-1} + (x_n - \bar{x}_n - \delta), \quad m_n = \min(m_{n-1}, U_n),$$
   triggering $\text{PH}_{t,k} = \mathbb{I}[n \ge 3 \land (U_n - m_n) > 0.10]$.

Client $k$ submits a 1-bit drift vote $v_{t,k}^{\text{drift}} = (\text{PSI}_{t,k} \ge 0.25) \lor \text{PH}_{t,k}$. Let $\mathcal{A}_t^{\text{cand}} = \{k : v_{t,k}^{\text{drift}} = 1\}$. If $|\mathcal{A}_t^{\text{cand}}| < q_{\min} = 3$ (**Phase 3 quorum check**), **zero clients train** (`0` gradient steps, `0 B` uplink/downlink model payload, $M_t = M_{t-1}$).

### C. Local Continual Adaptation and Minority-Aware Variant
When $|\mathcal{A}_t^{\text{cand}}| \ge 3$ (**Phase 4**), candidate clients execute `N_adapt_steps = 8` local `AdamW` steps (`lr = 2e-3`, `weight_decay = 1e-4`, `clip_grad_norm = 5.0`, `batch_size = 64`, `512` sample presentations/client-round) using per-client clamped inverse-prior positive weights `clean_pw[k] = min(10.0, max(0.1, n_neg / n_pos))` (clamped at `0.10` under `42:1` attack prevalence). The primary system (`Full-System`) mixes `32` current samples with `32` proportionally sampled rows from a frozen local reservoir $B_k$ (`cap = 500`), whereas compute-matched `Fine-Tune` uses `64` current / `0` replay samples. To test minority preservation under `42.24:1` benign scarcity, the **Minority-Aware Replay** treatment builds $B_k$ without replacement (up to `<= 250` unique minority rows, remainder majority up to `500`) and draws fixed `16/16` class-balanced shuffled-cycle replay half-batches (allowing within-step wrap-around when $1 \le |B_{k,c}| < 16$) while holding `clean_pw[k]` unchanged for single-factor attribution.

### D. Server-Side Drift-Aware Attribution and Four-Tier Aggregation
When $|\mathcal{A}_t^{\text{cand}}| \ge 3$, the server invokes the role-isolated attribution module (**Phase 5**) strictly over the active candidate cohort $C_t = \mathcal{A}_t^{\text{cand}}$ using a disjoint clean validation probe $D_{\text{val\_probe}}$ (`1,200` stratified rows). For each $k \in C_t$ with submitted update $\Delta_{t,k} \in \mathbb{R}^P$:
1. **Cohort Geometry & Probe Signals:** Let $\tilde{\Delta}_t = \operatorname{coord\_median}_{j \in C_t}(\Delta_{t,j})$, relative norm $r_{t,k} = \|\Delta_{t,k}\|_2 / \max(\|\tilde{\Delta}_t\|_2, 10^{-9})$, cosine alignment $c_{t,k} = \langle \Delta_{t,k}, \tilde{\Delta}_t \rangle / (\max(\|\Delta_{t,k}\|_2, 10^{-9})\max(\|\tilde{\Delta}_t\|_2, 10^{-9}))$, drift indicator $I_{t,k} = \mathbb{I}[\text{PSI}_{t,k} \ge 0.25]$, and probe loss delta $\Delta\ell_{t,k}^{\text{val}} = \mathcal{L}_{\text{BCE}}(M_{t-1} + \Delta_{t,k}; D_{\text{val\_probe}}) - \mathcal{L}_{\text{BCE}}(M_{t-1}; D_{\text{val\_probe}})$ with cohort median $m_t = \operatorname{median}_{j \in C_t}(\Delta\ell_{t,j}^{\text{val}})$.
2. **Drift-Stratified Probe $z$-Score:** Stratify the reference median by $I_{t,k}$ whenever at least two cohort peers share the same drift state:
   $$v_{t,k} = \max\!\left(0,\; \frac{\Delta\ell_{t,k}^{\text{val}} - m^{\text{ref}}_{t,k}}{\max(\operatorname{med}_{j \in C_t} |\Delta\ell_{t,j}^{\text{val}} - m_t|,\; 0.015)}\right),$$
   where $m^{\text{ref}}_{t,k} = \operatorname{med}_{j \in C_t: I_{t,j}=I_{t,k}}(\Delta\ell_{t,j}^{\text{val}})$ if $|\{j \in C_t : I_{t,j} = I_{t,k}\}| \ge 2$, else $m_t$.
3. **Geometry Risk & Alignment Dampening:** For finite updates,
   $$g_{t,k} = \mathbb{I}[c_{t,k} < 0]\min(3.0,\, 3.0|c_{t,k}|) + \mathbb{I}[r_{t,k} > 2.5]\min(3.0,\, 0.8(r_{t,k} - 2.5)),$$
   (and $g_{t,k} = 6.0$ if non-finite). If $I_{t,k} = 1 \land c_{t,k} \ge 0.15 \land r_{t,k} < 3.0$, benign-aligned drifted updates are dampened via $g_{t,k} \leftarrow 0.25\,g_{t,k}$ and $v_{t,k} \leftarrow 0.40\,v_{t,k}$.
4. **Persistent Exponential Moving Average (EMA), Catastrophic Check & Strikes:** Client $k$'s EMA initializes on $k$'s first attributed round and remains unchanged when $k \notin C_t$:
   $$s^{\text{inst}}_{t,k} = 0.55\,g_{t,k} + 0.45\min(3.5,\, v_{t,k}), \qquad e_{t,k} = \begin{cases} s^{\text{inst}}_{t,k}, & \text{first attributed round for } k \\ 0.60\,e_{\text{prev},k} + 0.40\,s^{\text{inst}}_{t,k}, & \text{otherwise,} \end{cases}$$
   $$\text{cat}_{t,k} = \mathbb{I}\!\left[\neg\text{all\_finite}(\Delta_{t,k}) \lor r_{t,k} \ge 5.0 \lor (c_{t,k} \le -0.35 \land r_{t,k} \ge 2.0)\right],$$
   $$\text{strikes}_{t,k} = \begin{cases} \text{strikes}_{\text{prev},k} + 1, & \text{cat}_{t,k} \lor e_{t,k} \ge 1.65 \\ \max(0,\, \text{strikes}_{\text{prev},k} - 1), & \text{otherwise.} \end{cases}$$
5. **Four-Tier Response, Fail-Closed Veto & Hybrid Aggregation:** Thresholds `(0.75, 1.15, 1.65)` assign weights $w_{t,k}^{\text{attr}}$: `Quarantine` (`0.00`) if $\text{cat}_{t,k} \lor \text{strikes}_{t,k} \ge 2$; else `Hold` (`0.10`) if $e_{t,k} \ge 1.15$; else `Downweight` (`0.35`) if $e_{t,k} \ge 0.75$; else `Accept` (`1.00`). If fewer than `3` clients receive `Accept` ($|\mathcal{A}_t^{\text{acc}}| < 3$), the server executes a **fail-closed quorum veto** ($M_t = M_{t-1}$, `0 B` downlink). Otherwise, kept updates ($w_{t,k}^{\text{attr}} > 0$) are weighted by $w_k^{\text{eff}} = w_{t,k}^{\text{attr}} \cdot |S_{t,k}|$ and aggregated via $0.5 \cdot \text{WeightedFedAvg} + 0.5 \cdot \text{TrimmedMean}(0.15)$ when $|\text{kept}| \ge 5$ (else `WeightedFedAvg`). On committed rounds (**Phase 6**), $M_t$ is broadcast and `Page-Hinkley` detectors reset strictly for accepted clients.

**Algorithm 1: Synchronous Closed-Loop Round (`t = 1..10`)**
```text
Input: Global model M_{t-1}, gateways k=0..9, probe D_val_probe, quorum q_min=3
1. [Evaluation-Only, Phase 1] Evaluate M_{t-1} on unmodified benign streams S_{t,k};
   log fleet F1@0.50 (averaged over R5..R10) and per-client pre-adaptation BCE.
2. [Client Protocol, Phase 2] Each client k computes PSI_{t,k} and PH_{t,k},
   then sends 1-bit drift vote v_{t,k}^{drift} = (PSI_{t,k} >= 0.25) OR PH_{t,k}.
3. [Server Protocol, Phase 3] Form A_t^{cand} = {k : v_{t,k}^{drift} = 1}.
   If |A_t^{cand}| < q_min: set M_t <- M_{t-1} (0 steps, 0 B payload); continue.
4. [Client Protocol, Phase 4] Each k in A_t^{cand} runs 8 local AdamW steps
   (batch 64; proportional 32/32 replay, 16/16 MinAware, or 64/0 Fine-Tune)
   and uploads parameter delta Delta_{t,k} (19,460 B on CICIoT2023).
5. [Server Protocol, Phase 5] Over C_t = A_t^{cand}, compute (r, c, v, g, e, strikes)
   against D_val_probe; assign 4-tier weights w_{t,k}^{attr} in {0, 0.10, 0.35, 1.00}.
   If |{k : w_{t,k}^{attr} = 1.00}| < q_min: veto update (M_t <- M_{t-1}, 0 B downlink).
   Else: aggregate kept updates via 0.5*WeightedFedAvg + 0.5*TrimmedMean(0.15)
   (|kept| >= 5, else WeightedFedAvg) to form M_t.
6. [Protocol Commit, Phase 6] Broadcast M_t; reset PH_k strictly for Accept clients.
7. [Evaluation-Only, Post-R10] Compute Forgetting on untouched D_prior_audit and
   secondary metrics on untouched X_test.
```

![Fig. 1. Six-phase closed-loop federated adaptation and attribution round on CICIoT2023.](figures/fig1_closed_loop_architecture.pdf)

---

## IV. Pre-Registered Experimental Methodology

### A. Corpora and Leakage-Free Split Designs
All splits are deterministic and verified leak-free (Table I):
- **CICIoT2023:** Across `63` CSV shards (`45,019,234` valid rows, `9` malformed skipped), uniform global striding (`stride = 200`) yields `225,097` rows across `39` float64 features. Grouping by `BLAKE2b-128` 39-feature hashes drops `3` binary-conflict groups (`12` rows), retaining `225,085` binary rows (`189,779` groups; `5,206` Benign / `219,879` Attack; `42.24:1`) split `70/15/15` (`157,559 / 33,763 / 33,763`) with **`0` cross-split feature-hash overlap**. Each seed splits `Train` (`85/15`) into $D_{\text{fl\_train}}$ (`133,925`) and $D_{\text{prior\_audit}}$ (`23,634`), partitions `Val` into $D_{\text{val\_cal}}$ (`5,065`), $D_{\text{val\_psi\_ref}}$ (`5,064`), $D_{\text{val\_probe}}$ (`1,200`), and `10` round streams $S_1 \dots S_{10}$ (`~1,857` rows/round), leaving $X_{\text{test}}$ (`33,763`) `100%` untouched.
- **Edge-IIoTset:** From `24` raw CSVs, `19` integrity-verified files (`8` Normal + `11` Attack) are retained (`4` integrity-failed CSVs and all-zero `DDoS_ICMP_Flood` excluded) under two schemas: `Clean-19` ($d = 19$, ARP/HTTP/TCP/MQTT) and `TCP-7` ($d = 7$, transport-only). Two strictly separated split designs are evaluated (Figure 2): **Design B** (capture-order `70/15/15` per file with `2%` internal discard buffers guarded by live `buf >= max_timestamp_inversion_span + 1` on `19/19` files, minimum margin `+19` rows; `346,450` capped rows) and **Design A** (whole-file disjoint `9/5/5` split; `346,926` rows, placing `DDoS_HTTP_Flood_attack.csv` in `Val` and `5` unseen files in `Test`).

| Corpus | Evaluation Mode & Split | Schema (`Params`) | Train / Val / Test | Ratio & Integrity Guard |
|---|---|---|---|---|
| **CICIoT2023** | Closed-loop (`stride=200`, `BLAKE2b-128` grouped `70/15/15`) | `39` features (`4,865`) | `157,559 / 33,763 / 33,763` | `42.24:1`; `0` cross-split hash overlap; `X_test` untouched |
| **Edge Design B** | Static Base-FL (`19` files, capture-order `70/15/15` + `2%` buf) | `Clean-19` (`3,585`) vs `TCP-7` (`2,817`) | `242,514 / 51,967 / 51,969` | `1.37:1`; `buf >= max_inversion + 1` on `19/19` files |
| **Edge Design A** | Static Base-FL (`19` files, whole-file `9 / 5 / 5`) | `Clean-19` (`3,585`) vs `TCP-7` (`2,817`) | `175,000 / 95,000 / 76,926` | Test `1.86:1`; `0` file overlap; separated from Design B |

*Table I.* Corpus, feature-schema, and leakage-free split configurations.

![Fig. 2. Edge-IIoTset Design B capture-order buffered split versus Design A whole-file disjoint holdout.](figures/fig2_edge_split_designs.pdf)

### B. Scenarios, Primary Metrics, Seeds, and Statistical Analysis Plan
All experiments use `10` fixed matched random seeds: `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` ($n = 10$, $df = 9$, exact two-sided Wilcoxon floor $p_{\min} = 0.001953$). Base federated training (`Base-FL`) executes `10` rounds of `Dir(0.5)` non-IID `FedAvg` (`2` local epochs, `batch_size = 1024`, `AdamW(lr = 5e-3)`). On CICIoT2023, closed-loop trajectories run `R1–R3` clean and `R4–R10` active across four scenarios: **S0** (stationary control), **S1** (synthetic covariate shift $+1.5 + \mathcal{N}(0, 0.1^2)$ on verified features `[Rate, Tot sum, Max]` for $k \in \{2..9\}$), **S2** (`S1` + `40%` label-flip on $k \in \{0,1\}$), and **S5** (`S1` + $-8.0\times$ scaled sign-flip on $k \in \{0,1\}$). Because Edge-IIoTset failed its pre-registered PSI drift-detectability precheck (`0.00%` fleet recall on `tcp.len`-only shift), Edge-IIoTset is evaluated strictly under static `Base-FL`. Across `17` configurations (`11` CICIoT2023 + `6` Edge-IIoTset), the confirmatory suite comprises **`380` disjoint confirmatory runs** (`320` CICIoT2023 + `60` Edge-IIoTset) plus `30` reusable shared CICIoT2023 $M_0$ checkpoints (`410` total jobs; `2` determinism-pilot runs strictly excluded).

Three pre-registered primary metrics govern confirmatory testing:
1. **CICIoT2023 Utility (`F1@0.50`):** Mean pre-adaptation fixed-`0.50` Macro-F1 across active rounds `R5–R10` (higher favorable, `> 0`).
2. **CICIoT2023 Prior-Audit Forgetting ($\Delta_{\text{forget}}$):**
   $$\Delta_{\text{forget}} = \mathcal{L}_{\text{BCE}}(M_{10}; D_{\text{prior\_audit}}) - \mathcal{L}_{\text{BCE}}(M_0; D_{\text{prior\_audit}})$$
   (lower favorable, `< 0`; negative values indicate reduced loss on the prior audit split).
3. **Edge-IIoTset Static Utility (`Test F1`):** Fixed-`0.50` Macro-F1 of $M_0$ on untouched $X_{\text{test}}$ (higher favorable, `> 0`).

Secondary operational telemetry logged outside primary inference includes validation-calibrated Macro-F1 (`F1@tau_val`), binary positive-class Expected Calibration Error (`ECE`), Benign Effective Weight Retention (`BEWR`, fraction of honest client weight retained after attribution), Benign False-Quarantine Rate (`BFQR`, fraction of honest client-rounds quarantined), and Malicious Weight Acceptance Rate (`MAR`, fraction of adversarial client weight accepted).

Twenty primary hypotheses across `8` strictly corpus-separated families (`H1`–`H8`) are tested via matched-seed paired Student-$t$ tests ($n = 10, df = 9$), companion exact two-sided Wilcoxon signed-rank tests `[@wilcoxon1945individual]`, and within-family step-down Holm-Bonferroni adjustment `[@holm1979simple]` ($\alpha = 0.05$). Reported `95%` CIs are unadjusted nominal per-test intervals; confirmatory significance requires $p_{\text{Holm}} < 0.05$, yielding four non-interchangeable tiers: **Favorable**, **Adverse**, **Exploratory Raw-Only** (raw $p < 0.05$ with $p_{\text{Holm}} \ge 0.05$), and **NS** (raw $p \ge 0.05$). Attribution-free `TrimmedMean(0.20)` `[@yin2018byzantine]` and `Binary-Tier` (removing intermediate `Downweight`/`Hold` tiers) are pre-registered strictly as exploratory ablations outside primary Holm inference.

---

## V. Confirmatory and Diagnostic Results

### A. Master Holm-Bonferroni Outcome Accounting (`20` Primary Tests)
Table II and Figure 3 report all `20` primary tests: **`3` favorable**, **`7` adverse**, **`1` exploratory raw-only adverse**, and **`9` non-significant**. Exact Wilcoxon signed-rank tests corroborate every Holm-confirmed verdict ($p_{\text{Wilc}} \le 0.01367$ across all `10` confirmed results).

| Corpus | Family (`m`) | Scen. | Treatment vs. Baseline | Metric (Fav.) | Treat Mean ± SD | Base Mean ± SD | Mean Diff (`95% CI`) | $d_z$ | Raw $p$ ($p_{\text{Wilc}}$) | $p_{\text{Holm}}$ | Tier |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| CIC | `H1` (`3`) | `S1` | Full vs Static | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.7673 ± 0.1035` | `+0.0358` (`[-0.0136, +0.0853]`) | `+0.518` | `0.1358` (`0.4316`) | `0.4073` | `NS` |
| CIC | `H1` (`3`) | `S2` | Full vs Static | `F1@0.50` (`>0`) | `0.7969 ± 0.0260` | `0.7667 ± 0.1042` | `+0.0303` (`[-0.0287, +0.0893]`) | `+0.367` | `0.2757` (`1.0000`) | `0.4073` | `NS` |
| CIC | `H1` (`3`) | `S5` | Full vs Static | `F1@0.50` (`>0`) | `0.8040 ± 0.0346` | `0.7672 ± 0.1042` | `+0.0368` (`[-0.0161, +0.0897]`) | `+0.497` | `0.1503` (`0.6953`) | `0.4073` | `NS` |
| CIC | `H2` (`2`) | `S2` | Full vs Unprot-Replay | `F1@0.50` (`>0`) | `0.7969 ± 0.0260` | `0.7970 ± 0.0248` | `-0.0001` (`[-0.0031, +0.0029]`) | `-0.030` | `0.9263` (`0.9219`) | `0.9263` | `NS` |
| CIC | `H2` (`2`) | `S5` | Full vs Unprot-Replay | `F1@0.50` (`>0`) | `0.8040 ± 0.0346` | `0.5911 ± 0.1073` | **`+0.2129`** (`[+0.1400, +0.2857]`) | **`+2.090`** | `9.82e-5` (`0.00391`) | **`0.000196`** | **FAVORABLE** |
| CIC | `H3` (`3`) | `S1` | Full vs Fine-Tune | Forget (`<0`) | `-0.0162 ± 0.0941` | `-0.0191 ± 0.0916` | `+0.0029` (`[-0.0013, +0.0070]`) | `+0.494` | `0.1526` (`0.2754`) | `0.2872` | `NS` |
| CIC | `H3` (`3`) | `S2` | Full vs Fine-Tune | Forget (`<0`) | `-0.0143 ± 0.0910` | `-0.0173 ± 0.0868` | `+0.0030` (`[-0.0012, +0.0073]`) | `+0.507` | `0.1436` (`0.1602`) | `0.2872` | `NS` |
| CIC | `H3` (`3`) | `S5` | Full vs Fine-Tune | Forget (`<0`) | `-0.0142 ± 0.0915` | `-0.0196 ± 0.0926` | `+0.0054` (`[+0.0007, +0.0102]`) | `+0.819` | `0.0292` (`0.0371`) | `0.0876` | `EXPLOR. (adv.)` |
| CIC | `H4` (`3`) | `S1` | MinAware vs Full | `F1@0.50` (`>0`) | `0.7844 ± 0.0329` | `0.8032 ± 0.0386` | **`-0.0188`** (`[-0.0245, -0.0131]`) | **`-2.372`** | `3.70e-5` (`0.00195`) | **`6.56e-5`** | **ADVERSE** |
| CIC | `H4` (`3`) | `S2` | MinAware vs Full | `F1@0.50` (`>0`) | `0.7741 ± 0.0340` | `0.7969 ± 0.0260` | **`-0.0228`** (`[-0.0296, -0.0160]`) | **`-2.408`** | `3.28e-5` (`0.00195`) | **`6.56e-5`** | **ADVERSE** |
| CIC | `H4` (`3`) | `S5` | MinAware vs Full | `F1@0.50` (`>0`) | `0.7849 ± 0.0316` | `0.8040 ± 0.0346` | **`-0.0191`** (`[-0.0237, -0.0145]`) | **`-2.966`** | `6.08e-6` (`0.00195`) | **`1.82e-5`** | **ADVERSE** |
| CIC | `H5` (`3`) | `S1` | MinAware vs Full | Forget (`<0`) | `+0.0283 ± 0.0980` | `-0.0162 ± 0.0941` | **`+0.0446`** (`[+0.0405, +0.0486]`) | **`+7.817`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **ADVERSE** |
| CIC | `H5` (`3`) | `S2` | MinAware vs Full | Forget (`<0`) | `+0.0316 ± 0.0919` | `-0.0143 ± 0.0910` | **`+0.0459`** (`[+0.0421, +0.0497]`) | **`+8.564`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **ADVERSE** |
| CIC | `H5` (`3`) | `S5` | MinAware vs Full | Forget (`<0`) | `+0.0272 ± 0.0981` | `-0.0142 ± 0.0915` | **`+0.0413`** (`[+0.0354, +0.0472]`) | **`+5.038`** | `7.0e-8` (`0.00195`) | **`7.0e-8`** | **ADVERSE** |
| CIC | `H6` (`2`) | `S1` | `log1p20` vs `clip10` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.8000 ± 0.0412` | **`+0.0031`** (`[+0.0006, +0.0056]`) | **`+0.902`** | `0.0190` (`0.00977`) | **`0.0380`** | **FAVORABLE** |
| CIC | `H6` (`2`) | `S1` | `log1p20` vs `Robust` | `F1@0.50` (`>0`) | `0.8032 ± 0.0386` | `0.8135 ± 0.0266` | **`-0.0103`** (`[-0.0205, -0.0001]`) | **`-0.725`** | `0.0475` (`0.01367`) | **`0.0475`** | **ADVERSE** |
| Edge-B | `H7` (`2`) | static | `Clean-19` vs `TCP-7` | `Test F1` (`>0`) | `0.7741 ± 0.0016` | `0.7634 ± 0.0020` | **`+0.0107`** (`[+0.0096, +0.0117]`) | **`+7.506`** | `<1e-8` (`0.00195`) | **`<1e-8`** | **FAVORABLE** |
| Edge-B | `H7` (`2`) | static | `log1p20` vs `Robust` | `Test F1` (`>0`) | `0.7741 ± 0.0016` | `0.7744 ± 0.0018` | `-0.0004` (`[-0.0012, +0.0005]`) | `-0.316` | `0.3434` (`1.0000`) | `0.3434` | `NS` |
| Edge-A | `H8` (`2`) | static | `Clean-19` vs `TCP-7` | `Test F1` (`>0`) | `0.7056 ± 0.0059` | `0.7065 ± 0.0058` | `-0.0009` (`[-0.0035, +0.0016]`) | `-0.255` | `0.4407` (`0.0840`) | `0.6869` | `NS` |
| Edge-A | `H8` (`2`) | static | `log1p20` vs `Robust` | `Test F1` (`>0`) | `0.7056 ± 0.0059` | `0.7067 ± 0.0058` | `-0.0011` (`[-0.0037, +0.0014]`) | `-0.316` | `0.3434` (`1.0000`) | `0.6869` | `NS` |

*Table II.* Master confirmatory Holm-Bonferroni results (`20/20` tests, $n = 10, df = 9$). `SD`: standard deviation; `95%` CIs are nominal per-test intervals; `<1e-8` denotes reporting-floor rounding; `p_Wilc = 1.0000` in `H7`/`H8` scaler rows reflects `9/10` zero-difference ties.

![Fig. 3. Forest plot of all 20 primary Holm-Bonferroni mean differences and nominal 95% CIs.](figures/fig3_holm_forest_plot.pdf)

### B. Favorable, Adverse, Exploratory, and Systems Telemetry Findings
1. **Byzantine Sign-Flip Defense, Stationary Savings & Exploratory `TrimmedMean` Near-Parity:** On CICIoT2023 `S5`, `Full-System` outperformed unprotected continual replay by `+0.2129` Macro-F1 (`0.8040 ± 0.0346` vs. `0.5911 ± 0.1073`, $p_{\text{Holm}} = 0.000196$, `100.0%` malicious recall, `MAR = 0.0000`, `BEWR = 0.9860`, `BFQR = 0.0036`, `0` vetoes; Table III). Under stationary `S0`, quorum gating achieved `100.0%` compute/downlink savings (`0` false alarms), and all four `S1` attributed configurations passed benign-drift safety (`BEWR = 0.9725–0.9905`, `BFQR <= 0.0035`, `0` vetoes). Critically, exploratory ablations `TrimmedMean(0.20)` (`S5 F1@0.50 = 0.7996 ± 0.0401`) and `Binary-Tier` (`0.8040 ± 0.0331`) achieved similar descriptive `S5` utility. Because these configurations lie outside primary Holm inference, these results **do not** prove superiority or equivalence between closed-loop attribution and attribution-free `TrimmedMean(0.20)`; confirmatory defense is established specifically against unprotected replay.
2. **Honest Falsification of Uncoupled Minority-Aware Replay (`6/6` Adverse):** Relative to proportional replay, `16/16` minority-aware replay degraded fixed-`0.50` Macro-F1 across `S1/S2/S5` (`-0.0188`, `-0.0228`, `-0.0191`, all $p_{\text{Holm}} \le 6.56 \times 10^{-5}$), worsened prior-audit forgetting (`+0.0446`, `+0.0459`, `+0.0413`, all $p_{\text{Holm}} \le 7.0 \times 10^{-8}$), and elevated `X_test ECE` from `0.0204–0.0243` to `0.0306–0.0373` (Figure 4).
3. **Preprocessing & Edge-IIoTset Protocol-Shortcut Audit:** On CICIoT2023 `S1`, `[-20, 20]` clipping outperformed `[-10, 10]` (`+0.0031`, $p_{\text{Holm}} = 0.0380$) while trailing train-only `RobustScaler` (`-0.0103`, $p_{\text{Holm}} = 0.0475$). On Edge-IIoTset `Design B`, `Clean-19` exceeded `TCP-7` by `+0.0107` ($p_{\text{Holm}} < 10^{-8}$) with a `-0.1936` `DDoS_HTTP_Flood` recall drop (`0.5836` → `0.3900`; Figure 5, Table III), whereas `Design A` showed no confirmed advantage (`-0.0009`, NS).
4. **Non-Confirmed Hypotheses (`1` Exploratory, `9` NS):** `H1` recovery over static (`+0.0303` to `+0.0368`, $p_{\text{Holm}} = 0.4073$, high static standard deviation `SD = 0.104`), `H2` label-flip defense (`-0.0001`, $p_{\text{Holm}} = 0.9263$, `3.57%` malicious recall, `MAR = 0.7671`), `H3` forgetting advantage (`S1/S2` NS; `S5` `+0.0054`, raw $p = 0.0292$, $p_{\text{Holm}} = 0.0876$, exploratory raw-only adverse), and `Edge` scaler contrasts (`NS`) were not confirmed.

| Corpus / Scen. | Configuration | Primary `F1@0.50` | Sec. `F1@tau_val` | Forgetting $\Delta$ | `Test ECE` | Key Systems / Per-File Telemetry |
|---|---|---:|---:|---:|---:|---|
| CIC `S0` | All `log1p20` | `0.7855 ± 0.1033` | `0.7491 ± 0.2553` | `+0.0000` | `0.0132` | Savings `1.0000 ± 0.0000` (`0` false alarms, `0 B` downlink) |
| CIC `S1` | Full (`log1p20`) | `0.8032 ± 0.0386` | `0.7400 ± 0.2523` | `-0.0162 ± 0.0941` | `0.0204` | `BEWR=0.9774`, `BFQR=0.0017`, `0` vetoes |
| CIC `S1` | MinAware (`log1p20`) | `0.7844 ± 0.0329` | `0.7194 ± 0.2450` | `+0.0283 ± 0.0980` | `0.0310` | `BEWR=0.9905`, `BFQR=0.0000`, `pools<16 ∈ {0..3}` |
| CIC `S2` | Full (`log1p20`) | `0.7969 ± 0.0260` | `0.7342 ± 0.2503` | `-0.0143 ± 0.0910` | `0.0243` | `MAR=0.7671`, `mal_recall=0.0357`, `BEWR=0.9847` |
| CIC `S5` | Unprot-Replay | `0.5911 ± 0.1073` | `0.5080 ± 0.1872` | `+0.2187 ± 0.2261` | `0.0649` | `MAR=1.0000` (collapses under sign-flip) |
| CIC `S5` | Full (`log1p20`) | `0.8040 ± 0.0346` | `0.7409 ± 0.2526` | `-0.0142 ± 0.0915` | `0.0223` | `MAR=0.0000`, `mal_recall=1.0000`, `BEWR=0.9860`, `BFQR=0.0036` |
| Edge-B | `Clean-19` / `TCP-7` | `0.7741` / `0.7634` | `0.7771` / `0.7661` | — | `0.0314` / `0.0355` | `DDoS_HTTP_Flood` recall `0.5836` → `0.3900` (`-0.1936`) |
| Edge-A | `Clean-19` / `TCP-7` | `0.7056` / `0.7065` | `0.7074` / `0.6919` | — | `0.0380` / `0.0460` | `OS_Fing=0.8651`, `Ransom=0.5597`, `XSS=0.2814/0.2955` |

*Table III.* Selected aggregate descriptive telemetry on CICIoT2023 and Edge-IIoTset ($n = 10$).

![Fig. 4. Falsification of uncoupled minority-aware replay across S1, S2, and S5.](figures/fig4_minaware_falsification.pdf)

![Fig. 5. Edge-IIoTset Clean-19 vs TCP-7 sensitivity and Design B DDoS_HTTP_Flood recall drop.](figures/fig5_edge_protocol_shortcut.pdf)

---

## VI. Discussion, Limitations, and Threats to Validity

### A. Distributed-Systems Lessons
1. **Operational Role of Closed-Loop Control vs. `TrimmedMean`:** Because exploratory `TrimmedMean(0.20)` (`0.7996`) nearly matches `Full-System` (`0.8040`) under `S5` sign-flipping, the practical distributed-systems differentiation of drift-aware closed-loop control lies not in raw `S5` Macro-F1 superiority over robust aggregators, but in **`100.0%` stationary round suppression (`0 B` downlink under `S0`)**, **explicit benign-drift protection (`BEWR = 0.973–0.991`)**, and **client-level attribution telemetry**.
2. **Why Uncoupled Minority-Aware Replay Fails:** Combining `16/16` balanced replay with unchanged `clean_pw[k] = 0.10` creates an effective `~3.5:1` benign-over-attack batch weighting against CICIoT2023's `42.24:1` prior, shifting decision logits and elevating `ECE` (`0.0204–0.0243` → `0.0306–0.0373`), consistent with federated logit-bias findings `[@wang2022logit; @nwakanma2026calibration]`. Only the uncoupled variant is falsified; a recoupled weighting variant remains untested.
3. **Protocol-Shortcut Diagnosis and Benchmark Validity:** Edge-IIoTset `Design B`'s `+0.0107` gain and `-0.1936` `DDoS_HTTP_Flood` recall drop confirm sensitivity to application-layer protocol fields `[@geirhos2020shortcut; @arp2022dos]`. However, because `Design A` assigns `DDoS_HTTP_Flood_attack.csv` to `Val` rather than `Test` (Figure 2), `Design A`'s non-significance (`-0.0009`) reflects test-file composition as well as potential non-transfer and cannot prove non-transfer.

### B. Scope Boundaries and Explicit Non-Claims
All `380` runs are strictly **non-differentially private (Non-DP)** without Secure Aggregation, executed on `K = 10` simulated logical gateways on a desktop GPU (`GTX 1650`, `39.22 min` total, `67–84 MiB` video memory; not embedded IoT hardware). CICIoT2023 drift is controlled synthetic covariate shift (binary-only); Edge-IIoTset synthetic shift remains unresolved (static `Base-FL` only). Cross-dataset transfer is not tested. High `static` across-seed variance (`SD = 0.104`) limits `n = 10` power in `H1`; `40%` label-flipping on `2/10` clients did not collapse unprotected replay (`S2`), and frozen attribution exhibited `3.57%` label-flip recall (`MAR = 0.7671`). Aggregate-only reporting precludes per-seed decomposition of `F1@tau_val` dispersion (`SD = 0.1872–0.2557`, Table III) or `Design B` 4-decimal `SD = 0.0000` rounding. A pre-confirmatory binary positive-class `ECE` calibration bug was corrected and re-verified (`0.000e+00` bit-exact determinism diff, `13/13` unit tests) prior to confirmatory execution; primary metrics were unaffected. We explicitly do **not** claim live deployment, hardware-in-the-loop feasibility, differential privacy, Secure Aggregation, cross-dataset transfer, natural drift adaptation, adaptive Byzantine resilience, or superiority of closed-loop attribution over `TrimmedMean`.

---

## VII. Reproducibility and Artifact Availability

Following a four-tier availability distinction, we separate publicly verifiable artifacts from restricted components:
1. **Protocol Transparency (Available):** Frozen pre-registration protocols, exact mathematical specifications (role-isolated drift-aware attribution, PSI, Page-Hinkley, `SEEDS_10`), and experimental configuration definitions are archived (withheld as an identifying link during double-blind review; public link upon acceptance).
2. **Aggregate-Result Transparency (Available):** All `20` Holm statistical tables, aggregate telemetry, independent `7/7` post-confirmatory audit records (`457/457` `.sha256` sidecars, `20/20` independent Holm recomputations `<= 5.0e-7`), and aggregate figure-generation scripts are archived.
3. **Core Library Implementation (Available):** Core framework modules (drift detectors, preprocessing, federated primitives, and synthetic unit tests) are maintained in the project codebase.
4. **External Runners & Run-Level Artifacts (Restricted — Pending Institutional/IP Review):** Public datasets (`CICIoT2023`, `Edge-IIoTset`) are available from their original authors `[@neto2023ciciot2023; @ferrag2022edgeiiotset]`. External batch-execution runners and restricted run-level outputs remain subject to institutional and intellectual-property review and are **not** released with this submission. Accordingly, we claim **protocol and aggregate-evidence transparency**, not turnkey end-to-end computational reproducibility.

---

## VIII. Conclusion

This pre-registered, independently audited, corpus-separated evaluation across CICIoT2023 and Edge-IIoTset (`380` disjoint confirmatory runs, `20` primary Holm tests) yields a transparent empirical record: `3` confirmatory favorable, `7` confirmatory adverse, `1` exploratory raw-only adverse, and `9` non-significant outcomes. Closed-loop federated control confirms bounded sign-flip defense over unprotected continual replay (`+0.2129` Macro-F1, $p_{\text{Holm}} = 0.000196$), `100.0%` stationary round suppression, and benign-drift safety while demonstrating exploratory near-parity with `TrimmedMean(0.20)`. Simultaneously, the study decisively falsifies uncoupled `16/16` minority-aware replay (`6/6` adverse), quantifies zero-communication preprocessing trade-offs, and exposes capture-order HTTP/MQTT protocol sensitivity on Edge-IIoTset—illustrating the necessity of pre-registered systems auditing in federated IoT security.

---

## Use of AI Disclosure

During manuscript preparation and supporting workflow documentation, the authors used **ChatGPT (OpenAI)**, **Codex (OpenAI)**, and **Gemini 4 Neon (Medium; as displayed in the author's model selector)** (Google) for manuscript drafting and structural editing, protocol/audit documentation organization, bibliographic metadata checking, and supporting code/figure-script editing. For ChatGPT and Codex, exact historical model version identifiers were not retained in available project records and could not be independently verified. All scientific decisions, pre-registered experimental designs, deterministic execution on public benchmark corpora, data interpretation, and final verification of all numerical results (`20` primary Holm-Bonferroni tests and `457` artifact checksums) remain the sole responsibility of the authors. AI tools were **not** used to fabricate experimental data, statistical outcomes, or bibliographic references.
