# DA-FIDAF `EXP-GAP-4` — Final Experiment Report (`GAP-04` Fixed-Denominator Central & Local DP Coupled Into Closed-Loop `C1 + C2 + C3` `E6`, Fixed-`0.50` F1 & Preprocessing Sensitivity Audit)

**Report Date:** `2026-11-29`  
**Status:** **`COMPLETE & INDEPENDENTLY AUDITED (PASS 7/7)`**  
**Authoritative Frozen Protocol:** [`EXP_GAP_4_Protocol_v2_0.md`](EXP_GAP_4_Protocol_v2_0.md) (`SHA-256: 6afeec73f1cb799fd187603ce0f4785d7e1ca98aa78404aaa8834df9b4641287`; ratified `Option A` for `OD4-1`–`OD4-7`)  
**Audits:** Gate 1 Determinism Pilot [`PASS` (`0.000e+00`)](GAP_4_POST_PILOT_AUDIT_REPORT.md) | Gate 2 Post-Confirmatory Audit [`PASS (7/7)`](GAP_4_POST_CONFIRMATORY_AUDIT_REPORT.md) | Cross-Stage Ledger Addendum [`v1.4` (`Domain D10`, `5,665` cumulative disjoint runs)](GAP_4_CROSS_STAGE_EVIDENCE_LEDGER_ADDENDUM_v1_4.md)  
**Confirmed Hardware Execution:** `NVIDIA GeForce GTX 1650` CUDA (`torch 2.6.0+cu124`, driver `617.42`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`), `6,703.82s` (`111.73 min`) wall time, `224` live `nvidia-smi` samples (`3%–41%` GPU utilization, median `33.0%`, `1,501–2,433 MiB` VRAM, `27–42 °C`), `peak_gpu_vram_mb = 66.69–66.72 MiB` and `peak_cpu_rss_mb = 535.75–1,179.90 MiB` (`> 0.0` on all `1,400 / 1,400` runs).

---

## 1. Executive Summary & Headline Scientific Conclusions

`EXP-GAP-4` coupled fixed-denominator equal-weight Central DP (`K_pub = 10`, `C = 1.0`, $\sigma \in \{0.5, 1.0, 2.0, 4.0\}$) and Local DP ($\sigma \in \{0.5, 1.0\}$) across the full closed-loop lifecycle (`T_base = 10` Base FL rounds + up to `10` triggered `C1 + C2 + C3` adaptation rounds, $T_{\max} = 20$) on `ToN-IoT W1` and `ToN-IoT W3` (`W1 ⊂ W3`, strictly separated, never pooled; `n = 10` seeds `SEEDS_10`, `df = 9`), evaluated primarily with threshold-free **fixed-`0.50` Macro-F1** alongside a three-regime preprocessing sensitivity audit (`fixed_domain_log1p` [$\epsilon_{\text{prep}} = 0.0$] vs. `global_non_dp_robust` vs. `client_local_robust`). Across **`260` shared base FL models** and **`1,400` confirmatory trajectories** (`700 W1 + 700 W3`; `2` Gate 1 pilot runs strictly excluded), the **`64` pre-registered Holm-Bonferroni tests** (`32 W1 + 32 W3`) establish **five rigorous, non-inflated findings**:

1. **Severe, Statistically Confirmed Closed-Loop Privacy-Utility Cost (`F1_DP_UTIL`: `23 / 24 CONFIRMATORY_HOLM_ADVERSE`, `1 / 24 NS`):** Under full-lifecycle fixed-denominator DP and fixed-`0.50` Macro-F1, `12/12` `W1` tests (`-0.0666` to `-0.6412`, `holm_p <= 0.00181`) and `11/12` `W3` tests (`-0.0857` to `-0.4488`, `holm_p <= 0.0482`) suffer statistically confirmed utility degradation relative to matched Non-DP controls. Only mild Central DP (`cdp_pure_c3_s05`, $T=20$ Zero-Out `AG` $\epsilon = 77.33$) on `W3 E6-S1` avoids Holm significance (`-0.0171`, `holm_p = 0.0657`). At single-digit Zero-Out `AG` $\epsilon = 4.98$ ($\sigma = 4.0$, $T=20$), fixed-`0.50` Macro-F1 collapses (`W1 0.3532`, `W3 0.3941`), and Local DP collapses at $\sigma = 1.0$ (`W1 0.4082`, `W3 0.3752`).
2. **DP Noise Neutralizes Closed-Loop `C3` Recovery Significance & Reverses High-Noise Adaptation (`F2_DP_RECOVERY`: `0 / 18` Holm-Favorable, `15 NS`, `3` Adverse Raw-Only on `W3`):** Whereas Non-DP `EXP-GAP-3` recovered `+0.440–0.527` Macro-F1 on `W1`, under DP all `9/9` `W1` point estimates (`+0.0276` to `+0.1853`) and `6/6` `W3` $\sigma = 1.0$ point estimates (`+0.0413` to `+0.1338`) are swamped by DP noise variance (`NS` at `n = 10`). Critically, on `W3` at high noise ($\sigma = 4.0$), continuing to adapt under heavy DP noise performs *worse* than staying static (`-0.1305` `E6-S1`, `-0.1992` `E6-S2`, `-0.2806` `E6-S5`; all `3` adverse `EXPLORATORY_RAW_ONLY`, raw $p \le 0.0385$).
3. **Partial Replay Forgetting Protection Survives Under Moderate DP on `W1` Only (`F3_DP_FORGET`: `2 / 14 CONFIRMATORY_HOLM_FAVORABLE`, `2` Fav Raw-Only, `10 NS`):** On `W1`, `C3` replay significantly reduces `D_prior_audit` BCE forgetting vs. compute-matched DP `fine_tune` on `hcdp_c1_c2_c3_s10` `E6-S2` (`-0.2637`, `holm_p = 0.0242`) and `ldp_c1_c2_c3_s10` `E6-S5` (`-0.3064`, `holm_p = 0.0242`), with `2` additional favorable raw-only `W1` rows (`cdp_pure_c3_s10` `E6-S1` `-0.4702`, `p = 0.0226`; `hcdp_c1_c2_c3_s10` `E6-S5` `-0.3545`, `p = 0.0100`). On `W3`, `0/7` tests reach significance (`NS`).
4. **Zero-Leakage Preprocessing Breakthrough (`F4_PREP_SENS`: `3 / 8 CONFIRMATORY_HOLM_FAVORABLE`, `5 / 8 NS`, `0 / 8 ADVERSE`) vs. `client_local_robust` Collapse:** Replacing non-private global `TrainOnlyPreprocessor` (`global_non_dp_robust`) with zero-data-dependent **`fixed_domain_log1p` ($\epsilon_{\text{preprocess}} = 0.0$, fixed `d = 10`)** incurs **zero** confirmed penalty on either window and *significantly improves* fixed-`0.50` drifted Macro-F1 on Non-DP (`W1 +0.1876`, `holm_p = 4.0e-8`; `W3 +0.0482`, `holm_p = 0.00381`) and `W1` Central DP $\sigma = 1.0$ (`+0.1638`, `holm_p = 8.49e-4`). Conversely, `client_local_robust` suffers severe FL coordinate-misalignment collapse on `W1` server-holdout `X_test` (`0.3666` Non-DP, `0.2494` CDP $\sigma = 1.0$), empirically confirming `VER-DP-1`'s `1.3M×–62M×` scale-divergence warning.
5. **Fundamental Privacy × Byzantine Defense Asymmetry (`RQ4-2`, Exploratory):** Under `E6-S5` (`byzantine_sign_flip`), mandatory L2 clipping (`C = 1.0`) alone already mitigates much of `non_dp_pure_c3`'s unclipped `-8.0Δ` collapse (`W1 0.4536 → 0.8826` at `cdp_s05` / `0.6863` at `cdp_s10`; `W3 0.4372 → 0.6401` / `0.5725`). Adding pre-noise heuristic `C1 + C2` (`hcdp_c1_c2_c3_s10`, **strictly non-formal: `formal_dp_eps_valid = False`**) retains strong sign-flip filtering (`MAR = 0.0554` `W1` / `0.1136` `W3`, `malicious_recall = 83.6% / 75.7%`), lifting `E6-S5` F1 to `0.7560` (`W1`) / `0.6062` (`W3`). By contrast, **formally post-processed Local DP `C1 + C2`** (`ldp_c1_c2_c3_s10`) hits the verified Local DP SNR wall (`SNR ≈ 0.018`), losing Byzantine discriminability (`MAR = 0.8596` `W1` / `0.8704` `W3`, `malicious_recall = 0.7% / 0.0%`).

---

## 2. Complete Pre-Registered `64`-Test Primary Holm-Bonferroni Results (`n = 10`, `df = 9`)

*(Exact matched-seed paired Student-$t$ + exact two-sided Wilcoxon `p_W` + directional step-down Holm `p_H`, strictly separated by window. `*` in `F1_DP_UTIL` denotes `hcdp` fixed-`1/K_pub` vs. `non_dp_c1_c2_c3` `0.5/0.5 TrimmedMean` joint design contrast per frozen `v2.0` §4.2.)*

### 2.1 `ToN-IoT W1` Primary Holm Families (`32` Tests: `4` Favorable, `12` Adverse, `2` Raw-Only, `14` `NS`)

| Family | Scen. | Treatment vs. Baseline | Trt Mean | Base Mean | Mean Diff | Med Diff | `p_raw` | `p_W` | `p_Holm` | Tier |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `F1_DP_UTIL_W1` | `E6-S1` | `cdp_pure_c3_s05` vs `non_dp_pure_c3` | `0.9153` | `0.9819` | `-0.0666` | `-0.0544` | `0.001809` | `0.001953` | `0.001809` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S1` | `cdp_pure_c3_s10` vs `non_dp_pure_c3` | `0.7279` | `0.9819` | `-0.2540` | `-0.2399` | `0.000017` | `0.001953` | `0.000084` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S1` | `cdp_pure_c3_s20` vs `non_dp_pure_c3` | `0.5826` | `0.9819` | `-0.3993` | `-0.3864` | `0.000026` | `0.001953` | `0.000084` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S1` | `cdp_pure_c3_s40` vs `non_dp_pure_c3` | `0.3532` | `0.9819` | `-0.6288` | `-0.6170` | `0.000000` | `0.001953` | `0.000004` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S1` | `ldp_pure_c3_s05` vs `non_dp_pure_c3` | `0.6348` | `0.9819` | `-0.3472` | `-0.3260` | `0.000012` | `0.001953` | `0.000075` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S1` | `ldp_pure_c3_s10` vs `non_dp_pure_c3` | `0.4082` | `0.9819` | `-0.5737` | `-0.6541` | `0.000017` | `0.001953` | `0.000084` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S2` | `hcdp_c1_c2_c3_s10*` vs `non_dp_c1_c2_c3` | `0.7074` | `0.9807` | `-0.2733` | `-0.2805` | `0.000000` | `0.001953` | `0.000002` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S2` | `hcdp_c1_c2_c3_s40*` vs `non_dp_c1_c2_c3` | `0.3470` | `0.9807` | `-0.6337` | `-0.6521` | `0.000000` | `0.001953` | `0.000002` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S2` | `ldp_c1_c2_c3_s10` vs `non_dp_c1_c2_c3` | `0.5169` | `0.9807` | `-0.4638` | `-0.4806` | `0.000005` | `0.001953` | `0.000042` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S5` | `hcdp_c1_c2_c3_s10*` vs `non_dp_c1_c2_c3` | `0.7560` | `0.9820` | `-0.2260` | `-0.2271` | `0.000001` | `0.001953` | `0.000009` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S5` | `hcdp_c1_c2_c3_s40*` vs `non_dp_c1_c2_c3` | `0.3408` | `0.9820` | `-0.6412` | `-0.6948` | `0.000009` | `0.001953` | `0.000060` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W1` | `E6-S5` | `ldp_c1_c2_c3_s10` vs `non_dp_c1_c2_c3` | `0.4369` | `0.9820` | `-0.5451` | `-0.5420` | `0.000022` | `0.001953` | `0.000084` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F2_DP_RECOVERY_W1` | `E6-S1` | `cdp_pure_c3_s10` vs `cdp_static_s10` | `0.7279` | `0.6802` | `+0.0477` | `+0.0789` | `0.336062` | `0.375000` | `1.000000` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S1` | `cdp_pure_c3_s40` vs `cdp_static_s40` | `0.3532` | `0.2800` | `+0.0732` | `+0.0338` | `0.392769` | `0.382812` | `1.000000` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S1` | `ldp_pure_c3_s10` vs `ldp_static_s10` | `0.4082` | `0.3319` | `+0.0763` | `+0.2044` | `0.523883` | `0.431641` | `1.000000` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S2` | `hcdp_c1_c2_c3_s10` vs `cdp_static_s10` | `0.7074` | `0.6797` | `+0.0276` | `-0.0162` | `0.545991` | `0.769531` | `1.000000` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S2` | `hcdp_c1_c2_c3_s40` vs `cdp_static_s40` | `0.3470` | `0.2799` | `+0.0671` | `+0.1154` | `0.475552` | `0.492188` | `1.000000` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S2` | `ldp_c1_c2_c3_s10` vs `ldp_static_s10` | `0.5169` | `0.3316` | `+0.1853` | `+0.2850` | `0.106800` | `0.160156` | `0.854398` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S5` | `hcdp_c1_c2_c3_s10` vs `cdp_static_s10` | `0.7560` | `0.6803` | `+0.0757` | `+0.0593` | `0.051831` | `0.083984` | `0.466480` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S5` | `hcdp_c1_c2_c3_s40` vs `cdp_static_s40` | `0.3408` | `0.2796` | `+0.0612` | `+0.0125` | `0.463522` | `0.492188` | `1.000000` | `NS` |
| `F2_DP_RECOVERY_W1` | `E6-S5` | `ldp_c1_c2_c3_s10` vs `ldp_static_s10` | `0.4369` | `0.3320` | `+0.1050` | `+0.1028` | `0.412967` | `0.496094` | `1.000000` | `NS` |
| `F3_DP_FORGET_W1` | `E6-S1` | `cdp_pure_c3_s10` vs `cdp_pure_ft_s10` | `0.1154` | `0.5857` | `-0.4702` | `-0.2289` | `0.022597` | `0.001953` | `0.090388` | `EXPLORATORY_RAW_ONLY` |
| `F3_DP_FORGET_W1` | `E6-S1` | `cdp_pure_c3_s40` vs `cdp_pure_ft_s40` | `0.7694` | `0.7625` | `+0.0068` | `-0.0434` | `0.963024` | `0.910156` | `0.963024` | `NS` |
| `F3_DP_FORGET_W1` | `E6-S1` | `ldp_pure_c3_s10` vs `ldp_pure_ft_s10` | `-0.0851` | `0.0496` | `-0.1347` | `-0.1118` | `0.228553` | `0.232422` | `0.457105` | `NS` |
| `F3_DP_FORGET_W1` | `E6-S2` | `hcdp_c1_c2_c3_s10` vs `hcdp_c1_c2_ft_s10` | `0.0294` | `0.2930` | `-0.2637` | `-0.2616` | `0.003652` | `0.003906` | `0.024227` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `F3_DP_FORGET_W1` | `E6-S2` | `ldp_c1_c2_c3_s10` vs `ldp_c1_c2_ft_s10` | `0.1183` | `0.3732` | `-0.2550` | `-0.2379` | `0.096996` | `0.105469` | `0.290989` | `NS` |
| `F3_DP_FORGET_W1` | `E6-S5` | `hcdp_c1_c2_c3_s10` vs `hcdp_c1_c2_ft_s10` | `0.1161` | `0.4706` | `-0.3545` | `-0.1984` | `0.010041` | `0.001953` | `0.050203` | `EXPLORATORY_RAW_ONLY` |
| `F3_DP_FORGET_W1` | `E6-S5` | `ldp_c1_c2_c3_s10` vs `ldp_c1_c2_ft_s10` | `0.8283` | `1.1347` | `-0.3064` | `-0.3396` | `0.003461` | `0.009766` | `0.024227` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `F4_PREP_SENS_W1` | `E6-S1` | `non_dp_pure_c3` vs `glob_non_dp_pure_c3` | `0.9819` | `0.7944` | `+0.1876` | `+0.1725` | `0.000000` | `0.001953` | `0.000000` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `F4_PREP_SENS_W1` | `E6-S1` | `cdp_pure_c3_s10` vs `glob_cdp_pure_c3_s10` | `0.7279` | `0.5641` | `+0.1638` | `+0.1841` | `0.000283` | `0.001953` | `0.000849` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `F4_PREP_SENS_W1` | `E6-S1` | `cdp_pure_c3_s40` vs `glob_cdp_pure_c3_s40` | `0.3532` | `0.3388` | `+0.0144` | `+0.0106` | `0.789610` | `0.843750` | `0.789610` | `NS` |
| `F4_PREP_SENS_W1` | `E6-S1` | `ldp_pure_c3_s10` vs `glob_ldp_pure_c3_s10` | `0.4082` | `0.3226` | `+0.0856` | `+0.0331` | `0.247902` | `0.431641` | `0.495804` | `NS` |

### 2.2 `ToN-IoT W3` Primary Holm Families (`32` Tests: `1` Favorable, `11` Adverse, `3` Adverse Raw-Only, `17` `NS`)

| Family | Scen. | Treatment vs. Baseline | Trt Mean | Base Mean | Mean Diff | Med Diff | `p_raw` | `p_W` | `p_Holm` | Tier |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `F1_DP_UTIL_W3` | `E6-S1` | `cdp_pure_c3_s05` vs `non_dp_pure_c3` | `0.6658` | `0.6828` | `-0.0171` | `-0.0230` | `0.065712` | `0.083984` | `0.065712` | `NS` |
| `F1_DP_UTIL_W3` | `E6-S1` | `cdp_pure_c3_s10` vs `non_dp_pure_c3` | `0.5880` | `0.6828` | `-0.0949` | `-0.1006` | `0.005003` | `0.009766` | `0.020011` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S1` | `cdp_pure_c3_s20` vs `non_dp_pure_c3` | `0.4993` | `0.6828` | `-0.1835` | `-0.1697` | `0.000031` | `0.001953` | `0.000375` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S1` | `cdp_pure_c3_s40` vs `non_dp_pure_c3` | `0.3941` | `0.6828` | `-0.2888` | `-0.2614` | `0.000916` | `0.001953` | `0.005987` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S1` | `ldp_pure_c3_s05` vs `non_dp_pure_c3` | `0.5117` | `0.6828` | `-0.1711` | `-0.1594` | `0.001613` | `0.001953` | `0.008064` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S1` | `ldp_pure_c3_s10` vs `non_dp_pure_c3` | `0.3752` | `0.6828` | `-0.3076` | `-0.2605` | `0.000748` | `0.001953` | `0.005987` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S2` | `hcdp_c1_c2_c3_s10*` vs `non_dp_c1_c2_c3` | `0.5907` | `0.6825` | `-0.0918` | `-0.0538` | `0.024092` | `0.001953` | `0.048185` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S2` | `hcdp_c1_c2_c3_s40*` vs `non_dp_c1_c2_c3` | `0.3242` | `0.6825` | `-0.3583` | `-0.3021` | `0.000125` | `0.001953` | `0.001248` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S2` | `ldp_c1_c2_c3_s10` vs `non_dp_c1_c2_c3` | `0.4013` | `0.6825` | `-0.2812` | `-0.2364` | `0.000241` | `0.001953` | `0.002166` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S5` | `hcdp_c1_c2_c3_s10*` vs `non_dp_c1_c2_c3` | `0.6062` | `0.6920` | `-0.0857` | `-0.0806` | `0.005655` | `0.003906` | `0.020011` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S5` | `hcdp_c1_c2_c3_s40*` vs `non_dp_c1_c2_c3` | `0.2432` | `0.6920` | `-0.4488` | `-0.5010` | `0.000032` | `0.001953` | `0.000375` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F1_DP_UTIL_W3` | `E6-S5` | `ldp_c1_c2_c3_s10` vs `non_dp_c1_c2_c3` | `0.4259` | `0.6920` | `-0.2661` | `-0.1978` | `0.000852` | `0.001953` | `0.005987` | **`CONFIRMATORY_HOLM_ADVERSE`** |
| `F2_DP_RECOVERY_W3` | `E6-S1` | `cdp_pure_c3_s10` vs `cdp_static_s10` | `0.5880` | `0.5467` | `+0.0413` | `+0.0155` | `0.298703` | `0.431641` | `0.597406` | `NS` |
| `F2_DP_RECOVERY_W3` | `E6-S1` | `cdp_pure_c3_s40` vs `cdp_static_s40` | `0.3941` | `0.5245` | `-0.1305` | `-0.1070` | `0.030704` | `0.039062` | `0.245628` | `EXPLORATORY_RAW_ONLY` *(adv)* |
| `F2_DP_RECOVERY_W3` | `E6-S1` | `ldp_pure_c3_s10` vs `ldp_static_s10` | `0.3752` | `0.2921` | `+0.0831` | `+0.0349` | `0.163915` | `0.193359` | `0.551134` | `NS` |
| `F2_DP_RECOVERY_W3` | `E6-S2` | `hcdp_c1_c2_c3_s10` vs `cdp_static_s10` | `0.5907` | `0.5455` | `+0.0452` | `+0.0274` | `0.324739` | `0.492188` | `0.597406` | `NS` |
| `F2_DP_RECOVERY_W3` | `E6-S2` | `hcdp_c1_c2_c3_s40` vs `cdp_static_s40` | `0.3242` | `0.5235` | `-0.1992` | `-0.1158` | `0.038459` | `0.037109` | `0.269213` | `EXPLORATORY_RAW_ONLY` *(adv)* |
| `F2_DP_RECOVERY_W3` | `E6-S2` | `ldp_c1_c2_c3_s10` vs `ldp_static_s10` | `0.4013` | `0.2924` | `+0.1089` | `+0.0508` | `0.077191` | `0.083984` | `0.463147` | `NS` |
| `F2_DP_RECOVERY_W3` | `E6-S5` | `hcdp_c1_c2_c3_s10` vs `cdp_static_s10` | `0.6062` | `0.5446` | `+0.0616` | `+0.0790` | `0.137784` | `0.193359` | `0.551134` | `NS` |
| `F2_DP_RECOVERY_W3` | `E6-S5` | `hcdp_c1_c2_c3_s40` vs `cdp_static_s40` | `0.2432` | `0.5238` | `-0.2806` | `-0.3002` | `0.011447` | `0.019531` | `0.103026` | `EXPLORATORY_RAW_ONLY` *(adv)* |
| `F2_DP_RECOVERY_W3` | `E6-S5` | `ldp_c1_c2_c3_s10` vs `ldp_static_s10` | `0.4259` | `0.2921` | `+0.1338` | `+0.0159` | `0.086215` | `0.148438` | `0.463147` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S1` | `cdp_pure_c3_s10` vs `cdp_pure_ft_s10` | `-0.0501` | `0.0138` | `-0.0639` | `+0.0013` | `0.188589` | `0.769531` | `0.916970` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S1` | `cdp_pure_c3_s40` vs `cdp_pure_ft_s40` | `0.6153` | `0.6159` | `-0.0006` | `-0.0182` | `0.997931` | `0.734375` | `1.000000` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S1` | `ldp_pure_c3_s10` vs `ldp_pure_ft_s10` | `0.6455` | `1.1417` | `-0.4961` | `-0.0395` | `0.134726` | `0.193359` | `0.916970` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S2` | `hcdp_c1_c2_c3_s10` vs `hcdp_c1_c2_ft_s10` | `0.0195` | `0.1030` | `-0.0835` | `-0.0572` | `0.130996` | `0.105469` | `0.916970` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S2` | `ldp_c1_c2_c3_s10` vs `ldp_c1_c2_ft_s10` | `-0.4350` | `-0.4006` | `-0.0343` | `-0.0049` | `0.686954` | `0.431641` | `1.000000` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S5` | `hcdp_c1_c2_c3_s10` vs `hcdp_c1_c2_ft_s10` | `-0.0543` | `-0.0653` | `+0.0110` | `+0.0049` | `0.310009` | `0.130859` | `0.930028` | `NS` |
| `F3_DP_FORGET_W3` | `E6-S5` | `ldp_c1_c2_c3_s10` vs `ldp_c1_c2_ft_s10` | `-0.5385` | `-0.4762` | `-0.0623` | `-0.0023` | `0.165265` | `0.048828` | `0.916970` | `NS` |
| `F4_PREP_SENS_W3` | `E6-S1` | `non_dp_pure_c3` vs `glob_non_dp_pure_c3` | `0.6828` | `0.6347` | `+0.0482` | `+0.0420` | `0.000952` | `0.003906` | `0.003809` | **`CONFIRMATORY_HOLM_FAVORABLE`** |
| `F4_PREP_SENS_W3` | `E6-S1` | `cdp_pure_c3_s10` vs `glob_cdp_pure_c3_s10` | `0.5880` | `0.5741` | `+0.0139` | `+0.0023` | `0.562391` | `0.769531` | `1.000000` | `NS` |
| `F4_PREP_SENS_W3` | `E6-S1` | `cdp_pure_c3_s40` vs `glob_cdp_pure_c3_s40` | `0.3941` | `0.3859` | `+0.0082` | `+0.0145` | `0.914710` | `0.921875` | `1.000000` | `NS` |
| `F4_PREP_SENS_W3` | `E6-S1` | `ldp_pure_c3_s10` vs `glob_ldp_pure_c3_s10` | `0.3752` | `0.4023` | `-0.0271` | `-0.0540` | `0.634037` | `0.845703` | `1.000000` | `NS` |

---

## 3. Mechanistic & Exploratory Diagnostics (Strictly Per-Window, Never Pooled)

### 3.1 `E6-S1` Privacy-Utility, Calibration & Three-Regime Preprocessing Audit (`A4F-08` & `A4F-09`)

| Arm (`E6-S1`) | Formal DP Status (`T=20` ZO `AG` $\epsilon$) | `W1` F1 (`0.50`) | `W1` `tau_val` *(non-priv)* | `W1` ROC | `W1` `X_test` M10 F1 (`ECE`) | `W3` F1 (`0.50`) | `W3` `tau_val` *(non-priv)* | `W3` ROC | `W3` `X_test` M10 F1 (`ECE`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `non_dp_pure_c3` (`fixed_domain_log1p`) | Non-DP ($\infty$) | `0.9819` | `0.9954` | `1.0000` | `0.8559` (`0.0512`) | `0.6828` | `0.6979` | `0.9481` | `0.7959` (`0.1012`) |
| `cdp_pure_c3_s05` | Formal CDP (`77.33`) | `0.9153` | `0.9043` | `0.9999` | `0.7885` (`0.0752`) | `0.6658` | `0.6401` | `0.9265` | `0.7815` (`0.1198`) |
| `cdp_pure_c3_s10` | Formal CDP (`28.37`) | `0.7279` | `0.4851` | `0.9242` | `0.7449` (`0.1645`) | `0.5880` | `0.5621` | `0.7740` | `0.5163` (`0.2140`) |
| `cdp_pure_c3_s20` | Formal CDP (`11.48`) | `0.5826` | `0.4978` | `0.7439` | `0.5790` (`0.2346`) | `0.4993` | `0.4518` | `0.6564` | `0.5445` (`0.2346`) |
| `cdp_pure_c3_s40` | Formal CDP (`4.98`) | `0.3532` | `0.3643` | `0.4841` | `0.3262` (`0.4360`) | `0.3941` | `0.3572` | `0.5276` | `0.3200` (`0.5008`) |
| `ldp_pure_c3_s05` | Formal LDP (`77.33`) | `0.6348` | `0.5232` | `0.8077` | `0.5803` (`0.1580`) | `0.5117` | `0.5240` | `0.7214` | `0.7084` (`0.2051`) |
| `ldp_pure_c3_s10` | Formal LDP (`28.37`) | `0.4082` | `0.4053` | `0.5461` | `0.2972` (`0.4395`) | `0.3752` | `0.3479` | `0.5328` | `0.3882` (`0.4380`) |
| `glob_non_dp_pure_c3` (`global_non_dp_robust`) | Non-DP (non-priv prep) | `0.7944` | `0.8435` | `0.9193` | `0.9672` (`0.0165`) | `0.6347` | `0.6087` | `0.8306` | `0.8654` (`0.0960`) |
| `glob_cdp_pure_c3_s10` (`global_non_dp_robust`) | Cond. CDP (`28.37`) | `0.5641` | `0.4546` | `0.6989` | `0.5814` (`0.3528`) | `0.5741` | `0.5537` | `0.7171` | `0.7541` (`0.1694`) |
| `glob_cdp_pure_c3_s40` (`global_non_dp_robust`) | Cond. CDP (`4.98`) | `0.3388` | `0.4438` | `0.6065` | `0.3674` (`0.4840`) | `0.3859` | `0.4417` | `0.4517` | `0.5064` (`0.3997`) |
| `glob_ldp_pure_c3_s10` (`global_non_dp_robust`) | Cond. LDP (`28.37`) | `0.3226` | `0.2433` | `0.3474` | `0.3262` (`0.5955`) | `0.4023` | `0.4742` | `0.5878` | `0.4274` (`0.4224`) |
| `cloc_non_dp_pure_c3` (`client_local_robust`) | Non-DP (client-local) | `0.7768` | `0.6742` | `0.8573` | **`0.3666`** (`0.4969`) | `0.6468` | `0.6153` | `0.8727` | `0.8651` (`0.1063`) |
| `cloc_cdp_pure_c3_s10` (`client_local_robust`) | Client-Local CDP (`28.37`) | `0.5526` | `0.5187` | `0.6397` | **`0.2494`** (`0.5979`) | `0.5858` | `0.5519` | `0.7440` | `0.6769` (`0.1533`) |

- **Empirical Validation of `A4F-09` (`fixed-0.50` vs. `tau_val`):** On `W1 E6-S1` `cdp_pure_c3_s10`, fixed-`0.50` Macro-F1 reaches `0.7279`, whereas non-private `tau_val` frozen on noisy $M_0$ collapses to `0.4851` — demonstrating that non-private `Val` threshold calibration is not only a privacy violation under DP (`A4F-09`) but actively brittle under DP noise + drift.

### 3.2 `E6-S2` (Label-Flip) & `E6-S5` (Byzantine Sign-Flip) — Clipping vs. Heuristic `hcdp` vs. Formal Post-Processed Local DP

| Scenario & Arm | Formal DP Bound Valid (`R1..R10`)? | `W1` F1 (`0.50`) | `W1` `BEWR` | `W1` `MAR` (`mRec`) | `W3` F1 (`0.50`) | `W3` `BEWR` | `W3` `MAR` (`mRec`) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`E6-S2` `non_dp_c1_c2_c3`** | No (Non-DP) | `0.9807` | `0.9857` | `0.5464` (`14.3%`) | `0.6825` | `0.9846` | `0.9143` (`3.6%`) |
| **`E6-S2` `cdp_pure_c3_s10`** | **Yes (Formal CDP)** | `0.7150` | `1.0000` | `1.0000` (`0.0%`) | `0.5918` | `1.0000` | `1.0000` (`0.0%`) |
| **`E6-S2` `hcdp_c1_c2_c3_s10`** | **NO (Heuristic only)** | `0.7073` | `0.9651` | `0.6739` (`6.4%`) | `0.5907` | `0.9679` | `0.8489` (`0.7%`) |
| **`E6-S2` `ldp_c1_c2_c3_s10`** | **Yes (Exact Post-Proc LDP)** | `0.5169` | `0.8779` | `0.8518` (`0.0%`) | `0.4013` | `0.8999` | `0.8511` (`0.0%`) |
| **`E6-S5` `non_dp_pure_c3`** *(unclipped)* | No (Non-DP) | `0.4536` | `1.0000` | `1.0000` (`0.0%`) | `0.4372` | `1.0000` | `1.0000` (`0.0%`) |
| **`E6-S5` `non_dp_c1_c2_c3`** | No (Non-DP) | `0.9820` | `0.9863` | **`0.0000`** (`100.0%`) | `0.6920` | `0.9490` | **`0.0000`** (`100.0%`) |
| **`E6-S5` `cdp_pure_c3_s05`** *(clipped `C=1`)* | **Yes (Formal CDP)** | `0.8826` | `1.0000` | `1.0000` (`0.0%`) | `0.6401` | `1.0000` | `1.0000` (`0.0%`) |
| **`E6-S5` `cdp_pure_c3_s10`** *(clipped `C=1`)* | **Yes (Formal CDP)** | `0.6863` | `1.0000` | `1.0000` (`0.0%`) | `0.5725` | `1.0000` | `1.0000` (`0.0%`) |
| **`E6-S5` `hcdp_c1_c2_c3_s10`** | **NO (Heuristic only)** | `0.7560` | `0.9885` | **`0.0554`** (`83.6%`) | `0.6062` | `0.9449` | **`0.1136`** (`75.7%`) |
| **`E6-S5` `ldp_pure_c3_s10`** | **Yes (Formal LDP)** | `0.3780` | `1.0000` | `1.0000` (`0.0%`) | `0.4280` | `1.0000` | `1.0000` (`0.0%`) |
| **`E6-S5` `ldp_c1_c2_c3_s10`** | **Yes (Exact Post-Proc LDP)** | `0.4369` | `0.9302` | **`0.8596`** (`0.7%`) | `0.4259` | `0.9250` | **`0.8704`** (`0.0%`) |

### 3.3 `E6-S0` Clean Stationary Control & Desktop Telemetry
- **Stationary Compute Savings (`E6-S0`):** `90.7%–96.9%` across all `12` core arms on `W1` (`Non-DP: 96.9%`, `CDP s05–s40: 93.0%–96.1%`, `LDP: 90.7%–96.4%`; `raw_quorum_far` rises modestly from `10.0%` Non-DP to `21.0%` on `ldp_pure_c3_s10` due to noisier models triggering Page-Hinkley more often) and **`98.9%–100.0%`** on `W3` (`100.0%` on `8/12` arms; `raw_quorum_far = 0.0%–3.0%`, `0.00` vetoes across all `12` arms).
- **Desktop Telemetry Scope (`GAP-08`):** `peak_cpu_rss_mb` = `535.75–1,179.90 MiB` (median `681.72 MiB`), `peak_gpu_vram_mb` = `66.69–66.72 MiB` (`1,400/1,400` positive), per-run wall time = `0.28–8.41s` (median `3.68s`). Explicitly desktop-only (`hardware_telemetry_scope = "desktop_gpu_relative_overhead_only_not_embedded_iot"`), NOT embedded IoT latency/energy/RAM.

---

## 4. Mandatory Non-Claims & Residual Program Limitations (`A4F-01`–`A4F-16`, `U-B6-07`)

`EXP-GAP-4` strictly **cannot** claim — and explicitly disclaims:
1. **Production Cryptographic DP (`formal_deployment_dp_claim = False`):** Continuous IEEE-754 `float64` Gaussian draws via HMAC-SHA256 CTR-mode DRBG + Box-Muller are simulation-grade only and not discrete Gaussian (Mironov 2012).
2. **Formal Central DP for `hcdp_c1_c2_*` (`ARM_ID 6, 7, 18`):** Pre-noise cross-client `C1` attribution breaks $\Delta_{2,\text{ZO}} = C / K_{\text{pub}}$ (`formal_dp_eps_valid = False`, `formal_cumulative_accounting = null`).
3. **End-to-End Raw-Dataset DP:** Pre-split `ToN-IoT` chronological boundaries/embargo/class floors, `Dir(0.5)` partitioning, auxiliary un-noised `local_psi`/`drift_vote` signaling, server-side `D_val_probe`/`D_val_cal`, internal pre-noise clipping norms (`A4F-11`), and exploratory `tau_val` remain outside $\epsilon$ accounting. Reported $(\epsilon, 10^{-5})$ bounds cover **one single run** only (`T_max = 20` / realized `T_actual`).
4. **Trust, Hardware & Scope Boundaries:** `secure_aggregation_active = False`; privacy units are simulated logical gateways (`K_pub = 10`); desktop `GTX 1650` telemetry is NOT embedded IoT feasibility (`GAP-08`); `GAP-01` (missing `Methodology v1.0`), `GAP-05` (`CICIoT2023`/`Edge-IIoTset`/`E5: HOLD`), and natural/conditional concept drift remain unchanged open work.
