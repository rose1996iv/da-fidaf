# Phase 9 Audit 3 — Statistical Validity Assessment

**Audit Date:** `2026-12-03`  
**Audited Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) §4.3, §5 (Table 4, Fig. 3; untouched)

---

## 1. Audit of All 20 Primary Holm-Bonferroni Tests

- **Numerical & Tier Integrity (`VERIFIED`):** All `20/20` mean differences, `95%` CIs, $d_z$, raw $p$, `p_Wilc`, `p_Holm`, and 4-tier labels (`3` favorable / `7` adverse / `1` exploratory raw-only / `9` NS) in `v0.3` Table 4 match `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2 verbatim (`0` errors).
- **Unadjusted `95% CI` vs. `p_Holm` Distinction (`VERIFIED`):** §4.3 and Table 4 explicitly clarify that `95%` Student-$t$ CIs are unadjusted nominal intervals (`alpha = 0.05`, `df = 9`), whereas confirmatory significance requires `p_Holm < 0.05`. `F3 E6-S5` (`CI [+0.0007, +0.0102]`, `p_Holm = 0.0876`) is properly restricted to `EXPLORATORY_RAW_ONLY`.
- **Wilcoxon Signed-Rank Floor (`VERIFIED`):** §4.3 states `n = 10`, `df = 9`, and exact two-sided Wilcoxon floor `p_min = 0.001953`.

## 2. Subtle Statistical Concerns Flagged by Independent Review

1. **Paired Student-$t$ Normality Sensitivity & Wilcoxon Concordance (`Minor–Moderate`):** In `F1_CIC_RECOVERY` (`E6-S2`), `mean_diff = +0.0303` while the median diff is negative (`-0.0088` in committed Holm CSV; `p_Wilc = 1.0000`), indicating skew driven by outlier `static` seeds (`SD = 0.104`). Because `F1` is `NS`, this does not distort any confirmatory claim, but noting that `p_Wilc` corroborates every `CONFIRMATORY_HOLM_*` verdict (`p_Wilc <= 0.01367` on all `10` confirmed favorable/adverse tests!) would strengthen §5.1.
2. **Notation Precision in Table 4 (`Minor`):** Four tests (`F5 E6-S1`, `F5 E6-S2`, `F7 Clean-19 vs TCP-7`) report `raw p` / `p_Holm` as `<1e-8` (matching `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2). Acceptable, though adding a table footnote explaining `<1e-8` denotes `p < 10^{-8}` under 8-decimal export rounding avoids any ambiguity.
3. **Zero-Variance / Degenerate Edge Cases (`Minor`):** In `F7` and `F8` `log1p20` vs. `RobustScaler`, `p_Wilc = 1.0000` (`n_nonzero = 1` seed differed, `9` exact ties). Explaining in a footnote why `t = -1.0` and `p_Wilc = 1.0000` occur (9/10 identical seeds) prevents reviewers from thinking the test glitched.
4. **Proportionality of Conclusions (`PASS`):** Conclusions in Abstract, §5, §6, and §9 are strictly proportional to the statistical evidence; no `NS` or `EXPLORATORY_RAW_ONLY` result is overstated.
