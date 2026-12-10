# Phase 9 Audit 2 — Methodological Soundness Assessment

**Audit Date:** `2026-12-03`  
**Audited Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) §3–§4, §7 (untouched)

---

## 1. Critical Assessment by Methodological Dimension

| Dimension | Verified Strength | Reviewer Concern / Risk |
|---|---|---|
| **Dataset Selection & Leakage Prevention** | `CICIoT2023` `BLAKE2b-128` zero-overlap hash grouping (`0` cross-split overlaps) and `Edge-IIoTset` `19`-file `MAX_INVERSION_SPAN` `2%` buffer guard (`min margin +19`) are unusually rigorous and well-documented. | `CICIoT2023` `stride = 200` retains only `0.5%` (`225,085 / 45,019,234`) of raw flows and evaluates binary-only (`6,540` intra-Attack raw-34 conflicts collapsed). Reviewers may ask whether uniform striding preserves rare attack families (must remain explicitly scoped to binary detection). |
| **Synthetic Concept Drift (`CICIoT2023`)** | Verified `VER-PSI` preflight (`70/70` fleet hits) across all `3` preprocessing regimes. | **Major Methodological Risk:** Adding `+1.5 + N(0, 0.1^2)` to `[Rate, Tot sum, Max]` in transformed space while holding `AVG`, `Tot size`, `Min`, `Std`, `Variance`, `IAT` fixed violates exact packet-aggregate algebraic identities. Already disclosed in §7, but reviewers will scrutinize realism vs. natural temporal drift (*future work*). |
| **Threat Model Scope (`E6-S2`, `E6-S5`)** | `E6-S5` (`-8.0×` sign-flip) cleanly tests magnitude-amplified Byzantine failure; Phase 1 benign evaluation avoids ground-truth contamination. | `E6-S2` (`40%` label-flip on `2/10` clients) did not even degrade unprotected `c3_only` (`0.7970` vs. `0.7969`), making `F2 E6-S2` an under-stressed attack test. Meanwhile, stealthy/adaptive attacks (`ALIE`, backdoor) were excluded from GAP-5. |
| **Continual Replay & `7B` Design** | Unique without-replacement reservoir storage (`<= 250` minority) cleanly isolated from `16/16` replay sampling; single-factor attribution against `ARM 5` is methodologically pure. | Retaining `clean_pw[k] = 0.10` alongside `16/16` balanced replay virtually guaranteed `~3.5:1` benign over-weighting; reviewers may view `7B` as an obvious misconfiguration unless framed clearly as testing a naive practitioner heuristic (*future work*: recoupled weighting). |
| **`Edge-IIoTset` `Design B` vs. `Design A`** | Separating capture-order (`Design B`) from whole-file holdout (`Design A`) and testing `Clean-19` vs. `TCP-7` is a strong benchmark-audit contribution. | **Major Confound (`T3`):** Placing `DDoS_HTTP_Flood` in `Design A` `Val` rather than `Test` weakens the contrast between `F7` (`+0.0107`) and `F8` (`-0.0009 NS`). Correctly disclosed in §6–§7, but limits causal claims about shortcut non-transfer (*future work*: Design A split with HTTP attack in Test). |
| **Federated Topology & Privacy Scope** | Consistent `K = 10`, `Dir(0.5)`, `n = 10` seeds across all arms. | Small federation (`K = 10`), `Non-DP` (`dp_enabled = False`), no Secure Aggregation, and desktop `GTX 1650` telemetry (`GAP-08`) restrict deployment claims. |
| **Statistical Power (`n = 10`)** | Pre-registered corpus-separated Holm families (`m = 2–3`) avoid cross-corpus inflation. | No a priori power calculation is reported; `static` `SD = 0.104` leaves `F1` underpowered for `+0.03`–`+0.04` effects at `n = 10` (`T1`). |
