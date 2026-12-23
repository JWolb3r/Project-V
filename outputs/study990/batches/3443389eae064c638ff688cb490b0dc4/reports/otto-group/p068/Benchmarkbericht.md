# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57517 | 0.73053 |
| 2 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55211 | 0.71905 |
| 2 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52903 | 0.70588 |
| 2 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52903 | 0.70588 |
| 2 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55211 | 0.71905 |
| 2 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57552 | 0.73319 |
| 2 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55211 | 0.71905 |
| 2 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55211 | 0.71905 |
| 2 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55211 | 0.71905 |
| 2 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53645 | 0.71437 |
| 2 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69733 | 0.77190 |
| 2 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52903 | 0.70588 |
| 2 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55211 | 0.71905 |
| 3 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47573 | 0.66475 |
| 4 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52067 | 0.69069 |
| 4 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52067 | 0.69069 |
| 4 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57642 | 0.73117 |
| 4 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54619 | 0.72237 |
| 4 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70163 | 0.76753 |
| 4 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 4 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54451 | 0.71881 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58255 | 0.73344 |
| 6 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49973 | 0.67720 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51318 | 0.67372 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57637 | 0.72713 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55109 | 0.71824 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69052 | 0.76648 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54801 | 0.71728 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.58074 | 0.73093 |
| 9 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41644 | 0.62363 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.03044 | -0.01438 |
| 2 | best_party | 5 | paired | -0.05352 | -0.02755 |
| 2 | cost_aware | 5 | paired | -0.05352 | -0.02755 |
| 2 | diversity_selection | 5 | paired | -0.03044 | -0.01438 |
| 2 | dynamic_selection | 5 | paired | -0.00703 | -0.00024 |
| 2 | equal_weights | 5 | paired | -0.03044 | -0.01438 |
| 2 | exhaustive_selection | 5 | paired | -0.03044 | -0.01438 |
| 2 | forward_selection | 5 | paired | -0.03044 | -0.01438 |
| 2 | learned_weights | 5 | paired | -0.04610 | -0.01907 |
| 2 | stacking | 5 | paired | +0.11477 | +0.03846 |
| 2 | threshold | 5 | paired | -0.05352 | -0.02755 |
| 2 | top_k | 5 | paired | -0.03044 | -0.01438 |
| 3 | – | 1 | paired | -0.09944 | -0.06577 |
| 4 | backward_elimination | 8 | paired | -0.03623 | -0.01212 |
| 4 | best_party | 8 | paired | -0.06007 | -0.04024 |
| 4 | cost_aware | 8 | paired | -0.06007 | -0.04024 |
| 4 | diversity_selection | 8 | paired | -0.03623 | -0.01212 |
| 4 | dynamic_selection | 8 | paired | -0.00432 | +0.00024 |
| 4 | equal_weights | 8 | paired | -0.03623 | -0.01212 |
| 4 | exhaustive_selection | 8 | paired | -0.03623 | -0.01212 |
| 4 | forward_selection | 8 | paired | -0.03623 | -0.01212 |
| 4 | learned_weights | 8 | paired | -0.03455 | -0.00856 |
| 4 | stacking | 8 | paired | +0.12089 | +0.03660 |
| 4 | threshold | 8 | paired | -0.03623 | -0.01212 |
| 4 | top_k | 8 | paired | -0.03623 | -0.01212 |
| 6 | – | 8 | paired | -0.08101 | -0.05373 |
| 7 | backward_elimination | 1 | paired | -0.02716 | -0.01325 |
| 7 | best_party | 1 | paired | -0.06199 | -0.05680 |
| 7 | cost_aware | 1 | paired | -0.02716 | -0.01325 |
| 7 | diversity_selection | 1 | paired | -0.02716 | -0.01325 |
| 7 | dynamic_selection | 1 | paired | +0.00120 | -0.00339 |
| 7 | equal_weights | 1 | paired | -0.02716 | -0.01325 |
| 7 | exhaustive_selection | 1 | paired | -0.02716 | -0.01325 |
| 7 | forward_selection | 1 | paired | -0.02716 | -0.01325 |
| 7 | learned_weights | 1 | paired | -0.02408 | -0.01228 |
| 7 | stacking | 1 | paired | +0.11535 | +0.03596 |
| 7 | threshold | 1 | paired | -0.02716 | -0.01325 |
| 7 | top_k | 1 | paired | -0.02716 | -0.01325 |
| 9 | – | 5 | paired | -0.16611 | -0.10981 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03491 | -0.01331 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00338 | -0.00113 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03897 | -0.01764 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04692 | -0.02701 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.11552 | -0.07644 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03128 | -0.01325 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.11700 | +0.03701 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05853 | -0.04153 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.0739 | 0.3097 | – | – | – |
| 2 | – | – | 7.0820 | – | backward_elimination 0.3921, best_party 0.1897, cost_aware 0.1885, diversity_selection 0.3433, dynamic_selection 0.3523, equal_weights 0.3960, exhaustive_selection 0.3358, forward_selection 0.3639, learned_weights 0.3106, stacking 0.4043, threshold 0.1996, top_k 0.3450 | 11247616 | – |
| 3 | – | – | 0.1597 | 0.2007 | – | 2183168 | – |
| 4 | – | – | 7.6076 | – | backward_elimination 0.3716, best_party 0.1753, cost_aware 0.1688, diversity_selection 0.3249, dynamic_selection 0.3024, equal_weights 0.2900, exhaustive_selection 0.2803, forward_selection 0.2566, learned_weights 0.2748, stacking 0.2532, threshold 0.2519, top_k 0.2447 | 13811712 | – |
| 5 | – | – | 5.1284 | 0.2941 | – | – | – |
| 6 | – | – | 0.1993 | 0.2241 | – | 3768320 | – |
| 7 | – | – | 7.0953 | – | backward_elimination 0.2982, best_party 0.1285, cost_aware 0.2560, diversity_selection 0.2507, dynamic_selection 0.2540, equal_weights 0.2479, exhaustive_selection 0.2970, forward_selection 0.2460, learned_weights 0.2627, stacking 0.2412, threshold 0.2480, top_k 0.2958 | 11853824 | – |
| 8 | – | – | 5.4814 | 0.3655 | – | – | – |
| 9 | – | – | 0.2184 | 0.2807 | – | 2060288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
