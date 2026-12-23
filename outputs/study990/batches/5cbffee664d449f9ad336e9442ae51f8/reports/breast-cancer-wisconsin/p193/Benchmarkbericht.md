# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77792 | 0.78947 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92105 | 0.92982 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90821 | 0.91228 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90821 | 0.91228 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.02037 | -0.01754 |
| 4 | backward_elimination | 2 | paired | -0.00042 | +0.00000 |
| 4 | best_party | 2 | paired | -0.18399 | -0.17544 |
| 4 | cost_aware | 2 | paired | -0.00042 | +0.00000 |
| 4 | diversity_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | dynamic_selection | 2 | paired | +0.00937 | +0.00877 |
| 4 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 4 | exhaustive_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | forward_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | learned_weights | 2 | paired | -0.01034 | -0.00877 |
| 4 | stacking | 2 | paired | +0.00937 | +0.00877 |
| 4 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 4 | top_k | 2 | paired | -0.00042 | +0.00000 |
| 6 | backward_elimination | 5 | paired | +0.01004 | +0.00877 |
| 6 | best_party | 5 | paired | -0.03676 | -0.03509 |
| 6 | cost_aware | 5 | paired | -0.03676 | -0.03509 |
| 6 | diversity_selection | 5 | paired | +0.01004 | +0.00877 |
| 6 | dynamic_selection | 5 | paired | -0.00933 | -0.00877 |
| 6 | equal_weights | 5 | paired | +0.01004 | +0.00877 |
| 6 | exhaustive_selection | 5 | paired | +0.01004 | +0.00877 |
| 6 | forward_selection | 5 | paired | +0.01004 | +0.00877 |
| 6 | learned_weights | 5 | paired | -0.03676 | -0.03509 |
| 6 | stacking | 5 | paired | -0.00933 | -0.00877 |
| 6 | threshold | 5 | paired | -0.02049 | -0.01754 |
| 6 | top_k | 5 | paired | +0.01004 | +0.00877 |
| 7 | – | 5 | paired | -0.00933 | -0.00877 |
| 8 | – | 1 | paired | -0.00759 | -0.00877 |
| 9 | backward_elimination | 1 | paired | +0.01034 | +0.00877 |
| 9 | best_party | 1 | paired | -0.04336 | -0.04386 |
| 9 | cost_aware | 1 | paired | -0.04336 | -0.04386 |
| 9 | diversity_selection | 1 | paired | +0.01034 | +0.00877 |
| 9 | dynamic_selection | 1 | paired | +0.02001 | +0.01754 |
| 9 | equal_weights | 1 | paired | +0.02938 | +0.02632 |
| 9 | exhaustive_selection | 1 | paired | +0.01034 | +0.00877 |
| 9 | forward_selection | 1 | paired | +0.01034 | +0.00877 |
| 9 | learned_weights | 1 | paired | -0.01663 | -0.01754 |
| 9 | stacking | 1 | paired | -0.00759 | -0.00877 |
| 9 | threshold | 1 | paired | +0.01034 | +0.00877 |
| 9 | top_k | 1 | paired | +0.01034 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01300 | +0.01170 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02685 | -0.02632 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02124 | -0.02047 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08804 | -0.08480 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | -0.01170 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00252 | -0.00292 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00668 | +0.00585 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00353 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0052 | 0.0045 | – | – | – |
| 2 | – | – | 0.0031 | 0.0065 | – | – | – |
| 3 | – | – | 0.0106 | 0.0031 | – | 24576 | – |
| 4 | – | – | 0.0592 | – | backward_elimination 0.0112, best_party 0.0056, cost_aware 0.0331, diversity_selection 0.0143, dynamic_selection 0.0105, equal_weights 0.0122, exhaustive_selection 0.0158, forward_selection 0.0165, learned_weights 0.0173, stacking 0.0159, threshold 0.0163, top_k 0.0157 | 507904 | – |
| 5 | – | – | 0.0051 | 0.0048 | – | – | – |
| 6 | – | – | 0.1158 | – | backward_elimination 0.0207, best_party 0.0040, cost_aware 0.0075, diversity_selection 0.0142, dynamic_selection 0.0147, equal_weights 0.0133, exhaustive_selection 0.0185, forward_selection 0.0159, learned_weights 0.0151, stacking 0.0220, threshold 0.0163, top_k 0.0112 | 20480 | – |
| 7 | – | – | 0.0125 | 0.0056 | – | 24576 | – |
| 8 | – | – | 0.0127 | 0.0062 | – | 20480 | – |
| 9 | – | – | 0.0818 | – | backward_elimination 0.0071, best_party 0.0038, cost_aware 0.0065, diversity_selection 0.0190, dynamic_selection 0.0186, equal_weights 0.0144, exhaustive_selection 0.0123, forward_selection 0.0107, learned_weights 0.0147, stacking 0.0098, threshold 0.0072, top_k 0.0076 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
