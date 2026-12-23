# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37631 | 0.68133 |
| 1 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37631 | 0.68133 |
| 1 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38563 | 0.71213 |
| 1 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35985 | 0.70974 |
| 1 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37769 | 0.70333 |
| 1 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43948 | 0.72538 |
| 1 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39071 | 0.71682 |
| 2 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34948 | 0.63391 |
| 3 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 4 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 5 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35882 | 0.65568 |
| 6 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 7 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35952 | 0.63946 |
| 8 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 8 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35952 | 0.63946 |
| 8 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 8 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 8 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36634 | 0.71176 |
| 8 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33870 | 0.70986 |
| 8 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 8 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 8 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35602 | 0.70097 |
| 8 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45002 | 0.73471 |
| 8 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 8 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38090 | 0.70682 |
| 9 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36096 | 0.69041 |
| 9 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36096 | 0.69041 |
| 9 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36096 | 0.69041 |
| 9 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35676 | 0.70548 |
| 9 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35573 | 0.70459 |
| 9 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33212 | 0.70231 |
| 9 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36096 | 0.69041 |
| 9 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36096 | 0.69041 |
| 9 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36135 | 0.69966 |
| 9 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47261 | 0.72736 |
| 9 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35676 | 0.70548 |
| 9 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36096 | 0.69041 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.29706 | +0.22922 |
| 1 | best_party | 6 | paired | +0.28266 | +0.19373 |
| 1 | cost_aware | 6 | paired | +0.28266 | +0.19373 |
| 1 | diversity_selection | 6 | paired | +0.29706 | +0.22922 |
| 1 | dynamic_selection | 6 | paired | +0.29198 | +0.22453 |
| 1 | equal_weights | 6 | paired | +0.26620 | +0.22214 |
| 1 | exhaustive_selection | 6 | paired | +0.29706 | +0.22922 |
| 1 | forward_selection | 6 | paired | +0.29706 | +0.22922 |
| 1 | learned_weights | 6 | paired | +0.28404 | +0.21573 |
| 1 | stacking | 6 | paired | +0.34583 | +0.23777 |
| 1 | threshold | 6 | paired | +0.29706 | +0.22922 |
| 1 | top_k | 6 | paired | +0.29706 | +0.22922 |
| 2 | – | 3 | paired | +0.00413 | -0.11176 |
| 5 | – | 6 | paired | +0.26516 | +0.16808 |
| 7 | – | 4 | paired | -0.10566 | -0.16677 |
| 8 | backward_elimination | 4 | paired | -0.08428 | -0.09940 |
| 8 | best_party | 4 | paired | -0.10566 | -0.16677 |
| 8 | cost_aware | 4 | paired | -0.08428 | -0.09940 |
| 8 | diversity_selection | 4 | paired | -0.08428 | -0.09940 |
| 8 | dynamic_selection | 4 | paired | -0.09884 | -0.09446 |
| 8 | equal_weights | 4 | paired | -0.12648 | -0.09637 |
| 8 | exhaustive_selection | 4 | paired | -0.08428 | -0.09940 |
| 8 | forward_selection | 4 | paired | -0.08428 | -0.09940 |
| 8 | learned_weights | 4 | paired | -0.10916 | -0.10526 |
| 8 | stacking | 4 | paired | -0.01516 | -0.07152 |
| 8 | threshold | 4 | paired | -0.08428 | -0.09940 |
| 8 | top_k | 4 | paired | -0.08428 | -0.09940 |
| 9 | backward_elimination | 3 | paired | +0.01561 | -0.05526 |
| 9 | best_party | 3 | paired | +0.01561 | -0.05526 |
| 9 | cost_aware | 3 | paired | +0.01561 | -0.05526 |
| 9 | diversity_selection | 3 | paired | +0.01140 | -0.04019 |
| 9 | dynamic_selection | 3 | paired | +0.01037 | -0.04108 |
| 9 | equal_weights | 3 | paired | -0.01324 | -0.04336 |
| 9 | exhaustive_selection | 3 | paired | +0.01561 | -0.05526 |
| 9 | forward_selection | 3 | paired | +0.01561 | -0.05526 |
| 9 | learned_weights | 3 | paired | +0.01600 | -0.04601 |
| 9 | stacking | 3 | paired | +0.12726 | -0.01831 |
| 9 | threshold | 3 | paired | +0.01140 | -0.04019 |
| 9 | top_k | 3 | paired | +0.01561 | -0.05526 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06784 | +0.02966 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04216 | +0.02747 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07473 | +0.02988 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07133 | +0.01302 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.15264 | +0.04931 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05454 | -0.03682 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06363 | +0.02149 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06420 | -0.00943 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.07473 | +0.02988 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3472.2940 | – | backward_elimination 0.7452, best_party 0.3779, cost_aware 0.3869, diversity_selection 0.7229, dynamic_selection 1.0279, equal_weights 1.0873, exhaustive_selection 0.5888, forward_selection 0.5983, learned_weights 0.8017, stacking 1.0497, threshold 0.5928, top_k 0.6717 | 20557824 | – |
| 2 | – | – | 0.1806 | 0.8301 | – | 13791232 | – |
| 3 | – | – | 552.6858 | 0.8482 | – | – | – |
| 4 | – | – | 580.8210 | 0.7745 | – | – | – |
| 5 | – | – | 0.1492 | 0.6062 | – | 16011264 | – |
| 6 | – | – | 21.9883 | 0.9214 | – | – | – |
| 7 | – | – | 0.1534 | 0.6354 | – | 13447168 | – |
| 8 | – | – | 1599.3763 | – | backward_elimination 0.6726, best_party 0.3590, cost_aware 0.7202, diversity_selection 0.5170, dynamic_selection 0.9038, equal_weights 0.7766, exhaustive_selection 0.7377, forward_selection 0.7740, learned_weights 0.9963, stacking 1.0148, threshold 0.6926, top_k 0.5903 | 20316160 | – |
| 9 | – | – | 1579.6794 | – | backward_elimination 0.3469, best_party 0.3231, cost_aware 0.3037, diversity_selection 0.5884, dynamic_selection 0.9815, equal_weights 1.1332, exhaustive_selection 0.3219, forward_selection 0.3348, learned_weights 1.2301, stacking 0.8530, threshold 0.6187, top_k 0.3865 | 20307968 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
