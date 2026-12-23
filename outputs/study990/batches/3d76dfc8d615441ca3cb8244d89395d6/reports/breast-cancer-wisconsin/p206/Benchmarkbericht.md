# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.01004 | +0.00877 |
| 1 | best_party | 8 | paired | -0.01772 | -0.01754 |
| 1 | cost_aware | 8 | paired | -0.01772 | -0.01754 |
| 1 | diversity_selection | 8 | paired | +0.00069 | +0.00000 |
| 1 | dynamic_selection | 8 | paired | +0.01004 | +0.00877 |
| 1 | equal_weights | 8 | paired | +0.01004 | +0.00877 |
| 1 | exhaustive_selection | 8 | paired | +0.01004 | +0.00877 |
| 1 | forward_selection | 8 | paired | +0.01004 | +0.00877 |
| 1 | learned_weights | 8 | paired | -0.00933 | -0.00877 |
| 1 | stacking | 8 | paired | +0.01004 | +0.00877 |
| 1 | threshold | 8 | paired | +0.01004 | +0.00877 |
| 1 | top_k | 8 | paired | +0.01004 | +0.00877 |
| 4 | – | 2 | paired | -0.04786 | -0.04386 |
| 5 | backward_elimination | 2 | paired | -0.02021 | -0.01754 |
| 5 | best_party | 2 | paired | -0.05380 | -0.05263 |
| 5 | cost_aware | 2 | paired | -0.05380 | -0.05263 |
| 5 | diversity_selection | 2 | paired | +0.00055 | +0.00000 |
| 5 | dynamic_selection | 2 | paired | -0.00871 | -0.00877 |
| 5 | equal_weights | 2 | paired | +0.00055 | +0.00000 |
| 5 | exhaustive_selection | 2 | paired | -0.02021 | -0.01754 |
| 5 | forward_selection | 2 | paired | +0.00106 | +0.00000 |
| 5 | learned_weights | 2 | paired | +0.00055 | +0.00000 |
| 5 | stacking | 2 | paired | -0.01723 | -0.01754 |
| 5 | threshold | 2 | paired | +0.00055 | +0.00000 |
| 5 | top_k | 2 | paired | +0.00055 | +0.00000 |
| 6 | – | 3 | paired | -0.01968 | -0.01754 |
| 7 | – | 8 | paired | -0.01772 | -0.01754 |
| 9 | backward_elimination | 3 | paired | -0.01968 | -0.01754 |
| 9 | best_party | 3 | paired | -0.03809 | -0.03509 |
| 9 | cost_aware | 3 | paired | -0.03809 | -0.03509 |
| 9 | diversity_selection | 3 | paired | -0.03809 | -0.03509 |
| 9 | dynamic_selection | 3 | paired | -0.00042 | +0.00000 |
| 9 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | -0.01034 | -0.00877 |
| 9 | forward_selection | 3 | paired | -0.03809 | -0.03509 |
| 9 | learned_weights | 3 | paired | -0.02893 | -0.02632 |
| 9 | stacking | 3 | paired | -0.00042 | +0.00000 |
| 9 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 9 | top_k | 3 | paired | -0.03809 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03654 | -0.03509 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00030 | +0.00000 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02842 | -0.02632 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00917 | -0.00877 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00900 | -0.00877 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03654 | -0.03509 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00254 | -0.00292 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00684 | -0.00585 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01257 | -0.01170 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00995 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1235 | – | backward_elimination 0.0069, best_party 0.0034, cost_aware 0.0039, diversity_selection 0.0283, dynamic_selection 0.0214, equal_weights 0.0167, exhaustive_selection 0.0068, forward_selection 0.0066, learned_weights 0.0140, stacking 0.0147, threshold 0.0142, top_k 0.0113 | 20480 | – |
| 2 | – | – | 0.0031 | 0.0030 | – | – | – |
| 3 | – | – | 0.0039 | 0.0061 | – | – | – |
| 4 | – | – | 0.0105 | 0.0053 | – | 16384 | – |
| 5 | – | – | 0.1180 | – | backward_elimination 0.0248, best_party 0.0068, cost_aware 0.0055, diversity_selection 0.0116, dynamic_selection 0.0148, equal_weights 0.0154, exhaustive_selection 0.0109, forward_selection 0.0131, learned_weights 0.0205, stacking 0.0205, threshold 0.0153, top_k 0.0132 | 20480 | – |
| 6 | – | – | 0.0117 | 0.0054 | – | 28672 | – |
| 7 | – | – | 0.0110 | 0.0049 | – | 20480 | – |
| 8 | – | – | 0.0042 | 0.0040 | – | – | – |
| 9 | – | – | 0.1216 | – | backward_elimination 0.0086, best_party 0.0036, cost_aware 0.0035, diversity_selection 0.0038, dynamic_selection 0.0135, equal_weights 0.0130, exhaustive_selection 0.0146, forward_selection 0.0037, learned_weights 0.0152, stacking 0.0148, threshold 0.0133, top_k 0.0035 | 368640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
