# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01904 | -0.01754 |
| 1 | best_party | 3 | paired | -0.02822 | -0.02632 |
| 1 | cost_aware | 3 | paired | -0.01904 | -0.01754 |
| 1 | diversity_selection | 3 | paired | -0.01904 | -0.01754 |
| 1 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 3 | paired | -0.00978 | -0.00877 |
| 1 | exhaustive_selection | 3 | paired | -0.01904 | -0.01754 |
| 1 | forward_selection | 3 | paired | -0.01904 | -0.01754 |
| 1 | learned_weights | 3 | paired | -0.00927 | -0.00877 |
| 1 | stacking | 3 | paired | -0.00927 | -0.00877 |
| 1 | threshold | 3 | paired | -0.00978 | -0.00877 |
| 1 | top_k | 3 | paired | -0.01904 | -0.01754 |
| 4 | backward_elimination | 2 | paired | +0.00991 | +0.00877 |
| 4 | best_party | 2 | paired | +0.00055 | +0.00000 |
| 4 | cost_aware | 2 | paired | +0.00055 | +0.00000 |
| 4 | diversity_selection | 2 | paired | +0.00991 | +0.00877 |
| 4 | dynamic_selection | 2 | paired | +0.02957 | +0.02632 |
| 4 | equal_weights | 2 | paired | +0.00991 | +0.00877 |
| 4 | exhaustive_selection | 2 | paired | +0.00055 | +0.00000 |
| 4 | forward_selection | 2 | paired | +0.00055 | +0.00000 |
| 4 | learned_weights | 2 | paired | +0.01970 | +0.01754 |
| 4 | stacking | 2 | paired | +0.02938 | +0.02632 |
| 4 | threshold | 2 | paired | +0.00991 | +0.00877 |
| 4 | top_k | 2 | paired | +0.00055 | +0.00000 |
| 5 | – | 8 | paired | -0.02679 | -0.02632 |
| 6 | backward_elimination | 8 | paired | -0.02870 | -0.02632 |
| 6 | best_party | 8 | paired | -0.02870 | -0.02632 |
| 6 | cost_aware | 8 | paired | -0.02870 | -0.02632 |
| 6 | diversity_selection | 8 | paired | -0.01017 | -0.00877 |
| 6 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 8 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 8 | paired | -0.02870 | -0.02632 |
| 6 | forward_selection | 8 | paired | -0.02870 | -0.02632 |
| 6 | learned_weights | 8 | paired | -0.01857 | -0.01754 |
| 6 | stacking | 8 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 8 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 8 | paired | -0.02870 | -0.02632 |
| 7 | – | 3 | paired | -0.01968 | -0.01754 |
| 9 | – | 2 | paired | +0.00055 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00271 | -0.00292 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01879 | -0.01754 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00644 | -0.00585 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01261 | -0.01170 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00986 | +0.00877 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01573 | -0.01462 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01531 | -0.01462 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00670 | +0.00585 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0531 | – | backward_elimination 0.0079, best_party 0.0040, cost_aware 0.0068, diversity_selection 0.0070, dynamic_selection 0.0176, equal_weights 0.0324, exhaustive_selection 0.0104, forward_selection 0.0092, learned_weights 0.0147, stacking 0.0139, threshold 0.0138, top_k 0.0094 | 372736 | – |
| 2 | – | – | 0.0030 | 0.0045 | – | – | – |
| 3 | – | – | 0.0073 | 0.0122 | – | – | – |
| 4 | – | – | 0.0752 | – | backward_elimination 0.0131, best_party 0.0039, cost_aware 0.0044, diversity_selection 0.0102, dynamic_selection 0.0104, equal_weights 0.0098, exhaustive_selection 0.0039, forward_selection 0.0042, learned_weights 0.0098, stacking 0.0102, threshold 0.0273, top_k 0.0043 | 20480 | – |
| 5 | – | – | 0.0124 | 0.0052 | – | 16384 | – |
| 6 | – | – | 0.0764 | – | backward_elimination 0.0043, best_party 0.0044, cost_aware 0.0040, diversity_selection 0.0072, dynamic_selection 0.0112, equal_weights 0.0157, exhaustive_selection 0.0078, forward_selection 0.0062, learned_weights 0.0129, stacking 0.0152, threshold 0.0106, top_k 0.0042 | 20480 | – |
| 7 | – | – | 0.0105 | 0.0064 | – | 28672 | – |
| 8 | – | – | 0.0043 | 0.0021 | – | – | – |
| 9 | – | – | 0.0120 | 0.0064 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
