# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84410 | 0.85965 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98133 | 0.98246 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89215 | 0.90351 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.10747 | -0.09649 |
| 3 | – | 6 | paired | +0.00069 | +0.00000 |
| 5 | backward_elimination | 2 | paired | +0.02029 | +0.01754 |
| 5 | best_party | 2 | paired | +0.02029 | +0.01754 |
| 5 | cost_aware | 2 | paired | +0.02029 | +0.01754 |
| 5 | diversity_selection | 2 | paired | +0.02029 | +0.01754 |
| 5 | dynamic_selection | 2 | paired | +0.02938 | +0.02632 |
| 5 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 2 | paired | +0.02029 | +0.01754 |
| 5 | forward_selection | 2 | paired | +0.02029 | +0.01754 |
| 5 | learned_weights | 2 | paired | +0.02029 | +0.01754 |
| 5 | stacking | 2 | paired | +0.02975 | +0.02632 |
| 5 | threshold | 2 | paired | +0.02029 | +0.01754 |
| 5 | top_k | 2 | paired | +0.02029 | +0.01754 |
| 7 | – | 4 | paired | -0.06414 | -0.06140 |
| 8 | backward_elimination | 4 | paired | +0.01904 | +0.01754 |
| 8 | best_party | 4 | paired | +0.01904 | +0.01754 |
| 8 | cost_aware | 4 | paired | +0.01904 | +0.01754 |
| 8 | diversity_selection | 4 | paired | +0.01904 | +0.01754 |
| 8 | dynamic_selection | 4 | paired | +0.00937 | +0.00877 |
| 8 | equal_weights | 4 | paired | +0.00937 | +0.00877 |
| 8 | exhaustive_selection | 4 | paired | +0.01904 | +0.01754 |
| 8 | forward_selection | 4 | paired | +0.01904 | +0.01754 |
| 8 | learned_weights | 4 | paired | +0.01904 | +0.01754 |
| 8 | stacking | 4 | paired | +0.00937 | +0.00877 |
| 8 | threshold | 4 | paired | +0.00937 | +0.00877 |
| 8 | top_k | 4 | paired | +0.01904 | +0.01754 |
| 9 | backward_elimination | 6 | paired | +0.00069 | +0.00000 |
| 9 | best_party | 6 | paired | +0.00069 | +0.00000 |
| 9 | cost_aware | 6 | paired | +0.00069 | +0.00000 |
| 9 | diversity_selection | 6 | paired | +0.00069 | +0.00000 |
| 9 | dynamic_selection | 6 | paired | +0.00133 | +0.00000 |
| 9 | equal_weights | 6 | paired | -0.04939 | -0.04386 |
| 9 | exhaustive_selection | 6 | paired | +0.00069 | +0.00000 |
| 9 | forward_selection | 6 | paired | +0.00069 | +0.00000 |
| 9 | learned_weights | 6 | paired | +0.00069 | +0.00000 |
| 9 | stacking | 6 | paired | +0.01004 | +0.00877 |
| 9 | threshold | 6 | paired | +0.00069 | +0.00000 |
| 9 | top_k | 6 | paired | +0.00069 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01334 | -0.01170 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01336 | +0.01170 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01012 | +0.00877 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01639 | +0.01462 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05697 | -0.05263 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01334 | +0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0132 | 0.0074 | – | 16384 | – |
| 2 | – | – | 0.0035 | 0.0032 | – | – | – |
| 3 | – | – | 0.0127 | 0.0051 | – | 16384 | – |
| 4 | – | – | 0.0034 | 0.0061 | – | – | – |
| 5 | – | – | 0.0485 | – | backward_elimination 0.0080, best_party 0.0082, cost_aware 0.0061, diversity_selection 0.0042, dynamic_selection 0.0148, equal_weights 0.0128, exhaustive_selection 0.0057, forward_selection 0.0069, learned_weights 0.0106, stacking 0.0102, threshold 0.0061, top_k 0.0054 | 20480 | – |
| 6 | – | – | 0.0039 | 0.0038 | – | – | – |
| 7 | – | – | 0.0124 | 0.0049 | – | 24576 | – |
| 8 | – | – | 0.0448 | – | backward_elimination 0.0078, best_party 0.0043, cost_aware 0.0043, diversity_selection 0.0057, dynamic_selection 0.0104, equal_weights 0.0121, exhaustive_selection 0.0060, forward_selection 0.0057, learned_weights 0.0336, stacking 0.0294, threshold 0.0104, top_k 0.0057 | 372736 | – |
| 9 | – | – | 0.0524 | – | backward_elimination 0.0058, best_party 0.0042, cost_aware 0.0045, diversity_selection 0.0040, dynamic_selection 0.0087, equal_weights 0.0074, exhaustive_selection 0.0040, forward_selection 0.0041, learned_weights 0.0113, stacking 0.0079, threshold 0.0062, top_k 0.0060 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
