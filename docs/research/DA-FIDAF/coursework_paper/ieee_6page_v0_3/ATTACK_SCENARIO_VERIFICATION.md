# Scenario inventory

Source: `docs/research/DA-FIDAF/GAP-3/EXP_GAP_3_Protocol_v3_0.md` sections 3.1, 4.1, 5.2; `stage_b6_exp_gap3_e6_closed_loop.py`. R1--R3 are clean; interventions R4--R10. Honest drift affects clients 2--9, three transformed features, shift 1.5 plus Gaussian noise SD 0.1.

| Scenario | Intervention | Malicious clients | Statistical status |
|---|---|---:|---|
| S0 | Stationary, no shift | 0 | Control; efficiency exploratory |
| S1 | Abrupt benign covariate shift | 0 | Control; F4 benign retention is primary |
| S2 | Random 40% label flips | 2 | Primary F1--F3; F4 safety |
| S3 | Gaussian SD 3 feature noise on random 40% samples | 2 | Primary F1--F3; F4 safety |
| S4 | Trigger first two features to 5; 30% attack-class labels to benign | 2 | Primary F1--F3; triggered test evasion exploratory |
| S5 | Send -8 times locally trained update | 2 | Primary F1--F3; F4 safety |
| S6 | Omniscient ALIE using honest cohort mean and SD; no attacker training | 2 | Exploratory stress; not in primary families |

S2--S6 malicious clients force drift votes. Primary detection metric is validation-calibrated prequential R5--R10 macro-F1. F3 uses prior-audit BCE change. Benign effective weight retention is F4. Malicious acceptance and S4 backdoor evasion are exploratory. No additional small-update scenario is inferred.
