# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50608 | 0.91916 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50642 | 0.91913 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 4 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48390 | 0.91914 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48390 | 0.91914 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48390 | 0.91914 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48390 | 0.91914 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48390 | 0.91914 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51006 | 0.91898 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48390 | 0.91914 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48119 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01415 | -0.00041 |
| 1 | best_party | 3 | paired | -0.01415 | -0.00041 |
| 1 | cost_aware | 3 | paired | -0.01415 | -0.00041 |
| 1 | diversity_selection | 3 | paired | -0.01415 | -0.00041 |
| 1 | dynamic_selection | 3 | paired | -0.01637 | -0.00047 |
| 1 | equal_weights | 3 | paired | -0.01637 | -0.00047 |
| 1 | exhaustive_selection | 3 | paired | -0.01415 | -0.00041 |
| 1 | forward_selection | 3 | paired | -0.01415 | -0.00041 |
| 1 | learned_weights | 3 | paired | -0.01637 | -0.00047 |
| 1 | stacking | 3 | paired | +0.01075 | -0.00059 |
| 1 | threshold | 3 | paired | -0.01637 | -0.00047 |
| 1 | top_k | 3 | paired | -0.01415 | -0.00041 |
| 2 | backward_elimination | 7 | paired | -0.01808 | -0.00011 |
| 2 | best_party | 7 | paired | -0.01787 | -0.00010 |
| 2 | cost_aware | 7 | paired | -0.01787 | -0.00010 |
| 2 | diversity_selection | 7 | paired | -0.01787 | -0.00010 |
| 2 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 2 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 2 | exhaustive_selection | 7 | paired | -0.01787 | -0.00010 |
| 2 | forward_selection | 7 | paired | -0.01787 | -0.00010 |
| 2 | learned_weights | 7 | paired | -0.01808 | -0.00011 |
| 2 | stacking | 7 | paired | +0.00938 | -0.00026 |
| 2 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 2 | top_k | 7 | paired | -0.01787 | -0.00010 |
| 4 | – | 5 | paired | -0.01743 | -0.00033 |
| 6 | backward_elimination | 5 | paired | -0.01743 | -0.00033 |
| 6 | best_party | 5 | paired | -0.01250 | -0.00046 |
| 6 | cost_aware | 5 | paired | -0.01250 | -0.00046 |
| 6 | diversity_selection | 5 | paired | -0.01250 | -0.00046 |
| 6 | dynamic_selection | 5 | paired | -0.01743 | -0.00033 |
| 6 | equal_weights | 5 | paired | -0.01743 | -0.00033 |
| 6 | exhaustive_selection | 5 | paired | -0.01250 | -0.00046 |
| 6 | forward_selection | 5 | paired | -0.01250 | -0.00046 |
| 6 | learned_weights | 5 | paired | -0.01743 | -0.00033 |
| 6 | stacking | 5 | paired | +0.01366 | -0.00062 |
| 6 | threshold | 5 | paired | -0.01743 | -0.00033 |
| 6 | top_k | 5 | paired | -0.01250 | -0.00046 |
| 8 | – | 3 | paired | -0.01415 | -0.00041 |
| 9 | – | 7 | paired | -0.01808 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01484 | -0.00032 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01126 | -0.00049 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01484 | -0.00032 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01484 | -0.00032 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01655 | -0.00028 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01484 | -0.00032 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01484 | -0.00032 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01484 | -0.00032 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01655 | -0.00029 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.4734 | – | backward_elimination 0.3628, best_party 0.3509, cost_aware 0.3813, diversity_selection 0.5785, dynamic_selection 2.2574, equal_weights 2.4463, exhaustive_selection 0.5098, forward_selection 0.3408, learned_weights 2.1296, stacking 1.7725, threshold 1.8386, top_k 0.5332 | 35840000 | – |
| 2 | – | – | 14.7212 | – | backward_elimination 1.0002, best_party 0.3629, cost_aware 0.3683, diversity_selection 0.3454, dynamic_selection 1.6876, equal_weights 2.0506, exhaustive_selection 0.2737, forward_selection 0.3202, learned_weights 1.9500, stacking 1.7438, threshold 2.3057, top_k 0.2747 | 18350080 | – |
| 3 | – | – | 19.0583 | 1.5791 | – | – | – |
| 4 | – | – | 0.1024 | 0.6916 | – | 7372800 | – |
| 5 | – | – | 19.9774 | 1.2038 | – | – | – |
| 6 | – | – | 16.0082 | – | backward_elimination 0.5994, best_party 0.5276, cost_aware 0.5409, diversity_selection 0.5612, dynamic_selection 2.4105, equal_weights 2.1860, exhaustive_selection 0.3472, forward_selection 0.4212, learned_weights 2.0825, stacking 1.4049, threshold 1.8651, top_k 0.2828 | 34398208 | – |
| 7 | – | – | 18.7761 | 1.0891 | – | – | – |
| 8 | – | – | 0.1241 | 0.7686 | – | 7372800 | – |
| 9 | – | – | 0.0934 | 0.5807 | – | 7376896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
