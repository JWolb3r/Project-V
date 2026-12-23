# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 3 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 3 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 3 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50838 | 0.73402 |
| 3 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46721 | 0.73003 |
| 3 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40970 | 0.71527 |
| 3 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 3 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 3 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56042 | 0.73861 |
| 3 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67055 | 0.77875 |
| 3 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 3 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52483 | 0.69545 |
| 4 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44490 | 0.62721 |
| 4 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37992 | 0.57913 |
| 4 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44490 | 0.62721 |
| 4 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44490 | 0.62721 |
| 4 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40787 | 0.68298 |
| 4 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39100 | 0.68089 |
| 4 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44490 | 0.62721 |
| 4 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44490 | 0.62721 |
| 4 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41106 | 0.69003 |
| 4 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60293 | 0.72499 |
| 4 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42463 | 0.67898 |
| 4 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44490 | 0.62721 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35685 | 0.63002 |
| 6 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45552 | 0.63130 |
| 6 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42071 | 0.61399 |
| 6 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45552 | 0.63130 |
| 6 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45552 | 0.63130 |
| 6 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43872 | 0.68304 |
| 6 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38392 | 0.67344 |
| 6 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45552 | 0.63130 |
| 6 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45552 | 0.63130 |
| 6 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44664 | 0.69453 |
| 6 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59914 | 0.72267 |
| 6 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42071 | 0.61399 |
| 6 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43690 | 0.67932 |
| 7 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28139 | 0.48901 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28387 | 0.50000 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.33980 | -0.22663 |
| 3 | best_party | 1 | paired | -0.33980 | -0.22663 |
| 3 | cost_aware | 1 | paired | -0.33980 | -0.22663 |
| 3 | diversity_selection | 1 | paired | -0.35625 | -0.18806 |
| 3 | dynamic_selection | 1 | paired | -0.39741 | -0.19204 |
| 3 | equal_weights | 1 | paired | -0.45492 | -0.20680 |
| 3 | exhaustive_selection | 1 | paired | -0.33980 | -0.22663 |
| 3 | forward_selection | 1 | paired | -0.33980 | -0.22663 |
| 3 | learned_weights | 1 | paired | -0.30421 | -0.18346 |
| 3 | stacking | 1 | paired | -0.19408 | -0.14333 |
| 3 | threshold | 1 | paired | -0.33980 | -0.22663 |
| 3 | top_k | 1 | paired | -0.33980 | -0.22663 |
| 4 | backward_elimination | 8 | paired | -0.42142 | -0.29350 |
| 4 | best_party | 8 | paired | -0.48640 | -0.34158 |
| 4 | cost_aware | 8 | paired | -0.42142 | -0.29350 |
| 4 | diversity_selection | 8 | paired | -0.42142 | -0.29350 |
| 4 | dynamic_selection | 8 | paired | -0.45845 | -0.23774 |
| 4 | equal_weights | 8 | paired | -0.47532 | -0.23982 |
| 4 | exhaustive_selection | 8 | paired | -0.42142 | -0.29350 |
| 4 | forward_selection | 8 | paired | -0.42142 | -0.29350 |
| 4 | learned_weights | 8 | paired | -0.45526 | -0.23069 |
| 4 | stacking | 8 | paired | -0.26339 | -0.19573 |
| 4 | threshold | 8 | paired | -0.44169 | -0.24174 |
| 4 | top_k | 8 | paired | -0.42142 | -0.29350 |
| 5 | – | 8 | paired | -0.50947 | -0.29070 |
| 6 | backward_elimination | 2 | paired | -0.40905 | -0.28892 |
| 6 | best_party | 2 | paired | -0.44385 | -0.30623 |
| 6 | cost_aware | 2 | paired | -0.40905 | -0.28892 |
| 6 | diversity_selection | 2 | paired | -0.40905 | -0.28892 |
| 6 | dynamic_selection | 2 | paired | -0.42585 | -0.23718 |
| 6 | equal_weights | 2 | paired | -0.48065 | -0.24678 |
| 6 | exhaustive_selection | 2 | paired | -0.40905 | -0.28892 |
| 6 | forward_selection | 2 | paired | -0.40905 | -0.28892 |
| 6 | learned_weights | 2 | paired | -0.41793 | -0.22568 |
| 6 | stacking | 2 | paired | -0.26543 | -0.19755 |
| 6 | threshold | 2 | paired | -0.44385 | -0.30623 |
| 6 | top_k | 2 | paired | -0.42766 | -0.24090 |
| 7 | – | 1 | paired | -0.58324 | -0.43306 |
| 9 | – | 2 | paired | -0.58070 | -0.42021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.42335 | -0.29148 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39629 | -0.25368 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39557 | -0.25683 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.47030 | -0.23113 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.40845 | -0.25820 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.42724 | -0.22232 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.55780 | -0.38132 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39247 | -0.21328 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.24097 | -0.17887 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.5245 | 406.7388 | – | – | – |
| 2 | – | – | 2.3204 | 391.8226 | – | – | – |
| 3 | – | – | 16.1098 | – | backward_elimination 497.8656, best_party 511.7762, cost_aware 509.3831, diversity_selection 1584.4993, dynamic_selection 3903.9110, equal_weights 3834.9323, exhaustive_selection 519.1241, forward_selection 531.4471, learned_weights 3856.4195, stacking 3875.8454, threshold 514.8466, top_k 512.2873 | 18792448 | – |
| 4 | – | – | 15.2716 | – | backward_elimination 1354.6186, best_party 733.7407, cost_aware 1321.6098, diversity_selection 1335.4490, dynamic_selection 3937.6761, equal_weights 3866.6734, exhaustive_selection 1332.6154, forward_selection 1327.5981, learned_weights 3850.0311, stacking 3663.2793, threshold 2668.5566, top_k 2013.3642 | 19206144 | – |
| 5 | – | – | 5.1832 | 1238.2322 | – | 16011264 | – |
| 6 | – | – | 15.1244 | – | backward_elimination 1628.0795, best_party 611.1978, cost_aware 1564.0614, diversity_selection 1490.7576, dynamic_selection 4288.9924, equal_weights 3710.5577, exhaustive_selection 1348.7883, forward_selection 1265.4172, learned_weights 3491.7760, stacking 3562.7891, threshold 409.3281, top_k 1680.0039 | 20623360 | – |
| 7 | – | – | 0.3668 | 1320.0008 | – | 15757312 | – |
| 8 | – | – | 4.6299 | 409.9549 | – | – | – |
| 9 | – | – | 0.7146 | 1217.4496 | – | 16486400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
