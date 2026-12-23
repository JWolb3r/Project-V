# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 3 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84410 | 0.85965 |
| 4 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89215 | 0.90351 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98133 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01904 | +0.01754 |
| 1 | best_party | 5 | paired | +0.01904 | +0.01754 |
| 1 | cost_aware | 5 | paired | +0.01904 | +0.01754 |
| 1 | diversity_selection | 5 | paired | +0.01904 | +0.01754 |
| 1 | dynamic_selection | 5 | paired | +0.00937 | +0.00877 |
| 1 | equal_weights | 5 | paired | +0.00937 | +0.00877 |
| 1 | exhaustive_selection | 5 | paired | +0.01904 | +0.01754 |
| 1 | forward_selection | 5 | paired | +0.01904 | +0.01754 |
| 1 | learned_weights | 5 | paired | +0.01904 | +0.01754 |
| 1 | stacking | 5 | paired | +0.00937 | +0.00877 |
| 1 | threshold | 5 | paired | +0.00937 | +0.00877 |
| 1 | top_k | 5 | paired | +0.01904 | +0.01754 |
| 2 | – | 5 | paired | -0.06414 | -0.06140 |
| 3 | – | 4 | paired | -0.10747 | -0.09649 |
| 6 | backward_elimination | 7 | paired | +0.00069 | +0.00000 |
| 6 | best_party | 7 | paired | +0.00069 | +0.00000 |
| 6 | cost_aware | 7 | paired | +0.00069 | +0.00000 |
| 6 | diversity_selection | 7 | paired | +0.00069 | +0.00000 |
| 6 | dynamic_selection | 7 | paired | +0.00133 | +0.00000 |
| 6 | equal_weights | 7 | paired | -0.04939 | -0.04386 |
| 6 | exhaustive_selection | 7 | paired | +0.00069 | +0.00000 |
| 6 | forward_selection | 7 | paired | +0.00069 | +0.00000 |
| 6 | learned_weights | 7 | paired | +0.00069 | +0.00000 |
| 6 | stacking | 7 | paired | +0.01004 | +0.00877 |
| 6 | threshold | 7 | paired | +0.00069 | +0.00000 |
| 6 | top_k | 7 | paired | +0.00069 | +0.00000 |
| 8 | – | 7 | paired | +0.00069 | +0.00000 |
| 9 | backward_elimination | 4 | paired | +0.02029 | +0.01754 |
| 9 | best_party | 4 | paired | +0.02029 | +0.01754 |
| 9 | cost_aware | 4 | paired | +0.02029 | +0.01754 |
| 9 | diversity_selection | 4 | paired | +0.02029 | +0.01754 |
| 9 | dynamic_selection | 4 | paired | +0.02938 | +0.02632 |
| 9 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 4 | paired | +0.02029 | +0.01754 |
| 9 | forward_selection | 4 | paired | +0.02029 | +0.01754 |
| 9 | learned_weights | 4 | paired | +0.02029 | +0.01754 |
| 9 | stacking | 4 | paired | +0.02975 | +0.02632 |
| 9 | threshold | 4 | paired | +0.02029 | +0.01754 |
| 9 | top_k | 4 | paired | +0.02029 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01639 | +0.01462 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01012 | +0.00877 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01334 | -0.01170 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01336 | +0.01170 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05697 | -0.05263 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0870 | – | backward_elimination 0.0069, best_party 0.0060, cost_aware 0.0065, diversity_selection 0.0091, dynamic_selection 0.0106, equal_weights 0.0104, exhaustive_selection 0.0059, forward_selection 0.0055, learned_weights 0.0116, stacking 0.0103, threshold 0.0099, top_k 0.0056 | 376832 | – |
| 2 | – | – | 0.0126 | 0.0050 | – | 28672 | – |
| 3 | – | – | 0.0127 | 0.0056 | – | 16384 | – |
| 4 | – | – | 0.0048 | 0.0044 | – | – | – |
| 5 | – | – | 0.0029 | 0.0054 | – | – | – |
| 6 | – | – | 0.0567 | – | backward_elimination 0.0057, best_party 0.0055, cost_aware 0.0057, diversity_selection 0.0059, dynamic_selection 0.0106, equal_weights 0.0095, exhaustive_selection 0.0120, forward_selection 0.0052, learned_weights 0.0106, stacking 0.0098, threshold 0.0055, top_k 0.0071 | 20480 | – |
| 7 | – | – | 0.0048 | 0.0056 | – | – | – |
| 8 | – | – | 0.0114 | 0.0041 | – | 16384 | – |
| 9 | – | – | 0.0655 | – | backward_elimination 0.0056, best_party 0.0056, cost_aware 0.0054, diversity_selection 0.0058, dynamic_selection 0.0103, equal_weights 0.0102, exhaustive_selection 0.0043, forward_selection 0.0043, learned_weights 0.0085, stacking 0.0081, threshold 0.0049, top_k 0.0059 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
