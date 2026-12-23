# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.98133 | 0.98246 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38710 | 0.63158 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 7 | paired | -0.00920 | -0.00877 |
| 1 | cost_aware | 7 | paired | -0.00920 | -0.00877 |
| 1 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 7 | paired | +0.00947 | +0.00877 |
| 1 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 7 | paired | -0.00920 | -0.00877 |
| 1 | stacking | 7 | paired | -0.00920 | -0.00877 |
| 1 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 1 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 2 | backward_elimination | 5 | paired | +0.54660 | +0.30702 |
| 2 | best_party | 5 | paired | +0.54660 | +0.30702 |
| 2 | cost_aware | 5 | paired | +0.54660 | +0.30702 |
| 2 | diversity_selection | 5 | paired | +0.55636 | +0.31579 |
| 2 | dynamic_selection | 5 | paired | +0.56448 | +0.32456 |
| 2 | equal_weights | 5 | paired | +0.55636 | +0.31579 |
| 2 | exhaustive_selection | 5 | paired | +0.54660 | +0.30702 |
| 2 | forward_selection | 5 | paired | +0.54660 | +0.30702 |
| 2 | learned_weights | 5 | paired | +0.54660 | +0.30702 |
| 2 | stacking | 5 | paired | +0.56448 | +0.32456 |
| 2 | threshold | 5 | paired | +0.55636 | +0.31579 |
| 2 | top_k | 5 | paired | +0.54660 | +0.30702 |
| 3 | – | 6 | paired | -0.59405 | -0.35088 |
| 4 | – | 7 | paired | -0.00028 | +0.00000 |
| 8 | – | 5 | paired | +0.54660 | +0.30702 |
| 9 | backward_elimination | 6 | paired | -0.59405 | -0.35088 |
| 9 | best_party | 6 | paired | -0.59405 | -0.35088 |
| 9 | cost_aware | 6 | paired | -0.59405 | -0.35088 |
| 9 | diversity_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | dynamic_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | equal_weights | 6 | paired | -0.59405 | -0.35088 |
| 9 | exhaustive_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | forward_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | learned_weights | 6 | paired | -0.59405 | -0.35088 |
| 9 | stacking | 6 | paired | -0.59405 | -0.35088 |
| 9 | threshold | 6 | paired | -0.59405 | -0.35088 |
| 9 | top_k | 6 | paired | -0.59405 | -0.35088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01293 | -0.01170 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01889 | -0.01754 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01591 | -0.01462 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01257 | -0.01170 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01889 | -0.01754 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01257 | -0.01170 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01257 | -0.01170 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00670 | -0.00585 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01889 | -0.01754 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01582 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2247 | – | backward_elimination 0.0064, best_party 0.0036, cost_aware 0.0032, diversity_selection 0.0054, dynamic_selection 0.0073, equal_weights 0.0056, exhaustive_selection 0.0066, forward_selection 0.0121, learned_weights 0.0099, stacking 0.0104, threshold 0.0087, top_k 0.0109 | 61440 | – |
| 2 | – | – | 0.0992 | – | backward_elimination 0.0057, best_party 0.0040, cost_aware 0.0036, diversity_selection 0.0055, dynamic_selection 0.0059, equal_weights 0.0103, exhaustive_selection 0.0056, forward_selection 0.0047, learned_weights 0.0072, stacking 0.0093, threshold 0.0105, top_k 0.0176 | 20480 | – |
| 3 | – | – | 0.0091 | 0.0029 | – | 20480 | – |
| 4 | – | – | 0.0145 | 0.0029 | – | 20480 | – |
| 5 | – | – | 0.0056 | 0.0020 | – | – | – |
| 6 | – | – | 0.0233 | 0.0022 | – | – | – |
| 7 | – | – | 0.0243 | 0.0029 | – | – | – |
| 8 | – | – | 0.0116 | 0.0040 | – | 16384 | – |
| 9 | – | – | 0.0739 | – | backward_elimination 0.0034, best_party 0.0037, cost_aware 0.0035, diversity_selection 0.0050, dynamic_selection 0.0106, equal_weights 0.0096, exhaustive_selection 0.0045, forward_selection 0.0054, learned_weights 0.0194, stacking 0.0057, threshold 0.0074, top_k 0.0057 | 204800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
