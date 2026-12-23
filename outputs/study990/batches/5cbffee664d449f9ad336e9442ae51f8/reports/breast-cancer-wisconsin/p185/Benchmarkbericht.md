# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92205 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 6 | paired | -0.02771 | -0.02632 |
| 3 | best_party | 6 | paired | -0.02771 | -0.02632 |
| 3 | cost_aware | 6 | paired | -0.02771 | -0.02632 |
| 3 | diversity_selection | 6 | paired | -0.02771 | -0.02632 |
| 3 | dynamic_selection | 6 | paired | -0.02771 | -0.02632 |
| 3 | equal_weights | 6 | paired | -0.02771 | -0.02632 |
| 3 | exhaustive_selection | 6 | paired | -0.02771 | -0.02632 |
| 3 | forward_selection | 6 | paired | -0.02771 | -0.02632 |
| 3 | learned_weights | 6 | paired | -0.02771 | -0.02632 |
| 3 | stacking | 6 | paired | -0.02771 | -0.02632 |
| 3 | threshold | 6 | paired | -0.02771 | -0.02632 |
| 3 | top_k | 6 | paired | -0.02771 | -0.02632 |
| 4 | – | 1 | paired | +0.00991 | +0.00877 |
| 5 | backward_elimination | 1 | paired | +0.00991 | +0.00877 |
| 5 | best_party | 1 | paired | +0.00991 | +0.00877 |
| 5 | cost_aware | 1 | paired | +0.00991 | +0.00877 |
| 5 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 1 | paired | +0.01970 | +0.01754 |
| 5 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 1 | paired | +0.00991 | +0.00877 |
| 5 | forward_selection | 1 | paired | +0.00991 | +0.00877 |
| 5 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 1 | paired | +0.01970 | +0.01754 |
| 5 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 1 | paired | +0.00991 | +0.00877 |
| 7 | backward_elimination | 2 | paired | -0.01904 | -0.01754 |
| 7 | best_party | 2 | paired | -0.01904 | -0.01754 |
| 7 | cost_aware | 2 | paired | -0.01904 | -0.01754 |
| 7 | diversity_selection | 2 | paired | -0.01904 | -0.01754 |
| 7 | dynamic_selection | 2 | paired | +0.00937 | +0.00877 |
| 7 | equal_weights | 2 | paired | +0.00937 | +0.00877 |
| 7 | exhaustive_selection | 2 | paired | -0.01904 | -0.01754 |
| 7 | forward_selection | 2 | paired | -0.01904 | -0.01754 |
| 7 | learned_weights | 2 | paired | -0.01904 | -0.01754 |
| 7 | stacking | 2 | paired | +0.00937 | +0.00877 |
| 7 | threshold | 2 | paired | +0.00937 | +0.00877 |
| 7 | top_k | 2 | paired | -0.01904 | -0.01754 |
| 8 | – | 6 | paired | -0.01949 | -0.01754 |
| 9 | – | 2 | paired | -0.00978 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01558 | -0.01462 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00611 | -0.00585 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00611 | -0.00585 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00045 | +0.00000 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01558 | -0.01462 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00045 | +0.00000 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00645 | -0.00585 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0032 | 0.0037 | – | – | – |
| 2 | – | – | 0.0034 | 0.0052 | – | – | – |
| 3 | – | – | 0.0660 | – | backward_elimination 0.0068, best_party 0.0052, cost_aware 0.0044, diversity_selection 0.0068, dynamic_selection 0.0080, equal_weights 0.0084, exhaustive_selection 0.0047, forward_selection 0.0044, learned_weights 0.0087, stacking 0.0079, threshold 0.0121, top_k 0.0044 | 20480 | – |
| 4 | – | – | 0.0120 | 0.0049 | – | 20480 | – |
| 5 | – | – | 0.0595 | – | backward_elimination 0.0046, best_party 0.0059, cost_aware 0.0048, diversity_selection 0.0115, dynamic_selection 0.0115, equal_weights 0.0418, exhaustive_selection 0.0066, forward_selection 0.0085, learned_weights 0.0104, stacking 0.0124, threshold 0.0204, top_k 0.0059 | 20480 | – |
| 6 | – | – | 0.0048 | 0.0036 | – | – | – |
| 7 | – | – | 0.0610 | – | backward_elimination 0.0063, best_party 0.0057, cost_aware 0.0059, diversity_selection 0.0059, dynamic_selection 0.0109, equal_weights 0.0105, exhaustive_selection 0.0067, forward_selection 0.0064, learned_weights 0.0091, stacking 0.0084, threshold 0.0076, top_k 0.0061 | 376832 | – |
| 8 | – | – | 0.0150 | 0.0062 | – | 16384 | – |
| 9 | – | – | 0.0141 | 0.0059 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
