# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96266 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00974 | -0.00877 |
| 1 | best_party | 8 | paired | -0.00903 | -0.00877 |
| 1 | cost_aware | 8 | paired | -0.00903 | -0.00877 |
| 1 | diversity_selection | 8 | paired | -0.00974 | -0.00877 |
| 1 | dynamic_selection | 8 | paired | -0.01960 | -0.01754 |
| 1 | equal_weights | 8 | paired | -0.00974 | -0.00877 |
| 1 | exhaustive_selection | 8 | paired | -0.00974 | -0.00877 |
| 1 | forward_selection | 8 | paired | -0.00974 | -0.00877 |
| 1 | learned_weights | 8 | paired | -0.00903 | -0.00877 |
| 1 | stacking | 8 | paired | -0.01053 | -0.00877 |
| 1 | threshold | 8 | paired | -0.00974 | -0.00877 |
| 1 | top_k | 8 | paired | -0.00974 | -0.00877 |
| 2 | backward_elimination | 3 | paired | +0.00955 | +0.00877 |
| 2 | best_party | 3 | paired | +0.00955 | +0.00877 |
| 2 | cost_aware | 3 | paired | +0.00955 | +0.00877 |
| 2 | diversity_selection | 3 | paired | +0.00955 | +0.00877 |
| 2 | dynamic_selection | 3 | paired | -0.01024 | -0.00877 |
| 2 | equal_weights | 3 | paired | -0.00047 | +0.00000 |
| 2 | exhaustive_selection | 3 | paired | +0.00955 | +0.00877 |
| 2 | forward_selection | 3 | paired | +0.00955 | +0.00877 |
| 2 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 2 | threshold | 3 | paired | -0.00047 | +0.00000 |
| 2 | top_k | 3 | paired | +0.00955 | +0.00877 |
| 4 | – | 3 | paired | +0.00955 | +0.00877 |
| 6 | – | 8 | paired | -0.00903 | -0.00877 |
| 7 | – | 5 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00006 | +0.00000 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00301 | -0.00292 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00340 | -0.00292 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00351 | -0.00292 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00006 | +0.00000 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00018 | +0.00000 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00340 | -0.00292 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00006 | +0.00000 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00018 | +0.00000 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00006 | +0.00000 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00006 | +0.00000 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00995 | -0.00877 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00018 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5148 | – | backward_elimination 0.0194, best_party 0.0130, cost_aware 0.0147, diversity_selection 0.0177, dynamic_selection 0.0171, equal_weights 0.0242, exhaustive_selection 0.0225, forward_selection 0.0177, learned_weights 0.0179, stacking 0.0165, threshold 0.0205, top_k 0.0209 | 20480 | – |
| 2 | – | – | 0.4534 | – | backward_elimination 0.0112, best_party 0.0088, cost_aware 0.0090, diversity_selection 0.0091, dynamic_selection 0.0225, equal_weights 0.0173, exhaustive_selection 0.0085, forward_selection 0.0083, learned_weights 0.0179, stacking 0.0174, threshold 0.0173, top_k 0.0099 | 24576 | – |
| 3 | – | – | 0.1871 | 0.0087 | – | – | – |
| 4 | – | – | 0.0335 | 0.0164 | – | 16384 | – |
| 5 | – | – | 0.1860 | 0.0178 | – | – | – |
| 6 | – | – | 0.0409 | 0.0146 | – | 16384 | – |
| 7 | – | – | 0.0395 | 0.0127 | – | 20480 | – |
| 8 | – | – | 0.1828 | 0.0102 | – | – | – |
| 9 | – | – | 0.4679 | – | backward_elimination 0.0096, best_party 0.0118, cost_aware 0.0084, diversity_selection 0.0079, dynamic_selection 0.0156, equal_weights 0.0169, exhaustive_selection 0.0082, forward_selection 0.0085, learned_weights 0.0158, stacking 0.0163, threshold 0.0177, top_k 0.0079 | 266240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
