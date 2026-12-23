# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87807 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88446 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88446 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88446 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88308 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.04653 | -0.04386 |
| 2 | backward_elimination | 5 | paired | +0.02753 | +0.02632 |
| 2 | best_party | 5 | paired | +0.02753 | +0.02632 |
| 2 | cost_aware | 5 | paired | +0.02753 | +0.02632 |
| 2 | diversity_selection | 5 | paired | +0.02753 | +0.02632 |
| 2 | dynamic_selection | 5 | paired | +0.02753 | +0.02632 |
| 2 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 5 | paired | +0.02753 | +0.02632 |
| 2 | forward_selection | 5 | paired | +0.02753 | +0.02632 |
| 2 | learned_weights | 5 | paired | +0.02753 | +0.02632 |
| 2 | stacking | 5 | paired | +0.02753 | +0.02632 |
| 2 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 2 | top_k | 5 | paired | +0.02753 | +0.02632 |
| 3 | backward_elimination | 8 | paired | +0.01057 | +0.00877 |
| 3 | best_party | 8 | paired | +0.01057 | +0.00877 |
| 3 | cost_aware | 8 | paired | +0.01057 | +0.00877 |
| 3 | diversity_selection | 8 | paired | +0.01057 | +0.00877 |
| 3 | dynamic_selection | 8 | paired | +0.00907 | +0.00877 |
| 3 | equal_weights | 8 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 8 | paired | +0.01057 | +0.00877 |
| 3 | forward_selection | 8 | paired | +0.01057 | +0.00877 |
| 3 | learned_weights | 8 | paired | +0.01057 | +0.00877 |
| 3 | stacking | 8 | paired | +0.00907 | +0.00877 |
| 3 | threshold | 8 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 8 | paired | +0.01057 | +0.00877 |
| 4 | – | 7 | paired | -0.01134 | -0.00877 |
| 6 | backward_elimination | 7 | paired | +0.00897 | +0.00877 |
| 6 | best_party | 7 | paired | -0.01134 | -0.00877 |
| 6 | cost_aware | 7 | paired | -0.01134 | -0.00877 |
| 6 | diversity_selection | 7 | paired | +0.00897 | +0.00877 |
| 6 | dynamic_selection | 7 | paired | -0.01273 | -0.00877 |
| 6 | equal_weights | 7 | paired | +0.00897 | +0.00877 |
| 6 | exhaustive_selection | 7 | paired | +0.00897 | +0.00877 |
| 6 | forward_selection | 7 | paired | +0.00897 | +0.00877 |
| 6 | learned_weights | 7 | paired | -0.00234 | +0.00000 |
| 6 | stacking | 7 | paired | -0.00234 | +0.00000 |
| 6 | threshold | 7 | paired | +0.00897 | +0.00877 |
| 6 | top_k | 7 | paired | +0.00897 | +0.00877 |
| 9 | – | 8 | paired | +0.01057 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00892 | +0.00877 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01192 | +0.01170 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00299 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00796 | +0.00877 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01577 | -0.01462 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00892 | +0.00877 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01142 | +0.01170 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00299 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0136 | 0.0032 | – | 20480 | – |
| 2 | – | – | 0.0657 | – | backward_elimination 0.0041, best_party 0.0105, cost_aware 0.0039, diversity_selection 0.0057, dynamic_selection 0.0089, equal_weights 0.0355, exhaustive_selection 0.0056, forward_selection 0.0046, learned_weights 0.0103, stacking 0.0058, threshold 0.0072, top_k 0.0062 | 348160 | – |
| 3 | – | – | 0.0615 | – | backward_elimination 0.0079, best_party 0.0109, cost_aware 0.0053, diversity_selection 0.0050, dynamic_selection 0.0078, equal_weights 0.0099, exhaustive_selection 0.0079, forward_selection 0.0061, learned_weights 0.0074, stacking 0.0156, threshold 0.0096, top_k 0.0068 | 24576 | – |
| 4 | – | – | 0.0127 | 0.0032 | – | 16384 | – |
| 5 | – | – | 0.0040 | 0.0027 | – | – | – |
| 6 | – | – | 0.0736 | – | backward_elimination 0.0056, best_party 0.0033, cost_aware 0.0040, diversity_selection 0.0098, dynamic_selection 0.0116, equal_weights 0.0105, exhaustive_selection 0.0063, forward_selection 0.0094, learned_weights 0.0073, stacking 0.0073, threshold 0.0084, top_k 0.0095 | 20480 | – |
| 7 | – | – | 0.0032 | 0.0021 | – | – | – |
| 8 | – | – | 0.0032 | 0.0023 | – | – | – |
| 9 | – | – | 0.0163 | 0.0036 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
