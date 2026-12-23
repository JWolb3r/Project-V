# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85027 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89013 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83867 | 0.99932 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.73447 | 0.99909 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77864 | 0.99919 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83316 | 0.99930 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87176 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86051 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76091 | 0.99888 |
| 4 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87390 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82011 | 0.99919 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00579 | +0.00007 |
| 1 | best_party | 7 | paired | +0.01789 | +0.00011 |
| 1 | cost_aware | 7 | paired | +0.01789 | +0.00011 |
| 1 | diversity_selection | 7 | paired | -0.01881 | -0.00002 |
| 1 | dynamic_selection | 7 | paired | -0.04493 | -0.00009 |
| 1 | equal_weights | 7 | paired | +0.00579 | +0.00007 |
| 1 | exhaustive_selection | 7 | paired | +0.01789 | +0.00011 |
| 1 | forward_selection | 7 | paired | +0.01789 | +0.00011 |
| 1 | learned_weights | 7 | paired | +0.02104 | +0.00012 |
| 1 | stacking | 7 | paired | +0.01096 | +0.00009 |
| 1 | threshold | 7 | paired | -0.01578 | +0.00000 |
| 1 | top_k | 7 | paired | +0.01789 | +0.00011 |
| 2 | backward_elimination | 4 | paired | -0.00858 | +0.00000 |
| 2 | best_party | 4 | paired | -0.03041 | -0.00009 |
| 2 | cost_aware | 4 | paired | -0.00858 | +0.00000 |
| 2 | diversity_selection | 4 | paired | -0.00858 | +0.00000 |
| 2 | dynamic_selection | 4 | paired | -0.13462 | -0.00032 |
| 2 | equal_weights | 4 | paired | -0.09044 | -0.00021 |
| 2 | exhaustive_selection | 4 | paired | -0.00858 | +0.00000 |
| 2 | forward_selection | 4 | paired | -0.00858 | +0.00000 |
| 2 | learned_weights | 4 | paired | -0.03592 | -0.00011 |
| 2 | stacking | 4 | paired | +0.00268 | +0.00005 |
| 2 | threshold | 4 | paired | -0.00858 | +0.00000 |
| 2 | top_k | 4 | paired | -0.00858 | +0.00000 |
| 3 | – | 7 | paired | -0.10817 | -0.00053 |
| 6 | – | 4 | paired | +0.00482 | +0.00002 |
| 8 | backward_elimination | 5 | paired | -0.03296 | -0.00005 |
| 8 | best_party | 5 | paired | +0.02450 | +0.00012 |
| 8 | cost_aware | 5 | paired | +0.02450 | +0.00012 |
| 8 | diversity_selection | 5 | paired | +0.02450 | +0.00012 |
| 8 | dynamic_selection | 5 | paired | -0.07020 | -0.00016 |
| 8 | equal_weights | 5 | paired | -0.02713 | -0.00004 |
| 8 | exhaustive_selection | 5 | paired | +0.02450 | +0.00012 |
| 8 | forward_selection | 5 | paired | +0.02450 | +0.00012 |
| 8 | learned_weights | 5 | paired | +0.02450 | +0.00012 |
| 8 | stacking | 5 | paired | +0.01096 | +0.00009 |
| 8 | threshold | 5 | paired | +0.01662 | +0.00009 |
| 8 | top_k | 5 | paired | +0.02450 | +0.00012 |
| 9 | – | 5 | paired | -0.04897 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08325 | -0.00019 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00820 | +0.00008 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05077 | -0.00024 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00399 | +0.00005 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03726 | -0.00006 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01192 | +0.00001 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00321 | +0.00005 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00258 | +0.00003 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00096 | +0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2903 | – | backward_elimination 0.7579, best_party 0.1577, cost_aware 0.1421, diversity_selection 0.2802, dynamic_selection 0.8380, equal_weights 0.7535, exhaustive_selection 0.1312, forward_selection 0.1181, learned_weights 0.7058, stacking 0.6624, threshold 0.4207, top_k 0.1309 | 9760768 | – |
| 2 | – | – | 6.6991 | – | backward_elimination 0.2833, best_party 0.1401, cost_aware 0.2614, diversity_selection 0.2390, dynamic_selection 0.7022, equal_weights 0.6267, exhaustive_selection 0.2498, forward_selection 0.2504, learned_weights 0.5687, stacking 0.6620, threshold 0.3081, top_k 0.3180 | 11128832 | – |
| 3 | – | – | 0.0450 | 0.2983 | – | 9236480 | – |
| 4 | – | – | 4.7337 | 0.2662 | – | – | – |
| 5 | – | – | 4.5248 | 0.2948 | – | – | – |
| 6 | – | – | 0.0507 | 0.3672 | – | 7811072 | – |
| 7 | – | – | 4.0709 | 0.2757 | – | – | – |
| 8 | – | – | 6.3458 | – | backward_elimination 0.4877, best_party 0.1676, cost_aware 0.1123, diversity_selection 0.1200, dynamic_selection 0.7029, equal_weights 0.7682, exhaustive_selection 0.1499, forward_selection 0.2178, learned_weights 0.5009, stacking 0.6650, threshold 0.2674, top_k 0.1277 | 7884800 | – |
| 9 | – | – | 0.0366 | 0.2423 | – | 6373376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
