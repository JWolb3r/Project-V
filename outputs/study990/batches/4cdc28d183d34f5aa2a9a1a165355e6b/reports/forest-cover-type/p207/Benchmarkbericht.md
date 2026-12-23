# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35685 | 0.63002 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45552 | 0.63130 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42071 | 0.61399 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45552 | 0.63130 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45552 | 0.63130 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43872 | 0.68304 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38392 | 0.67344 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45552 | 0.63130 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45552 | 0.63130 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44664 | 0.69453 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59914 | 0.72267 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42071 | 0.61399 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43690 | 0.67932 |
| 4 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 5 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28387 | 0.50000 |
| 6 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28139 | 0.48901 |
| 7 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 7 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 7 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 7 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50838 | 0.73402 |
| 7 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46721 | 0.73003 |
| 7 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40970 | 0.71527 |
| 7 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 7 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 7 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56042 | 0.73861 |
| 7 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67055 | 0.77875 |
| 7 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 7 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52483 | 0.69545 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44490 | 0.62721 |
| 9 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37992 | 0.57913 |
| 9 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44490 | 0.62721 |
| 9 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44490 | 0.62721 |
| 9 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40787 | 0.68298 |
| 9 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39100 | 0.68089 |
| 9 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44490 | 0.62721 |
| 9 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44490 | 0.62721 |
| 9 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41106 | 0.69003 |
| 9 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60293 | 0.72499 |
| 9 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42463 | 0.67898 |
| 9 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44490 | 0.62721 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.50947 | -0.29070 |
| 3 | backward_elimination | 4 | paired | -0.40905 | -0.28892 |
| 3 | best_party | 4 | paired | -0.44385 | -0.30623 |
| 3 | cost_aware | 4 | paired | -0.40905 | -0.28892 |
| 3 | diversity_selection | 4 | paired | -0.40905 | -0.28892 |
| 3 | dynamic_selection | 4 | paired | -0.42585 | -0.23718 |
| 3 | equal_weights | 4 | paired | -0.48065 | -0.24678 |
| 3 | exhaustive_selection | 4 | paired | -0.40905 | -0.28892 |
| 3 | forward_selection | 4 | paired | -0.40905 | -0.28892 |
| 3 | learned_weights | 4 | paired | -0.41793 | -0.22568 |
| 3 | stacking | 4 | paired | -0.26543 | -0.19755 |
| 3 | threshold | 4 | paired | -0.44385 | -0.30623 |
| 3 | top_k | 4 | paired | -0.42766 | -0.24090 |
| 5 | – | 4 | paired | -0.58070 | -0.42021 |
| 6 | – | 1 | paired | -0.58324 | -0.43306 |
| 7 | backward_elimination | 1 | paired | -0.33980 | -0.22663 |
| 7 | best_party | 1 | paired | -0.33980 | -0.22663 |
| 7 | cost_aware | 1 | paired | -0.33980 | -0.22663 |
| 7 | diversity_selection | 1 | paired | -0.35625 | -0.18806 |
| 7 | dynamic_selection | 1 | paired | -0.39741 | -0.19204 |
| 7 | equal_weights | 1 | paired | -0.45492 | -0.20680 |
| 7 | exhaustive_selection | 1 | paired | -0.33980 | -0.22663 |
| 7 | forward_selection | 1 | paired | -0.33980 | -0.22663 |
| 7 | learned_weights | 1 | paired | -0.30421 | -0.18346 |
| 7 | stacking | 1 | paired | -0.19408 | -0.14333 |
| 7 | threshold | 1 | paired | -0.33980 | -0.22663 |
| 7 | top_k | 1 | paired | -0.33980 | -0.22663 |
| 9 | backward_elimination | 8 | paired | -0.42142 | -0.29350 |
| 9 | best_party | 8 | paired | -0.48640 | -0.34158 |
| 9 | cost_aware | 8 | paired | -0.42142 | -0.29350 |
| 9 | diversity_selection | 8 | paired | -0.42142 | -0.29350 |
| 9 | dynamic_selection | 8 | paired | -0.45845 | -0.23774 |
| 9 | equal_weights | 8 | paired | -0.47532 | -0.23982 |
| 9 | exhaustive_selection | 8 | paired | -0.42142 | -0.29350 |
| 9 | forward_selection | 8 | paired | -0.42142 | -0.29350 |
| 9 | learned_weights | 8 | paired | -0.45526 | -0.23069 |
| 9 | stacking | 8 | paired | -0.26339 | -0.19573 |
| 9 | threshold | 8 | paired | -0.44169 | -0.24174 |
| 9 | top_k | 8 | paired | -0.42142 | -0.29350 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.42335 | -0.29148 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.40845 | -0.25820 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39629 | -0.25368 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39557 | -0.25683 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39247 | -0.21328 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.24097 | -0.17887 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39009 | -0.26968 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.55780 | -0.38132 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.42724 | -0.22232 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.47030 | -0.23113 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5621 | 403.5246 | – | – | – |
| 2 | – | – | 0.6333 | 1322.8672 | – | 12902400 | – |
| 3 | – | – | 13.9701 | – | backward_elimination 1277.1482, best_party 427.7448, cost_aware 1301.8443, diversity_selection 1294.6171, dynamic_selection 3732.5254, equal_weights 3675.8787, exhaustive_selection 1294.3809, forward_selection 1304.0499, learned_weights 3704.5520, stacking 3722.2108, threshold 423.6091, top_k 2174.5356 | 20303872 | – |
| 4 | – | – | 2.7464 | 388.2918 | – | – | – |
| 5 | – | – | 0.6680 | 1239.4207 | – | 13365248 | – |
| 6 | – | – | 0.3331 | 1335.7180 | – | 15044608 | – |
| 7 | – | – | 14.8630 | – | backward_elimination 517.3873, best_party 523.1501, cost_aware 525.8210, diversity_selection 1592.6197, dynamic_selection 3911.5007, equal_weights 3859.3316, exhaustive_selection 527.0435, forward_selection 519.5677, learned_weights 3801.7627, stacking 3686.2692, threshold 491.8635, top_k 447.7391 | 17788928 | – |
| 8 | – | – | 4.4563 | 351.3589 | – | – | – |
| 9 | – | – | 15.5924 | – | backward_elimination 2080.1644, best_party 1063.2045, cost_aware 1757.9417, diversity_selection 1758.6231, dynamic_selection 4591.5557, equal_weights 4031.8168, exhaustive_selection 1367.3925, forward_selection 1420.1870, learned_weights 3780.6384, stacking 3732.6291, threshold 1953.4462, top_k 1012.9505 | 19374080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
