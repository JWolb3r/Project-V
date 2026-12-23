# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45527 | 0.73123 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49721 | 0.75529 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52023 | 0.76610 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47168 | 0.76444 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51871 | 0.76512 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49841 | 0.76583 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34191 | 0.70334 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47798 | 0.75101 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49055 | 0.75475 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47798 | 0.75101 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47798 | 0.75101 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49055 | 0.75475 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42223 | 0.74543 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47001 | 0.75862 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49055 | 0.75475 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49055 | 0.75475 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48287 | 0.75221 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46708 | 0.76448 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49055 | 0.75475 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49055 | 0.75475 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46717 | 0.74698 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46717 | 0.74698 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46717 | 0.74698 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49269 | 0.75699 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45270 | 0.74914 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47687 | 0.75698 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46717 | 0.74698 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46717 | 0.74698 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47069 | 0.74892 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46323 | 0.76360 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49269 | 0.75699 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46717 | 0.74698 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00181 | +0.00422 |
| 1 | best_party | 3 | paired | -0.00181 | +0.00422 |
| 1 | cost_aware | 3 | paired | -0.00181 | +0.00422 |
| 1 | diversity_selection | 3 | paired | -0.00181 | +0.00422 |
| 1 | dynamic_selection | 3 | paired | -0.06525 | -0.02967 |
| 1 | equal_weights | 3 | paired | -0.02331 | -0.00561 |
| 1 | exhaustive_selection | 3 | paired | -0.00181 | +0.00422 |
| 1 | forward_selection | 3 | paired | -0.00181 | +0.00422 |
| 1 | learned_weights | 3 | paired | -0.00029 | +0.00520 |
| 1 | stacking | 3 | paired | -0.04884 | +0.00354 |
| 1 | threshold | 3 | paired | -0.00181 | +0.00422 |
| 1 | top_k | 3 | paired | -0.00181 | +0.00422 |
| 2 | – | 8 | paired | -0.02294 | +0.00457 |
| 4 | – | 3 | paired | -0.17861 | -0.05756 |
| 5 | – | 9 | paired | -0.03719 | -0.01105 |
| 6 | backward_elimination | 9 | paired | -0.02463 | -0.00732 |
| 6 | best_party | 9 | paired | -0.03719 | -0.01105 |
| 6 | cost_aware | 9 | paired | -0.03719 | -0.01105 |
| 6 | diversity_selection | 9 | paired | -0.02463 | -0.00732 |
| 6 | dynamic_selection | 9 | paired | -0.09294 | -0.01663 |
| 6 | equal_weights | 9 | paired | -0.04516 | -0.00344 |
| 6 | exhaustive_selection | 9 | paired | -0.02463 | -0.00732 |
| 6 | forward_selection | 9 | paired | -0.02463 | -0.00732 |
| 6 | learned_weights | 9 | paired | -0.03230 | -0.00985 |
| 6 | stacking | 9 | paired | -0.04809 | +0.00242 |
| 6 | threshold | 9 | paired | -0.02463 | -0.00732 |
| 6 | top_k | 9 | paired | -0.02463 | -0.00732 |
| 7 | backward_elimination | 8 | paired | -0.05418 | -0.01428 |
| 7 | best_party | 8 | paired | -0.05418 | -0.01428 |
| 7 | cost_aware | 8 | paired | -0.05418 | -0.01428 |
| 7 | diversity_selection | 8 | paired | -0.02866 | -0.00427 |
| 7 | dynamic_selection | 8 | paired | -0.06866 | -0.01212 |
| 7 | equal_weights | 8 | paired | -0.04448 | -0.00428 |
| 7 | exhaustive_selection | 8 | paired | -0.05418 | -0.01428 |
| 7 | forward_selection | 8 | paired | -0.05418 | -0.01428 |
| 7 | learned_weights | 8 | paired | -0.05067 | -0.01234 |
| 7 | stacking | 8 | paired | -0.05812 | +0.00234 |
| 7 | threshold | 8 | paired | -0.02866 | -0.00427 |
| 7 | top_k | 8 | paired | -0.05418 | -0.01428 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02687 | -0.00579 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02687 | -0.00579 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01837 | -0.00246 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01837 | -0.00246 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07562 | -0.01947 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03765 | -0.00444 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03106 | -0.00704 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07958 | -0.02135 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03106 | -0.00704 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05168 | +0.00277 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02687 | -0.00579 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02775 | -0.00566 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02687 | -0.00579 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.4650 | – | backward_elimination 1.8003, best_party 1.7090, cost_aware 1.6904, diversity_selection 1.6976, dynamic_selection 5.2327, equal_weights 4.9965, exhaustive_selection 1.6470, forward_selection 1.7075, learned_weights 5.8812, stacking 5.2918, threshold 1.6495, top_k 1.6735 | – | – |
| 2 | – | – | 0.0200 | 1.6760 | – | – | – |
| 3 | – | – | 19.9231 | 2.0883 | – | – | – |
| 4 | – | – | 0.0187 | 1.6628 | – | – | – |
| 5 | – | – | 0.0206 | 1.7488 | – | – | – |
| 6 | – | – | 22.1825 | – | backward_elimination 3.2300, best_party 1.6028, cost_aware 1.6000, diversity_selection 3.2625, dynamic_selection 5.1072, equal_weights 5.0433, exhaustive_selection 3.2310, forward_selection 3.3336, learned_weights 5.2492, stacking 5.2021, threshold 3.3417, top_k 3.2965 | – | – |
| 7 | – | – | 21.9022 | – | backward_elimination 1.6296, best_party 1.6518, cost_aware 1.6692, diversity_selection 3.3692, dynamic_selection 5.3207, equal_weights 5.1464, exhaustive_selection 1.5926, forward_selection 1.6230, learned_weights 5.1126, stacking 5.2936, threshold 3.4392, top_k 1.6927 | – | – |
| 8 | – | – | 19.6329 | 2.0442 | – | – | – |
| 9 | – | – | 19.1008 | 2.0214 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
