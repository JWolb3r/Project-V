# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | random_forest | 42 | central | identity / 1 | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49414 | 0.91921 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 5 | home-credit-default-risk | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | random_forest | 456 | central | identity / 1 | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49722 | 0.91935 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 123 | central | identity / 1 | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49734 | 0.91885 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00000 | +0.00000 |
| 3 | – | 6 | paired | +0.00021 | +0.00002 |
| 4 | backward_elimination | 6 | paired | +0.00021 | +0.00002 |
| 4 | best_party | 6 | paired | +0.00021 | +0.00002 |
| 4 | cost_aware | 6 | paired | +0.00021 | +0.00002 |
| 4 | diversity_selection | 6 | paired | +0.00021 | +0.00002 |
| 4 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 6 | paired | +0.00021 | +0.00002 |
| 4 | forward_selection | 6 | paired | +0.00021 | +0.00002 |
| 4 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 6 | paired | +0.01517 | -0.00007 |
| 4 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 6 | paired | +0.00021 | +0.00002 |
| 5 | – | 8 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 8 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 8 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 8 | paired | +0.01825 | +0.00008 |
| 7 | threshold | 8 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 8 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 1 | paired | +0.01837 | -0.00042 |
| 9 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 1 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01726 | -0.00014 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00001 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00000 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 23.4977 | 0.6782 | – | – | – |
| 2 | – | – | 0.0562 | 0.4969 | – | – | – |
| 3 | – | – | 0.0456 | 0.6784 | – | – | – |
| 4 | – | – | 33.6252 | – | backward_elimination 0.5584, best_party 0.4120, cost_aware 0.3850, diversity_selection 0.3675, dynamic_selection 1.1462, equal_weights 1.1263, exhaustive_selection 0.3751, forward_selection 0.3764, learned_weights 1.1070, stacking 1.1060, threshold 1.2264, top_k 0.3832 | – | – |
| 5 | – | – | 0.0493 | 0.4810 | – | – | – |
| 6 | – | – | 21.4537 | 0.6410 | – | – | – |
| 7 | – | – | 39.5402 | – | backward_elimination 0.3703, best_party 0.3748, cost_aware 0.3719, diversity_selection 0.4132, dynamic_selection 1.1303, equal_weights 1.1029, exhaustive_selection 0.3709, forward_selection 0.3834, learned_weights 1.1184, stacking 1.1830, threshold 1.1688, top_k 0.3848 | – | – |
| 8 | – | – | 22.5708 | 0.6789 | – | – | – |
| 9 | – | – | 37.9388 | – | backward_elimination 0.3490, best_party 0.3520, cost_aware 0.3363, diversity_selection 0.3351, dynamic_selection 1.1307, equal_weights 1.1095, exhaustive_selection 0.3549, forward_selection 0.3374, learned_weights 1.1077, stacking 1.1600, threshold 1.1032, top_k 0.3408 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
