# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89468 | 0.90351 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89468 | 0.90351 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.02779 | -0.02632 |
| 2 | best_party | 5 | paired | -0.02779 | -0.02632 |
| 2 | cost_aware | 5 | paired | -0.02779 | -0.02632 |
| 2 | diversity_selection | 5 | paired | -0.02850 | -0.02632 |
| 2 | dynamic_selection | 5 | paired | -0.01024 | -0.00877 |
| 2 | equal_weights | 5 | paired | -0.01024 | -0.00877 |
| 2 | exhaustive_selection | 5 | paired | -0.02779 | -0.02632 |
| 2 | forward_selection | 5 | paired | -0.02779 | -0.02632 |
| 2 | learned_weights | 5 | paired | -0.03752 | -0.03509 |
| 2 | stacking | 5 | paired | -0.00965 | -0.00877 |
| 2 | threshold | 5 | paired | -0.01941 | -0.01754 |
| 2 | top_k | 5 | paired | -0.02779 | -0.02632 |
| 4 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 4 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 3 | paired | -0.01876 | -0.01754 |
| 4 | dynamic_selection | 3 | paired | -0.03966 | -0.03509 |
| 4 | equal_weights | 3 | paired | -0.01960 | -0.01754 |
| 4 | exhaustive_selection | 3 | paired | -0.01876 | -0.01754 |
| 4 | forward_selection | 3 | paired | -0.01876 | -0.01754 |
| 4 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 3 | paired | -0.00974 | -0.00877 |
| 4 | threshold | 3 | paired | -0.03966 | -0.03509 |
| 4 | top_k | 3 | paired | -0.01876 | -0.01754 |
| 6 | – | 3 | paired | +0.00000 | +0.00000 |
| 7 | – | 5 | paired | -0.02779 | -0.02632 |
| 8 | – | 1 | paired | +0.00979 | +0.00877 |
| 9 | backward_elimination | 1 | paired | +0.00042 | +0.00000 |
| 9 | best_party | 1 | paired | +0.00979 | +0.00877 |
| 9 | cost_aware | 1 | paired | +0.00042 | +0.00000 |
| 9 | diversity_selection | 1 | paired | +0.00042 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 1 | paired | +0.00042 | +0.00000 |
| 9 | forward_selection | 1 | paired | +0.00042 | +0.00000 |
| 9 | learned_weights | 1 | paired | +0.00979 | +0.00877 |
| 9 | stacking | 1 | paired | +0.01947 | +0.01754 |
| 9 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 1 | paired | +0.00042 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00002 | -0.00000 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00912 | -0.00877 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00912 | -0.00877 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00600 | -0.00585 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01561 | -0.01462 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00924 | -0.00877 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01537 | -0.01462 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01663 | -0.01462 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00995 | -0.00877 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01537 | -0.01462 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01537 | -0.01462 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00600 | -0.00585 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01969 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0560 | 0.0034 | – | – | – |
| 2 | – | – | 0.2774 | – | backward_elimination 0.0040, best_party 0.0036, cost_aware 0.0033, diversity_selection 0.0065, dynamic_selection 0.0161, equal_weights 0.0161, exhaustive_selection 0.0033, forward_selection 0.0033, learned_weights 0.0161, stacking 0.0162, threshold 0.0097, top_k 0.0033 | – | – |
| 3 | – | – | 0.0764 | 0.0032 | – | – | – |
| 4 | – | – | 0.2800 | – | backward_elimination 0.0130, best_party 0.0036, cost_aware 0.0034, diversity_selection 0.0065, dynamic_selection 0.0167, equal_weights 0.0179, exhaustive_selection 0.0067, forward_selection 0.0070, learned_weights 0.0172, stacking 0.0167, threshold 0.0136, top_k 0.0067 | – | – |
| 5 | – | – | 0.0542 | 0.0030 | – | – | – |
| 6 | – | – | 0.0071 | 0.0035 | – | – | – |
| 7 | – | – | 0.0072 | 0.0034 | – | – | – |
| 8 | – | – | 0.0075 | 0.0034 | – | – | – |
| 9 | – | – | 0.2807 | – | backward_elimination 0.0069, best_party 0.0035, cost_aware 0.0069, diversity_selection 0.0070, dynamic_selection 0.0161, equal_weights 0.0163, exhaustive_selection 0.0070, forward_selection 0.0068, learned_weights 0.0163, stacking 0.0160, threshold 0.0161, top_k 0.0068 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
