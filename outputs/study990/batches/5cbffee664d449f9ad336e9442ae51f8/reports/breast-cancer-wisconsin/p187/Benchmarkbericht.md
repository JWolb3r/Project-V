# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.02001 | +0.01754 |
| 4 | – | 3 | paired | -0.03809 | -0.03509 |
| 5 | – | 9 | paired | -0.02870 | -0.02632 |
| 6 | backward_elimination | 9 | paired | -0.02870 | -0.02632 |
| 6 | best_party | 9 | paired | -0.02870 | -0.02632 |
| 6 | cost_aware | 9 | paired | -0.02870 | -0.02632 |
| 6 | diversity_selection | 9 | paired | -0.01017 | -0.00877 |
| 6 | dynamic_selection | 9 | paired | -0.01017 | -0.00877 |
| 6 | equal_weights | 9 | paired | -0.01017 | -0.00877 |
| 6 | exhaustive_selection | 9 | paired | -0.02870 | -0.02632 |
| 6 | forward_selection | 9 | paired | -0.02870 | -0.02632 |
| 6 | learned_weights | 9 | paired | -0.02870 | -0.02632 |
| 6 | stacking | 9 | paired | -0.01017 | -0.00877 |
| 6 | threshold | 9 | paired | -0.01017 | -0.00877 |
| 6 | top_k | 9 | paired | -0.02870 | -0.02632 |
| 7 | backward_elimination | 3 | paired | -0.01968 | -0.01754 |
| 7 | best_party | 3 | paired | -0.01968 | -0.01754 |
| 7 | cost_aware | 3 | paired | -0.01968 | -0.01754 |
| 7 | diversity_selection | 3 | paired | -0.01968 | -0.01754 |
| 7 | dynamic_selection | 3 | paired | +0.00937 | +0.00877 |
| 7 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 7 | exhaustive_selection | 3 | paired | -0.01968 | -0.01754 |
| 7 | forward_selection | 3 | paired | -0.01968 | -0.01754 |
| 7 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 7 | stacking | 3 | paired | +0.00937 | +0.00877 |
| 7 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 7 | top_k | 3 | paired | -0.01968 | -0.01754 |
| 8 | backward_elimination | 2 | paired | +0.02001 | +0.01754 |
| 8 | best_party | 2 | paired | +0.02001 | +0.01754 |
| 8 | cost_aware | 2 | paired | +0.02001 | +0.01754 |
| 8 | diversity_selection | 2 | paired | +0.02001 | +0.01754 |
| 8 | dynamic_selection | 2 | paired | +0.02001 | +0.01754 |
| 8 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 2 | paired | +0.02001 | +0.01754 |
| 8 | forward_selection | 2 | paired | +0.02001 | +0.01754 |
| 8 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 2 | paired | +0.02001 | +0.01754 |
| 8 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 2 | paired | +0.02001 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00640 | +0.00585 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01559 | -0.01462 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00353 | -0.00292 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00640 | +0.00585 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00353 | -0.00292 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00645 | -0.00585 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00328 | -0.00292 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00946 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0143 | 0.0045 | – | 16384 | – |
| 2 | – | – | 0.0042 | 0.0038 | – | – | – |
| 3 | – | – | 0.0035 | 0.0062 | – | – | – |
| 4 | – | – | 0.0095 | 0.0038 | – | 24576 | – |
| 5 | – | – | 0.0091 | 0.0047 | – | 16384 | – |
| 6 | – | – | 0.0560 | – | backward_elimination 0.0048, best_party 0.0043, cost_aware 0.0047, diversity_selection 0.0098, dynamic_selection 0.0084, equal_weights 0.0073, exhaustive_selection 0.0041, forward_selection 0.0043, learned_weights 0.0080, stacking 0.0078, threshold 0.0070, top_k 0.0041 | 151552 | – |
| 7 | – | – | 0.0530 | – | backward_elimination 0.0061, best_party 0.0043, cost_aware 0.0046, diversity_selection 0.0043, dynamic_selection 0.0074, equal_weights 0.0075, exhaustive_selection 0.0041, forward_selection 0.0058, learned_weights 0.0118, stacking 0.0138, threshold 0.0107, top_k 0.0058 | 368640 | – |
| 8 | – | – | 0.0576 | – | backward_elimination 0.0087, best_party 0.0056, cost_aware 0.0045, diversity_selection 0.0048, dynamic_selection 0.0076, equal_weights 0.0072, exhaustive_selection 0.0046, forward_selection 0.0038, learned_weights 0.0102, stacking 0.0104, threshold 0.0104, top_k 0.0108 | 20480 | – |
| 9 | – | – | 0.0041 | 0.0046 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
