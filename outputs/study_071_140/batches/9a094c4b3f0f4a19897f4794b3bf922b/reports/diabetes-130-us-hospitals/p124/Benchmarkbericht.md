# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29947 | 0.56215 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34878 | 0.57929 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34571 | 0.57899 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.39735 | 0.58678 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34878 | 0.57929 |
| 1 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36757 | 0.57249 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30003 | 0.55985 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34623 | 0.57849 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34237 | 0.57653 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40238 | 0.58916 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34623 | 0.57849 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36557 | 0.57325 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34468 | 0.56596 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30348 | 0.56517 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34938 | 0.58003 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34588 | 0.57894 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.39304 | 0.58867 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34938 | 0.58003 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.57179 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02619 | -0.01980 |
| 1 | best_party | 5 | paired | -0.02619 | -0.01980 |
| 1 | cost_aware | 5 | paired | -0.02619 | -0.01980 |
| 1 | diversity_selection | 5 | paired | -0.02619 | -0.01980 |
| 1 | dynamic_selection | 5 | paired | -0.09429 | -0.03015 |
| 1 | equal_weights | 5 | paired | -0.04498 | -0.01301 |
| 1 | exhaustive_selection | 5 | paired | -0.02619 | -0.01980 |
| 1 | forward_selection | 5 | paired | -0.02619 | -0.01980 |
| 1 | learned_weights | 5 | paired | -0.04804 | -0.01330 |
| 1 | stacking | 5 | paired | +0.00359 | -0.00552 |
| 1 | threshold | 5 | paired | -0.04498 | -0.01301 |
| 1 | top_k | 5 | paired | -0.02619 | -0.01980 |
| 2 | – | 5 | paired | -0.02619 | -0.01980 |
| 3 | backward_elimination | 4 | paired | -0.02996 | -0.01551 |
| 3 | best_party | 4 | paired | -0.02996 | -0.01551 |
| 3 | cost_aware | 4 | paired | -0.02996 | -0.01551 |
| 3 | diversity_selection | 4 | paired | -0.02996 | -0.01551 |
| 3 | dynamic_selection | 4 | paired | -0.09550 | -0.02892 |
| 3 | equal_weights | 4 | paired | -0.04930 | -0.01028 |
| 3 | exhaustive_selection | 4 | paired | -0.02996 | -0.01551 |
| 3 | forward_selection | 4 | paired | -0.02996 | -0.01551 |
| 3 | learned_weights | 4 | paired | -0.05316 | -0.01223 |
| 3 | stacking | 4 | paired | +0.00685 | +0.00039 |
| 3 | threshold | 4 | paired | -0.04930 | -0.01028 |
| 3 | top_k | 4 | paired | -0.02996 | -0.01551 |
| 6 | – | 4 | paired | -0.05085 | -0.02280 |
| 7 | backward_elimination | 8 | paired | -0.02876 | -0.01841 |
| 7 | best_party | 8 | paired | -0.02876 | -0.01841 |
| 7 | cost_aware | 8 | paired | -0.02876 | -0.01841 |
| 7 | diversity_selection | 8 | paired | -0.02876 | -0.01841 |
| 7 | dynamic_selection | 8 | paired | -0.09254 | -0.02502 |
| 7 | equal_weights | 8 | paired | -0.04663 | -0.01017 |
| 7 | exhaustive_selection | 8 | paired | -0.02876 | -0.01841 |
| 7 | forward_selection | 8 | paired | -0.02876 | -0.01841 |
| 7 | learned_weights | 8 | paired | -0.05013 | -0.01125 |
| 7 | stacking | 8 | paired | -0.00297 | -0.00153 |
| 7 | threshold | 8 | paired | -0.04663 | -0.01017 |
| 7 | top_k | 8 | paired | -0.02876 | -0.01841 |
| 9 | – | 8 | paired | -0.02876 | -0.01841 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.02034 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05044 | -0.01226 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04697 | -0.01115 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09411 | -0.02803 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00249 | -0.00222 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01791 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04697 | -0.01115 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.4695 | – | backward_elimination 0.1042, best_party 0.1021, cost_aware 0.0971, diversity_selection 0.0986, dynamic_selection 0.3214, equal_weights 0.3010, exhaustive_selection 0.1032, forward_selection 0.0997, learned_weights 0.2851, stacking 0.3135, threshold 0.2940, top_k 0.1078 | – | – |
| 2 | – | – | 0.0182 | 0.1544 | – | – | – |
| 3 | – | – | 10.5741 | – | backward_elimination 0.1026, best_party 0.0978, cost_aware 0.1048, diversity_selection 0.0994, dynamic_selection 0.2965, equal_weights 0.3134, exhaustive_selection 0.1065, forward_selection 0.1146, learned_weights 0.3041, stacking 0.3084, threshold 0.2848, top_k 0.0988 | – | – |
| 4 | – | – | 11.0698 | 0.2695 | – | – | – |
| 5 | – | – | 11.7462 | 0.2876 | – | – | – |
| 6 | – | – | 0.0174 | 0.2496 | – | – | – |
| 7 | – | – | 10.9896 | – | backward_elimination 0.1021, best_party 0.0996, cost_aware 0.1042, diversity_selection 0.0990, dynamic_selection 0.2962, equal_weights 0.2896, exhaustive_selection 0.1008, forward_selection 0.0976, learned_weights 0.2846, stacking 0.2861, threshold 0.2834, top_k 0.1028 | – | – |
| 8 | – | – | 12.8909 | 0.5722 | – | – | – |
| 9 | – | – | 0.0107 | 0.1157 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
