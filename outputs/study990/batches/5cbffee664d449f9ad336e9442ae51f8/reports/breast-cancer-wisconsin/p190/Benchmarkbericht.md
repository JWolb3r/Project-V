# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 3 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.98133 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01846 | -0.01754 |
| 2 | – | 3 | paired | +0.03905 | +0.03509 |
| 6 | backward_elimination | 4 | paired | -0.01846 | -0.01754 |
| 6 | best_party | 4 | paired | -0.01846 | -0.01754 |
| 6 | cost_aware | 4 | paired | -0.01846 | -0.01754 |
| 6 | diversity_selection | 4 | paired | -0.01846 | -0.01754 |
| 6 | dynamic_selection | 4 | paired | -0.00042 | +0.00000 |
| 6 | equal_weights | 4 | paired | -0.00042 | +0.00000 |
| 6 | exhaustive_selection | 4 | paired | -0.01846 | -0.01754 |
| 6 | forward_selection | 4 | paired | -0.01846 | -0.01754 |
| 6 | learned_weights | 4 | paired | -0.00978 | -0.00877 |
| 6 | stacking | 4 | paired | -0.01904 | -0.01754 |
| 6 | threshold | 4 | paired | -0.00042 | +0.00000 |
| 6 | top_k | 4 | paired | -0.01846 | -0.01754 |
| 7 | backward_elimination | 5 | paired | -0.01857 | -0.01754 |
| 7 | best_party | 5 | paired | -0.01857 | -0.01754 |
| 7 | cost_aware | 5 | paired | -0.01857 | -0.01754 |
| 7 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 5 | paired | -0.00933 | -0.00877 |
| 7 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 5 | paired | -0.01857 | -0.01754 |
| 7 | forward_selection | 5 | paired | -0.01857 | -0.01754 |
| 7 | learned_weights | 5 | paired | -0.01857 | -0.01754 |
| 7 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 5 | paired | -0.01857 | -0.01754 |
| 8 | backward_elimination | 3 | paired | +0.03905 | +0.03509 |
| 8 | best_party | 3 | paired | +0.03905 | +0.03509 |
| 8 | cost_aware | 3 | paired | +0.03905 | +0.03509 |
| 8 | diversity_selection | 3 | paired | +0.03905 | +0.03509 |
| 8 | dynamic_selection | 3 | paired | +0.02938 | +0.02632 |
| 8 | equal_weights | 3 | paired | +0.02938 | +0.02632 |
| 8 | exhaustive_selection | 3 | paired | +0.03905 | +0.03509 |
| 8 | forward_selection | 3 | paired | +0.03905 | +0.03509 |
| 8 | learned_weights | 3 | paired | +0.03905 | +0.03509 |
| 8 | stacking | 3 | paired | +0.02975 | +0.02632 |
| 8 | threshold | 3 | paired | +0.02938 | +0.02632 |
| 8 | top_k | 3 | paired | +0.03905 | +0.03509 |
| 9 | – | 5 | paired | -0.01857 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00357 | +0.00292 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00965 | +0.00877 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00357 | +0.00292 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00965 | +0.00877 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00654 | +0.00585 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00686 | +0.00585 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00067 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0116 | 0.0056 | – | 28672 | – |
| 2 | – | – | 0.0123 | 0.0052 | – | 16384 | – |
| 3 | – | – | 0.0040 | 0.0037 | – | – | – |
| 4 | – | – | 0.0040 | 0.0060 | – | – | – |
| 5 | – | – | 0.0037 | 0.0033 | – | – | – |
| 6 | – | – | 0.0450 | – | backward_elimination 0.0066, best_party 0.0062, cost_aware 0.0055, diversity_selection 0.0057, dynamic_selection 0.0090, equal_weights 0.0101, exhaustive_selection 0.0073, forward_selection 0.0062, learned_weights 0.0127, stacking 0.0100, threshold 0.0096, top_k 0.0063 | 380928 | – |
| 7 | – | – | 0.0503 | – | backward_elimination 0.0043, best_party 0.0040, cost_aware 0.0065, diversity_selection 0.0101, dynamic_selection 0.0115, equal_weights 0.0107, exhaustive_selection 0.0058, forward_selection 0.0053, learned_weights 0.0073, stacking 0.0114, threshold 0.0112, top_k 0.0066 | 20480 | – |
| 8 | – | – | 0.0563 | – | backward_elimination 0.0047, best_party 0.0074, cost_aware 0.0062, diversity_selection 0.0057, dynamic_selection 0.0103, equal_weights 0.0108, exhaustive_selection 0.0062, forward_selection 0.0197, learned_weights 0.0114, stacking 0.0100, threshold 0.0145, top_k 0.0065 | 20480 | – |
| 9 | – | – | 0.0093 | 0.0037 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
