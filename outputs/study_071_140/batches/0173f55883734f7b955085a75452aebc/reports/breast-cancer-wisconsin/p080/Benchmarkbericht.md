# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90665 | 0.91228 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90665 | 0.91228 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90665 | 0.91228 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90665 | 0.91228 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02770 | -0.02632 |
| 3 | backward_elimination | 6 | paired | -0.03752 | -0.03509 |
| 3 | best_party | 6 | paired | -0.03752 | -0.03509 |
| 3 | cost_aware | 6 | paired | -0.03752 | -0.03509 |
| 3 | diversity_selection | 6 | paired | +0.00838 | +0.00877 |
| 3 | dynamic_selection | 6 | paired | -0.01024 | -0.00877 |
| 3 | equal_weights | 6 | paired | -0.00098 | +0.00000 |
| 3 | exhaustive_selection | 6 | paired | -0.03752 | -0.03509 |
| 3 | forward_selection | 6 | paired | -0.03752 | -0.03509 |
| 3 | learned_weights | 6 | paired | -0.03752 | -0.03509 |
| 3 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 6 | paired | -0.03752 | -0.03509 |
| 3 | top_k | 6 | paired | -0.03752 | -0.03509 |
| 4 | backward_elimination | 5 | paired | -0.01876 | -0.01754 |
| 4 | best_party | 5 | paired | -0.02770 | -0.02632 |
| 4 | cost_aware | 5 | paired | -0.02770 | -0.02632 |
| 4 | diversity_selection | 5 | paired | -0.01876 | -0.01754 |
| 4 | dynamic_selection | 5 | paired | -0.00137 | +0.00000 |
| 4 | equal_weights | 5 | paired | -0.02052 | -0.01754 |
| 4 | exhaustive_selection | 5 | paired | -0.01876 | -0.01754 |
| 4 | forward_selection | 5 | paired | -0.01876 | -0.01754 |
| 4 | learned_weights | 5 | paired | -0.02770 | -0.02632 |
| 4 | stacking | 5 | paired | -0.02052 | -0.01754 |
| 4 | threshold | 5 | paired | -0.02052 | -0.01754 |
| 4 | top_k | 5 | paired | -0.01876 | -0.01754 |
| 7 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 2 | paired | +0.00042 | +0.00000 |
| 7 | dynamic_selection | 2 | paired | -0.00936 | -0.00877 |
| 7 | equal_weights | 2 | paired | -0.00885 | -0.00877 |
| 7 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 2 | paired | -0.00885 | -0.00877 |
| 7 | top_k | 2 | paired | +0.00000 | +0.00000 |
| 8 | – | 6 | paired | -0.03752 | -0.03509 |
| 9 | – | 2 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00699 | -0.00585 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00332 | -0.00292 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01011 | -0.00877 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02229 | -0.02047 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00684 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0073 | 0.0032 | – | – | – |
| 2 | – | – | 0.0557 | 0.0034 | – | – | – |
| 3 | – | – | 0.1809 | – | backward_elimination 0.0041, best_party 0.0036, cost_aware 0.0034, diversity_selection 0.0065, dynamic_selection 0.0101, equal_weights 0.0099, exhaustive_selection 0.0034, forward_selection 0.0033, learned_weights 0.0096, stacking 0.0098, threshold 0.0065, top_k 0.0033 | – | – |
| 4 | – | – | 0.1815 | – | backward_elimination 0.0067, best_party 0.0034, cost_aware 0.0031, diversity_selection 0.0069, dynamic_selection 0.0099, equal_weights 0.0094, exhaustive_selection 0.0064, forward_selection 0.0067, learned_weights 0.0095, stacking 0.0098, threshold 0.0097, top_k 0.0073 | – | – |
| 5 | – | – | 0.0551 | 0.0029 | – | – | – |
| 6 | – | – | 0.0547 | 0.0029 | – | – | – |
| 7 | – | – | 0.1836 | – | backward_elimination 0.0035, best_party 0.0034, cost_aware 0.0033, diversity_selection 0.0066, dynamic_selection 0.0100, equal_weights 0.0099, exhaustive_selection 0.0033, forward_selection 0.0033, learned_weights 0.0098, stacking 0.0098, threshold 0.0098, top_k 0.0035 | – | – |
| 8 | – | – | 0.0071 | 0.0033 | – | – | – |
| 9 | – | – | 0.0075 | 0.0034 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
