# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72067 | 0.80512 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65559 | 0.72453 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72067 | 0.80512 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72067 | 0.80512 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68423 | 0.80723 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67757 | 0.81099 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72067 | 0.80512 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72067 | 0.80512 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73045 | 0.81647 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.76514 | 0.82893 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65559 | 0.72453 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72067 | 0.80512 |
| 4 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 4 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56853 | 0.71484 |
| 4 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 4 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 4 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60878 | 0.77933 |
| 4 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.78109 |
| 4 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 4 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 4 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65067 | 0.78362 |
| 4 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71555 | 0.80199 |
| 4 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 4 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65030 | 0.76816 |
| 5 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 6 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 6 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 6 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 6 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71041 | 0.84688 |
| 6 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70345 | 0.85380 |
| 6 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66854 | 0.82824 |
| 6 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 6 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 6 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73011 | 0.84378 |
| 6 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79109 | 0.86807 |
| 6 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 6 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 7 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71080 | 0.83507 |
| 8 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56708 | 0.73523 |
| 9 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52537 | 0.65529 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.14390 | -0.11510 |
| 3 | best_party | 2 | paired | -0.20898 | -0.19568 |
| 3 | cost_aware | 2 | paired | -0.14390 | -0.11510 |
| 3 | diversity_selection | 2 | paired | -0.14390 | -0.11510 |
| 3 | dynamic_selection | 2 | paired | -0.18034 | -0.11299 |
| 3 | equal_weights | 2 | paired | -0.18700 | -0.10923 |
| 3 | exhaustive_selection | 2 | paired | -0.14390 | -0.11510 |
| 3 | forward_selection | 2 | paired | -0.14390 | -0.11510 |
| 3 | learned_weights | 2 | paired | -0.13411 | -0.10375 |
| 3 | stacking | 2 | paired | -0.09943 | -0.09129 |
| 3 | threshold | 2 | paired | -0.20898 | -0.19568 |
| 3 | top_k | 2 | paired | -0.14390 | -0.11510 |
| 4 | backward_elimination | 1 | paired | -0.21432 | -0.15392 |
| 4 | best_party | 1 | paired | -0.29610 | -0.20723 |
| 4 | cost_aware | 1 | paired | -0.21432 | -0.15392 |
| 4 | diversity_selection | 1 | paired | -0.21432 | -0.15392 |
| 4 | dynamic_selection | 1 | paired | -0.25585 | -0.14275 |
| 4 | equal_weights | 1 | paired | -0.25792 | -0.14099 |
| 4 | exhaustive_selection | 1 | paired | -0.21432 | -0.15392 |
| 4 | forward_selection | 1 | paired | -0.21432 | -0.15392 |
| 4 | learned_weights | 1 | paired | -0.21395 | -0.13846 |
| 4 | stacking | 1 | paired | -0.14908 | -0.12008 |
| 4 | threshold | 1 | paired | -0.21432 | -0.15392 |
| 4 | top_k | 1 | paired | -0.21432 | -0.15392 |
| 6 | backward_elimination | 5 | paired | -0.15552 | -0.08564 |
| 6 | best_party | 5 | paired | -0.15552 | -0.08564 |
| 6 | cost_aware | 5 | paired | -0.15552 | -0.08564 |
| 6 | diversity_selection | 5 | paired | -0.15591 | -0.07384 |
| 6 | dynamic_selection | 5 | paired | -0.16287 | -0.06692 |
| 6 | equal_weights | 5 | paired | -0.19779 | -0.09248 |
| 6 | exhaustive_selection | 5 | paired | -0.15552 | -0.08564 |
| 6 | forward_selection | 5 | paired | -0.15552 | -0.08564 |
| 6 | learned_weights | 5 | paired | -0.13621 | -0.07693 |
| 6 | stacking | 5 | paired | -0.07524 | -0.05265 |
| 6 | threshold | 5 | paired | -0.15552 | -0.08564 |
| 6 | top_k | 5 | paired | -0.15552 | -0.08564 |
| 7 | – | 5 | paired | -0.15552 | -0.08564 |
| 8 | – | 2 | paired | -0.29749 | -0.18499 |
| 9 | – | 1 | paired | -0.33925 | -0.26678 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.22020 | -0.16285 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19294 | -0.14508 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.16143 | -0.10638 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.26409 | -0.17914 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17138 | -0.11429 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19969 | -0.10755 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10792 | -0.08801 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.21423 | -0.11423 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17125 | -0.11822 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6674 | 221.7587 | – | – | – |
| 2 | – | – | 1.8898 | 231.3732 | – | – | – |
| 3 | – | – | 2.6619 | – | backward_elimination 379.9743, best_party 204.6981, cost_aware 389.4655, diversity_selection 374.1967, dynamic_selection 536.1416, equal_weights 568.9755, exhaustive_selection 385.8865, forward_selection 385.2096, learned_weights 558.6199, stacking 547.0523, threshold 191.4297, top_k 374.7802 | 20639744 | – |
| 4 | – | – | 2.8314 | – | backward_elimination 376.8399, best_party 181.6284, cost_aware 355.3675, diversity_selection 377.3363, dynamic_selection 556.6354, equal_weights 556.8665, exhaustive_selection 382.9726, forward_selection 363.4727, learned_weights 558.2085, stacking 561.4995, threshold 360.8695, top_k 366.5282 | 17793024 | – |
| 5 | – | – | 1.5413 | 223.3584 | – | – | – |
| 6 | – | – | 2.6844 | – | backward_elimination 189.3692, best_party 187.0703, cost_aware 172.1140, diversity_selection 366.7285, dynamic_selection 539.4304, equal_weights 544.5825, exhaustive_selection 195.3674, forward_selection 190.4788, learned_weights 561.5466, stacking 533.3096, threshold 163.9503, top_k 186.8026 | 19034112 | – |
| 7 | – | – | 0.2812 | 140.6045 | – | 15372288 | – |
| 8 | – | – | 0.2745 | 137.5996 | – | 16486400 | – |
| 9 | – | – | 0.2492 | 147.8309 | – | 15822848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
