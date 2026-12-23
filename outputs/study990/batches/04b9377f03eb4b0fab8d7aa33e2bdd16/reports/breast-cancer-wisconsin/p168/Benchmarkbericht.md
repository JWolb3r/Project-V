# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92205 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92205 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92205 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92205 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98133 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98133 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98133 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 1.00000 | 1.00000 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.99062 | 0.99123 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98133 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98133 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.99062 | 0.99123 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.99062 | 0.99123 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02787 | -0.02632 |
| 5 | – | 2 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 2 | paired | +0.51866 | +0.28070 |
| 6 | best_party | 2 | paired | +0.52574 | +0.28947 |
| 6 | cost_aware | 2 | paired | +0.52574 | +0.28947 |
| 6 | diversity_selection | 2 | paired | +0.53495 | +0.29825 |
| 6 | dynamic_selection | 2 | paired | +0.53495 | +0.29825 |
| 6 | equal_weights | 2 | paired | +0.53495 | +0.29825 |
| 6 | exhaustive_selection | 2 | paired | +0.51866 | +0.28070 |
| 6 | forward_selection | 2 | paired | +0.51866 | +0.28070 |
| 6 | learned_weights | 2 | paired | +0.52574 | +0.28947 |
| 6 | stacking | 2 | paired | +0.53495 | +0.29825 |
| 6 | threshold | 2 | paired | +0.51866 | +0.28070 |
| 6 | top_k | 2 | paired | +0.51866 | +0.28070 |
| 7 | backward_elimination | 4 | paired | +0.00947 | +0.00877 |
| 7 | best_party | 4 | paired | -0.02787 | -0.02632 |
| 7 | cost_aware | 4 | paired | +0.00947 | +0.00877 |
| 7 | diversity_selection | 4 | paired | +0.00947 | +0.00877 |
| 7 | dynamic_selection | 4 | paired | +0.02814 | +0.02632 |
| 7 | equal_weights | 4 | paired | +0.01876 | +0.01754 |
| 7 | exhaustive_selection | 4 | paired | +0.00947 | +0.00877 |
| 7 | forward_selection | 4 | paired | +0.00947 | +0.00877 |
| 7 | learned_weights | 4 | paired | -0.01876 | -0.01754 |
| 7 | stacking | 4 | paired | +0.01876 | +0.01754 |
| 7 | threshold | 4 | paired | +0.01876 | +0.01754 |
| 7 | top_k | 4 | paired | +0.01876 | +0.01754 |
| 8 | – | 3 | paired | -0.02902 | -0.02632 |
| 9 | backward_elimination | 3 | paired | -0.02902 | -0.02632 |
| 9 | best_party | 3 | paired | -0.02902 | -0.02632 |
| 9 | cost_aware | 3 | paired | -0.02902 | -0.02632 |
| 9 | diversity_selection | 3 | paired | -0.02902 | -0.02632 |
| 9 | dynamic_selection | 3 | paired | -0.02902 | -0.02632 |
| 9 | equal_weights | 3 | paired | -0.03892 | -0.03509 |
| 9 | exhaustive_selection | 3 | paired | -0.02902 | -0.02632 |
| 9 | forward_selection | 3 | paired | -0.02902 | -0.02632 |
| 9 | learned_weights | 3 | paired | -0.02902 | -0.02632 |
| 9 | stacking | 3 | paired | -0.02902 | -0.02632 |
| 9 | threshold | 3 | paired | -0.00929 | -0.00877 |
| 9 | top_k | 3 | paired | -0.02902 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.17604 | +0.09649 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.16637 | +0.08772 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.16946 | +0.09064 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.16637 | +0.08772 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.17180 | +0.09357 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.15628 | +0.07895 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.17802 | +0.09942 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.16873 | +0.09064 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.15932 | +0.08187 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.17490 | +0.09649 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.16637 | +0.08772 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.17160 | +0.09357 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01897 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0112 | 0.0038 | – | 16384 | – |
| 2 | – | – | 0.0063 | 0.0024 | – | – | – |
| 3 | – | – | 0.0205 | 0.0020 | – | – | – |
| 4 | – | – | 0.0251 | 0.0036 | – | – | – |
| 5 | – | – | 0.0106 | 0.0047 | – | 16384 | – |
| 6 | – | – | 0.2925 | – | backward_elimination 0.0077, best_party 0.0031, cost_aware 0.0027, diversity_selection 0.0063, dynamic_selection 0.0080, equal_weights 0.0095, exhaustive_selection 0.0068, forward_selection 0.0080, learned_weights 0.0065, stacking 0.0098, threshold 0.0093, top_k 0.0080 | 20480 | – |
| 7 | – | – | 0.5505 | – | backward_elimination 0.0051, best_party 0.0026, cost_aware 0.0065, diversity_selection 0.0052, dynamic_selection 0.0126, equal_weights 0.0072, exhaustive_selection 0.0044, forward_selection 0.0082, learned_weights 0.0064, stacking 0.0108, threshold 0.0094, top_k 0.0063 | 20480 | – |
| 8 | – | – | 0.0131 | 0.0043 | – | 28672 | – |
| 9 | – | – | 0.1999 | – | backward_elimination 0.0044, best_party 0.0042, cost_aware 0.0038, diversity_selection 0.0067, dynamic_selection 0.0093, equal_weights 0.0118, exhaustive_selection 0.0057, forward_selection 0.0048, learned_weights 0.0173, stacking 0.0119, threshold 0.0073, top_k 0.0041 | 548864 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
