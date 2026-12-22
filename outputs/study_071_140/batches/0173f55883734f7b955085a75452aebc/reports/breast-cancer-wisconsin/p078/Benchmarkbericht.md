# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.01960 | -0.01754 |
| 4 | – | 5 | paired | -0.01941 | -0.01754 |
| 6 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 5 | paired | +0.01876 | +0.01754 |
| 6 | dynamic_selection | 5 | paired | +0.00955 | +0.00877 |
| 6 | equal_weights | 5 | paired | +0.01876 | +0.01754 |
| 6 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 5 | paired | -0.00912 | -0.00877 |
| 6 | stacking | 5 | paired | +0.00955 | +0.00877 |
| 6 | threshold | 5 | paired | +0.01876 | +0.01754 |
| 6 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 1 | paired | -0.01862 | -0.01754 |
| 7 | cost_aware | 1 | paired | -0.01862 | -0.01754 |
| 7 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 1 | paired | -0.00936 | -0.00877 |
| 7 | stacking | 1 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 1 | paired | +0.00000 | +0.00000 |
| 8 | – | 1 | paired | -0.00936 | -0.00877 |
| 9 | backward_elimination | 3 | paired | +0.00910 | +0.00877 |
| 9 | best_party | 3 | paired | +0.01829 | +0.01754 |
| 9 | cost_aware | 3 | paired | +0.00910 | +0.00877 |
| 9 | diversity_selection | 3 | paired | +0.00910 | +0.00877 |
| 9 | dynamic_selection | 3 | paired | +0.00910 | +0.00877 |
| 9 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | +0.00910 | +0.00877 |
| 9 | forward_selection | 3 | paired | +0.00910 | +0.00877 |
| 9 | learned_weights | 3 | paired | +0.02756 | +0.02632 |
| 9 | stacking | 3 | paired | -0.00065 | +0.00000 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | +0.00910 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00625 | +0.00585 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00929 | +0.00877 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01612 | -0.01462 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00297 | +0.00292 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00622 | +0.00585 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00011 | -0.00000 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00625 | +0.00585 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00303 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0558 | 0.0032 | – | – | – |
| 2 | – | – | 0.0083 | 0.0050 | – | – | – |
| 3 | – | – | 0.0556 | 0.0031 | – | – | – |
| 4 | – | – | 0.0073 | 0.0035 | – | – | – |
| 5 | – | – | 0.0557 | 0.0031 | – | – | – |
| 6 | – | – | 0.1758 | – | backward_elimination 0.0039, best_party 0.0035, cost_aware 0.0033, diversity_selection 0.0096, dynamic_selection 0.0097, equal_weights 0.0096, exhaustive_selection 0.0033, forward_selection 0.0034, learned_weights 0.0097, stacking 0.0097, threshold 0.0095, top_k 0.0033 | – | – |
| 7 | – | – | 0.1751 | – | backward_elimination 0.0067, best_party 0.0033, cost_aware 0.0033, diversity_selection 0.0093, dynamic_selection 0.0094, equal_weights 0.0094, exhaustive_selection 0.0064, forward_selection 0.0064, learned_weights 0.0096, stacking 0.0094, threshold 0.0094, top_k 0.0065 | – | – |
| 8 | – | – | 0.0074 | 0.0033 | – | – | – |
| 9 | – | – | 0.1802 | – | backward_elimination 0.0065, best_party 0.0033, cost_aware 0.0069, diversity_selection 0.0071, dynamic_selection 0.0129, equal_weights 0.0100, exhaustive_selection 0.0070, forward_selection 0.0069, learned_weights 0.0098, stacking 0.0101, threshold 0.0095, top_k 0.0066 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
