# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95353 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82860 | 0.84211 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 5 | paired | -0.01024 | -0.00877 |
| 3 | best_party | 5 | paired | -0.02779 | -0.02632 |
| 3 | cost_aware | 5 | paired | -0.02779 | -0.02632 |
| 3 | diversity_selection | 5 | paired | -0.01024 | -0.00877 |
| 3 | dynamic_selection | 5 | paired | -0.00965 | -0.00877 |
| 3 | equal_weights | 5 | paired | -0.00965 | -0.00877 |
| 3 | exhaustive_selection | 5 | paired | -0.01024 | -0.00877 |
| 3 | forward_selection | 5 | paired | -0.02779 | -0.02632 |
| 3 | learned_weights | 5 | paired | -0.02779 | -0.02632 |
| 3 | stacking | 5 | paired | +0.00043 | +0.00000 |
| 3 | threshold | 5 | paired | -0.00965 | -0.00877 |
| 3 | top_k | 5 | paired | -0.01876 | -0.01754 |
| 4 | – | 1 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 1 | paired | -0.01862 | -0.01754 |
| 6 | cost_aware | 1 | paired | -0.01862 | -0.01754 |
| 6 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 1 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 1 | paired | -0.00936 | -0.00877 |
| 7 | – | 2 | paired | -0.01799 | -0.01754 |
| 8 | backward_elimination | 2 | paired | -0.00137 | +0.00000 |
| 8 | best_party | 2 | paired | -0.01799 | -0.01754 |
| 8 | cost_aware | 2 | paired | -0.01799 | -0.01754 |
| 8 | diversity_selection | 2 | paired | -0.01799 | -0.01754 |
| 8 | dynamic_selection | 2 | paired | -0.00974 | -0.00877 |
| 8 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 2 | paired | -0.01799 | -0.01754 |
| 8 | forward_selection | 2 | paired | -0.01799 | -0.01754 |
| 8 | learned_weights | 2 | paired | -0.01799 | -0.01754 |
| 8 | stacking | 2 | paired | -0.00974 | -0.00877 |
| 8 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 2 | paired | -0.01799 | -0.01754 |
| 9 | – | 5 | paired | -0.12451 | -0.11404 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00311 | -0.00292 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02146 | -0.02047 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02146 | -0.02047 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01537 | -0.01462 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00941 | -0.00877 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00387 | -0.00292 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04750 | -0.04386 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00941 | -0.00877 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0553 | 0.0032 | – | – | – |
| 2 | – | – | 0.0548 | 0.0033 | – | – | – |
| 3 | – | – | 0.2800 | – | backward_elimination 0.0103, best_party 0.0035, cost_aware 0.0033, diversity_selection 0.0129, dynamic_selection 0.0162, equal_weights 0.0159, exhaustive_selection 0.0097, forward_selection 0.0034, learned_weights 0.0162, stacking 0.0162, threshold 0.0142, top_k 0.0097 | – | – |
| 4 | – | – | 0.0071 | 0.0033 | – | – | – |
| 5 | – | – | 0.0517 | 0.0030 | – | – | – |
| 6 | – | – | 0.2775 | – | backward_elimination 0.0069, best_party 0.0037, cost_aware 0.0035, diversity_selection 0.0066, dynamic_selection 0.0163, equal_weights 0.0162, exhaustive_selection 0.0071, forward_selection 0.0063, learned_weights 0.0164, stacking 0.0161, threshold 0.0127, top_k 0.0097 | – | – |
| 7 | – | – | 0.0073 | 0.0034 | – | – | – |
| 8 | – | – | 0.2777 | – | backward_elimination 0.0067, best_party 0.0032, cost_aware 0.0034, diversity_selection 0.0036, dynamic_selection 0.0162, equal_weights 0.0161, exhaustive_selection 0.0033, forward_selection 0.0035, learned_weights 0.0161, stacking 0.0154, threshold 0.0162, top_k 0.0034 | – | – |
| 9 | – | – | 0.0082 | 0.0036 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
