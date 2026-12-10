# Phase 13/14 — Independent Senior Reviewer Report: GAP-5 Manuscript v0.5 (IEEE ICDCS 2027)

- **Audited Package (Read-Only):** [v0.5 manuscript and source](../README.md) (`GAP_5_MANUSCRIPT_v0_5_ICDCS.md`, `main.tex`, `references.bib`, `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf`, and `5` clean-label vector PDF figures)
- **Target Venue:** 47th IEEE International Conference on Distributed Computing Systems (IEEE ICDCS 2027) — Track 5 (*Interplay of AI and Distributed Systems*)
- **Internal Reviewer Recommendation:** **Weak Accept** *(Internal independent assessment; not a prediction of the actual conference decision.)*
- **Final Readiness Verdict:** **B. READY AFTER AUTHOR CONFIRMATIONS**

---

## 1. Summary of the Work
This manuscript presents a pre-registered, independently audited, corpus-separated empirical systems audit of a drift-aware closed-loop federated intrusion detection protocol across two external IoT datasets: binary `CICIoT2023` (under synchronous six-phase drift-quorum adaptation and four-tier Byzantine attribution) and `Edge-IIoTset` (under static federated learning comparing capture-order buffered splits against whole-file holdouts). Across `380` disjoint confirmatory runs (`10` fixed matched seeds) and `20` primary hypotheses in `8` strictly corpus-separated Holm-Bonferroni families (`H1`–`H8`), the paper reports a deliberately balanced record (`3` favorable, `7` adverse, `1` exploratory raw-only adverse, `9` non-significant): confirmed Byzantine sign-flip defense over unprotected continual replay (`+0.2129` Macro-F1, $p_{\text{Holm}} = 0.000196$), `100.0%` stationary round suppression (`0 B` downlink), benign-drift retention (`BEWR = 0.973–0.991`), decisive `6/6` falsification of uncoupled `16/16` minority-aware replay, quantified zero-communication preprocessing trade-offs (`+0.0031` / `-0.0103`), and capture-order HTTP/MQTT shortcut inflation (`+0.0107`, $p_{\text{Holm}} < 10^{-8}$) that vanishes under whole-file holdout (`-0.0009`, NS).

## 2. Main Strengths
1. **Exceptional Methodological & Statistical Discipline:** Pre-registered corpus-separated Holm-Bonferroni testing (`20` primary tests, exact Wilcoxon concordance $p_{\text{Wilc}} \le 0.01367$ across all `10` confirmed verdicts), `0` cherry-picking, explicit separation of confirmatory vs. exploratory ablations, and `20/20` verbatim numerical parity with the committed final experiment report.
2. **High-Value Negative & Diagnostic Findings:** The `6/6` falsification of uncoupled minority-aware replay (`F4`/`F5` → `H4`/`H5`) and the `Edge-IIoTset` protocol-shortcut diagnosis (`-0.1936` `DDoS_HTTP_Flood` recall drop) provide concrete, actionable lessons for federated IoT security systems.
3. **Complete Mathematical Transparency:** Every core mechanism (`PSI` with `n_bins = 5`, `Page-Hinkley` with $\lambda = 0.10$, active-cohort `C1 v3` attribution $|C_t| \ge 3$, first-attributed-round EMA, $g_{t,k} = 6.0$ non-finite guard, hybrid aggregation, `Forgetting` $\Delta_{\text{forget}}$, `F1@0.50` `R5–R10` mean, `SEEDS_10`, and Algorithm 1) is explicitly specified without black-box omissions.
4. **Exemplary Epistemic & Double-Blind Hygiene:** All `5` regenerated figures and `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf` have stripped metadata (`Author="Anonymous"`, `Creator=""`, `Producer=""`), zero internal codes (`DA-FIDAF`, `GAP-5`, `E6`, `7B`, `ARM`, `T3`, `Gate`), and honest scoping of `TrimmedMean` near-parity, `Non-DP`, and IP-restricted external runners.

## 3. Major Scientific Concerns (Bounded Limitations — Already Disclosed Honestly in `v0.5`)
1. **Simulated Logical Gateways on Desktop GPU (`K = 10`):** No physical IoT/edge testbed, network latency/jitter, or embedded memory/energy profiling (`GTX 1650`, `67–84 MiB` VRAM). Appropriately disclosed in §VI-B, but limits systems-deployment weight for strict Track 5 reviewers.
2. **Exploratory `TrimmedMean(0.20)` Near-Parity (`0.7996` vs. `0.8040`):** Under `S5` sign-flipping, attribution-free `TrimmedMean(0.20)` achieves nearly identical descriptive utility without server-side validation probing. The paper handles this transparently (§V-B, §VI-A), shifting differentiation to `100.0%` stationary round suppression (`0 B` downlink) and benign-drift telemetry (`BEWR`), though some reviewers may still ask for a confirmatory head-to-head comparison.
3. **Non-DP & Non-Adaptive Threat Model:** Strictly `Non-DP` without Secure Aggregation; `S2` (`40%` label-flip) failed to collapse unprotected replay and yielded only `3.57%` malicious recall (`MAR = 0.7671`); adaptive Byzantine attacks (`ALIE`, `Min-Max`) are excluded from this evaluation.
4. **External Runner Scripts Withheld Pending Institutional/IP Review (`P1 — BLOCKED`):** While §VII honestly limits the claim to *protocol and aggregate-evidence transparency*, ICDCS Track 5 reviewers who expect turnkey artifact evaluation will note the absence of external batch-execution scripts.

## 4. Minor Presentation Concerns (Observed in `v0.5`)
1. **`P2` — Algorithm 1 Float Numbering (`main.tex`):** Wrapping Algorithm 1 inside `\begin{figure}[!t]` (`\label{fig:alg1}`) causes LaTeX to label it `Fig. 2`, shifting subsequent figure numbers (`Fig. 3–5`) relative to `GAP_5_MANUSCRIPT_v0_5_ICDCS.md` (`Fig. 1–5` + `Algorithm 1`) and rendering `Fig. 2` when referencing the algorithm in §III-B.
2. **`P3` — Minor Acronym First-Use Ordering (`main.tex`):** `SD` appears in Table II (`Treat Mean ± SD`) before being spelled out in §V-B (`standard deviation (SD)`), and `EMA` appears in the bold item heading (`Persistent EMA`) one clause before `exponential moving average (EMA)`.
3. **`P3` — Single Benign Overfull `\hbox` (`6.38pt`):** One minor `6.38pt` overfull line in §IV-A (`main.tex` lines 167–176); zero overfull equations or tables.

## 5. Novelty & Distributed-Systems Contribution Assessment
The paper's genuine novelty is **not** a new federated learning optimizer, but a **pre-registered empirical systems audit** quantifying distributed control-plane trade-offs (1-bit decentralized drift voting, `q_min = 3` quorum gating with `100.0%` stationary suppression, fail-closed quorum veto, zero-communication `ε_preprocess = 0.0` local scaling) alongside decisive falsification of uncoupled local replay and protocol-shortcut diagnosis. This fits **ICDCS 2027 Track 5** (*Interplay of AI and Distributed Systems*) credibly, provided reviewers evaluate it as an empirical-systems and auditing paper.

## 6. Experimental Design & Statistical Assessment
- **Verified (`PASS`):** `20/20` Holm Table II entries, `8/8` Table III rows (`missing_4dp_nums = []`), `H1–H8` family labels, nominal `95%` CI caveats, `<1e-8` rounding footnotes, `9/10` tie footnotes, `Forgetting` Eq. 6, and `F1@0.50` `R5–R10` active-round mean all match `GAP_5_FINAL_EXPERIMENT_REPORT.md` verbatim.
- No non-significant result is misrepresented as equivalence.

## 7. Reproducibility Assessment
§VII's four-tier availability structure is transparent, precise, and free of overclaiming. Independent researchers can reproduce the mathematical framework, drift detectors (`src/dafidaf/`), and aggregate visual plots, but **cannot** perform one-click re-execution of the `380`-run batch suite until external runners clear institutional/IP review.

## 8. Literature & Citation Assessment
All `32/32` BibTeX entries resolve cleanly with `0` warnings and `0` fabricated DOIs. Claims regarding the `5` non-local references (`yang2026falcon`, `carillo2026federated`, `geirhos2020shortcut`, `arp2022dos`, `engelen2021troubleshooting`) are appropriately restrained (including the narrowed `yang2026falcon` description), **but** because full-text PDFs were not inspected locally, all `5` remain **`AUTHOR CONFIRMATION REQUIRED`** (`P1`).

## 9. Double-Blind & ICDCS 2027 Policy Assessment
- **Double-Blind:** **VERIFIED (`PASS`)** — Zero identifying strings, scrubbed PDF metadata across `GAP_5_MANUSCRIPT_v0_5_ICDCS.pdf` and all `5` embedded vector PDFs, zero internal project codes in prose or figures.
- **Formatting & Page Limit:** **VERIFIED (`PASS`)** — `8` pages TOTAL (`<= 11`-page ICDCS 2027 limit, unmodified `IEEEtran` US Letter 10-pt template, `233–234`-word abstract `<= 250` words, references and Use of AI Disclosure included inside the 8-page count).
- **Use of AI Disclosure:** **AUTHOR CONFIRMATION REQUIRED (`P0`)** — Accurately names **ChatGPT (OpenAI)**, **Codex (OpenAI)**, and **Gemini Neon (Google)**, separates AI editing/documentation support from scientific decisions/execution/responsibility, and transparently notes unavailable model version identifiers; authors must either supply exact version strings from personal logs or ratify the transparent non-availability disclosure prior to upload.

## 10. Overall Recommendation
**Weak Accept** *(internal assessment)* — Scientifically rigorous, honest, and cleanly formatted for IEEE ICDCS 2027 Track 5, with **Verdict B (`READY AFTER AUTHOR CONFIRMATIONS`)** pending the `2` explicit author sign-offs (`P0` AI version confirmation, `P1` 5 non-local full-text reads) and optional `P2` Algorithm 1 float cleanup.
