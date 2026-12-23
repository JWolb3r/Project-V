# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90821 | 0.91228 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90821 | 0.91228 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77792 | 0.78947 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92105 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 7 | paired | -0.00933 | -0.00877 |
| 4 | backward_elimination | 1 | paired | +0.01034 | +0.00877 |
| 4 | best_party | 1 | paired | -0.04336 | -0.04386 |
| 4 | cost_aware | 1 | paired | -0.04336 | -0.04386 |
| 4 | diversity_selection | 1 | paired | +0.01034 | +0.00877 |
| 4 | dynamic_selection | 1 | paired | +0.02001 | +0.01754 |
| 4 | equal_weights | 1 | paired | +0.02938 | +0.02632 |
| 4 | exhaustive_selection | 1 | paired | +0.01034 | +0.00877 |
| 4 | forward_selection | 1 | paired | +0.01034 | +0.00877 |
| 4 | learned_weights | 1 | paired | -0.01663 | -0.01754 |
| 4 | stacking | 1 | paired | -0.00759 | -0.00877 |
| 4 | threshold | 1 | paired | +0.01034 | +0.00877 |
| 4 | top_k | 1 | paired | +0.01034 | +0.00877 |
| 5 | – | 1 | paired | -0.00759 | -0.00877 |
| 6 | – | 2 | paired | -0.02037 | -0.01754 |
| 8 | backward_elimination | 2 | paired | -0.00042 | +0.00000 |
| 8 | best_party | 2 | paired | -0.18399 | -0.17544 |
| 8 | cost_aware | 2 | paired | -0.00042 | +0.00000 |
| 8 | diversity_selection | 2 | paired | -0.00042 | +0.00000 |
| 8 | dynamic_selection | 2 | paired | +0.00937 | +0.00877 |
| 8 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 8 | exhaustive_selection | 2 | paired | -0.00042 | +0.00000 |
| 8 | forward_selection | 2 | paired | -0.00042 | +0.00000 |
| 8 | learned_weights | 2 | paired | -0.01034 | -0.00877 |
| 8 | stacking | 2 | paired | +0.00937 | +0.00877 |
| 8 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 8 | top_k | 2 | paired | -0.00042 | +0.00000 |
| 9 | backward_elimination | 7 | paired | +0.01004 | +0.00877 |
| 9 | best_party | 7 | paired | -0.03676 | -0.03509 |
| 9 | cost_aware | 7 | paired | -0.03676 | -0.03509 |
| 9 | diversity_selection | 7 | paired | +0.01004 | +0.00877 |
| 9 | dynamic_selection | 7 | paired | -0.00933 | -0.00877 |
| 9 | equal_weights | 7 | paired | +0.01004 | +0.00877 |
| 9 | exhaustive_selection | 7 | paired | +0.01004 | +0.00877 |
| 9 | forward_selection | 7 | paired | +0.01004 | +0.00877 |
| 9 | learned_weights | 7 | paired | -0.03676 | -0.03509 |
| 9 | stacking | 7 | paired | -0.00933 | -0.00877 |
| 9 | threshold | 7 | paired | -0.02049 | -0.01754 |
| 9 | top_k | 7 | paired | +0.01004 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02685 | -0.02632 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00353 | -0.00292 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00252 | -0.00292 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02124 | -0.02047 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00668 | +0.00585 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08804 | -0.08480 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01300 | +0.01170 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01243 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0055 | 0.0046 | – | – | – |
| 2 | – | – | 0.0032 | 0.0063 | – | – | – |
| 3 | – | – | 0.0141 | 0.0046 | – | 20480 | – |
| 4 | – | – | 0.0821 | – | backward_elimination 0.0106, best_party 0.0057, cost_aware 0.0104, diversity_selection 0.0110, dynamic_selection 0.0146, equal_weights 0.0157, exhaustive_selection 0.0116, forward_selection 0.0286, learned_weights 0.0184, stacking 0.0169, threshold 0.0146, top_k 0.0100 | 20480 | – |
| 5 | – | – | 0.0095 | 0.0062 | – | 16384 | – |
| 6 | – | – | 0.0143 | 0.0083 | – | 28672 | – |
| 7 | – | – | 0.0025 | 0.0046 | – | – | – |
| 8 | – | – | 0.1215 | – | backward_elimination 0.0158, best_party 0.0056, cost_aware 0.0139, diversity_selection 0.0138, dynamic_selection 0.0140, equal_weights 0.0134, exhaustive_selection 0.0130, forward_selection 0.0130, learned_weights 0.0137, stacking 0.0129, threshold 0.0143, top_k 0.0371 | 790528 | – |
| 9 | – | – | 0.0912 | – | backward_elimination 0.0143, best_party 0.0057, cost_aware 0.0060, diversity_selection 0.0143, dynamic_selection 0.0152, equal_weights 0.0184, exhaustive_selection 0.0140, forward_selection 0.0182, learned_weights 0.0172, stacking 0.0171, threshold 0.0072, top_k 0.0103 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
