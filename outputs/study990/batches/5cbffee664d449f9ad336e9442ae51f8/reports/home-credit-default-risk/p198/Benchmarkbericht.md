# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 1 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 1 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 1 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 1 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 1 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47913 | 0.91913 |
| 1 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 1 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 1 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47952 | 0.91909 |
| 1 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47913 | 0.91913 |
| 1 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50147 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49076 | 0.91235 |
| 4 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 4 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 4 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 4 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 4 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47955 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 4 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 4 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47975 | 0.91921 |
| 4 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47955 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49769 | 0.91342 |
| 5 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 6 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 6 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 6 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 6 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 6 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47935 | 0.91919 |
| 6 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 6 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 6 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47935 | 0.91919 |
| 6 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47935 | 0.91919 |
| 6 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49813 | 0.91293 |
| 7 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49811 | 0.91324 |
| 8 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49787 | 0.91275 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00204 | -0.00094 |
| 1 | best_party | 9 | paired | +0.00204 | -0.00094 |
| 1 | cost_aware | 9 | paired | +0.00204 | -0.00094 |
| 1 | diversity_selection | 9 | paired | +0.00204 | -0.00094 |
| 1 | dynamic_selection | 9 | paired | -0.02046 | +0.00580 |
| 1 | equal_weights | 9 | paired | -0.02029 | +0.00567 |
| 1 | exhaustive_selection | 9 | paired | +0.00204 | -0.00094 |
| 1 | forward_selection | 9 | paired | +0.00204 | -0.00094 |
| 1 | learned_weights | 9 | paired | -0.01990 | +0.00564 |
| 1 | stacking | 9 | paired | -0.02046 | +0.00579 |
| 1 | threshold | 9 | paired | -0.02029 | +0.00567 |
| 1 | top_k | 9 | paired | +0.00204 | -0.00094 |
| 3 | – | 5 | paired | -0.01014 | -0.00099 |
| 4 | backward_elimination | 5 | paired | -0.00321 | +0.00008 |
| 4 | best_party | 5 | paired | -0.00321 | +0.00008 |
| 4 | cost_aware | 5 | paired | -0.00321 | +0.00008 |
| 4 | diversity_selection | 5 | paired | -0.00321 | +0.00008 |
| 4 | dynamic_selection | 5 | paired | -0.02193 | +0.00593 |
| 4 | equal_weights | 5 | paired | -0.02135 | +0.00585 |
| 4 | exhaustive_selection | 5 | paired | -0.00321 | +0.00008 |
| 4 | forward_selection | 5 | paired | -0.00321 | +0.00008 |
| 4 | learned_weights | 5 | paired | -0.02115 | +0.00587 |
| 4 | stacking | 5 | paired | -0.02193 | +0.00593 |
| 4 | threshold | 5 | paired | -0.02135 | +0.00585 |
| 4 | top_k | 5 | paired | -0.00321 | +0.00008 |
| 6 | backward_elimination | 2 | paired | -0.00014 | -0.00028 |
| 6 | best_party | 2 | paired | -0.00014 | -0.00028 |
| 6 | cost_aware | 2 | paired | -0.00014 | -0.00028 |
| 6 | diversity_selection | 2 | paired | -0.00014 | -0.00028 |
| 6 | dynamic_selection | 2 | paired | -0.01930 | +0.00606 |
| 6 | equal_weights | 2 | paired | -0.01892 | +0.00598 |
| 6 | exhaustive_selection | 2 | paired | -0.00014 | -0.00028 |
| 6 | forward_selection | 2 | paired | -0.00014 | -0.00028 |
| 6 | learned_weights | 2 | paired | -0.01892 | +0.00598 |
| 6 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 6 | threshold | 2 | paired | -0.01892 | +0.00598 |
| 6 | top_k | 2 | paired | -0.00014 | -0.00028 |
| 7 | – | 9 | paired | -0.00131 | -0.00021 |
| 8 | – | 2 | paired | -0.00040 | -0.00046 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00395 | -0.00055 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02019 | +0.00584 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01999 | +0.00583 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00044 | -0.00038 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02019 | +0.00584 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.1083 | – | backward_elimination 90.9640, best_party 89.2606, cost_aware 101.3319, diversity_selection 105.1242, dynamic_selection 319.0752, equal_weights 310.5682, exhaustive_selection 93.1389, forward_selection 90.7617, learned_weights 309.4322, stacking 318.7917, threshold 327.2953, top_k 104.4607 | 24285184 | – |
| 2 | – | – | 6.0378 | 270.1261 | – | – | – |
| 3 | – | – | 0.5530 | 95.9175 | – | 6574080 | – |
| 4 | – | – | 4.8416 | – | backward_elimination 97.7014, best_party 84.5365, cost_aware 103.0415, diversity_selection 94.4343, dynamic_selection 315.9223, equal_weights 305.5913, exhaustive_selection 99.7020, forward_selection 93.5370, learned_weights 311.2375, stacking 326.8480, threshold 316.8235, top_k 100.9546 | 36032512 | – |
| 5 | – | – | 5.4279 | 260.6844 | – | – | – |
| 6 | – | – | 5.4209 | – | backward_elimination 80.4578, best_party 76.6223, cost_aware 78.2471, diversity_selection 70.4101, dynamic_selection 332.3593, equal_weights 319.5382, exhaustive_selection 78.3447, forward_selection 73.1845, learned_weights 323.7259, stacking 307.5243, threshold 309.6822, top_k 73.9724 | 36913152 | – |
| 7 | – | – | 0.5308 | 77.2519 | – | 8138752 | – |
| 8 | – | – | 0.5609 | 99.8844 | – | 7380992 | – |
| 9 | – | – | 5.0562 | 263.7671 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
