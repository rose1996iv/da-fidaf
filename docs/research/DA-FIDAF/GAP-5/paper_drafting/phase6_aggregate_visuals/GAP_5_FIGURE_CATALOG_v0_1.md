# DA-FIDAF `EXP-GAP-5` — Aggregate-Only Figure Catalog (`v0.1`)

**Catalog Date:** `2026-12-03`  
**Generator Script:** [`generate_gap5_aggregate_figures.py`](generate_gap5_aggregate_figures.py) (Python `matplotlib 3.10.8`, `numpy 2.4.2`, deterministic vector PDF + `300 DPI` PNG)  
**Strict Aggregate-Only Guarantee:** All figures use exclusively committed aggregate text/tables from [`EXP_GAP_5_Protocol_v2_0.md`](../../EXP_GAP_5_Protocol_v2_0.md) and [`GAP_5_FINAL_EXPERIMENT_REPORT.md`](../../GAP_5_FINAL_EXPERIMENT_REPORT.md). Zero Gate 2 raw JSONs, per-seed points, or per-round logs were accessed.

---

## 1. Generated Publication-Ready Figures (`5` Figures / `10` Files)

| Figure ID | Output Files | Visual Type & Scope | Exact Committed Data Source | Proposed Publication Caption |
|---|---|---|---|---|
| **Figure 1** | `fig1_e6_closed_loop_architecture.pdf` / `.png` | 6-phase closed-loop `E6` schematic (`C1 v3`, `C2` 4-tier + quorum veto, `C3` proportional vs. `7B` replay, untouched `D_prior_audit` & `X_test`) | `EXP_GAP_5_Protocol_v2_0.md` §4.1–§4.2 (`4b59bed6...`) | *Fig. 1. Six-phase closed-loop `E6` adaptation round on `CICIoT2023` (`K = 10`, `R1–R3` clean, `R4–R10` active). Drift proposals (`PSI >= 0.25` or Page-Hinkley) pass a raw quorum gate (`q_min = 3`), trigger 8-step local `C3` adaptation, and undergo frozen `C1 v3` attribution (`0.75/1.15/1.65`) and `C2` 4-tier aggregation with verified-quorum veto (`|A_t^acc| < 3`). `D_prior_audit` and `X_test` remain untouched.* |
| **Figure 2** | `fig2_edge_split_designs.pdf` / `.png` | Two-panel split schematic: `Edge-IIoTset` `Design B` (`2%` boundary buffers + `MAX_INVERSION_SPAN` guard) vs. `Design A` (whole-file holdout flagging `T3`) | `EXP_GAP_5_Protocol_v2_0.md` §3.2 (`4b59bed6...`) | *Fig. 2. `Edge-IIoTset` static Base-FL split designs (`19` integrity-verified files). (A) Capture-order `Design B` (`346,450` rows) enforces `2%` raw boundary buffers exceeding `max_timestamp_inversion_span + 1` on all `19` files (min margin `+19`). (B) Whole-file holdout `Design A` (`346,926` rows) isolates unseen attack/sensor files; `DDoS_HTTP_Flood` resides in `Val` rather than `Test` (`T3`).* |
| **Figure 3** | `fig3_holm_forest_plot.pdf` / `.png` | Forest plot of all **`20` primary corpus-separated Holm-Bonferroni mean differences & `95%` CIs** (`n = 10`, `df = 9`), color/shape-coded by 4-tier verdict | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2 (`e3c08e1c...`) | *Fig. 3. Forest plot of all `20` pre-registered primary Holm-Bonferroni comparisons (`n = 10` matched seeds, `df = 9`) across `8` corpus-separated families (`F1`–`F8`): `3` confirmatory favorable (green), `7` confirmatory adverse (red), `1` exploratory raw-only adverse (amber), and `9` non-significant (slate). Asterisks (`*`) mark forgetting families (`F3`, `F5`) where negative values (`< 0`) are favorable.* |
| **Figure 5** | `fig5_minaware_falsification.pdf` / `.png` | Two-panel aggregate bar + SD error-bar chart of the **`6/6` `7B` minority-aware falsification** (`F4` Macro-F1 & `F5` forgetting $\Delta$ across `E6-S1/S2/S5`) | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §2–§3.1 (`e3c08e1c...`) | *Fig. 5. Honest falsification of `7B` minority-aware `16/16` balanced replay with unchanged `clean_pw[k] = 0.10` (`ARM 6`) relative to proportional `C3` replay (`ARM 5`) across `E6-S1`, `E6-S2`, and `E6-S5` (`n = 10`, bars = Mean ± SD). All `6/6` primary tests are Holm-confirmatory adverse (`F4`: `-0.0188` to `-0.0228` `F1@0.50`; `F5`: `+0.0413` to `+0.0459` prior-audit BCE degradation).* |
| **Figure 7** | `fig7_edge_protocol_shortcut.pdf` / `.png` | Two-panel aggregate bar chart: `Edge-IIoTset` `Clean-19` vs. `TCP-7` vs. `RobustScaler` `X_test F1@0.50` (`Design B` & `A`) + committed `Design B` `DDoS_HTTP_Flood` recall drop (`0.5836 -> 0.3900`) | `GAP_5_FINAL_EXPERIMENT_REPORT.md` §3.2 (`e3c08e1c...`) | *Fig. 7. `Edge-IIoTset` protocol-feature sensitivity (`n = 10`, Mean ± SD). (A) `Clean-19` outperforms `TCP-7` by `+0.0107` on capture-order `Design B` (`p_Holm < 1e-8`), whereas `Design A` is non-significant (`-0.0009`, `NS`; `T3` composition caveat). (B) On `Design B`, removing HTTP/MQTT features drops `DDoS_HTTP_Flood` recall by `-0.1936` (`0.5836 -> 0.3900`).* |

---

## 2. Omitted Figures (Insufficient / Restricted Evidence Under `Q3`)

| Omitted ID | Proposed Content | Reason Omitted |
|---|---|---|
| **Figure 4** | Per-seed paired scatter plot of `F2 E6-S5` (`full_dafidaf` vs. `c3_only`) | Requires per-seed values from restricted Gate 2 JSONs (`Q3` boundary prohibits access). |
| **Figure 6** | Per-round pre-adaptation `F1@0.50` trajectory (`R1–R10`) | Requires per-round `round_logs` from restricted Gate 2 JSONs (`Q3` boundary prohibits access). |
| **Full 19-File Edge Recall Heatmap** | Per-file recall across all `19` `Edge-IIoTset` files | Only committed highlight rows (`DDoS_HTTP_Flood`, `OS_Fing`, `Ransomware`, `XSS`, Normal TNR) exist in committed `GAP_5_FINAL_EXPERIMENT_REPORT.md` §3.2. |
