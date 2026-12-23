# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73447 | 0.99909 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.75721 | 0.99914 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84467 | 0.99937 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 1 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 2 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 4 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60685 | 0.99884 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65704 | 0.99893 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88697 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91075 | 0.99960 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.77864 | 0.99919 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79888 | 0.99925 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00929 | +0.00004 |
| 1 | best_party | 4 | paired | +0.00929 | +0.00004 |
| 1 | cost_aware | 4 | paired | +0.00929 | +0.00004 |
| 1 | diversity_selection | 4 | paired | +0.00929 | +0.00004 |
| 1 | dynamic_selection | 4 | paired | -0.16700 | -0.00047 |
| 1 | equal_weights | 4 | paired | -0.14425 | -0.00042 |
| 1 | exhaustive_selection | 4 | paired | +0.00929 | +0.00004 |
| 1 | forward_selection | 4 | paired | +0.00929 | +0.00004 |
| 1 | learned_weights | 4 | paired | +0.00929 | +0.00004 |
| 1 | stacking | 4 | paired | -0.05680 | -0.00019 |
| 1 | threshold | 4 | paired | +0.00929 | +0.00004 |
| 1 | top_k | 4 | paired | +0.00929 | +0.00004 |
| 2 | – | 3 | paired | +0.00483 | +0.00002 |
| 6 | backward_elimination | 5 | paired | +0.00475 | +0.00002 |
| 6 | best_party | 5 | paired | +0.00475 | +0.00002 |
| 6 | cost_aware | 5 | paired | +0.00475 | +0.00002 |
| 6 | diversity_selection | 5 | paired | +0.00475 | +0.00002 |
| 6 | dynamic_selection | 5 | paired | -0.28986 | -0.00070 |
| 6 | equal_weights | 5 | paired | -0.23968 | -0.00061 |
| 6 | exhaustive_selection | 5 | paired | +0.00475 | +0.00002 |
| 6 | forward_selection | 5 | paired | +0.00475 | +0.00002 |
| 6 | learned_weights | 5 | paired | +0.00475 | +0.00002 |
| 6 | stacking | 5 | paired | -0.00974 | -0.00004 |
| 6 | threshold | 5 | paired | +0.00475 | +0.00002 |
| 6 | top_k | 5 | paired | +0.00475 | +0.00002 |
| 7 | – | 5 | paired | +0.00475 | +0.00002 |
| 8 | – | 4 | paired | +0.00929 | +0.00004 |
| 9 | backward_elimination | 3 | paired | +0.00483 | +0.00002 |
| 9 | best_party | 3 | paired | +0.00483 | +0.00002 |
| 9 | cost_aware | 3 | paired | +0.00483 | +0.00002 |
| 9 | diversity_selection | 3 | paired | +0.00483 | +0.00002 |
| 9 | dynamic_selection | 3 | paired | -0.11324 | -0.00033 |
| 9 | equal_weights | 3 | paired | -0.09300 | -0.00028 |
| 9 | exhaustive_selection | 3 | paired | +0.00483 | +0.00002 |
| 9 | forward_selection | 3 | paired | +0.00483 | +0.00002 |
| 9 | learned_weights | 3 | paired | +0.00483 | +0.00002 |
| 9 | stacking | 3 | paired | -0.03068 | -0.00011 |
| 9 | threshold | 3 | paired | +0.00483 | +0.00002 |
| 9 | top_k | 3 | paired | +0.00483 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03240 | -0.00011 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.19003 | -0.00050 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.15898 | -0.00044 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 149.9095 | – | backward_elimination 0.3181, best_party 0.2999, cost_aware 0.2713, diversity_selection 0.2768, dynamic_selection 0.5398, equal_weights 0.5723, exhaustive_selection 0.3485, forward_selection 0.2544, learned_weights 0.4754, stacking 0.5371, threshold 0.2423, top_k 0.2338 | 13938688 | – |
| 2 | – | – | 0.0884 | 0.8003 | – | 13238272 | – |
| 3 | – | – | 120.0988 | 0.4687 | – | – | – |
| 4 | – | – | 119.3213 | 0.4598 | – | – | – |
| 5 | – | – | 128.6658 | 0.4774 | – | – | – |
| 6 | – | – | 172.7508 | – | backward_elimination 0.2334, best_party 0.2521, cost_aware 0.2561, diversity_selection 0.2543, dynamic_selection 0.4960, equal_weights 0.4929, exhaustive_selection 0.2298, forward_selection 0.2341, learned_weights 0.4303, stacking 0.4280, threshold 0.2337, top_k 0.2256 | 11124736 | – |
| 7 | – | – | 0.1015 | 0.6656 | – | 8339456 | – |
| 8 | – | – | 0.0655 | 0.4172 | – | 10588160 | – |
| 9 | – | – | 155.0614 | – | backward_elimination 0.2523, best_party 0.2630, cost_aware 0.2533, diversity_selection 0.2367, dynamic_selection 0.4866, equal_weights 0.4806, exhaustive_selection 0.2448, forward_selection 0.2634, learned_weights 0.4713, stacking 0.4413, threshold 0.2437, top_k 0.2483 | 13402112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
