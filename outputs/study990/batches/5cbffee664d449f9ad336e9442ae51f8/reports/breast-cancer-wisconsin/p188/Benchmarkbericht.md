# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 3 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01968 | -0.01754 |
| 1 | best_party | 4 | paired | -0.01968 | -0.01754 |
| 1 | cost_aware | 4 | paired | -0.01968 | -0.01754 |
| 1 | diversity_selection | 4 | paired | -0.01968 | -0.01754 |
| 1 | dynamic_selection | 4 | paired | +0.00937 | +0.00877 |
| 1 | equal_weights | 4 | paired | -0.00042 | +0.00000 |
| 1 | exhaustive_selection | 4 | paired | -0.01968 | -0.01754 |
| 1 | forward_selection | 4 | paired | -0.01968 | -0.01754 |
| 1 | learned_weights | 4 | paired | +0.00937 | +0.00877 |
| 1 | stacking | 4 | paired | +0.00937 | +0.00877 |
| 1 | threshold | 4 | paired | -0.00042 | +0.00000 |
| 1 | top_k | 4 | paired | -0.01968 | -0.01754 |
| 2 | backward_elimination | 8 | paired | -0.02870 | -0.02632 |
| 2 | best_party | 8 | paired | -0.02870 | -0.02632 |
| 2 | cost_aware | 8 | paired | -0.02870 | -0.02632 |
| 2 | diversity_selection | 8 | paired | -0.01017 | -0.00877 |
| 2 | dynamic_selection | 8 | paired | -0.01017 | -0.00877 |
| 2 | equal_weights | 8 | paired | -0.01017 | -0.00877 |
| 2 | exhaustive_selection | 8 | paired | -0.02870 | -0.02632 |
| 2 | forward_selection | 8 | paired | -0.02870 | -0.02632 |
| 2 | learned_weights | 8 | paired | -0.02870 | -0.02632 |
| 2 | stacking | 8 | paired | -0.01017 | -0.00877 |
| 2 | threshold | 8 | paired | -0.01017 | -0.00877 |
| 2 | top_k | 8 | paired | -0.02870 | -0.02632 |
| 5 | – | 3 | paired | +0.02001 | +0.01754 |
| 6 | backward_elimination | 3 | paired | +0.02001 | +0.01754 |
| 6 | best_party | 3 | paired | +0.02001 | +0.01754 |
| 6 | cost_aware | 3 | paired | +0.02001 | +0.01754 |
| 6 | diversity_selection | 3 | paired | +0.02001 | +0.01754 |
| 6 | dynamic_selection | 3 | paired | +0.02001 | +0.01754 |
| 6 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | +0.02001 | +0.01754 |
| 6 | forward_selection | 3 | paired | +0.02001 | +0.01754 |
| 6 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 3 | paired | +0.02001 | +0.01754 |
| 6 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 3 | paired | +0.02001 | +0.01754 |
| 7 | – | 4 | paired | -0.03809 | -0.03509 |
| 9 | – | 8 | paired | -0.02870 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01559 | -0.01462 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00353 | -0.00292 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00353 | -0.00292 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00328 | -0.00292 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00640 | +0.00585 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00640 | +0.00585 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00645 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0650 | – | backward_elimination 0.0049, best_party 0.0045, cost_aware 0.0042, diversity_selection 0.0042, dynamic_selection 0.0074, equal_weights 0.0082, exhaustive_selection 0.0044, forward_selection 0.0047, learned_weights 0.0083, stacking 0.0091, threshold 0.0120, top_k 0.0045 | 368640 | – |
| 2 | – | – | 0.0585 | – | backward_elimination 0.0043, best_party 0.0048, cost_aware 0.0049, diversity_selection 0.0152, dynamic_selection 0.0072, equal_weights 0.0085, exhaustive_selection 0.0043, forward_selection 0.0040, learned_weights 0.0072, stacking 0.0092, threshold 0.0084, top_k 0.0045 | 20480 | – |
| 3 | – | – | 0.0043 | 0.0038 | – | – | – |
| 4 | – | – | 0.0045 | 0.0053 | – | – | – |
| 5 | – | – | 0.0117 | 0.0052 | – | 16384 | – |
| 6 | – | – | 0.0539 | – | backward_elimination 0.0058, best_party 0.0044, cost_aware 0.0047, diversity_selection 0.0041, dynamic_selection 0.0075, equal_weights 0.0082, exhaustive_selection 0.0042, forward_selection 0.0043, learned_weights 0.0080, stacking 0.0084, threshold 0.0071, top_k 0.0097 | 45056 | – |
| 7 | – | – | 0.0125 | 0.0061 | – | 24576 | – |
| 8 | – | – | 0.0047 | 0.0039 | – | – | – |
| 9 | – | – | 0.0126 | 0.0059 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
