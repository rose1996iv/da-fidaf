# DA-FIDAF `EXP-GAP-5` — Manuscript `v0.3` Claim Traceability Matrix

**Date:** `2026-12-03`  
**Manuscript:** [`GAP_5_MANUSCRIPT_DRAFT_v0_3.md`](../GAP_5_MANUSCRIPT_DRAFT_v0_3.md)

| Claim / Result in `v0.3` | Manuscript Section(s) | Authoritative Ledger Claim ID & Status | Grounded Source Artifact |
|---|---|---|---|
| Two-gate governance (`380` ledger runs / `410` jobs, `0.000e+00` Gate 1 diff, `13/13` tests, `457/457` sidecars, `20/20` Holm recomputations, `21/21` anchors, `PASS 7/7`) | Abstract, §1, §4.2, §8 (Table 7) | `U-B8-01` (**supported**) | Post-Pilot Audit §2–§3; Post-Confirmatory Audit §1; Ledger `v1.5` §3 |
| `CICIoT2023` `F2 E6-S5` sign-flip defense (`+0.2129`, `p_Holm = 0.000196`, `100%` recall, `MAR = 0.0000`), `100%` `E6-S0` savings, `E6-S1` benign-safety `PASS` | Abstract, §1, §5.2 (Table 4, Table 5, Fig. 3), §6, §9 | `U-B8-02` (**supported**) | Final Report §1–§3.1; Ledger `v1.5` §3 |
| Non-confirmed `F1` recovery (`3/3 NS`), `F2 E6-S2` label-flip (`NS`), `F3` replay forgetting (`2 NS` + `1` adverse raw-only) | Abstract, §1, §5.4 (Table 4, Fig. 3), §6, §9 | `U-B8-03` (**unsupported** — negative result) | Final Report §1–§2; Ledger `v1.5` §3 |
| Honest falsification of `7B` minority-aware `16/16` replay + unchanged `clean_pw = 0.10` (`F4`/`F5` `6/6` adverse, `~3.5:1` effective weighting, `X_test ECE` rise) | Abstract, §1, §3.1, §5.3 (Table 4, Table 5, Fig. 4), §6, §9 | `U-B8-04` (**supported as falsification**) | Protocol `v2.0` §4.2; Final Report §1–§3.1; Ledger `v1.5` §3 |
| `CICIoT2023` `F6` clip-width gain (`+0.0031`, `p_Holm = 0.0380`) & `RobustScaler` trade-off (`-0.0103`, `p_Holm = 0.0475`) | Abstract, §1, §5.2–§5.3 (Table 4, Fig. 3), §6 | `U-B8-05` (**supported**) | Final Report §1–§2; Ledger `v1.5` §3 |
| `Edge-IIoTset` `Design B` `Clean-19` vs. `TCP-7` inflation (`+0.0107`, `p_Holm < 1e-8`, `DDoS_HTTP_Flood` `-0.1936`) vs. `Design A` `NS` (`-0.0009`, `T3` caveat) | Abstract, §1, §4.1 (Fig. 2), §5.2, §5.4–§5.5 (Table 4, Table 6, Fig. 5), §6 | `U-B8-06` (**supported**, with `T3` limit) | Protocol `v2.0` §3.2; Final Report §1–§3.2; Ledger `v1.5` §3 |
| Negative boundaries (`E5: HOLD`, `Edge` synth drift `UNRESOLVED`, `Non-DP`, no SecAgg, binary CIC, desktop `GTX 1650`, no `C1 > TrimmedMean` claim) | Abstract, §1, §2.1, §4.2, §5.5, §7, §8, §9 | `U-B8-07` (**unsupported** — guardrail) | Protocol `v2.0` §2.2; Final Report §4; Ledger `v1.5` §3 |
