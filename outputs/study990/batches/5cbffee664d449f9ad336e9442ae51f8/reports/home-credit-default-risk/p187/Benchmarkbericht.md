# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 4 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 5 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 5 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 5 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 5 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 5 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47972 | 0.91908 |
| 5 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48068 | 0.91896 |
| 5 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 5 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 5 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48568 | 0.91864 |
| 5 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48068 | 0.91896 |
| 5 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49631 | 0.91202 |
| 6 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 6 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 6 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 6 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 6 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48033 | 0.91913 |
| 6 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48190 | 0.91904 |
| 6 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 6 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 6 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48610 | 0.91820 |
| 6 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48190 | 0.91904 |
| 6 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49916 | 0.91228 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 9 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 9 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 9 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 9 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47974 | 0.91916 |
| 9 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48134 | 0.91916 |
| 9 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 9 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |
| 9 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48464 | 0.91844 |
| 9 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48134 | 0.91916 |
| 9 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49748 | 0.91197 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00311 | -0.00143 |
| 3 | – | 7 | paired | -0.00174 | -0.00106 |
| 4 | – | 2 | paired | -0.00079 | -0.00124 |
| 5 | backward_elimination | 8 | paired | -0.00311 | -0.00143 |
| 5 | best_party | 8 | paired | -0.00311 | -0.00143 |
| 5 | cost_aware | 8 | paired | -0.00311 | -0.00143 |
| 5 | diversity_selection | 8 | paired | -0.00311 | -0.00143 |
| 5 | dynamic_selection | 8 | paired | -0.01971 | +0.00563 |
| 5 | equal_weights | 8 | paired | -0.01874 | +0.00551 |
| 5 | exhaustive_selection | 8 | paired | -0.00311 | -0.00143 |
| 5 | forward_selection | 8 | paired | -0.00311 | -0.00143 |
| 5 | learned_weights | 8 | paired | -0.01374 | +0.00519 |
| 5 | stacking | 8 | paired | -0.02045 | +0.00582 |
| 5 | threshold | 8 | paired | -0.01874 | +0.00551 |
| 5 | top_k | 8 | paired | -0.00311 | -0.00143 |
| 6 | backward_elimination | 7 | paired | -0.00174 | -0.00106 |
| 6 | best_party | 7 | paired | -0.00174 | -0.00106 |
| 6 | cost_aware | 7 | paired | -0.00174 | -0.00106 |
| 6 | diversity_selection | 7 | paired | -0.00174 | -0.00106 |
| 6 | dynamic_selection | 7 | paired | -0.02057 | +0.00579 |
| 6 | equal_weights | 7 | paired | -0.01900 | +0.00571 |
| 6 | exhaustive_selection | 7 | paired | -0.00174 | -0.00106 |
| 6 | forward_selection | 7 | paired | -0.00174 | -0.00106 |
| 6 | learned_weights | 7 | paired | -0.01479 | +0.00486 |
| 6 | stacking | 7 | paired | -0.02193 | +0.00593 |
| 6 | threshold | 7 | paired | -0.01900 | +0.00571 |
| 6 | top_k | 7 | paired | -0.00174 | -0.00106 |
| 9 | backward_elimination | 2 | paired | -0.00079 | -0.00124 |
| 9 | best_party | 2 | paired | -0.00079 | -0.00124 |
| 9 | cost_aware | 2 | paired | -0.00079 | -0.00124 |
| 9 | diversity_selection | 2 | paired | -0.00079 | -0.00124 |
| 9 | dynamic_selection | 2 | paired | -0.01853 | +0.00595 |
| 9 | equal_weights | 2 | paired | -0.01693 | +0.00595 |
| 9 | exhaustive_selection | 2 | paired | -0.00079 | -0.00124 |
| 9 | forward_selection | 2 | paired | -0.00079 | -0.00124 |
| 9 | learned_weights | 2 | paired | -0.01363 | +0.00524 |
| 9 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 9 | threshold | 2 | paired | -0.01693 | +0.00595 |
| 9 | top_k | 2 | paired | -0.00079 | -0.00124 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01823 | +0.00572 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01960 | +0.00579 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01823 | +0.00572 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00188 | -0.00124 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01405 | +0.00509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7609 | 142.7380 | – | 8089600 | – |
| 2 | – | – | 5.6860 | 261.2555 | – | – | – |
| 3 | – | – | 0.8426 | 152.6679 | – | 8523776 | – |
| 4 | – | – | 0.7753 | 139.4923 | – | 7385088 | – |
| 5 | – | – | 4.4039 | – | backward_elimination 141.8909, best_party 141.3928, cost_aware 154.1529, diversity_selection 151.7254, dynamic_selection 293.2210, equal_weights 292.3752, exhaustive_selection 145.9059, forward_selection 143.8007, learned_weights 294.6876, stacking 285.8605, threshold 281.2943, top_k 139.9550 | 22335488 | – |
| 6 | – | – | 4.2836 | – | backward_elimination 150.2504, best_party 143.6117, cost_aware 148.7538, diversity_selection 144.5988, dynamic_selection 279.3205, equal_weights 295.8013, exhaustive_selection 141.6304, forward_selection 150.7394, learned_weights 283.3329, stacking 292.8922, threshold 279.9640, top_k 143.9773 | 33923072 | – |
| 7 | – | – | 5.6405 | 255.5538 | – | – | – |
| 8 | – | – | 4.5438 | 265.6219 | – | – | – |
| 9 | – | – | 3.9871 | – | backward_elimination 140.7175, best_party 146.1872, cost_aware 139.7055, diversity_selection 137.6674, dynamic_selection 291.1008, equal_weights 277.4130, exhaustive_selection 146.9395, forward_selection 133.7796, learned_weights 291.6252, stacking 279.1454, threshold 287.7218, top_k 149.2907 | 34762752 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
