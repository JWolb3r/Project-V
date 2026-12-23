# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33024 | 0.69095 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26964 | 0.65273 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32668 | 0.70207 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34554 | 0.72885 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36267 | 0.74550 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40031 | 0.75472 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37696 | 0.73571 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38626 | 0.73777 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39436 | 0.74090 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39436 | 0.74090 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38626 | 0.73777 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33317 | 0.69952 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34421 | 0.71683 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38626 | 0.73777 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38626 | 0.73777 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39261 | 0.74090 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43378 | 0.75766 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36106 | 0.72996 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38446 | 0.73775 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31524 | 0.69763 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34907 | 0.72581 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37490 | 0.73533 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43581 | 0.76121 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38089 | 0.73284 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38960 | 0.76893 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.05582 | -0.05280 |
| 2 | – | 4 | paired | -0.12068 | -0.09286 |
| 3 | backward_elimination | 6 | paired | +0.00153 | -0.00901 |
| 3 | best_party | 6 | paired | +0.00153 | -0.00901 |
| 3 | cost_aware | 6 | paired | +0.00153 | -0.00901 |
| 3 | diversity_selection | 6 | paired | +0.00153 | -0.00901 |
| 3 | dynamic_selection | 6 | paired | -0.04875 | -0.04265 |
| 3 | equal_weights | 6 | paired | -0.02989 | -0.01587 |
| 3 | exhaustive_selection | 6 | paired | +0.00153 | -0.00901 |
| 3 | forward_selection | 6 | paired | +0.00153 | -0.00901 |
| 3 | learned_weights | 6 | paired | -0.01276 | +0.00078 |
| 3 | stacking | 6 | paired | +0.02488 | +0.01000 |
| 3 | threshold | 6 | paired | +0.00153 | -0.00901 |
| 3 | top_k | 6 | paired | +0.00153 | -0.00901 |
| 5 | backward_elimination | 8 | paired | +0.00021 | -0.00597 |
| 5 | best_party | 8 | paired | +0.00830 | -0.00284 |
| 5 | cost_aware | 8 | paired | +0.00830 | -0.00284 |
| 5 | diversity_selection | 8 | paired | +0.00021 | -0.00597 |
| 5 | dynamic_selection | 8 | paired | -0.05288 | -0.04423 |
| 5 | equal_weights | 8 | paired | -0.04184 | -0.02691 |
| 5 | exhaustive_selection | 8 | paired | +0.00021 | -0.00597 |
| 5 | forward_selection | 8 | paired | +0.00021 | -0.00597 |
| 5 | learned_weights | 8 | paired | +0.00655 | -0.00284 |
| 5 | stacking | 8 | paired | +0.04773 | +0.01391 |
| 5 | threshold | 8 | paired | -0.02499 | -0.01378 |
| 5 | top_k | 8 | paired | -0.00159 | -0.00599 |
| 7 | backward_elimination | 4 | paired | -0.00943 | -0.01276 |
| 7 | best_party | 4 | paired | -0.00943 | -0.01276 |
| 7 | cost_aware | 4 | paired | -0.00943 | -0.01276 |
| 7 | diversity_selection | 4 | paired | -0.00943 | -0.01276 |
| 7 | dynamic_selection | 4 | paired | -0.07508 | -0.04796 |
| 7 | equal_weights | 4 | paired | -0.04125 | -0.01978 |
| 7 | exhaustive_selection | 4 | paired | -0.00943 | -0.01276 |
| 7 | forward_selection | 4 | paired | -0.00943 | -0.01276 |
| 7 | learned_weights | 4 | paired | -0.01543 | -0.01027 |
| 7 | stacking | 4 | paired | +0.04549 | +0.01562 |
| 7 | threshold | 4 | paired | -0.00943 | -0.01276 |
| 7 | top_k | 4 | paired | -0.00943 | -0.01276 |
| 9 | – | 6 | paired | +0.01417 | +0.02421 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05891 | -0.04495 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05411 | -0.04048 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03937 | +0.01318 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03766 | -0.02085 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00256 | -0.00925 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00316 | -0.00925 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00014 | -0.00820 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00256 | -0.00925 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00721 | -0.00411 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01096 | -0.01185 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00014 | -0.00820 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00256 | -0.00925 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00256 | -0.00925 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0412 | 1.1241 | – | – | – |
| 2 | – | – | 0.0422 | 1.1173 | – | – | – |
| 3 | – | – | 16.3460 | – | backward_elimination 1.1642, best_party 1.0488, cost_aware 1.1130, diversity_selection 1.1981, dynamic_selection 5.3387, equal_weights 5.0650, exhaustive_selection 0.9983, forward_selection 1.0128, learned_weights 4.8124, stacking 5.1658, threshold 1.0460, top_k 1.0469 | – | – |
| 4 | – | – | 5.5577 | 1.2125 | – | – | – |
| 5 | – | – | 16.3459 | – | backward_elimination 2.9159, best_party 0.9155, cost_aware 0.8931, diversity_selection 2.8365, dynamic_selection 5.2684, equal_weights 5.2062, exhaustive_selection 3.1576, forward_selection 3.1013, learned_weights 5.5211, stacking 5.5002, threshold 4.0649, top_k 3.0269 | – | – |
| 6 | – | – | 5.4678 | 1.0988 | – | – | – |
| 7 | – | – | 16.3394 | – | backward_elimination 1.0017, best_party 1.0138, cost_aware 1.0676, diversity_selection 1.0682, dynamic_selection 5.2181, equal_weights 5.4002, exhaustive_selection 1.1681, forward_selection 1.1085, learned_weights 5.2681, stacking 5.2091, threshold 1.0477, top_k 1.0070 | – | – |
| 8 | – | – | 5.5247 | 1.1562 | – | – | – |
| 9 | – | – | 0.0388 | 1.0261 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
