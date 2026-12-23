# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79701 | 0.82456 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81124 | 0.83333 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83036 | 0.84211 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92205 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92205 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.14453 | -0.12281 |
| 4 | – | 2 | paired | -0.14033 | -0.12281 |
| 5 | – | 3 | paired | -0.13155 | -0.12281 |
| 7 | backward_elimination | 6 | paired | -0.01949 | -0.01754 |
| 7 | best_party | 6 | paired | -0.03676 | -0.03509 |
| 7 | cost_aware | 6 | paired | -0.00933 | -0.00877 |
| 7 | diversity_selection | 6 | paired | -0.01949 | -0.01754 |
| 7 | dynamic_selection | 6 | paired | +0.02974 | +0.02632 |
| 7 | equal_weights | 6 | paired | +0.01004 | +0.00877 |
| 7 | exhaustive_selection | 6 | paired | -0.00933 | -0.00877 |
| 7 | forward_selection | 6 | paired | -0.00933 | -0.00877 |
| 7 | learned_weights | 6 | paired | -0.01772 | -0.01754 |
| 7 | stacking | 6 | paired | +0.02037 | +0.01754 |
| 7 | threshold | 6 | paired | -0.03676 | -0.03509 |
| 7 | top_k | 6 | paired | -0.00933 | -0.00877 |
| 8 | backward_elimination | 3 | paired | -0.00978 | -0.00877 |
| 8 | best_party | 3 | paired | +0.00937 | +0.00877 |
| 8 | cost_aware | 3 | paired | +0.00937 | +0.00877 |
| 8 | diversity_selection | 3 | paired | +0.00937 | +0.00877 |
| 8 | dynamic_selection | 3 | paired | -0.00042 | +0.00000 |
| 8 | equal_weights | 3 | paired | -0.00978 | -0.00877 |
| 8 | exhaustive_selection | 3 | paired | -0.02822 | -0.02632 |
| 8 | forward_selection | 3 | paired | +0.00937 | +0.00877 |
| 8 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 8 | stacking | 3 | paired | -0.00927 | -0.00877 |
| 8 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 8 | top_k | 3 | paired | -0.00978 | -0.00877 |
| 9 | backward_elimination | 2 | paired | -0.01860 | -0.01754 |
| 9 | best_party | 2 | paired | -0.02697 | -0.02632 |
| 9 | cost_aware | 2 | paired | -0.00935 | -0.00877 |
| 9 | diversity_selection | 2 | paired | +0.01034 | +0.00877 |
| 9 | dynamic_selection | 2 | paired | +0.00055 | +0.00000 |
| 9 | equal_weights | 2 | paired | +0.00106 | +0.00000 |
| 9 | exhaustive_selection | 2 | paired | -0.01860 | -0.01754 |
| 9 | forward_selection | 2 | paired | -0.01860 | -0.01754 |
| 9 | learned_weights | 2 | paired | -0.00812 | -0.00877 |
| 9 | stacking | 2 | paired | +0.01073 | +0.00877 |
| 9 | threshold | 2 | paired | -0.00935 | -0.00877 |
| 9 | top_k | 2 | paired | -0.01860 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01551 | -0.01462 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00000 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00619 | -0.00585 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00728 | +0.00585 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01812 | -0.01754 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01257 | -0.01170 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00044 | +0.00000 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00549 | -0.00585 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01872 | -0.01754 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.01462 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00310 | -0.00292 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00996 | +0.00877 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13881 | -0.12281 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0114 | 0.0039 | – | 20480 | – |
| 2 | – | – | 0.0023 | 0.0036 | – | – | – |
| 3 | – | – | 0.0030 | 0.0056 | – | – | – |
| 4 | – | – | 0.0120 | 0.0048 | – | 20480 | – |
| 5 | – | – | 0.0108 | 0.0048 | – | 28672 | – |
| 6 | – | – | 0.0038 | 0.0037 | – | – | – |
| 7 | – | – | 0.2539 | – | backward_elimination 0.0086, best_party 0.0032, cost_aware 0.0084, diversity_selection 0.0080, dynamic_selection 0.0123, equal_weights 0.0126, exhaustive_selection 0.0059, forward_selection 0.0060, learned_weights 0.0134, stacking 0.0122, threshold 0.0087, top_k 0.0082 | 61440 | – |
| 8 | – | – | 0.0962 | – | backward_elimination 0.0187, best_party 0.0034, cost_aware 0.0061, diversity_selection 0.0060, dynamic_selection 0.0139, equal_weights 0.0149, exhaustive_selection 0.0116, forward_selection 0.0100, learned_weights 0.0187, stacking 0.0125, threshold 0.0080, top_k 0.0168 | 389120 | – |
| 9 | – | – | 0.1290 | – | backward_elimination 0.0136, best_party 0.0036, cost_aware 0.0104, diversity_selection 0.0080, dynamic_selection 0.0144, equal_weights 0.0133, exhaustive_selection 0.0083, forward_selection 0.0086, learned_weights 0.0122, stacking 0.0260, threshold 0.0088, top_k 0.0167 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
