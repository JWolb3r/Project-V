# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92205 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92205 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79701 | 0.82456 |
| 8 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83036 | 0.84211 |
| 9 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81124 | 0.83333 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.01949 | -0.01754 |
| 1 | best_party | 5 | paired | -0.03676 | -0.03509 |
| 1 | cost_aware | 5 | paired | -0.00933 | -0.00877 |
| 1 | diversity_selection | 5 | paired | -0.01949 | -0.01754 |
| 1 | dynamic_selection | 5 | paired | +0.02974 | +0.02632 |
| 1 | equal_weights | 5 | paired | +0.01004 | +0.00877 |
| 1 | exhaustive_selection | 5 | paired | -0.00933 | -0.00877 |
| 1 | forward_selection | 5 | paired | -0.00933 | -0.00877 |
| 1 | learned_weights | 5 | paired | -0.01772 | -0.01754 |
| 1 | stacking | 5 | paired | +0.02037 | +0.01754 |
| 1 | threshold | 5 | paired | -0.03676 | -0.03509 |
| 1 | top_k | 5 | paired | -0.00933 | -0.00877 |
| 4 | backward_elimination | 3 | paired | -0.00978 | -0.00877 |
| 4 | best_party | 3 | paired | +0.00937 | +0.00877 |
| 4 | cost_aware | 3 | paired | +0.00937 | +0.00877 |
| 4 | diversity_selection | 3 | paired | +0.00937 | +0.00877 |
| 4 | dynamic_selection | 3 | paired | -0.00042 | +0.00000 |
| 4 | equal_weights | 3 | paired | -0.00978 | -0.00877 |
| 4 | exhaustive_selection | 3 | paired | -0.02822 | -0.02632 |
| 4 | forward_selection | 3 | paired | +0.00937 | +0.00877 |
| 4 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 4 | stacking | 3 | paired | -0.00927 | -0.00877 |
| 4 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 4 | top_k | 3 | paired | -0.00978 | -0.00877 |
| 6 | backward_elimination | 2 | paired | -0.01860 | -0.01754 |
| 6 | best_party | 2 | paired | -0.02697 | -0.02632 |
| 6 | cost_aware | 2 | paired | -0.00935 | -0.00877 |
| 6 | diversity_selection | 2 | paired | +0.01034 | +0.00877 |
| 6 | dynamic_selection | 2 | paired | +0.00055 | +0.00000 |
| 6 | equal_weights | 2 | paired | +0.00106 | +0.00000 |
| 6 | exhaustive_selection | 2 | paired | -0.01860 | -0.01754 |
| 6 | forward_selection | 2 | paired | -0.01860 | -0.01754 |
| 6 | learned_weights | 2 | paired | -0.00812 | -0.00877 |
| 6 | stacking | 2 | paired | +0.01073 | +0.00877 |
| 6 | threshold | 2 | paired | -0.00935 | -0.00877 |
| 6 | top_k | 2 | paired | -0.01860 | -0.01754 |
| 7 | – | 5 | paired | -0.14453 | -0.12281 |
| 8 | – | 3 | paired | -0.13155 | -0.12281 |
| 9 | – | 2 | paired | -0.14033 | -0.12281 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00549 | -0.00585 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01872 | -0.01754 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01257 | -0.01170 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13881 | -0.12281 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01595 | -0.01462 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00996 | +0.00877 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00007 | +0.00000 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00728 | +0.00585 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01812 | -0.01754 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00619 | -0.00585 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01551 | -0.01462 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00310 | -0.00292 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00044 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1139 | – | backward_elimination 0.0094, best_party 0.0046, cost_aware 0.0077, diversity_selection 0.0095, dynamic_selection 0.0222, equal_weights 0.0210, exhaustive_selection 0.0089, forward_selection 0.0086, learned_weights 0.0192, stacking 0.0182, threshold 0.0114, top_k 0.0084 | 24576 | – |
| 2 | – | – | 0.0043 | 0.0038 | – | – | – |
| 3 | – | – | 0.0032 | 0.0067 | – | – | – |
| 4 | – | – | 0.1065 | – | backward_elimination 0.0139, best_party 0.0034, cost_aware 0.0058, diversity_selection 0.0057, dynamic_selection 0.0124, equal_weights 0.0123, exhaustive_selection 0.0080, forward_selection 0.0070, learned_weights 0.0150, stacking 0.0121, threshold 0.0078, top_k 0.0132 | 458752 | – |
| 5 | – | – | 0.0058 | 0.0069 | – | – | – |
| 6 | – | – | 0.1294 | – | backward_elimination 0.0079, best_party 0.0032, cost_aware 0.0094, diversity_selection 0.0079, dynamic_selection 0.0126, equal_weights 0.0250, exhaustive_selection 0.0123, forward_selection 0.0080, learned_weights 0.0126, stacking 0.0187, threshold 0.0056, top_k 0.0149 | 20480 | – |
| 7 | – | – | 0.0126 | 0.0060 | – | 20480 | – |
| 8 | – | – | 0.0112 | 0.0054 | – | 49152 | – |
| 9 | – | – | 0.0126 | 0.0048 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
