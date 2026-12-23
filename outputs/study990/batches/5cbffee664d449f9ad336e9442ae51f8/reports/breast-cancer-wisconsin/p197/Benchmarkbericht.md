# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 2 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92297 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.03894 | -0.03509 |
| 2 | – | 7 | paired | -0.00785 | -0.00877 |
| 3 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 4 | paired | +0.00055 | +0.00000 |
| 3 | cost_aware | 4 | paired | +0.00055 | +0.00000 |
| 3 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 4 | paired | +0.00991 | +0.00877 |
| 3 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 4 | paired | +0.00055 | +0.00000 |
| 3 | forward_selection | 4 | paired | +0.00055 | +0.00000 |
| 3 | learned_weights | 4 | paired | +0.00055 | +0.00000 |
| 3 | stacking | 4 | paired | +0.02001 | +0.01754 |
| 3 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 4 | paired | +0.00055 | +0.00000 |
| 6 | – | 4 | paired | -0.01860 | -0.01754 |
| 8 | backward_elimination | 5 | paired | -0.02970 | -0.02632 |
| 8 | best_party | 5 | paired | -0.03894 | -0.03509 |
| 8 | cost_aware | 5 | paired | -0.02970 | -0.02632 |
| 8 | diversity_selection | 5 | paired | -0.02970 | -0.02632 |
| 8 | dynamic_selection | 5 | paired | -0.00042 | +0.00000 |
| 8 | equal_weights | 5 | paired | -0.00042 | +0.00000 |
| 8 | exhaustive_selection | 5 | paired | -0.02970 | -0.02632 |
| 8 | forward_selection | 5 | paired | -0.02970 | -0.02632 |
| 8 | learned_weights | 5 | paired | -0.02893 | -0.02632 |
| 8 | stacking | 5 | paired | -0.00978 | -0.00877 |
| 8 | threshold | 5 | paired | -0.00042 | +0.00000 |
| 8 | top_k | 5 | paired | -0.00042 | +0.00000 |
| 9 | backward_elimination | 7 | paired | -0.01857 | -0.01754 |
| 9 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 7 | paired | -0.01857 | -0.01754 |
| 9 | dynamic_selection | 7 | paired | -0.00933 | -0.00877 |
| 9 | equal_weights | 7 | paired | +0.00069 | +0.00000 |
| 9 | exhaustive_selection | 7 | paired | -0.01857 | -0.01754 |
| 9 | forward_selection | 7 | paired | -0.01857 | -0.01754 |
| 9 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 7 | paired | +0.00069 | +0.00000 |
| 9 | top_k | 7 | paired | -0.01857 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01609 | -0.01462 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00009 | +0.00000 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02179 | -0.02047 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01280 | -0.01170 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00615 | -0.00585 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00972 | -0.00877 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01591 | -0.01462 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01591 | -0.01462 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00009 | +0.00000 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00341 | +0.00292 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00005 | +0.00000 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01609 | -0.01462 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0117 | 0.0055 | – | 24576 | – |
| 2 | – | – | 0.0113 | 0.0049 | – | 16384 | – |
| 3 | – | – | 0.0748 | – | backward_elimination 0.0110, best_party 0.0041, cost_aware 0.0062, diversity_selection 0.0112, dynamic_selection 0.0112, equal_weights 0.0099, exhaustive_selection 0.0042, forward_selection 0.0042, learned_weights 0.0099, stacking 0.0100, threshold 0.0159, top_k 0.0040 | 20480 | – |
| 4 | – | – | 0.0029 | 0.0028 | – | – | – |
| 5 | – | – | 0.0029 | 0.0060 | – | – | – |
| 6 | – | – | 0.0109 | 0.0057 | – | 20480 | – |
| 7 | – | – | 0.0040 | 0.0036 | – | – | – |
| 8 | – | – | 0.0596 | – | backward_elimination 0.0129, best_party 0.0064, cost_aware 0.0109, diversity_selection 0.0101, dynamic_selection 0.0150, equal_weights 0.0098, exhaustive_selection 0.0080, forward_selection 0.0074, learned_weights 0.0112, stacking 0.0102, threshold 0.0100, top_k 0.0100 | 372736 | – |
| 9 | – | – | 0.0766 | – | backward_elimination 0.0071, best_party 0.0062, cost_aware 0.0062, diversity_selection 0.0113, dynamic_selection 0.0128, equal_weights 0.0103, exhaustive_selection 0.0073, forward_selection 0.0072, learned_weights 0.0101, stacking 0.0105, threshold 0.0217, top_k 0.0166 | 167936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
