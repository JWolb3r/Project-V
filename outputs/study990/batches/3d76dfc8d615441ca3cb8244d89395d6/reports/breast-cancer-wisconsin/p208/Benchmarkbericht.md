# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92105 | 0.92982 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96230 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96230 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 6 | paired | -0.01017 | -0.00877 |
| 1 | cost_aware | 6 | paired | -0.01017 | -0.00877 |
| 1 | diversity_selection | 6 | paired | -0.01017 | -0.00877 |
| 1 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 6 | paired | -0.01017 | -0.00877 |
| 1 | forward_selection | 6 | paired | -0.01017 | -0.00877 |
| 1 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 1 | top_k | 6 | paired | -0.01017 | -0.00877 |
| 4 | – | 6 | paired | -0.01694 | -0.01754 |
| 5 | – | 3 | paired | -0.04086 | -0.03509 |
| 7 | backward_elimination | 3 | paired | -0.00978 | -0.00877 |
| 7 | best_party | 3 | paired | -0.01968 | -0.01754 |
| 7 | cost_aware | 3 | paired | -0.01968 | -0.01754 |
| 7 | diversity_selection | 3 | paired | -0.00978 | -0.00877 |
| 7 | dynamic_selection | 3 | paired | -0.00042 | +0.00000 |
| 7 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 7 | exhaustive_selection | 3 | paired | -0.00978 | -0.00877 |
| 7 | forward_selection | 3 | paired | -0.01968 | -0.01754 |
| 7 | learned_weights | 3 | paired | -0.01968 | -0.01754 |
| 7 | stacking | 3 | paired | -0.00978 | -0.00877 |
| 7 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 7 | top_k | 3 | paired | -0.00978 | -0.00877 |
| 8 | backward_elimination | 2 | paired | -0.01937 | -0.01754 |
| 8 | best_party | 2 | paired | -0.03599 | -0.03509 |
| 8 | cost_aware | 2 | paired | -0.03599 | -0.03509 |
| 8 | diversity_selection | 2 | paired | -0.00935 | -0.00877 |
| 8 | dynamic_selection | 2 | paired | +0.00106 | +0.00000 |
| 8 | equal_weights | 2 | paired | -0.01860 | -0.01754 |
| 8 | exhaustive_selection | 2 | paired | -0.01937 | -0.01754 |
| 8 | forward_selection | 2 | paired | -0.03599 | -0.03509 |
| 8 | learned_weights | 2 | paired | +0.02001 | +0.01754 |
| 8 | stacking | 2 | paired | +0.01073 | +0.00877 |
| 8 | threshold | 2 | paired | +0.02001 | +0.01754 |
| 8 | top_k | 2 | paired | -0.01860 | -0.01754 |
| 9 | – | 2 | paired | +0.01073 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00977 | -0.00877 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00972 | -0.00877 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00653 | +0.00585 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00011 | +0.00000 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01311 | -0.01170 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01285 | -0.01170 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02195 | -0.02047 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00021 | +0.00000 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00634 | -0.00585 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01569 | -0.01462 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02195 | -0.02047 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02195 | -0.02047 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00031 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1241 | – | backward_elimination 0.0200, best_party 0.0070, cost_aware 0.0106, diversity_selection 0.0104, dynamic_selection 0.0235, equal_weights 0.0235, exhaustive_selection 0.0094, forward_selection 0.0091, learned_weights 0.0255, stacking 0.0206, threshold 0.0237, top_k 0.0091 | 20480 | – |
| 2 | – | – | 0.0037 | 0.0040 | – | – | – |
| 3 | – | – | 0.0037 | 0.0059 | – | – | – |
| 4 | – | – | 0.0118 | 0.0055 | – | 20480 | – |
| 5 | – | – | 0.0103 | 0.0052 | – | 24576 | – |
| 6 | – | – | 0.0040 | 0.0025 | – | – | – |
| 7 | – | – | 0.0962 | – | backward_elimination 0.0113, best_party 0.0047, cost_aware 0.0124, diversity_selection 0.0158, dynamic_selection 0.0345, equal_weights 0.0268, exhaustive_selection 0.0136, forward_selection 0.0033, learned_weights 0.0235, stacking 0.0229, threshold 0.0247, top_k 0.0127 | 364544 | – |
| 8 | – | – | 0.1335 | – | backward_elimination 0.0124, best_party 0.0054, cost_aware 0.0053, diversity_selection 0.0219, dynamic_selection 0.0192, equal_weights 0.0217, exhaustive_selection 0.0114, forward_selection 0.0047, learned_weights 0.0192, stacking 0.0142, threshold 0.0180, top_k 0.0208 | 20480 | – |
| 9 | – | – | 0.0147 | 0.0056 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
