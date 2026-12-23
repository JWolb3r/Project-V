# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93549 | 0.93860 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91636 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91636 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91636 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89580 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00912 | -0.00877 |
| 2 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 5 | paired | -0.00885 | -0.00877 |
| 2 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 2 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 2 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 5 | paired | -0.00936 | -0.00877 |
| 2 | learned_weights | 5 | paired | -0.00936 | -0.00877 |
| 2 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 2 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 2 | top_k | 5 | paired | -0.00936 | -0.00877 |
| 3 | backward_elimination | 8 | paired | -0.01876 | -0.01754 |
| 3 | best_party | 8 | paired | -0.00912 | -0.00877 |
| 3 | cost_aware | 8 | paired | -0.00912 | -0.00877 |
| 3 | diversity_selection | 8 | paired | +0.00881 | +0.00877 |
| 3 | dynamic_selection | 8 | paired | -0.02928 | -0.02632 |
| 3 | equal_weights | 8 | paired | -0.03836 | -0.03509 |
| 3 | exhaustive_selection | 8 | paired | -0.01876 | -0.01754 |
| 3 | forward_selection | 8 | paired | +0.00881 | +0.00877 |
| 3 | learned_weights | 8 | paired | +0.00881 | +0.00877 |
| 3 | stacking | 8 | paired | -0.01761 | -0.01754 |
| 3 | threshold | 8 | paired | -0.03836 | -0.03509 |
| 3 | top_k | 8 | paired | -0.03836 | -0.03509 |
| 4 | backward_elimination | 6 | paired | -0.01876 | -0.01754 |
| 4 | best_party | 6 | paired | -0.01799 | -0.01754 |
| 4 | cost_aware | 6 | paired | -0.01799 | -0.01754 |
| 4 | diversity_selection | 6 | paired | -0.00974 | -0.00877 |
| 4 | dynamic_selection | 6 | paired | -0.01053 | -0.00877 |
| 4 | equal_weights | 6 | paired | -0.01960 | -0.01754 |
| 4 | exhaustive_selection | 6 | paired | -0.01876 | -0.01754 |
| 4 | forward_selection | 6 | paired | -0.01799 | -0.01754 |
| 4 | learned_weights | 6 | paired | -0.00903 | -0.00877 |
| 4 | stacking | 6 | paired | -0.01960 | -0.01754 |
| 4 | threshold | 6 | paired | -0.01960 | -0.01754 |
| 4 | top_k | 6 | paired | -0.01960 | -0.01754 |
| 7 | – | 5 | paired | -0.03012 | -0.02632 |
| 9 | – | 6 | paired | -0.03854 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01932 | -0.01754 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01251 | -0.01170 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02593 | -0.02339 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00903 | -0.00877 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01251 | -0.01170 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01198 | -0.01170 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00319 | -0.00292 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01932 | -0.01754 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00031 | +0.00000 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01240 | -0.01170 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00618 | -0.00585 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02244 | -0.02047 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01327 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0075 | 0.0034 | – | – | – |
| 2 | – | – | 0.2751 | – | backward_elimination 0.0102, best_party 0.0036, cost_aware 0.0088, diversity_selection 0.0068, dynamic_selection 0.0156, equal_weights 0.0148, exhaustive_selection 0.0095, forward_selection 0.0098, learned_weights 0.0152, stacking 0.0154, threshold 0.0159, top_k 0.0097 | – | – |
| 3 | – | – | 0.2761 | – | backward_elimination 0.0128, best_party 0.0035, cost_aware 0.0034, diversity_selection 0.0098, dynamic_selection 0.0159, equal_weights 0.0158, exhaustive_selection 0.0130, forward_selection 0.0098, learned_weights 0.0160, stacking 0.0163, threshold 0.0153, top_k 0.0160 | – | – |
| 4 | – | – | 0.2739 | – | backward_elimination 0.0098, best_party 0.0032, cost_aware 0.0034, diversity_selection 0.0097, dynamic_selection 0.0158, equal_weights 0.0158, exhaustive_selection 0.0096, forward_selection 0.0034, learned_weights 0.0164, stacking 0.0160, threshold 0.0160, top_k 0.0166 | – | – |
| 5 | – | – | 0.0554 | 0.0031 | – | – | – |
| 6 | – | – | 0.0545 | 0.0033 | – | – | – |
| 7 | – | – | 0.0077 | 0.0035 | – | – | – |
| 8 | – | – | 0.0552 | 0.0035 | – | – | – |
| 9 | – | – | 0.0076 | 0.0034 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
