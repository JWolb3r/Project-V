# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96230 | 0.96491 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 1 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92105 | 0.92982 |
| 6 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01937 | -0.01754 |
| 1 | best_party | 3 | paired | -0.03599 | -0.03509 |
| 1 | cost_aware | 3 | paired | -0.03599 | -0.03509 |
| 1 | diversity_selection | 3 | paired | -0.00935 | -0.00877 |
| 1 | dynamic_selection | 3 | paired | +0.00106 | +0.00000 |
| 1 | equal_weights | 3 | paired | -0.01860 | -0.01754 |
| 1 | exhaustive_selection | 3 | paired | -0.01937 | -0.01754 |
| 1 | forward_selection | 3 | paired | -0.03599 | -0.03509 |
| 1 | learned_weights | 3 | paired | +0.02001 | +0.01754 |
| 1 | stacking | 3 | paired | +0.01073 | +0.00877 |
| 1 | threshold | 3 | paired | +0.02001 | +0.01754 |
| 1 | top_k | 3 | paired | -0.01860 | -0.01754 |
| 2 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 7 | paired | -0.01017 | -0.00877 |
| 2 | cost_aware | 7 | paired | -0.01017 | -0.00877 |
| 2 | diversity_selection | 7 | paired | -0.01017 | -0.00877 |
| 2 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 7 | paired | -0.01017 | -0.00877 |
| 2 | forward_selection | 7 | paired | -0.01017 | -0.00877 |
| 2 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 2 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 2 | top_k | 7 | paired | -0.01017 | -0.00877 |
| 5 | – | 4 | paired | -0.04086 | -0.03509 |
| 6 | – | 3 | paired | +0.01073 | +0.00877 |
| 8 | – | 7 | paired | -0.01694 | -0.01754 |
| 9 | backward_elimination | 4 | paired | -0.00978 | -0.00877 |
| 9 | best_party | 4 | paired | -0.01968 | -0.01754 |
| 9 | cost_aware | 4 | paired | -0.01968 | -0.01754 |
| 9 | diversity_selection | 4 | paired | -0.00978 | -0.00877 |
| 9 | dynamic_selection | 4 | paired | -0.00042 | +0.00000 |
| 9 | equal_weights | 4 | paired | -0.00042 | +0.00000 |
| 9 | exhaustive_selection | 4 | paired | -0.00978 | -0.00877 |
| 9 | forward_selection | 4 | paired | -0.01968 | -0.01754 |
| 9 | learned_weights | 4 | paired | -0.01968 | -0.01754 |
| 9 | stacking | 4 | paired | -0.00978 | -0.00877 |
| 9 | threshold | 4 | paired | -0.00042 | +0.00000 |
| 9 | top_k | 4 | paired | -0.00978 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00021 | +0.00000 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00972 | -0.00877 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02195 | -0.02047 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01311 | -0.01170 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00653 | +0.00585 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00031 | +0.00000 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02195 | -0.02047 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01569 | -0.01462 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00634 | -0.00585 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01285 | -0.01170 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00977 | -0.00877 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00011 | +0.00000 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02195 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1477 | – | backward_elimination 0.0144, best_party 0.0053, cost_aware 0.0036, diversity_selection 0.0085, dynamic_selection 0.0138, equal_weights 0.0194, exhaustive_selection 0.0130, forward_selection 0.0050, learned_weights 0.0211, stacking 0.0174, threshold 0.0174, top_k 0.0167 | 20480 | – |
| 2 | – | – | 0.1239 | – | backward_elimination 0.0137, best_party 0.0039, cost_aware 0.0074, diversity_selection 0.0066, dynamic_selection 0.0141, equal_weights 0.0135, exhaustive_selection 0.0065, forward_selection 0.0064, learned_weights 0.0139, stacking 0.0152, threshold 0.0438, top_k 0.0127 | 20480 | – |
| 3 | – | – | 0.0032 | 0.0023 | – | – | – |
| 4 | – | – | 0.0028 | 0.0052 | – | – | – |
| 5 | – | – | 0.0101 | 0.0051 | – | 36864 | – |
| 6 | – | – | 0.0114 | 0.0053 | – | 0 | – |
| 7 | – | – | 0.0037 | 0.0034 | – | – | – |
| 8 | – | – | 0.0112 | 0.0050 | – | 16384 | – |
| 9 | – | – | 0.0971 | – | backward_elimination 0.0134, best_party 0.0056, cost_aware 0.0051, diversity_selection 0.0142, dynamic_selection 0.0337, equal_weights 0.0251, exhaustive_selection 0.0126, forward_selection 0.0060, learned_weights 0.0203, stacking 0.0198, threshold 0.0224, top_k 0.0227 | 368640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
