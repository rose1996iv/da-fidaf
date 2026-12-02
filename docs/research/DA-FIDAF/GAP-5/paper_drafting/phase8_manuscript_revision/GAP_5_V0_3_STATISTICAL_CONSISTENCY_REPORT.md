# DA-FIDAF `EXP-GAP-5` — Manuscript `v0.3` Statistical Consistency Report

**Date:** `2026-12-03`  
**Audit Verdict:** **`PASS (100% Parity)`**  
**Manuscript Audited:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md)  
**Authoritative Source:** [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) §2 (`e3c08e1c...`)

---

## Verification Results

1. **Complete `20 / 20` Primary Holm Table Parity:** Programmatic regex comparison confirmed all `20` primary Holm mean differences and `95%` confidence intervals in `v0.3` Table 4 match `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2 verbatim (**`20 / 20 exact match = True`, `0` discrepancies**).
2. **4-Tier Verdict Classification Preserved:** `3` `CONFIRMATORY_HOLM_FAVORABLE` + `7` `CONFIRMATORY_HOLM_ADVERSE` + `1` `EXPLORATORY_RAW_ONLY` *(adverse)* + `9` `NS` = **`20`** (`0` tier changes).
3. **Complete Companion Statistics Integrated:** Unlike `v0.2` (which omitted `p_Wilc` in `20/20` prose entries and `95% CI` in `15/20`), `v0.3` Table 4 reports Treat Mean ± SD, Base Mean ± SD, Mean Diff, `95% CI`, $d_z$, raw $p$, exact companion `p_Wilc`, and `p_Holm` for all **`20 / 20`** primary tests.
4. **Explicit Sample Size, Degrees of Freedom & Exact Wilcoxon Floor:** `v0.3` §4.3 explicitly specifies `n = 10` matched seeds, `df = 9`, and the exact two-sided Wilcoxon minimum attainable $p$-value `p_min = 0.001953`.
5. **Unadjusted `95% CI` vs. `p_Holm` Separation Enforced:** `v0.3` §4.3 and Table 4 caption explicitly state that `95%` Student-$t$ CIs are unadjusted nominal intervals (`alpha = 0.05`) while confirmatory significance requires `p_Holm < 0.05`. `F3 E6-S5` (`95% CI [+0.0007, +0.0102]`, `p_Holm = 0.0876`) is strictly classified as `EXPLORATORY_RAW_ONLY`, never as statistically significant.
