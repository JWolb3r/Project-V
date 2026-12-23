# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 7 | paired | -0.02870 | -0.02632 |
| 3 | best_party | 7 | paired | -0.02870 | -0.02632 |
| 3 | cost_aware | 7 | paired | -0.02870 | -0.02632 |
| 3 | diversity_selection | 7 | paired | -0.01017 | -0.00877 |
| 3 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 3 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 7 | paired | -0.02870 | -0.02632 |
| 3 | forward_selection | 7 | paired | -0.02870 | -0.02632 |
| 3 | learned_weights | 7 | paired | -0.01857 | -0.01754 |
| 3 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 7 | paired | -0.02870 | -0.02632 |
| 4 | backward_elimination | 1 | paired | +0.00991 | +0.00877 |
| 4 | best_party | 1 | paired | +0.00055 | +0.00000 |
| 4 | cost_aware | 1 | paired | +0.00055 | +0.00000 |
| 4 | diversity_selection | 1 | paired | +0.00991 | +0.00877 |
| 4 | dynamic_selection | 1 | paired | +0.02957 | +0.02632 |
| 4 | equal_weights | 1 | paired | +0.00991 | +0.00877 |
| 4 | exhaustive_selection | 1 | paired | +0.00055 | +0.00000 |
| 4 | forward_selection | 1 | paired | +0.00055 | +0.00000 |
| 4 | learned_weights | 1 | paired | +0.01970 | +0.01754 |
| 4 | stacking | 1 | paired | +0.02938 | +0.02632 |
| 4 | threshold | 1 | paired | +0.00991 | +0.00877 |
| 4 | top_k | 1 | paired | +0.00055 | +0.00000 |
| 5 | – | 2 | paired | -0.01968 | -0.01754 |
| 6 | – | 1 | paired | +0.00055 | +0.00000 |
| 8 | backward_elimination | 2 | paired | -0.01904 | -0.01754 |
| 8 | best_party | 2 | paired | -0.02822 | -0.02632 |
| 8 | cost_aware | 2 | paired | -0.01904 | -0.01754 |
| 8 | diversity_selection | 2 | paired | -0.01904 | -0.01754 |
| 8 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 2 | paired | -0.00978 | -0.00877 |
| 8 | exhaustive_selection | 2 | paired | -0.01904 | -0.01754 |
| 8 | forward_selection | 2 | paired | -0.01904 | -0.01754 |
| 8 | learned_weights | 2 | paired | -0.00927 | -0.00877 |
| 8 | stacking | 2 | paired | -0.00927 | -0.00877 |
| 8 | threshold | 2 | paired | -0.00978 | -0.00877 |
| 8 | top_k | 2 | paired | -0.01904 | -0.01754 |
| 9 | – | 7 | paired | -0.02679 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00271 | -0.00292 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00670 | +0.00585 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01261 | -0.01170 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00644 | -0.00585 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00986 | +0.00877 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01531 | -0.01462 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01879 | -0.01754 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0040 | 0.0034 | – | – | – |
| 2 | – | – | 0.0073 | 0.0121 | – | – | – |
| 3 | – | – | 0.0861 | – | backward_elimination 0.0048, best_party 0.0040, cost_aware 0.0050, diversity_selection 0.0069, dynamic_selection 0.0099, equal_weights 0.0105, exhaustive_selection 0.0042, forward_selection 0.0071, learned_weights 0.0106, stacking 0.0118, threshold 0.0110, top_k 0.0058 | 20480 | – |
| 4 | – | – | 0.0771 | – | backward_elimination 0.0165, best_party 0.0058, cost_aware 0.0066, diversity_selection 0.0152, dynamic_selection 0.0150, equal_weights 0.0129, exhaustive_selection 0.0045, forward_selection 0.0056, learned_weights 0.0173, stacking 0.0157, threshold 0.0112, top_k 0.0045 | 20480 | – |
| 5 | – | – | 0.0198 | 0.0055 | – | 24576 | – |
| 6 | – | – | 0.0125 | 0.0056 | – | 16384 | – |
| 7 | – | – | 0.0047 | 0.0033 | – | – | – |
| 8 | – | – | 0.0606 | – | backward_elimination 0.0077, best_party 0.0047, cost_aware 0.0104, diversity_selection 0.0108, dynamic_selection 0.0157, equal_weights 0.0144, exhaustive_selection 0.0109, forward_selection 0.0102, learned_weights 0.0146, stacking 0.0157, threshold 0.0115, top_k 0.0077 | 368640 | – |
| 9 | – | – | 0.0134 | 0.0058 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
