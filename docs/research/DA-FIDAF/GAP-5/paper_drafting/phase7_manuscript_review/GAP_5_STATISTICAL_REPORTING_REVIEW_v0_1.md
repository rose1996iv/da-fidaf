# DA-FIDAF `EXP-GAP-5` — Statistical Reporting Review (`v0.1`)

**Review Date:** `2026-12-03`  
**Reviewed Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_2.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_2.md) *(untouched)*  
**Authoritative Baseline:** [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md) §2 (`e3c08e1c...`), [`EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) §6.2 (`4b59bed6...`), [`GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md`](../../GAP_5_POST_CONFIRMATORY_AUDIT_REPORT.md) §1 (`72692eaf...`)

---

## 1. Consistency Audit Against Committed Authoritative Sources

| Statistical Element | Status in `v0.2` | Verdict & Exact Finding |
|---|---|---|
| **20 Primary Holm Tests & 4-Tier Tally** | `3` favorable / `7` adverse / `1` exploratory raw-only / `9` NS (`3+7+1+9 = 20`) | **EXACT MATCH** across Abstract, §5.1, §9, and Final Report §2 (`0` discrepancies). |
| **Numerical Point Estimates Reported in `v0.2` Prose** | Every reported mean diff (`+0.2129`, `+0.0031`, `+0.0107`, `-0.0188/-0.0228/-0.0191`, `+0.0446/+0.0459/+0.0413`, `-0.0103`, `+0.0054`, `+0.0358/+0.0303/+0.0368`, `-0.0001`, `+0.0029/+0.0030`, `-0.0004`, `-0.0009/-0.0011`) and `p_Holm` value | **EXACT MATCH** to Final Report §2 (`0` transcription errors). |
| **Completeness of `95% CI`, $d_z$, and Companion Wilcoxon $p_{\text{Wilc}}$ in `v0.2` §5** | Only `5/20` tests include `95% CI` in prose; `10/20` include `p_Holm`; `2/20` include $d_z$; **`0/20` include $p_{\text{Wilc}}$** (despite §4.3 L79 stating companion exact two-sided Wilcoxon tests are part of the plan). | **GAP (HIGH PRIORITY):** Integrating **Table 4** (`GAP_5_TABLES_v0_1.md`) completely resolves this by reporting Treat/Base Mean ± SD, Mean Diff, `95% CI`, $d_z$, raw $p$, $p_{\text{Wilc}}$, and $p_{\text{Holm}}$ for all `20/20` tests. |
| **Sample Size & Degrees of Freedom Disclosure** | `n = 10` is stated in Abstract, §4.3, §5.5, §7, but `df = 9` and the exact two-sided Wilcoxon floor (`p_min = 0.001953`) are omitted in §4.3. | **MINOR GAP:** Add `df = 9` and exact Wilcoxon floor `p_min = 0.001953` to §4.3 and Table 4 caption. |
| **Directionality Clarity (`< 0` vs. `> 0`)** | §4.3 notes lower forgetting is favorable, and §5.3–§5.4 correctly classify positive forgetting diffs (`+0.0446..+0.0459`, `+0.0054`) as adverse, but §5.5 (`F3 E6-S1/S2`: `+0.0029`, `+0.0030`) does not remind the reader that `< 0` is favorable. | **MINOR CLARIFICATION:** Ensure Table 4's `Metric (Fav.)` column and Figure 3's `*` footnote explicitly indicate `< 0` favorable for `F3` and `F5`. |

---

## 2. Critical Check: Separate Interpretation of `95% CIs` vs. `p_Holm`

1. **Unadjusted `95%` Student-$t$ CIs vs. Family-Wise Holm Adjustment:**
   - In `EXP-GAP-5`, every `95% CI` is an **unadjusted** per-test paired Student-$t$ interval (`df = 9`, nominal $\alpha = 0.05$), whereas confirmatory verdicts are governed by **family-wise step-down Holm-adjusted $p_{\text{Holm}} < 0.05$**.
   - **Concrete Case Requiring Explicit Prose Clarification (`F3_CIC_FORGET` `E6-S5`):** The `95% CI` is `[+0.0007, +0.0102]` (which excludes `0`, matching raw $p = 0.0292 < 0.05$ and $p_{\text{Wilc}} = 0.0371$), **yet $p_{\text{Holm}} = 0.0876 \ge 0.05$**, placing it strictly in `EXPLORATORY_RAW_ONLY`. `v0.2` §5.4 classifies it correctly, **but §4.3 should explicitly state** that `95% CIs` are unadjusted nominal intervals while confirmatory significance requires $p_{\text{Holm}} < 0.05$, preventing reviewer confusion when an unadjusted CI excludes `0` yet the Holm tier is `EXPLORATORY_RAW_ONLY`.
2. **Non-Significance Is Not Equivalence (`v0.2` §5.5):**
   - `v0.2` L113 properly states *"Non-significance is not treated as equivalence or as proof of no effect."* For `F1_CIC_RECOVERY` (`3/3 NS`, wide CIs `[-0.0136, +0.0853]` to `[-0.0287, +0.0893]`), note explicitly that `static` seed variance (`SD = 0.104`) limits statistical power at `n = 10` (`T1`), so `NS` reflects insufficient power to confirm a modest `+0.030`–`+0.037` mean difference—not proof of zero effect.
3. **Exploratory vs. Primary Metric Boundary:**
   - `v0.2` properly keeps `tau_val` F1, `ROC-AUC`, `PR-AUC`, `ECE`, `BEWR`, `BFQR`, `MAR`, `E6-S0` savings, and `ARM 2`/`ARM 4` outside Holm confirmation. When adding Table 5 and Table 6, preserve explicit `(Primary)` vs. `(Sec.)` / `(Exploratory)` column tags.
