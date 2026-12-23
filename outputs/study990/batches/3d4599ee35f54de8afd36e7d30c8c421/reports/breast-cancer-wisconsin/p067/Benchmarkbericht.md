# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00965 | -0.00877 |
| 4 | – | 5 | paired | -0.00974 | -0.00877 |
| 6 | – | 3 | paired | -0.00936 | -0.00877 |
| 7 | backward_elimination | 5 | paired | -0.00903 | -0.00877 |
| 7 | best_party | 5 | paired | -0.00974 | -0.00877 |
| 7 | cost_aware | 5 | paired | -0.00974 | -0.00877 |
| 7 | diversity_selection | 5 | paired | -0.00903 | -0.00877 |
| 7 | dynamic_selection | 5 | paired | -0.00903 | -0.00877 |
| 7 | equal_weights | 5 | paired | -0.00903 | -0.00877 |
| 7 | exhaustive_selection | 5 | paired | -0.00903 | -0.00877 |
| 7 | forward_selection | 5 | paired | -0.00903 | -0.00877 |
| 7 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 5 | paired | -0.00903 | -0.00877 |
| 7 | top_k | 5 | paired | -0.00903 | -0.00877 |
| 8 | backward_elimination | 2 | paired | -0.00965 | -0.00877 |
| 8 | best_party | 2 | paired | -0.00965 | -0.00877 |
| 8 | cost_aware | 2 | paired | -0.00965 | -0.00877 |
| 8 | diversity_selection | 2 | paired | -0.00047 | +0.00000 |
| 8 | dynamic_selection | 2 | paired | -0.00965 | -0.00877 |
| 8 | equal_weights | 2 | paired | -0.00047 | +0.00000 |
| 8 | exhaustive_selection | 2 | paired | -0.00965 | -0.00877 |
| 8 | forward_selection | 2 | paired | -0.00965 | -0.00877 |
| 8 | learned_weights | 2 | paired | -0.00965 | -0.00877 |
| 8 | stacking | 2 | paired | -0.00912 | -0.00877 |
| 8 | threshold | 2 | paired | -0.00047 | +0.00000 |
| 8 | top_k | 2 | paired | -0.00965 | -0.00877 |
| 9 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00959 | -0.00877 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00322 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0285 | 0.0089 | – | 16384 | – |
| 2 | – | – | 0.1529 | 0.0150 | – | – | – |
| 3 | – | – | 0.1901 | 0.0079 | – | – | – |
| 4 | – | – | 0.0260 | 0.0085 | – | 16384 | – |
| 5 | – | – | 0.1406 | 0.0081 | – | – | – |
| 6 | – | – | 0.0280 | 0.0084 | – | 20480 | – |
| 7 | – | – | 0.3822 | – | backward_elimination 0.0247, best_party 0.0138, cost_aware 0.0113, diversity_selection 0.0204, dynamic_selection 0.0261, equal_weights 0.0170, exhaustive_selection 0.0265, forward_selection 0.0273, learned_weights 0.0361, stacking 0.0192, threshold 0.0185, top_k 0.0255 | 32768 | – |
| 8 | – | – | 0.4304 | – | backward_elimination 0.0095, best_party 0.0100, cost_aware 0.0102, diversity_selection 0.0178, dynamic_selection 0.0274, equal_weights 0.0233, exhaustive_selection 0.0128, forward_selection 0.0088, learned_weights 0.0239, stacking 0.0167, threshold 0.0184, top_k 0.0114 | 24576 | – |
| 9 | – | – | 0.3378 | – | backward_elimination 0.0095, best_party 0.0136, cost_aware 0.0086, diversity_selection 0.0099, dynamic_selection 0.0175, equal_weights 0.0186, exhaustive_selection 0.0113, forward_selection 0.0146, learned_weights 0.0204, stacking 0.0554, threshold 0.0170, top_k 0.0140 | 299008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
