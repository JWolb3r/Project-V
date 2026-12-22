# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.01024 | -0.00877 |
| 1 | best_party | 8 | paired | -0.01876 | -0.01754 |
| 1 | cost_aware | 8 | paired | -0.01024 | -0.00877 |
| 1 | diversity_selection | 8 | paired | -0.01024 | -0.00877 |
| 1 | dynamic_selection | 8 | paired | -0.00965 | -0.00877 |
| 1 | equal_weights | 8 | paired | -0.00965 | -0.00877 |
| 1 | exhaustive_selection | 8 | paired | -0.01024 | -0.00877 |
| 1 | forward_selection | 8 | paired | -0.01024 | -0.00877 |
| 1 | learned_weights | 8 | paired | -0.01876 | -0.01754 |
| 1 | stacking | 8 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 8 | paired | -0.00965 | -0.00877 |
| 1 | top_k | 8 | paired | -0.00965 | -0.00877 |
| 3 | – | 6 | paired | -0.02957 | -0.02632 |
| 4 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 4 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 2 | paired | -0.00936 | -0.00877 |
| 5 | best_party | 2 | paired | -0.00936 | -0.00877 |
| 5 | cost_aware | 2 | paired | -0.00936 | -0.00877 |
| 5 | diversity_selection | 2 | paired | -0.00936 | -0.00877 |
| 5 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 2 | paired | -0.00936 | -0.00877 |
| 5 | forward_selection | 2 | paired | -0.00936 | -0.00877 |
| 5 | learned_weights | 2 | paired | -0.00936 | -0.00877 |
| 5 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 5 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 2 | paired | -0.00936 | -0.00877 |
| 7 | – | 8 | paired | -0.02850 | -0.02632 |
| 9 | – | 2 | paired | -0.00936 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00937 | -0.00877 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02248 | -0.02047 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00937 | -0.00877 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00634 | -0.00585 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1801 | – | backward_elimination 0.0074, best_party 0.0035, cost_aware 0.0067, diversity_selection 0.0066, dynamic_selection 0.0100, equal_weights 0.0097, exhaustive_selection 0.0065, forward_selection 0.0065, learned_weights 0.0095, stacking 0.0095, threshold 0.0097, top_k 0.0095 | – | – |
| 2 | – | – | 0.0572 | 0.0038 | – | – | – |
| 3 | – | – | 0.0076 | 0.0035 | – | – | – |
| 4 | – | – | 0.1908 | – | backward_elimination 0.0065, best_party 0.0039, cost_aware 0.0036, diversity_selection 0.0075, dynamic_selection 0.0109, equal_weights 0.0096, exhaustive_selection 0.0066, forward_selection 0.0070, learned_weights 0.0098, stacking 0.0094, threshold 0.0103, top_k 0.0091 | – | – |
| 5 | – | – | 0.1828 | – | backward_elimination 0.0032, best_party 0.0033, cost_aware 0.0032, diversity_selection 0.0031, dynamic_selection 0.0095, equal_weights 0.0100, exhaustive_selection 0.0033, forward_selection 0.0031, learned_weights 0.0101, stacking 0.0107, threshold 0.0095, top_k 0.0033 | – | – |
| 6 | – | – | 0.0575 | 0.0036 | – | – | – |
| 7 | – | – | 0.0075 | 0.0036 | – | – | – |
| 8 | – | – | 0.0551 | 0.0031 | – | – | – |
| 9 | – | – | 0.0080 | 0.0038 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
