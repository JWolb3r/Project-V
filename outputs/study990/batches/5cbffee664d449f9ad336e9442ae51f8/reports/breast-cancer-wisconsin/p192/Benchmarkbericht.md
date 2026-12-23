# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87410 | 0.88596 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.00978 | -0.00877 |
| 4 | backward_elimination | 1 | paired | +0.02001 | +0.01754 |
| 4 | best_party | 1 | paired | +0.02001 | +0.01754 |
| 4 | cost_aware | 1 | paired | +0.02001 | +0.01754 |
| 4 | diversity_selection | 1 | paired | +0.02001 | +0.01754 |
| 4 | dynamic_selection | 1 | paired | +0.01970 | +0.01754 |
| 4 | equal_weights | 1 | paired | +0.00991 | +0.00877 |
| 4 | exhaustive_selection | 1 | paired | +0.02001 | +0.01754 |
| 4 | forward_selection | 1 | paired | +0.02001 | +0.01754 |
| 4 | learned_weights | 1 | paired | +0.02001 | +0.01754 |
| 4 | stacking | 1 | paired | +0.02957 | +0.02632 |
| 4 | threshold | 1 | paired | +0.00991 | +0.00877 |
| 4 | top_k | 1 | paired | +0.02001 | +0.01754 |
| 6 | – | 5 | paired | -0.06744 | -0.06140 |
| 7 | backward_elimination | 5 | paired | +0.00069 | +0.00000 |
| 7 | best_party | 5 | paired | -0.02771 | -0.02632 |
| 7 | cost_aware | 5 | paired | -0.02771 | -0.02632 |
| 7 | diversity_selection | 5 | paired | -0.02771 | -0.02632 |
| 7 | dynamic_selection | 5 | paired | +0.01004 | +0.00877 |
| 7 | equal_weights | 5 | paired | +0.00069 | +0.00000 |
| 7 | exhaustive_selection | 5 | paired | -0.02771 | -0.02632 |
| 7 | forward_selection | 5 | paired | -0.02771 | -0.02632 |
| 7 | learned_weights | 5 | paired | -0.02771 | -0.02632 |
| 7 | stacking | 5 | paired | +0.01004 | +0.00877 |
| 7 | threshold | 5 | paired | +0.00069 | +0.00000 |
| 7 | top_k | 5 | paired | -0.02771 | -0.02632 |
| 8 | – | 1 | paired | -0.02860 | -0.02632 |
| 9 | backward_elimination | 2 | paired | -0.02037 | -0.01754 |
| 9 | best_party | 2 | paired | -0.03809 | -0.03509 |
| 9 | cost_aware | 2 | paired | -0.03809 | -0.03509 |
| 9 | diversity_selection | 2 | paired | -0.00042 | +0.00000 |
| 9 | dynamic_selection | 2 | paired | -0.00042 | +0.00000 |
| 9 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 9 | exhaustive_selection | 2 | paired | -0.02037 | -0.01754 |
| 9 | forward_selection | 2 | paired | -0.03809 | -0.03509 |
| 9 | learned_weights | 2 | paired | +0.00937 | +0.00877 |
| 9 | stacking | 2 | paired | +0.00937 | +0.00877 |
| 9 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 9 | top_k | 2 | paired | -0.03809 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00936 | -0.00877 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00271 | -0.00292 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03528 | -0.03216 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00977 | +0.00877 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00056 | +0.00000 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01633 | +0.01462 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00011 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0039 | 0.0034 | – | – | – |
| 2 | – | – | 0.0033 | 0.0079 | – | – | – |
| 3 | – | – | 0.0095 | 0.0049 | – | 24576 | – |
| 4 | – | – | 0.1553 | – | backward_elimination 0.0064, best_party 0.0042, cost_aware 0.0054, diversity_selection 0.0059, dynamic_selection 0.0146, equal_weights 0.0148, exhaustive_selection 0.0042, forward_selection 0.0076, learned_weights 0.0098, stacking 0.0112, threshold 0.0115, top_k 0.0042 | 20480 | – |
| 5 | – | – | 0.0026 | 0.0025 | – | – | – |
| 6 | – | – | 0.0121 | 0.0054 | – | 16384 | – |
| 7 | – | – | 0.0681 | – | backward_elimination 0.0098, best_party 0.0039, cost_aware 0.0039, diversity_selection 0.0112, dynamic_selection 0.0147, equal_weights 0.0141, exhaustive_selection 0.0063, forward_selection 0.0052, learned_weights 0.0151, stacking 0.0143, threshold 0.0133, top_k 0.0052 | 20480 | – |
| 8 | – | – | 0.0081 | 0.0038 | – | 16384 | – |
| 9 | – | – | 0.0673 | – | backward_elimination 0.0094, best_party 0.0105, cost_aware 0.0057, diversity_selection 0.0140, dynamic_selection 0.0144, equal_weights 0.0142, exhaustive_selection 0.0090, forward_selection 0.0064, learned_weights 0.0108, stacking 0.0128, threshold 0.0104, top_k 0.0068 | 311296 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
