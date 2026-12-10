# Statistical reconciliation

The frozen CSV rounds raw p-values to eight decimal places before Holm adjustment (`stage_b5_exp_gap2_c1_attr.py`, `paired_t_wilcoxon` and `apply_directional_holm`). Reanalysis of stored six-decimal run metrics uses full precision after reading. W1 S5 F2: raw 2.920272226e-7; full-precision Holm 1.168108891e-6; frozen CSV 2.90e-7 and 1.16e-6. W1 S5 F3: raw 5.081476949e-7; Holm 2.032590780e-6; CSV 5.10e-7 and 2.04e-6. Report rounding agrees with recomputation. Decisions unchanged. All four members of each original family were included.

F2 W1, ordered S5/S3/S4/S2: Holm 0.0000011681 / 0.03072416 / 0.03809080 / 0.03809080. F3 W1, S5/S4/S2/S3: 0.0000020326 / 0.0000053062 / 0.0000115043 / 0.0000274973. F2 W3, S5/S3/S2/S4: 0.00347565 / 0.95819179 / 1 / 1. F1 W3, S2/S5/S4/S3: 0.97029919 / 1 / 1 / 1. CI values are nominal, not simultaneous.
