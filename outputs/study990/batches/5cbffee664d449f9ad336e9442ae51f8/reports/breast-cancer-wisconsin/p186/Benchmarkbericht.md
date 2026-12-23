# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92205 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.00978 | -0.00877 |
| 4 | – | 1 | paired | +0.00991 | +0.00877 |
| 5 | backward_elimination | 6 | paired | -0.02771 | -0.02632 |
| 5 | best_party | 6 | paired | -0.02771 | -0.02632 |
| 5 | cost_aware | 6 | paired | -0.02771 | -0.02632 |
| 5 | diversity_selection | 6 | paired | -0.02771 | -0.02632 |
| 5 | dynamic_selection | 6 | paired | -0.02771 | -0.02632 |
| 5 | equal_weights | 6 | paired | -0.02771 | -0.02632 |
| 5 | exhaustive_selection | 6 | paired | -0.02771 | -0.02632 |
| 5 | forward_selection | 6 | paired | -0.02771 | -0.02632 |
| 5 | learned_weights | 6 | paired | -0.02771 | -0.02632 |
| 5 | stacking | 6 | paired | -0.02771 | -0.02632 |
| 5 | threshold | 6 | paired | -0.02771 | -0.02632 |
| 5 | top_k | 6 | paired | -0.02771 | -0.02632 |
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
| 9 | backward_elimination | 1 | paired | +0.00991 | +0.00877 |
| 9 | best_party | 1 | paired | +0.00991 | +0.00877 |
| 9 | cost_aware | 1 | paired | +0.00991 | +0.00877 |
| 9 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | +0.01970 | +0.01754 |
| 9 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 1 | paired | +0.00991 | +0.00877 |
| 9 | forward_selection | 1 | paired | +0.00991 | +0.00877 |
| 9 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 1 | paired | +0.01970 | +0.01754 |
| 9 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 1 | paired | +0.00991 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00611 | -0.00585 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00045 | +0.00000 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00645 | -0.00585 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00045 | +0.00000 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01558 | -0.01462 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00611 | -0.00585 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01558 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0037 | 0.0037 | – | – | – |
| 2 | – | – | 0.0043 | 0.0058 | – | – | – |
| 3 | – | – | 0.0121 | 0.0062 | – | 24576 | – |
| 4 | – | – | 0.0119 | 0.0058 | – | 16384 | – |
| 5 | – | – | 0.0491 | – | backward_elimination 0.0050, best_party 0.0058, cost_aware 0.0046, diversity_selection 0.0042, dynamic_selection 0.0122, equal_weights 0.0077, exhaustive_selection 0.0049, forward_selection 0.0042, learned_weights 0.0082, stacking 0.0172, threshold 0.0101, top_k 0.0074 | 20480 | – |
| 6 | – | – | 0.0032 | 0.0034 | – | – | – |
| 7 | – | – | 0.0565 | – | backward_elimination 0.0061, best_party 0.0060, cost_aware 0.0060, diversity_selection 0.0073, dynamic_selection 0.0098, equal_weights 0.0104, exhaustive_selection 0.0057, forward_selection 0.0060, learned_weights 0.0125, stacking 0.0128, threshold 0.0288, top_k 0.0045 | 471040 | – |
| 8 | – | – | 0.0110 | 0.0042 | – | 16384 | – |
| 9 | – | – | 0.0577 | – | backward_elimination 0.0048, best_party 0.0049, cost_aware 0.0056, diversity_selection 0.0125, dynamic_selection 0.0113, equal_weights 0.0113, exhaustive_selection 0.0063, forward_selection 0.0063, learned_weights 0.0104, stacking 0.0073, threshold 0.0115, top_k 0.0062 | 118784 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
