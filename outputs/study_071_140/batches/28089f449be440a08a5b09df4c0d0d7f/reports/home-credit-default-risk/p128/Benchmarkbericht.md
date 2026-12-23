# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47937 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51839 | 0.91901 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47917 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51891 | 0.91857 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48094 | 0.91917 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47958 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51860 | 0.91883 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48455 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 9 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48237 | 0.91930 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.01467 | -0.00008 |
| 1 | best_party | 8 | paired | -0.01467 | -0.00008 |
| 1 | cost_aware | 8 | paired | -0.01467 | -0.00008 |
| 1 | diversity_selection | 8 | paired | -0.01467 | -0.00008 |
| 1 | dynamic_selection | 8 | paired | -0.01808 | -0.00011 |
| 1 | equal_weights | 8 | paired | -0.01787 | -0.00010 |
| 1 | exhaustive_selection | 8 | paired | -0.01467 | -0.00008 |
| 1 | forward_selection | 8 | paired | -0.01467 | -0.00008 |
| 1 | learned_weights | 8 | paired | -0.01768 | -0.00011 |
| 1 | stacking | 8 | paired | +0.02134 | -0.00037 |
| 1 | threshold | 8 | paired | -0.01787 | -0.00010 |
| 1 | top_k | 8 | paired | -0.01467 | -0.00008 |
| 4 | – | 2 | paired | -0.01078 | -0.00042 |
| 5 | – | 3 | paired | -0.01546 | -0.00042 |
| 6 | backward_elimination | 3 | paired | -0.01546 | -0.00042 |
| 6 | best_party | 3 | paired | -0.01546 | -0.00042 |
| 6 | cost_aware | 3 | paired | -0.01546 | -0.00042 |
| 6 | diversity_selection | 3 | paired | -0.01546 | -0.00042 |
| 6 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 6 | equal_weights | 3 | paired | -0.01743 | -0.00034 |
| 6 | exhaustive_selection | 3 | paired | -0.01546 | -0.00042 |
| 6 | forward_selection | 3 | paired | -0.01546 | -0.00042 |
| 6 | learned_weights | 3 | paired | -0.01723 | -0.00033 |
| 6 | stacking | 3 | paired | +0.02251 | -0.00102 |
| 6 | threshold | 3 | paired | -0.01743 | -0.00034 |
| 6 | top_k | 3 | paired | -0.01546 | -0.00042 |
| 7 | backward_elimination | 2 | paired | -0.01078 | -0.00042 |
| 7 | best_party | 2 | paired | -0.01078 | -0.00042 |
| 7 | cost_aware | 2 | paired | -0.01078 | -0.00042 |
| 7 | diversity_selection | 2 | paired | -0.01078 | -0.00042 |
| 7 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 7 | equal_weights | 2 | paired | -0.01596 | -0.00046 |
| 7 | exhaustive_selection | 2 | paired | -0.01078 | -0.00042 |
| 7 | forward_selection | 2 | paired | -0.01078 | -0.00042 |
| 7 | learned_weights | 2 | paired | -0.01576 | -0.00044 |
| 7 | stacking | 2 | paired | +0.02326 | -0.00091 |
| 7 | threshold | 2 | paired | -0.01596 | -0.00046 |
| 7 | top_k | 2 | paired | -0.01078 | -0.00042 |
| 9 | – | 8 | paired | -0.01467 | -0.00008 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02237 | -0.00077 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01709 | -0.00030 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01709 | -0.00030 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01689 | -0.00029 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01364 | -0.00031 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3768 | – | backward_elimination 0.1624, best_party 0.1560, cost_aware 0.1601, diversity_selection 0.1560, dynamic_selection 0.3273, equal_weights 0.3197, exhaustive_selection 0.1608, forward_selection 0.1539, learned_weights 0.3249, stacking 0.3213, threshold 0.3243, top_k 0.1542 | – | – |
| 2 | – | – | 8.4428 | 0.3255 | – | – | – |
| 3 | – | – | 9.2314 | 0.3497 | – | – | – |
| 4 | – | – | 0.0203 | 0.2378 | – | – | – |
| 5 | – | – | 0.0196 | 0.2247 | – | – | – |
| 6 | – | – | 8.0851 | – | backward_elimination 0.1531, best_party 0.1449, cost_aware 0.1484, diversity_selection 0.1456, dynamic_selection 0.3261, equal_weights 0.3504, exhaustive_selection 0.1445, forward_selection 0.1456, learned_weights 0.3210, stacking 0.3194, threshold 0.3138, top_k 0.1431 | – | – |
| 7 | – | – | 6.8420 | – | backward_elimination 0.1685, best_party 0.1619, cost_aware 0.1594, diversity_selection 0.1591, dynamic_selection 0.3273, equal_weights 0.4171, exhaustive_selection 0.1724, forward_selection 0.1823, learned_weights 0.3352, stacking 0.3265, threshold 0.3241, top_k 0.1642 | – | – |
| 8 | – | – | 8.8631 | 0.3374 | – | – | – |
| 9 | – | – | 0.0208 | 0.2652 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
