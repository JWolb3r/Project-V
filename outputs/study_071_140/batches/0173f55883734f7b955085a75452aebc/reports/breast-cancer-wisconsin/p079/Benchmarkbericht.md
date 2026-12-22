# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90665 | 0.91228 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 1 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 3 | paired | +0.00042 | +0.00000 |
| 1 | dynamic_selection | 3 | paired | -0.00936 | -0.00877 |
| 1 | equal_weights | 3 | paired | -0.00885 | -0.00877 |
| 1 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 3 | paired | -0.00885 | -0.00877 |
| 1 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 2 | – | 3 | paired | +0.00000 | +0.00000 |
| 4 | – | 6 | paired | -0.02770 | -0.02632 |
| 5 | – | 9 | paired | -0.03752 | -0.03509 |
| 7 | backward_elimination | 9 | paired | -0.03752 | -0.03509 |
| 7 | best_party | 9 | paired | -0.03752 | -0.03509 |
| 7 | cost_aware | 9 | paired | -0.03752 | -0.03509 |
| 7 | diversity_selection | 9 | paired | +0.00838 | +0.00877 |
| 7 | dynamic_selection | 9 | paired | -0.01024 | -0.00877 |
| 7 | equal_weights | 9 | paired | -0.00098 | +0.00000 |
| 7 | exhaustive_selection | 9 | paired | -0.03752 | -0.03509 |
| 7 | forward_selection | 9 | paired | -0.03752 | -0.03509 |
| 7 | learned_weights | 9 | paired | -0.03752 | -0.03509 |
| 7 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 9 | paired | -0.03752 | -0.03509 |
| 7 | top_k | 9 | paired | -0.03752 | -0.03509 |
| 8 | backward_elimination | 6 | paired | -0.01876 | -0.01754 |
| 8 | best_party | 6 | paired | -0.02770 | -0.02632 |
| 8 | cost_aware | 6 | paired | -0.02770 | -0.02632 |
| 8 | diversity_selection | 6 | paired | -0.01876 | -0.01754 |
| 8 | dynamic_selection | 6 | paired | -0.00137 | +0.00000 |
| 8 | equal_weights | 6 | paired | -0.02052 | -0.01754 |
| 8 | exhaustive_selection | 6 | paired | -0.01876 | -0.01754 |
| 8 | forward_selection | 6 | paired | -0.01876 | -0.01754 |
| 8 | learned_weights | 6 | paired | -0.02770 | -0.02632 |
| 8 | stacking | 6 | paired | -0.02052 | -0.01754 |
| 8 | threshold | 6 | paired | -0.02052 | -0.01754 |
| 8 | top_k | 6 | paired | -0.01876 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00699 | -0.00585 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00332 | -0.00292 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02174 | -0.02047 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01011 | -0.00877 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00684 | -0.00585 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02229 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1795 | – | backward_elimination 0.0040, best_party 0.0035, cost_aware 0.0032, diversity_selection 0.0063, dynamic_selection 0.0100, equal_weights 0.0097, exhaustive_selection 0.0035, forward_selection 0.0034, learned_weights 0.0098, stacking 0.0098, threshold 0.0097, top_k 0.0032 | – | – |
| 2 | – | – | 0.0074 | 0.0033 | – | – | – |
| 3 | – | – | 0.0536 | 0.0031 | – | – | – |
| 4 | – | – | 0.0074 | 0.0034 | – | – | – |
| 5 | – | – | 0.0074 | 0.0034 | – | – | – |
| 6 | – | – | 0.0550 | 0.0032 | – | – | – |
| 7 | – | – | 0.1799 | – | backward_elimination 0.0031, best_party 0.0033, cost_aware 0.0033, diversity_selection 0.0066, dynamic_selection 0.0091, equal_weights 0.0093, exhaustive_selection 0.0033, forward_selection 0.0033, learned_weights 0.0097, stacking 0.0100, threshold 0.0066, top_k 0.0032 | – | – |
| 8 | – | – | 0.1841 | – | backward_elimination 0.0067, best_party 0.0034, cost_aware 0.0033, diversity_selection 0.0063, dynamic_selection 0.0099, equal_weights 0.0098, exhaustive_selection 0.0066, forward_selection 0.0066, learned_weights 0.0097, stacking 0.0097, threshold 0.0098, top_k 0.0065 | – | – |
| 9 | – | – | 0.0537 | 0.0031 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
