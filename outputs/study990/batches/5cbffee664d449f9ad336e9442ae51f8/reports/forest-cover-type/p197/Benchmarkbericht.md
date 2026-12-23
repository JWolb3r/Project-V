# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52537 | 0.65529 |
| 4 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 5 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56708 | 0.73523 |
| 6 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 6 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56853 | 0.71484 |
| 6 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 6 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 6 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60878 | 0.77933 |
| 6 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60670 | 0.78109 |
| 6 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 6 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 6 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65067 | 0.78362 |
| 6 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71555 | 0.80199 |
| 6 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 6 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65030 | 0.76816 |
| 7 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.80512 |
| 7 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65559 | 0.72453 |
| 7 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.80512 |
| 7 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.80512 |
| 7 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68423 | 0.80723 |
| 7 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67757 | 0.81099 |
| 7 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.80512 |
| 7 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.80512 |
| 7 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73045 | 0.81647 |
| 7 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.76514 | 0.82893 |
| 7 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65559 | 0.72453 |
| 7 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.80512 |
| 8 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71041 | 0.84688 |
| 9 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70345 | 0.85380 |
| 9 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66854 | 0.82824 |
| 9 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73011 | 0.84378 |
| 9 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79109 | 0.86807 |
| 9 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |
| 9 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.83507 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.33925 | -0.26678 |
| 5 | – | 2 | paired | -0.29749 | -0.18499 |
| 6 | backward_elimination | 1 | paired | -0.21432 | -0.15392 |
| 6 | best_party | 1 | paired | -0.29610 | -0.20723 |
| 6 | cost_aware | 1 | paired | -0.21432 | -0.15392 |
| 6 | diversity_selection | 1 | paired | -0.21432 | -0.15392 |
| 6 | dynamic_selection | 1 | paired | -0.25585 | -0.14275 |
| 6 | equal_weights | 1 | paired | -0.25792 | -0.14099 |
| 6 | exhaustive_selection | 1 | paired | -0.21432 | -0.15392 |
| 6 | forward_selection | 1 | paired | -0.21432 | -0.15392 |
| 6 | learned_weights | 1 | paired | -0.21395 | -0.13846 |
| 6 | stacking | 1 | paired | -0.14908 | -0.12008 |
| 6 | threshold | 1 | paired | -0.21432 | -0.15392 |
| 6 | top_k | 1 | paired | -0.21432 | -0.15392 |
| 7 | backward_elimination | 2 | paired | -0.14390 | -0.11510 |
| 7 | best_party | 2 | paired | -0.20898 | -0.19568 |
| 7 | cost_aware | 2 | paired | -0.14390 | -0.11510 |
| 7 | diversity_selection | 2 | paired | -0.14390 | -0.11510 |
| 7 | dynamic_selection | 2 | paired | -0.18034 | -0.11299 |
| 7 | equal_weights | 2 | paired | -0.18700 | -0.10923 |
| 7 | exhaustive_selection | 2 | paired | -0.14390 | -0.11510 |
| 7 | forward_selection | 2 | paired | -0.14390 | -0.11510 |
| 7 | learned_weights | 2 | paired | -0.13411 | -0.10375 |
| 7 | stacking | 2 | paired | -0.09943 | -0.09129 |
| 7 | threshold | 2 | paired | -0.20898 | -0.19568 |
| 7 | top_k | 2 | paired | -0.14390 | -0.11510 |
| 8 | – | 4 | paired | -0.15552 | -0.08564 |
| 9 | backward_elimination | 4 | paired | -0.15552 | -0.08564 |
| 9 | best_party | 4 | paired | -0.15552 | -0.08564 |
| 9 | cost_aware | 4 | paired | -0.15552 | -0.08564 |
| 9 | diversity_selection | 4 | paired | -0.15591 | -0.07384 |
| 9 | dynamic_selection | 4 | paired | -0.16287 | -0.06692 |
| 9 | equal_weights | 4 | paired | -0.19779 | -0.09248 |
| 9 | exhaustive_selection | 4 | paired | -0.15552 | -0.08564 |
| 9 | forward_selection | 4 | paired | -0.15552 | -0.08564 |
| 9 | learned_weights | 4 | paired | -0.13621 | -0.07693 |
| 9 | stacking | 4 | paired | -0.07524 | -0.05265 |
| 9 | threshold | 4 | paired | -0.15552 | -0.08564 |
| 9 | top_k | 4 | paired | -0.15552 | -0.08564 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19969 | -0.10755 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19294 | -0.14508 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17125 | -0.11822 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.16143 | -0.10638 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.10792 | -0.08801 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17138 | -0.11429 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22020 | -0.16285 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.21423 | -0.11423 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.26409 | -0.17914 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0120 | 220.4219 | – | – | – |
| 2 | – | – | 1.7477 | 239.0809 | – | – | – |
| 3 | – | – | 0.2324 | 143.1285 | – | 15155200 | – |
| 4 | – | – | 1.7236 | 229.0980 | – | – | – |
| 5 | – | – | 0.2562 | 134.9406 | – | 16683008 | – |
| 6 | – | – | 2.5445 | – | backward_elimination 317.4200, best_party 188.5947, cost_aware 376.1696, diversity_selection 378.3004, dynamic_selection 566.9171, equal_weights 567.3640, exhaustive_selection 374.8878, forward_selection 376.8052, learned_weights 602.8059, stacking 536.3704, threshold 372.0299, top_k 382.7824 | 19054592 | – |
| 7 | – | – | 2.6549 | – | backward_elimination 366.4605, best_party 195.3526, cost_aware 388.6939, diversity_selection 378.3086, dynamic_selection 549.8098, equal_weights 560.7524, exhaustive_selection 384.1541, forward_selection 375.1728, learned_weights 585.7288, stacking 562.9094, threshold 188.8840, top_k 379.3097 | 20783104 | – |
| 8 | – | – | 0.4961 | 141.4909 | – | 15806464 | – |
| 9 | – | – | 2.9767 | – | backward_elimination 192.5576, best_party 188.9545, cost_aware 190.3977, diversity_selection 367.4280, dynamic_selection 582.1182, equal_weights 561.7113, exhaustive_selection 186.5793, forward_selection 195.0749, learned_weights 550.7579, stacking 573.3919, threshold 188.2061, top_k 181.3529 | 18382848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
