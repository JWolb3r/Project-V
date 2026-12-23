# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 2 | paired | -0.01862 | -0.01754 |
| 1 | cost_aware | 2 | paired | -0.01862 | -0.01754 |
| 1 | diversity_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 2 | paired | -0.00936 | -0.00877 |
| 1 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 1 | top_k | 2 | paired | +0.00000 | +0.00000 |
| 3 | – | 4 | paired | -0.01960 | -0.01754 |
| 5 | backward_elimination | 4 | paired | +0.00910 | +0.00877 |
| 5 | best_party | 4 | paired | +0.01829 | +0.01754 |
| 5 | cost_aware | 4 | paired | +0.00910 | +0.00877 |
| 5 | diversity_selection | 4 | paired | +0.00910 | +0.00877 |
| 5 | dynamic_selection | 4 | paired | +0.00910 | +0.00877 |
| 5 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 4 | paired | +0.00910 | +0.00877 |
| 5 | forward_selection | 4 | paired | +0.00910 | +0.00877 |
| 5 | learned_weights | 4 | paired | +0.02756 | +0.02632 |
| 5 | stacking | 4 | paired | -0.00065 | +0.00000 |
| 5 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 4 | paired | +0.00910 | +0.00877 |
| 6 | – | 2 | paired | -0.00936 | -0.00877 |
| 7 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 8 | paired | +0.01876 | +0.01754 |
| 7 | dynamic_selection | 8 | paired | +0.00955 | +0.00877 |
| 7 | equal_weights | 8 | paired | +0.01876 | +0.01754 |
| 7 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 8 | paired | -0.00912 | -0.00877 |
| 7 | stacking | 8 | paired | +0.00955 | +0.00877 |
| 7 | threshold | 8 | paired | +0.01876 | +0.01754 |
| 7 | top_k | 8 | paired | +0.00000 | +0.00000 |
| 9 | – | 8 | paired | -0.01941 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00011 | -0.00000 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00297 | +0.00292 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00622 | +0.00585 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00317 | -0.00292 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00625 | +0.00585 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01612 | -0.01462 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00929 | +0.00877 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00625 | +0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1745 | – | backward_elimination 0.0073, best_party 0.0035, cost_aware 0.0035, diversity_selection 0.0097, dynamic_selection 0.0098, equal_weights 0.0096, exhaustive_selection 0.0065, forward_selection 0.0066, learned_weights 0.0095, stacking 0.0095, threshold 0.0145, top_k 0.0066 | – | – |
| 2 | – | – | 0.0558 | 0.0031 | – | – | – |
| 3 | – | – | 0.0075 | 0.0034 | – | – | – |
| 4 | – | – | 0.0555 | 0.0032 | – | – | – |
| 5 | – | – | 0.1788 | – | backward_elimination 0.0066, best_party 0.0034, cost_aware 0.0068, diversity_selection 0.0068, dynamic_selection 0.0096, equal_weights 0.0097, exhaustive_selection 0.0065, forward_selection 0.0065, learned_weights 0.0096, stacking 0.0098, threshold 0.0096, top_k 0.0065 | – | – |
| 6 | – | – | 0.0074 | 0.0035 | – | – | – |
| 7 | – | – | 0.1754 | – | backward_elimination 0.0034, best_party 0.0033, cost_aware 0.0033, diversity_selection 0.0101, dynamic_selection 0.0099, equal_weights 0.0094, exhaustive_selection 0.0047, forward_selection 0.0035, learned_weights 0.0108, stacking 0.0107, threshold 0.0102, top_k 0.0033 | – | – |
| 8 | – | – | 0.0562 | 0.0032 | – | – | – |
| 9 | – | – | 0.0073 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
