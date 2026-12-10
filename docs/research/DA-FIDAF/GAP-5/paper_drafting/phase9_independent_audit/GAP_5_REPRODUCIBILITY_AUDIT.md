# Phase 9 Audit 5 — Reproducibility and Transparency Assessment

**Audit Date:** `2026-12-03`  
**Audited Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md) §3–§4, §8 (untouched)

---

## 1. What an Independent Researcher Can Reproduce From `v0.3`
- **Data Sources & Splits (`GOOD`):** `CICIoT2023` `stride = 200`, `BLAKE2b-128` 39-feature hash grouping, `70/15/15` counts, and `Edge-IIoTset` `19`-file `Design B` (`2%` buffers + `MAX_INVERSION_SPAN`) vs. `Design A` (`9/5/5` file partition) are clearly specified.
- **Model & Training Hyperparameters (`GOOD`):** `CompactMLP` (`64->32->1`), `T_base = 10`, `K = 10`, `Dir(0.5)`, `2` epochs, `batch_size = 1024`, `AdamW(5e-3)` for Base-FL, and `8` steps × `64`, `AdamW(2e-3)` for `C3` adaptation are explicit.
- **Statistical Plan (`GOOD`):** `n = 10`, `df = 9`, paired $t$, exact Wilcoxon (`p_min = 0.001953`), and `8` Holm families are fully specified.

## 2. Critical Reproducibility Barriers Identified (Must Address Before Submission)
1. **Missing `C1 v3` Anomaly-Score Mathematical Formula (CRITICAL):** §3.1 states thresholds `0.75 / 1.15 / 1.65`, `catastrophic score`, and `strikes >= 2`, **but never defines how `C1 v3` computes the client anomaly score `e`** from client updates and `D_val_probe`! Because earlier DA-FIDAF stages (`GAP-1`–`GAP-4`) are not yet published in peer-reviewed venues, an external reader **cannot re-implement `C1 v3`** from `v0.3` alone.
2. **Code & Runner Withheld Pending IP Approval (HIGH BARRIER):** §8 states external execution runners, test suites, and raw Gate 2 outputs are **not released**. For a paper whose #1 contribution is an *audited, reproducible evaluation protocol*, withholding code without at least a clear anonymized artifact/pseudocode appendix will draw immediate criticism at IEEE TNSM / Computer Networks.
3. **Minor Missing Implementation Details:**
   - Exact `SEEDS_10 = (42, 101, 202, 303, 404, 505, 606, 707, 808, 909)` list is omitted in §4.2.
   - Exact `PSI` formula (`sum((p_i - q_i) ln(p_i / q_i))` with quantile/equal-width binning) and `Page-Hinkley` update equation are not written out.
   - Exact `Edge-IIoTset` `Clean-19` and `TCP-7` column names are summarized rather than listed (can be placed in an Appendix / Supplementary table).
   - `CUBLAS_WORKSPACE_CONFIG=:4096:8` and deterministic PyTorch flags used for `0.000e+00` Gate 1 parity are not stated in §8.
