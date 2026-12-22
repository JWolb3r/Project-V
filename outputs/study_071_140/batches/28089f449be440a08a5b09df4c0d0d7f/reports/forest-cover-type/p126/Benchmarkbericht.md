# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65466 | 0.76684 |
| 1 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67767 | 0.77943 |
| 1 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65466 | 0.76684 |
| 1 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73064 | 0.78513 |
| 1 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 1 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68602 | 0.78274 |
| 3 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67838 | 0.77875 |
| 3 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67838 | 0.77875 |
| 3 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68602 | 0.78274 |
| 3 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68919 | 0.78523 |
| 3 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68602 | 0.78274 |
| 3 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68602 | 0.78274 |
| 3 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68602 | 0.78274 |
| 3 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67838 | 0.77875 |
| 3 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74543 | 0.79098 |
| 3 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67838 | 0.77875 |
| 3 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68602 | 0.78274 |
| 4 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64900 | 0.76776 |
| 5 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 5 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64900 | 0.76776 |
| 5 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64900 | 0.76776 |
| 5 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 5 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66846 | 0.78161 |
| 5 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 5 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 5 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 5 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64962 | 0.76791 |
| 5 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72573 | 0.78720 |
| 5 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 5 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66477 | 0.77571 |
| 6 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 7 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67838 | 0.77875 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65466 | 0.76684 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.06862 | -0.03003 |
| 1 | best_party | 8 | paired | -0.09618 | -0.04424 |
| 1 | cost_aware | 8 | paired | -0.06862 | -0.03003 |
| 1 | diversity_selection | 8 | paired | -0.06862 | -0.03003 |
| 1 | dynamic_selection | 8 | paired | -0.07317 | -0.03165 |
| 1 | equal_weights | 8 | paired | -0.06862 | -0.03003 |
| 1 | exhaustive_selection | 8 | paired | -0.06862 | -0.03003 |
| 1 | forward_selection | 8 | paired | -0.06862 | -0.03003 |
| 1 | learned_weights | 8 | paired | -0.09618 | -0.04424 |
| 1 | stacking | 8 | paired | -0.02019 | -0.02595 |
| 1 | threshold | 8 | paired | -0.06862 | -0.03003 |
| 1 | top_k | 8 | paired | -0.06862 | -0.03003 |
| 3 | backward_elimination | 6 | paired | -0.06655 | -0.02568 |
| 3 | best_party | 6 | paired | -0.07419 | -0.02967 |
| 3 | cost_aware | 6 | paired | -0.07419 | -0.02967 |
| 3 | diversity_selection | 6 | paired | -0.06655 | -0.02568 |
| 3 | dynamic_selection | 6 | paired | -0.06338 | -0.02319 |
| 3 | equal_weights | 6 | paired | -0.06655 | -0.02568 |
| 3 | exhaustive_selection | 6 | paired | -0.06655 | -0.02568 |
| 3 | forward_selection | 6 | paired | -0.06655 | -0.02568 |
| 3 | learned_weights | 6 | paired | -0.07419 | -0.02967 |
| 3 | stacking | 6 | paired | -0.00714 | -0.01744 |
| 3 | threshold | 6 | paired | -0.07419 | -0.02967 |
| 3 | top_k | 6 | paired | -0.06655 | -0.02568 |
| 4 | – | 2 | paired | -0.09886 | -0.04497 |
| 5 | backward_elimination | 2 | paired | -0.08308 | -0.03702 |
| 5 | best_party | 2 | paired | -0.09886 | -0.04497 |
| 5 | cost_aware | 2 | paired | -0.09886 | -0.04497 |
| 5 | diversity_selection | 2 | paired | -0.08308 | -0.03702 |
| 5 | dynamic_selection | 2 | paired | -0.07939 | -0.03113 |
| 5 | equal_weights | 2 | paired | -0.08308 | -0.03702 |
| 5 | exhaustive_selection | 2 | paired | -0.08308 | -0.03702 |
| 5 | forward_selection | 2 | paired | -0.08308 | -0.03702 |
| 5 | learned_weights | 2 | paired | -0.09823 | -0.04482 |
| 5 | stacking | 2 | paired | -0.02212 | -0.02553 |
| 5 | threshold | 2 | paired | -0.08308 | -0.03702 |
| 5 | top_k | 2 | paired | -0.08308 | -0.03702 |
| 7 | – | 6 | paired | -0.07419 | -0.02967 |
| 9 | – | 8 | paired | -0.09618 | -0.04424 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.02866 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07530 | -0.03224 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08953 | -0.03958 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01648 | -0.02298 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08974 | -0.03963 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08055 | -0.03489 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08974 | -0.03963 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.6456 | – | backward_elimination 1.1595, best_party 0.5769, cost_aware 1.1267, diversity_selection 1.1257, dynamic_selection 1.1339, equal_weights 1.1255, exhaustive_selection 1.1257, forward_selection 1.1208, learned_weights 1.1256, stacking 1.1303, threshold 1.1224, top_k 1.1255 | – | – |
| 2 | – | – | 18.4955 | 0.8978 | – | – | – |
| 3 | – | – | 23.2544 | – | backward_elimination 1.1235, best_party 0.5540, cost_aware 0.5777, diversity_selection 1.1522, dynamic_selection 1.1473, equal_weights 1.1565, exhaustive_selection 1.2148, forward_selection 1.2055, learned_weights 1.2097, stacking 1.2174, threshold 0.6046, top_k 1.2014 | – | – |
| 4 | – | – | 0.0482 | 0.7243 | – | – | – |
| 5 | – | – | 20.7514 | – | backward_elimination 1.2066, best_party 0.5869, cost_aware 0.5629, diversity_selection 1.1283, dynamic_selection 1.1513, equal_weights 1.1420, exhaustive_selection 1.2091, forward_selection 1.1989, learned_weights 1.1905, stacking 1.2027, threshold 1.1763, top_k 1.1949 | – | – |
| 6 | – | – | 19.0637 | 1.0698 | – | – | – |
| 7 | – | – | 0.0573 | 0.9061 | – | – | – |
| 8 | – | – | 15.0138 | 0.7110 | – | – | – |
| 9 | – | – | 0.0345 | 0.6597 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
