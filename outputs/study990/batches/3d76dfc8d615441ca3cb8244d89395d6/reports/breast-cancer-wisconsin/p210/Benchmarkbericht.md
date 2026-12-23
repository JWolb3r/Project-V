# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 4 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84202 | 0.85088 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96230 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.01995 | +0.01754 |
| 1 | best_party | 7 | paired | -0.01694 | -0.01754 |
| 1 | cost_aware | 7 | paired | -0.01694 | -0.01754 |
| 1 | diversity_selection | 7 | paired | -0.00933 | -0.00877 |
| 1 | dynamic_selection | 7 | paired | -0.01017 | -0.00877 |
| 1 | equal_weights | 7 | paired | -0.01017 | -0.00877 |
| 1 | exhaustive_selection | 7 | paired | +0.01995 | +0.01754 |
| 1 | forward_selection | 7 | paired | +0.01995 | +0.01754 |
| 1 | learned_weights | 7 | paired | -0.01694 | -0.01754 |
| 1 | stacking | 7 | paired | +0.01004 | +0.00877 |
| 1 | threshold | 7 | paired | -0.00933 | -0.00877 |
| 1 | top_k | 7 | paired | +0.01995 | +0.01754 |
| 4 | backward_elimination | 2 | paired | +0.00055 | +0.00000 |
| 4 | best_party | 2 | paired | -0.03599 | -0.03509 |
| 4 | cost_aware | 2 | paired | -0.03599 | -0.03509 |
| 4 | diversity_selection | 2 | paired | +0.00055 | +0.00000 |
| 4 | dynamic_selection | 2 | paired | +0.00055 | +0.00000 |
| 4 | equal_weights | 2 | paired | +0.00055 | +0.00000 |
| 4 | exhaustive_selection | 2 | paired | -0.03599 | -0.03509 |
| 4 | forward_selection | 2 | paired | -0.03599 | -0.03509 |
| 4 | learned_weights | 2 | paired | -0.00871 | -0.00877 |
| 4 | stacking | 2 | paired | +0.00106 | +0.00000 |
| 4 | threshold | 2 | paired | -0.01860 | -0.01754 |
| 4 | top_k | 2 | paired | -0.03599 | -0.03509 |
| 5 | – | 2 | paired | -0.03599 | -0.03509 |
| 6 | – | 7 | paired | -0.01694 | -0.01754 |
| 8 | backward_elimination | 3 | paired | -0.00927 | -0.00877 |
| 8 | best_party | 3 | paired | -0.11990 | -0.11404 |
| 8 | cost_aware | 3 | paired | -0.00927 | -0.00877 |
| 8 | diversity_selection | 3 | paired | -0.00927 | -0.00877 |
| 8 | dynamic_selection | 3 | paired | -0.01968 | -0.01754 |
| 8 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 8 | exhaustive_selection | 3 | paired | -0.00927 | -0.00877 |
| 8 | forward_selection | 3 | paired | -0.00927 | -0.00877 |
| 8 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 8 | stacking | 3 | paired | +0.00039 | +0.00000 |
| 8 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 8 | top_k | 3 | paired | -0.00927 | -0.00877 |
| 9 | – | 3 | paired | +0.00937 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00383 | +0.00292 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00844 | -0.00877 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00543 | -0.00585 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00977 | -0.00877 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01452 | -0.01462 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00844 | -0.00877 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00602 | -0.00585 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00374 | +0.00292 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00335 | -0.00292 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02073 | -0.02047 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00945 | -0.00877 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05761 | -0.05556 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00844 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1297 | – | backward_elimination 0.0100, best_party 0.0039, cost_aware 0.0037, diversity_selection 0.0118, dynamic_selection 0.0152, equal_weights 0.0136, exhaustive_selection 0.0114, forward_selection 0.0098, learned_weights 0.0145, stacking 0.0171, threshold 0.0174, top_k 0.0134 | 20480 | – |
| 2 | – | – | 0.0039 | 0.0037 | – | – | – |
| 3 | – | – | 0.0035 | 0.0060 | – | – | – |
| 4 | – | – | 0.1284 | – | backward_elimination 0.0089, best_party 0.0036, cost_aware 0.0036, diversity_selection 0.0094, dynamic_selection 0.0129, equal_weights 0.0139, exhaustive_selection 0.0034, forward_selection 0.0036, learned_weights 0.0122, stacking 0.0120, threshold 0.0078, top_k 0.0034 | 20480 | – |
| 5 | – | – | 0.0116 | 0.0051 | – | 16384 | – |
| 6 | – | – | 0.0126 | 0.0049 | – | 16384 | – |
| 7 | – | – | 0.0038 | 0.0036 | – | – | – |
| 8 | – | – | 0.0916 | – | backward_elimination 0.0062, best_party 0.0041, cost_aware 0.0069, diversity_selection 0.0071, dynamic_selection 0.0136, equal_weights 0.0123, exhaustive_selection 0.0065, forward_selection 0.0118, learned_weights 0.0196, stacking 0.0136, threshold 0.0138, top_k 0.0056 | 446464 | – |
| 9 | – | – | 0.0117 | 0.0055 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
