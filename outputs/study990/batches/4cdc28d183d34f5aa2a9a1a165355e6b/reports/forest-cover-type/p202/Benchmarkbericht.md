# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29943 | 0.50478 |
| 3 | forest-cover-type | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62023 | 0.77205 |
| 3 | forest-cover-type | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55366 | 0.70935 |
| 3 | forest-cover-type | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62023 | 0.77205 |
| 3 | forest-cover-type | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62023 | 0.77205 |
| 3 | forest-cover-type | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58968 | 0.76717 |
| 3 | forest-cover-type | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57174 | 0.76125 |
| 3 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62023 | 0.77205 |
| 3 | forest-cover-type | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62023 | 0.77205 |
| 3 | forest-cover-type | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62457 | 0.76876 |
| 3 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72858 | 0.80390 |
| 3 | forest-cover-type | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55366 | 0.70935 |
| 3 | forest-cover-type | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62023 | 0.77205 |
| 4 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21251 | 0.41316 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44932 | 0.63769 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 8 | forest-cover-type | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47864 | 0.64251 |
| 8 | forest-cover-type | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 8 | forest-cover-type | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 8 | forest-cover-type | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47144 | 0.70300 |
| 8 | forest-cover-type | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41097 | 0.69114 |
| 8 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 8 | forest-cover-type | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 8 | forest-cover-type | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54746 | 0.71444 |
| 8 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63519 | 0.74096 |
| 8 | forest-cover-type | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 8 | forest-cover-type | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54219 | 0.71033 |
| 9 | forest-cover-type | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45069 | 0.67651 |
| 9 | forest-cover-type | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39220 | 0.66277 |
| 9 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53848 | 0.69575 |
| 9 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58214 | 0.71514 |
| 9 | forest-cover-type | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |
| 9 | forest-cover-type | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53024 | 0.68529 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.56520 | -0.41730 |
| 3 | backward_elimination | 7 | paired | -0.24609 | -0.14867 |
| 3 | best_party | 7 | paired | -0.31266 | -0.21136 |
| 3 | cost_aware | 7 | paired | -0.24609 | -0.14867 |
| 3 | diversity_selection | 7 | paired | -0.24609 | -0.14867 |
| 3 | dynamic_selection | 7 | paired | -0.27665 | -0.15354 |
| 3 | equal_weights | 7 | paired | -0.29459 | -0.15946 |
| 3 | exhaustive_selection | 7 | paired | -0.24609 | -0.14867 |
| 3 | forward_selection | 7 | paired | -0.24609 | -0.14867 |
| 3 | learned_weights | 7 | paired | -0.24175 | -0.15196 |
| 3 | stacking | 7 | paired | -0.13774 | -0.11681 |
| 3 | threshold | 7 | paired | -0.31266 | -0.21136 |
| 3 | top_k | 7 | paired | -0.24609 | -0.14867 |
| 5 | – | 7 | paired | -0.65381 | -0.50756 |
| 6 | – | 4 | paired | -0.41525 | -0.28252 |
| 8 | backward_elimination | 4 | paired | -0.32238 | -0.20988 |
| 8 | best_party | 4 | paired | -0.38593 | -0.27770 |
| 8 | cost_aware | 4 | paired | -0.32238 | -0.20988 |
| 8 | diversity_selection | 4 | paired | -0.32238 | -0.20988 |
| 8 | dynamic_selection | 4 | paired | -0.39313 | -0.21721 |
| 8 | equal_weights | 4 | paired | -0.45359 | -0.22907 |
| 8 | exhaustive_selection | 4 | paired | -0.32238 | -0.20988 |
| 8 | forward_selection | 4 | paired | -0.32238 | -0.20988 |
| 8 | learned_weights | 4 | paired | -0.31710 | -0.20578 |
| 8 | stacking | 4 | paired | -0.22938 | -0.17926 |
| 8 | threshold | 4 | paired | -0.32238 | -0.20988 |
| 8 | top_k | 4 | paired | -0.32238 | -0.20988 |
| 9 | backward_elimination | 1 | paired | -0.33439 | -0.23678 |
| 9 | best_party | 1 | paired | -0.33439 | -0.23678 |
| 9 | cost_aware | 1 | paired | -0.33439 | -0.23678 |
| 9 | diversity_selection | 1 | paired | -0.33439 | -0.23678 |
| 9 | dynamic_selection | 1 | paired | -0.41394 | -0.24556 |
| 9 | equal_weights | 1 | paired | -0.47243 | -0.25930 |
| 9 | exhaustive_selection | 1 | paired | -0.33439 | -0.23678 |
| 9 | forward_selection | 1 | paired | -0.33439 | -0.23678 |
| 9 | learned_weights | 1 | paired | -0.32615 | -0.22633 |
| 9 | stacking | 1 | paired | -0.28249 | -0.20694 |
| 9 | threshold | 1 | paired | -0.33439 | -0.23678 |
| 9 | top_k | 1 | paired | -0.33439 | -0.23678 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30095 | -0.19845 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.54475 | -0.40246 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.32314 | -0.21934 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.34433 | -0.24195 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30095 | -0.19845 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.40687 | -0.21595 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.36124 | -0.20544 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30095 | -0.19845 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30095 | -0.19845 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30095 | -0.19845 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21654 | -0.16767 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29500 | -0.19469 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30095 | -0.19845 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8237 | 337.2353 | – | – | – |
| 2 | – | – | 0.5218 | 844.4877 | – | 16289792 | – |
| 3 | – | – | 13.0379 | – | backward_elimination 1943.2465, best_party 751.4644, cost_aware 1978.3878, diversity_selection 1991.1028, dynamic_selection 4122.3351, equal_weights 4193.8063, exhaustive_selection 1975.4359, forward_selection 1961.3046, learned_weights 4158.3509, stacking 4138.7548, threshold 743.9225, top_k 2018.0318 | 19640320 | – |
| 4 | – | – | 1.9872 | 286.3362 | – | – | – |
| 5 | – | – | 0.2337 | 712.5241 | – | 15941632 | – |
| 6 | – | – | 0.4579 | 367.8465 | – | 16363520 | – |
| 7 | – | – | 2.2252 | 423.9473 | – | – | – |
| 8 | – | – | 1.9831 | – | backward_elimination 1252.7404, best_party 863.7767, cost_aware 1264.3875, diversity_selection 1252.4581, dynamic_selection 3926.0112, equal_weights 3852.0967, exhaustive_selection 1125.4780, forward_selection 1160.2036, learned_weights 5235.2885, stacking 4854.4250, threshold 1429.4903, top_k 1372.1143 | 16003072 | – |
| 9 | – | – | 14.1488 | – | backward_elimination 610.2037, best_party 572.9116, cost_aware 567.5263, diversity_selection 569.2070, dynamic_selection 3947.7092, equal_weights 3774.6969, exhaustive_selection 593.1056, forward_selection 656.2670, learned_weights 3363.8411, stacking 2311.1973, threshold 311.2790, top_k 298.1281 | 20475904 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
