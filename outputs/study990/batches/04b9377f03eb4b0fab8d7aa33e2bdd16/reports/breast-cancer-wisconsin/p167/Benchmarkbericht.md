# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.98133 | 0.98246 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.98133 | 0.98246 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.98133 | 0.98246 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 1.00000 | 1.00000 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.98133 | 0.98246 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.98133 | 0.98246 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.99062 | 0.99123 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.99062 | 0.99123 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92205 | 0.92982 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92205 | 0.92982 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92205 | 0.92982 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92205 | 0.92982 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90575 | 0.91228 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02902 | -0.02632 |
| 2 | – | 3 | paired | +0.00000 | +0.00000 |
| 6 | – | 5 | paired | -0.02787 | -0.02632 |
| 7 | backward_elimination | 4 | paired | -0.02902 | -0.02632 |
| 7 | best_party | 4 | paired | -0.02902 | -0.02632 |
| 7 | cost_aware | 4 | paired | -0.02902 | -0.02632 |
| 7 | diversity_selection | 4 | paired | -0.02902 | -0.02632 |
| 7 | dynamic_selection | 4 | paired | -0.02902 | -0.02632 |
| 7 | equal_weights | 4 | paired | -0.03892 | -0.03509 |
| 7 | exhaustive_selection | 4 | paired | -0.02902 | -0.02632 |
| 7 | forward_selection | 4 | paired | -0.02902 | -0.02632 |
| 7 | learned_weights | 4 | paired | -0.02902 | -0.02632 |
| 7 | stacking | 4 | paired | -0.02902 | -0.02632 |
| 7 | threshold | 4 | paired | -0.00929 | -0.00877 |
| 7 | top_k | 4 | paired | -0.02902 | -0.02632 |
| 8 | backward_elimination | 5 | paired | +0.00947 | +0.00877 |
| 8 | best_party | 5 | paired | -0.02787 | -0.02632 |
| 8 | cost_aware | 5 | paired | +0.00947 | +0.00877 |
| 8 | diversity_selection | 5 | paired | +0.00947 | +0.00877 |
| 8 | dynamic_selection | 5 | paired | +0.02814 | +0.02632 |
| 8 | equal_weights | 5 | paired | +0.01876 | +0.01754 |
| 8 | exhaustive_selection | 5 | paired | +0.00947 | +0.00877 |
| 8 | forward_selection | 5 | paired | +0.00947 | +0.00877 |
| 8 | learned_weights | 5 | paired | -0.01876 | -0.01754 |
| 8 | stacking | 5 | paired | +0.01876 | +0.01754 |
| 8 | threshold | 5 | paired | +0.01876 | +0.01754 |
| 8 | top_k | 5 | paired | +0.01876 | +0.01754 |
| 9 | backward_elimination | 3 | paired | +0.51866 | +0.28070 |
| 9 | best_party | 3 | paired | +0.52574 | +0.28947 |
| 9 | cost_aware | 3 | paired | +0.52574 | +0.28947 |
| 9 | diversity_selection | 3 | paired | +0.53495 | +0.29825 |
| 9 | dynamic_selection | 3 | paired | +0.53495 | +0.29825 |
| 9 | equal_weights | 3 | paired | +0.53495 | +0.29825 |
| 9 | exhaustive_selection | 3 | paired | +0.51866 | +0.28070 |
| 9 | forward_selection | 3 | paired | +0.51866 | +0.28070 |
| 9 | learned_weights | 3 | paired | +0.52574 | +0.28947 |
| 9 | stacking | 3 | paired | +0.53495 | +0.29825 |
| 9 | threshold | 3 | paired | +0.51866 | +0.28070 |
| 9 | top_k | 3 | paired | +0.51866 | +0.28070 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.17160 | +0.09357 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.16637 | +0.08772 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.17490 | +0.09649 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.17802 | +0.09942 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.17180 | +0.09357 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.15628 | +0.07895 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01897 | -0.01754 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.16946 | +0.09064 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.16637 | +0.08772 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.15932 | +0.08187 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.16873 | +0.09064 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.16637 | +0.08772 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.17604 | +0.09649 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0133 | 0.0044 | – | 24576 | – |
| 2 | – | – | 0.0114 | 0.0043 | – | 16384 | – |
| 3 | – | – | 0.0094 | 0.0033 | – | – | – |
| 4 | – | – | 0.0215 | 0.0023 | – | – | – |
| 5 | – | – | 0.0249 | 0.0034 | – | – | – |
| 6 | – | – | 0.0136 | 0.0037 | – | 16384 | – |
| 7 | – | – | 0.1509 | – | backward_elimination 0.0033, best_party 0.0045, cost_aware 0.0042, diversity_selection 0.0053, dynamic_selection 0.0109, equal_weights 0.0092, exhaustive_selection 0.0051, forward_selection 0.0049, learned_weights 0.0105, stacking 0.0072, threshold 0.0070, top_k 0.0045 | 204800 | – |
| 8 | – | – | 0.5495 | – | backward_elimination 0.0067, best_party 0.0039, cost_aware 0.0067, diversity_selection 0.0065, dynamic_selection 0.0068, equal_weights 0.0091, exhaustive_selection 0.0047, forward_selection 0.0068, learned_weights 0.0108, stacking 0.0075, threshold 0.0097, top_k 0.0100 | 20480 | – |
| 9 | – | – | 0.2384 | – | backward_elimination 0.0085, best_party 0.0032, cost_aware 0.0028, diversity_selection 0.0089, dynamic_selection 0.0109, equal_weights 0.0083, exhaustive_selection 0.0086, forward_selection 0.0070, learned_weights 0.0106, stacking 0.0129, threshold 0.0062, top_k 0.0046 | 233472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
