# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 7 | paired | -0.01772 | -0.01754 |
| 4 | backward_elimination | 2 | paired | -0.01968 | -0.01754 |
| 4 | best_party | 2 | paired | -0.03809 | -0.03509 |
| 4 | cost_aware | 2 | paired | -0.03809 | -0.03509 |
| 4 | diversity_selection | 2 | paired | -0.03809 | -0.03509 |
| 4 | dynamic_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 4 | exhaustive_selection | 2 | paired | -0.01034 | -0.00877 |
| 4 | forward_selection | 2 | paired | -0.03809 | -0.03509 |
| 4 | learned_weights | 2 | paired | -0.02893 | -0.02632 |
| 4 | stacking | 2 | paired | -0.00042 | +0.00000 |
| 4 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 4 | top_k | 2 | paired | -0.03809 | -0.03509 |
| 5 | backward_elimination | 1 | paired | -0.02021 | -0.01754 |
| 5 | best_party | 1 | paired | -0.05380 | -0.05263 |
| 5 | cost_aware | 1 | paired | -0.05380 | -0.05263 |
| 5 | diversity_selection | 1 | paired | +0.00055 | +0.00000 |
| 5 | dynamic_selection | 1 | paired | -0.00871 | -0.00877 |
| 5 | equal_weights | 1 | paired | +0.00055 | +0.00000 |
| 5 | exhaustive_selection | 1 | paired | -0.02021 | -0.01754 |
| 5 | forward_selection | 1 | paired | +0.00106 | +0.00000 |
| 5 | learned_weights | 1 | paired | +0.00055 | +0.00000 |
| 5 | stacking | 1 | paired | -0.01723 | -0.01754 |
| 5 | threshold | 1 | paired | +0.00055 | +0.00000 |
| 5 | top_k | 1 | paired | +0.00055 | +0.00000 |
| 6 | – | 1 | paired | -0.04786 | -0.04386 |
| 8 | – | 2 | paired | -0.01968 | -0.01754 |
| 9 | backward_elimination | 7 | paired | +0.01004 | +0.00877 |
| 9 | best_party | 7 | paired | -0.01772 | -0.01754 |
| 9 | cost_aware | 7 | paired | -0.01772 | -0.01754 |
| 9 | diversity_selection | 7 | paired | +0.00069 | +0.00000 |
| 9 | dynamic_selection | 7 | paired | +0.01004 | +0.00877 |
| 9 | equal_weights | 7 | paired | +0.01004 | +0.00877 |
| 9 | exhaustive_selection | 7 | paired | +0.01004 | +0.00877 |
| 9 | forward_selection | 7 | paired | +0.01004 | +0.00877 |
| 9 | learned_weights | 7 | paired | -0.00933 | -0.00877 |
| 9 | stacking | 7 | paired | +0.01004 | +0.00877 |
| 9 | threshold | 7 | paired | +0.01004 | +0.00877 |
| 9 | top_k | 7 | paired | +0.01004 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02842 | -0.02632 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01228 | -0.01170 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00917 | -0.00877 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03654 | -0.03509 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00254 | -0.00292 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03654 | -0.03509 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00030 | +0.00000 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00684 | -0.00585 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00900 | -0.00877 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00995 | -0.00877 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01257 | -0.01170 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0039 | 0.0041 | – | – | – |
| 2 | – | – | 0.0038 | 0.0062 | – | – | – |
| 3 | – | – | 0.0104 | 0.0057 | – | 20480 | – |
| 4 | – | – | 0.0939 | – | backward_elimination 0.0087, best_party 0.0034, cost_aware 0.0045, diversity_selection 0.0036, dynamic_selection 0.0528, equal_weights 0.0241, exhaustive_selection 0.0096, forward_selection 0.0041, learned_weights 0.0337, stacking 0.0251, threshold 0.0349, top_k 0.0056 | 376832 | – |
| 5 | – | – | 0.1297 | – | backward_elimination 0.0288, best_party 0.0051, cost_aware 0.0049, diversity_selection 0.0187, dynamic_selection 0.0208, equal_weights 0.0143, exhaustive_selection 0.0118, forward_selection 0.0097, learned_weights 0.0155, stacking 0.0150, threshold 0.0136, top_k 0.0117 | 20480 | – |
| 6 | – | – | 0.0126 | 0.0054 | – | 16384 | – |
| 7 | – | – | 0.0100 | 0.0096 | – | – | – |
| 8 | – | – | 0.0079 | 0.0032 | – | 24576 | – |
| 9 | – | – | 0.1152 | – | backward_elimination 0.0063, best_party 0.0045, cost_aware 0.0039, diversity_selection 0.0113, dynamic_selection 0.0138, equal_weights 0.0148, exhaustive_selection 0.0066, forward_selection 0.0062, learned_weights 0.0157, stacking 0.0138, threshold 0.0142, top_k 0.0077 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
