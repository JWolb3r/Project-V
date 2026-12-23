# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29956 | 0.56379 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31683 | 0.57065 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35000 | 0.57939 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39677 | 0.58966 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34457 | 0.57776 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36781 | 0.57347 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29373 | 0.56067 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31456 | 0.56904 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33227 | 0.57540 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39801 | 0.58870 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36473 | 0.57431 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33088 | 0.55848 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30049 | 0.56342 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31569 | 0.56944 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37159 | 0.58304 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40259 | 0.59121 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37803 | 0.58191 |
| 8 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29822 | 0.54737 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33803 | 0.56246 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.02821 | -0.01673 |
| 1 | best_party | 6 | paired | -0.02821 | -0.01673 |
| 1 | cost_aware | 6 | paired | -0.02821 | -0.01673 |
| 1 | diversity_selection | 6 | paired | -0.02821 | -0.01673 |
| 1 | dynamic_selection | 6 | paired | -0.09646 | -0.02641 |
| 1 | equal_weights | 6 | paired | -0.07919 | -0.01954 |
| 1 | exhaustive_selection | 6 | paired | -0.02821 | -0.01673 |
| 1 | forward_selection | 6 | paired | -0.02821 | -0.01673 |
| 1 | learned_weights | 6 | paired | -0.04601 | -0.01081 |
| 1 | stacking | 6 | paired | +0.00075 | -0.00054 |
| 1 | threshold | 6 | paired | -0.05144 | -0.01244 |
| 1 | top_k | 6 | paired | -0.02821 | -0.01673 |
| 2 | backward_elimination | 5 | paired | -0.02903 | -0.01798 |
| 2 | best_party | 5 | paired | -0.02903 | -0.01798 |
| 2 | cost_aware | 5 | paired | -0.02903 | -0.01798 |
| 2 | diversity_selection | 5 | paired | -0.02903 | -0.01798 |
| 2 | dynamic_selection | 5 | paired | -0.10002 | -0.03163 |
| 2 | equal_weights | 5 | paired | -0.07920 | -0.02325 |
| 2 | exhaustive_selection | 5 | paired | -0.02903 | -0.01798 |
| 2 | forward_selection | 5 | paired | -0.02903 | -0.01798 |
| 2 | learned_weights | 5 | paired | -0.06148 | -0.01690 |
| 2 | stacking | 5 | paired | +0.00425 | -0.00360 |
| 2 | threshold | 5 | paired | -0.02903 | -0.01798 |
| 2 | top_k | 5 | paired | -0.02903 | -0.01798 |
| 3 | – | 4 | paired | -0.06465 | -0.03029 |
| 7 | backward_elimination | 4 | paired | -0.01750 | -0.00685 |
| 7 | best_party | 4 | paired | -0.01750 | -0.00685 |
| 7 | cost_aware | 4 | paired | -0.01750 | -0.00685 |
| 7 | diversity_selection | 4 | paired | -0.01750 | -0.00685 |
| 7 | dynamic_selection | 4 | paired | -0.09503 | -0.02535 |
| 7 | equal_weights | 4 | paired | -0.07984 | -0.01933 |
| 7 | exhaustive_selection | 4 | paired | -0.01750 | -0.00685 |
| 7 | forward_selection | 4 | paired | -0.01750 | -0.00685 |
| 7 | learned_weights | 4 | paired | -0.02394 | -0.00573 |
| 7 | stacking | 4 | paired | +0.00707 | +0.00245 |
| 7 | threshold | 4 | paired | -0.01750 | -0.00685 |
| 7 | top_k | 4 | paired | -0.01750 | -0.00685 |
| 8 | – | 5 | paired | -0.09553 | -0.04493 |
| 9 | – | 6 | paired | -0.05798 | -0.02774 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00402 | -0.00056 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07941 | -0.02071 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04381 | -0.01114 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09717 | -0.02779 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07272 | -0.03432 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03265 | -0.01242 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02491 | -0.01385 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.7494 | – | backward_elimination 0.1320, best_party 0.1244, cost_aware 0.1129, diversity_selection 0.1146, dynamic_selection 0.3741, equal_weights 0.3687, exhaustive_selection 0.1192, forward_selection 0.1124, learned_weights 0.3631, stacking 0.3855, threshold 0.2404, top_k 0.1076 | – | – |
| 2 | – | – | 12.0078 | – | backward_elimination 0.1362, best_party 0.1385, cost_aware 0.1281, diversity_selection 0.1239, dynamic_selection 0.4224, equal_weights 0.3734, exhaustive_selection 0.1257, forward_selection 0.1232, learned_weights 0.3692, stacking 0.4072, threshold 0.1202, top_k 0.1212 | – | – |
| 3 | – | – | 0.0134 | 0.1418 | – | – | – |
| 4 | – | – | 12.1811 | 0.2422 | – | – | – |
| 5 | – | – | 12.9448 | 0.3039 | – | – | – |
| 6 | – | – | 12.5309 | 0.2561 | – | – | – |
| 7 | – | – | 10.8646 | – | backward_elimination 0.1053, best_party 0.1021, cost_aware 0.1013, diversity_selection 0.0997, dynamic_selection 0.3555, equal_weights 0.3383, exhaustive_selection 0.1003, forward_selection 0.1027, learned_weights 0.3555, stacking 0.3618, threshold 0.1022, top_k 0.0979 | – | – |
| 8 | – | – | 0.0172 | 0.1583 | – | – | – |
| 9 | – | – | 0.0129 | 0.1611 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
