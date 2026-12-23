# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01860 | -0.01754 |
| 2 | – | 6 | paired | -0.00785 | -0.00877 |
| 5 | backward_elimination | 4 | paired | -0.02970 | -0.02632 |
| 5 | best_party | 4 | paired | -0.03894 | -0.03509 |
| 5 | cost_aware | 4 | paired | -0.02970 | -0.02632 |
| 5 | diversity_selection | 4 | paired | -0.02970 | -0.02632 |
| 5 | dynamic_selection | 4 | paired | -0.00042 | +0.00000 |
| 5 | equal_weights | 4 | paired | -0.00042 | +0.00000 |
| 5 | exhaustive_selection | 4 | paired | -0.02970 | -0.02632 |
| 5 | forward_selection | 4 | paired | -0.02970 | -0.02632 |
| 5 | learned_weights | 4 | paired | -0.02893 | -0.02632 |
| 5 | stacking | 4 | paired | -0.00978 | -0.00877 |
| 5 | threshold | 4 | paired | -0.00042 | +0.00000 |
| 5 | top_k | 4 | paired | -0.00042 | +0.00000 |
| 7 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 3 | paired | +0.00055 | +0.00000 |
| 7 | cost_aware | 3 | paired | +0.00055 | +0.00000 |
| 7 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 3 | paired | +0.00991 | +0.00877 |
| 7 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 3 | paired | +0.00055 | +0.00000 |
| 7 | forward_selection | 3 | paired | +0.00055 | +0.00000 |
| 7 | learned_weights | 3 | paired | +0.00055 | +0.00000 |
| 7 | stacking | 3 | paired | +0.02001 | +0.01754 |
| 7 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 3 | paired | +0.00055 | +0.00000 |
| 8 | – | 4 | paired | -0.03894 | -0.03509 |
| 9 | backward_elimination | 6 | paired | -0.01857 | -0.01754 |
| 9 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 6 | paired | -0.01857 | -0.01754 |
| 9 | dynamic_selection | 6 | paired | -0.00933 | -0.00877 |
| 9 | equal_weights | 6 | paired | +0.00069 | +0.00000 |
| 9 | exhaustive_selection | 6 | paired | -0.01857 | -0.01754 |
| 9 | forward_selection | 6 | paired | -0.01857 | -0.01754 |
| 9 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 6 | paired | +0.00069 | +0.00000 |
| 9 | top_k | 6 | paired | -0.01857 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00009 | +0.00000 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00615 | -0.00585 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01591 | -0.01462 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00972 | -0.00877 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01609 | -0.01462 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01280 | -0.01170 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02179 | -0.02047 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00009 | +0.00000 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00005 | +0.00000 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00341 | +0.00292 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01591 | -0.01462 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01609 | -0.01462 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0112 | 0.0057 | – | 20480 | – |
| 2 | – | – | 0.0117 | 0.0067 | – | 16384 | – |
| 3 | – | – | 0.0039 | 0.0036 | – | – | – |
| 4 | – | – | 0.0034 | 0.0053 | – | – | – |
| 5 | – | – | 0.0600 | – | backward_elimination 0.0092, best_party 0.0056, cost_aware 0.0084, diversity_selection 0.0071, dynamic_selection 0.0107, equal_weights 0.0242, exhaustive_selection 0.0068, forward_selection 0.0071, learned_weights 0.0113, stacking 0.0105, threshold 0.0146, top_k 0.0150 | 376832 | – |
| 6 | – | – | 0.0040 | 0.0034 | – | – | – |
| 7 | – | – | 0.0741 | – | backward_elimination 0.0146, best_party 0.0056, cost_aware 0.0055, diversity_selection 0.0154, dynamic_selection 0.0135, equal_weights 0.0135, exhaustive_selection 0.0060, forward_selection 0.0058, learned_weights 0.0141, stacking 0.0109, threshold 0.0187, top_k 0.0054 | 172032 | – |
| 8 | – | – | 0.0083 | 0.0034 | – | 24576 | – |
| 9 | – | – | 0.0830 | – | backward_elimination 0.0109, best_party 0.0058, cost_aware 0.0040, diversity_selection 0.0148, dynamic_selection 0.0154, equal_weights 0.0211, exhaustive_selection 0.0096, forward_selection 0.0095, learned_weights 0.0222, stacking 0.0171, threshold 0.0201, top_k 0.0110 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
