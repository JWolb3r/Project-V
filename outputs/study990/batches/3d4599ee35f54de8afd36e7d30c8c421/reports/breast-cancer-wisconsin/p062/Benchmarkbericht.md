# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00000 | +0.00000 |
| 3 | – | 6 | paired | -0.00903 | -0.00877 |
| 5 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 5 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 5 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 5 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | learned_weights | 4 | paired | -0.00936 | -0.00877 |
| 5 | stacking | 4 | paired | +0.00000 | +0.00000 |
| 5 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 7 | – | 2 | paired | -0.00965 | -0.00877 |
| 8 | backward_elimination | 6 | paired | -0.00903 | -0.00877 |
| 8 | best_party | 6 | paired | -0.00903 | -0.00877 |
| 8 | cost_aware | 6 | paired | -0.00903 | -0.00877 |
| 8 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 6 | paired | -0.00903 | -0.00877 |
| 8 | forward_selection | 6 | paired | -0.00903 | -0.00877 |
| 8 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 6 | paired | -0.00903 | -0.00877 |
| 9 | backward_elimination | 2 | paired | -0.00965 | -0.00877 |
| 9 | best_party | 2 | paired | -0.00965 | -0.00877 |
| 9 | cost_aware | 2 | paired | -0.00965 | -0.00877 |
| 9 | diversity_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | dynamic_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | equal_weights | 2 | paired | -0.01941 | -0.01754 |
| 9 | exhaustive_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | forward_selection | 2 | paired | -0.00965 | -0.00877 |
| 9 | learned_weights | 2 | paired | -0.00965 | -0.00877 |
| 9 | stacking | 2 | paired | -0.00965 | -0.00877 |
| 9 | threshold | 2 | paired | -0.01941 | -0.01754 |
| 9 | top_k | 2 | paired | -0.00965 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00634 | -0.00585 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0511 | 0.0085 | – | 20480 | – |
| 2 | – | – | 0.1391 | 0.0079 | – | – | – |
| 3 | – | – | 0.0275 | 0.0085 | – | 16384 | – |
| 4 | – | – | 0.2010 | 0.0177 | – | – | – |
| 5 | – | – | 0.5041 | – | backward_elimination 0.0289, best_party 0.0194, cost_aware 0.0114, diversity_selection 0.0314, dynamic_selection 0.0265, equal_weights 0.0267, exhaustive_selection 0.0318, forward_selection 0.0299, learned_weights 0.0247, stacking 0.0304, threshold 0.0240, top_k 0.0277 | 221184 | – |
| 6 | – | – | 0.1440 | 0.0151 | – | – | – |
| 7 | – | – | 0.0262 | 0.0084 | – | 16384 | – |
| 8 | – | – | 0.4012 | – | backward_elimination 0.0096, best_party 0.0096, cost_aware 0.0146, diversity_selection 0.0326, dynamic_selection 0.0200, equal_weights 0.0302, exhaustive_selection 0.0211, forward_selection 0.0129, learned_weights 0.0652, stacking 0.0233, threshold 0.0287, top_k 0.0129 | 20480 | – |
| 9 | – | – | 0.4181 | – | backward_elimination 0.0150, best_party 0.0138, cost_aware 0.0130, diversity_selection 0.0097, dynamic_selection 0.0168, equal_weights 0.0206, exhaustive_selection 0.0092, forward_selection 0.0109, learned_weights 0.0258, stacking 0.0291, threshold 0.0278, top_k 0.0128 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
