# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00936 | -0.00877 |
| 4 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 4 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 4 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 4 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 4 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 5 | – | 2 | paired | -0.00965 | -0.00877 |
| 7 | – | 6 | paired | -0.00974 | -0.00877 |
| 8 | backward_elimination | 6 | paired | -0.00903 | -0.00877 |
| 8 | best_party | 6 | paired | -0.00974 | -0.00877 |
| 8 | cost_aware | 6 | paired | -0.00974 | -0.00877 |
| 8 | diversity_selection | 6 | paired | -0.00903 | -0.00877 |
| 8 | dynamic_selection | 6 | paired | -0.00903 | -0.00877 |
| 8 | equal_weights | 6 | paired | -0.00903 | -0.00877 |
| 8 | exhaustive_selection | 6 | paired | -0.00903 | -0.00877 |
| 8 | forward_selection | 6 | paired | -0.00903 | -0.00877 |
| 8 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 6 | paired | -0.00903 | -0.00877 |
| 8 | top_k | 6 | paired | -0.00903 | -0.00877 |
| 9 | backward_elimination | 2 | paired | -0.00965 | -0.00877 |
| 9 | best_party | 2 | paired | -0.00965 | -0.00877 |
| 9 | cost_aware | 2 | paired | -0.00965 | -0.00877 |
| 9 | diversity_selection | 2 | paired | -0.00047 | +0.00000 |
| 9 | dynamic_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | equal_weights | 2 | paired | -0.00047 | +0.00000 |
| 9 | exhaustive_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | forward_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | learned_weights | 2 | paired | -0.00965 | -0.00877 |
| 9 | stacking | 2 | paired | -0.00912 | -0.00877 |
| 9 | threshold | 2 | paired | -0.00047 | +0.00000 |
| 9 | top_k | 2 | paired | -0.00965 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00959 | -0.00877 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00317 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0287 | 0.0085 | – | 20480 | – |
| 2 | – | – | 0.2166 | 0.0077 | – | – | – |
| 3 | – | – | 0.1713 | 0.0140 | – | – | – |
| 4 | – | – | 0.5368 | – | backward_elimination 0.0102, best_party 0.0090, cost_aware 0.0094, diversity_selection 0.0089, dynamic_selection 0.0191, equal_weights 0.0188, exhaustive_selection 0.0116, forward_selection 0.0084, learned_weights 0.0193, stacking 0.0166, threshold 0.0201, top_k 0.0095 | 266240 | – |
| 5 | – | – | 0.0385 | 0.0130 | – | 16384 | – |
| 6 | – | – | 0.1831 | 0.0108 | – | – | – |
| 7 | – | – | 0.0503 | 0.0127 | – | 16384 | – |
| 8 | – | – | 0.4950 | – | backward_elimination 0.0200, best_party 0.0105, cost_aware 0.0118, diversity_selection 0.0188, dynamic_selection 0.0167, equal_weights 0.0152, exhaustive_selection 0.0162, forward_selection 0.0162, learned_weights 0.0147, stacking 0.0158, threshold 0.0191, top_k 0.0166 | 20480 | – |
| 9 | – | – | 0.4461 | – | backward_elimination 0.0076, best_party 0.0105, cost_aware 0.0082, diversity_selection 0.0163, dynamic_selection 0.0149, equal_weights 0.0130, exhaustive_selection 0.0074, forward_selection 0.0069, learned_weights 0.0148, stacking 0.0152, threshold 0.0161, top_k 0.0070 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
