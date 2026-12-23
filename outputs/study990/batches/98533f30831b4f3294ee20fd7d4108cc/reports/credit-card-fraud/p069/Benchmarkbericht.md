# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77864 | 0.99919 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86120 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73447 | 0.99909 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.75721 | 0.99914 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60685 | 0.99884 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65704 | 0.99893 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00483 | +0.00002 |
| 1 | best_party | 4 | paired | +0.00483 | +0.00002 |
| 1 | cost_aware | 4 | paired | +0.00483 | +0.00002 |
| 1 | diversity_selection | 4 | paired | +0.00483 | +0.00002 |
| 1 | dynamic_selection | 4 | paired | -0.11324 | -0.00033 |
| 1 | equal_weights | 4 | paired | -0.09300 | -0.00028 |
| 1 | exhaustive_selection | 4 | paired | +0.00483 | +0.00002 |
| 1 | forward_selection | 4 | paired | +0.00483 | +0.00002 |
| 1 | learned_weights | 4 | paired | +0.00483 | +0.00002 |
| 1 | stacking | 4 | paired | -0.03068 | -0.00011 |
| 1 | threshold | 4 | paired | +0.00483 | +0.00002 |
| 1 | top_k | 4 | paired | +0.00483 | +0.00002 |
| 2 | – | 7 | paired | +0.00929 | +0.00004 |
| 3 | backward_elimination | 7 | paired | +0.00929 | +0.00004 |
| 3 | best_party | 7 | paired | +0.00929 | +0.00004 |
| 3 | cost_aware | 7 | paired | +0.00929 | +0.00004 |
| 3 | diversity_selection | 7 | paired | +0.00929 | +0.00004 |
| 3 | dynamic_selection | 7 | paired | -0.16700 | -0.00047 |
| 3 | equal_weights | 7 | paired | -0.14425 | -0.00042 |
| 3 | exhaustive_selection | 7 | paired | +0.00929 | +0.00004 |
| 3 | forward_selection | 7 | paired | +0.00929 | +0.00004 |
| 3 | learned_weights | 7 | paired | +0.00929 | +0.00004 |
| 3 | stacking | 7 | paired | -0.05680 | -0.00019 |
| 3 | threshold | 7 | paired | +0.00929 | +0.00004 |
| 3 | top_k | 7 | paired | +0.00929 | +0.00004 |
| 5 | backward_elimination | 8 | paired | +0.00475 | +0.00002 |
| 5 | best_party | 8 | paired | +0.00475 | +0.00002 |
| 5 | cost_aware | 8 | paired | +0.00475 | +0.00002 |
| 5 | diversity_selection | 8 | paired | +0.00475 | +0.00002 |
| 5 | dynamic_selection | 8 | paired | -0.28986 | -0.00070 |
| 5 | equal_weights | 8 | paired | -0.23968 | -0.00061 |
| 5 | exhaustive_selection | 8 | paired | +0.00475 | +0.00002 |
| 5 | forward_selection | 8 | paired | +0.00475 | +0.00002 |
| 5 | learned_weights | 8 | paired | +0.00475 | +0.00002 |
| 5 | stacking | 8 | paired | -0.00974 | -0.00004 |
| 5 | threshold | 8 | paired | +0.00475 | +0.00002 |
| 5 | top_k | 8 | paired | +0.00475 | +0.00002 |
| 6 | – | 8 | paired | +0.00475 | +0.00002 |
| 9 | – | 4 | paired | +0.00483 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03240 | -0.00011 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.19003 | -0.00050 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.15898 | -0.00044 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00629 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 156.6245 | – | backward_elimination 0.3234, best_party 0.3322, cost_aware 0.3325, diversity_selection 0.3216, dynamic_selection 0.7372, equal_weights 0.7263, exhaustive_selection 0.3467, forward_selection 0.3452, learned_weights 0.5697, stacking 0.5486, threshold 0.3093, top_k 0.2819 | 10907648 | – |
| 2 | – | – | 0.0669 | 0.4253 | – | 9392128 | – |
| 3 | – | – | 148.9634 | – | backward_elimination 0.2840, best_party 0.2750, cost_aware 0.2494, diversity_selection 0.2494, dynamic_selection 0.4723, equal_weights 0.4616, exhaustive_selection 0.2546, forward_selection 0.2372, learned_weights 0.5194, stacking 0.4740, threshold 0.2276, top_k 0.3032 | 10321920 | – |
| 4 | – | – | 120.0969 | 0.5581 | – | – | – |
| 5 | – | – | 171.1408 | – | backward_elimination 0.2483, best_party 0.2372, cost_aware 0.2284, diversity_selection 0.2307, dynamic_selection 0.4469, equal_weights 0.4431, exhaustive_selection 0.2402, forward_selection 0.2372, learned_weights 0.4414, stacking 0.4580, threshold 0.2312, top_k 0.2427 | 10715136 | – |
| 6 | – | – | 0.0897 | 0.5431 | – | 9822208 | – |
| 7 | – | – | 120.4090 | 0.4227 | – | – | – |
| 8 | – | – | 132.2042 | 0.5048 | – | – | – |
| 9 | – | – | 0.1001 | 0.6302 | – | 13230080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
