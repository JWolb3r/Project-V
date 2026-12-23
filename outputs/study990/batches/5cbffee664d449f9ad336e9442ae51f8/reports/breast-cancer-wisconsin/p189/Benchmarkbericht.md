# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93221 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 6 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.98133 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99062 | 0.99123 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 7 | paired | -0.01857 | -0.01754 |
| 3 | best_party | 7 | paired | -0.01857 | -0.01754 |
| 3 | cost_aware | 7 | paired | -0.01857 | -0.01754 |
| 3 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 7 | paired | -0.00933 | -0.00877 |
| 3 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 7 | paired | -0.01857 | -0.01754 |
| 3 | forward_selection | 7 | paired | -0.01857 | -0.01754 |
| 3 | learned_weights | 7 | paired | -0.01857 | -0.01754 |
| 3 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 7 | paired | -0.01857 | -0.01754 |
| 4 | backward_elimination | 2 | paired | -0.01846 | -0.01754 |
| 4 | best_party | 2 | paired | -0.01846 | -0.01754 |
| 4 | cost_aware | 2 | paired | -0.01846 | -0.01754 |
| 4 | diversity_selection | 2 | paired | -0.01846 | -0.01754 |
| 4 | dynamic_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 4 | exhaustive_selection | 2 | paired | -0.01846 | -0.01754 |
| 4 | forward_selection | 2 | paired | -0.01846 | -0.01754 |
| 4 | learned_weights | 2 | paired | -0.00978 | -0.00877 |
| 4 | stacking | 2 | paired | -0.01904 | -0.01754 |
| 4 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 4 | top_k | 2 | paired | -0.01846 | -0.01754 |
| 5 | – | 7 | paired | -0.01857 | -0.01754 |
| 6 | – | 1 | paired | +0.03905 | +0.03509 |
| 8 | – | 2 | paired | -0.01846 | -0.01754 |
| 9 | backward_elimination | 1 | paired | +0.03905 | +0.03509 |
| 9 | best_party | 1 | paired | +0.03905 | +0.03509 |
| 9 | cost_aware | 1 | paired | +0.03905 | +0.03509 |
| 9 | diversity_selection | 1 | paired | +0.03905 | +0.03509 |
| 9 | dynamic_selection | 1 | paired | +0.02938 | +0.02632 |
| 9 | equal_weights | 1 | paired | +0.02938 | +0.02632 |
| 9 | exhaustive_selection | 1 | paired | +0.03905 | +0.03509 |
| 9 | forward_selection | 1 | paired | +0.03905 | +0.03509 |
| 9 | learned_weights | 1 | paired | +0.03905 | +0.03509 |
| 9 | stacking | 1 | paired | +0.02975 | +0.02632 |
| 9 | threshold | 1 | paired | +0.02938 | +0.02632 |
| 9 | top_k | 1 | paired | +0.03905 | +0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00686 | +0.00585 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00965 | +0.00877 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00357 | +0.00292 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00965 | +0.00877 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00654 | +0.00585 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00357 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0038 | 0.0036 | – | – | – |
| 2 | – | – | 0.0039 | 0.0069 | – | – | – |
| 3 | – | – | 0.0470 | – | backward_elimination 0.0069, best_party 0.0047, cost_aware 0.0043, diversity_selection 0.0082, dynamic_selection 0.0109, equal_weights 0.0104, exhaustive_selection 0.0059, forward_selection 0.0042, learned_weights 0.0083, stacking 0.0104, threshold 0.0109, top_k 0.0059 | 32768 | – |
| 4 | – | – | 0.0464 | – | backward_elimination 0.0070, best_party 0.0061, cost_aware 0.0068, diversity_selection 0.0067, dynamic_selection 0.0105, equal_weights 0.0082, exhaustive_selection 0.0064, forward_selection 0.0061, learned_weights 0.0108, stacking 0.0083, threshold 0.0076, top_k 0.0042 | 376832 | – |
| 5 | – | – | 0.0103 | 0.0056 | – | 16384 | – |
| 6 | – | – | 0.0111 | 0.0055 | – | 20480 | – |
| 7 | – | – | 0.0037 | 0.0030 | – | – | – |
| 8 | – | – | 0.0127 | 0.0037 | – | 28672 | – |
| 9 | – | – | 0.0484 | – | backward_elimination 0.0060, best_party 0.0060, cost_aware 0.0055, diversity_selection 0.0056, dynamic_selection 0.0129, equal_weights 0.0109, exhaustive_selection 0.0087, forward_selection 0.0070, learned_weights 0.0103, stacking 0.0090, threshold 0.0074, top_k 0.0059 | 413696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
