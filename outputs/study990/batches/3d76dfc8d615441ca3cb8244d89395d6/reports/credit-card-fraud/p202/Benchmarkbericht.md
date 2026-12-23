# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 1 | credit-card-fraud | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 1 | credit-card-fraud | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 1 | credit-card-fraud | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 4 | credit-card-fraud | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77864 | 0.99919 |
| 4 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81514 | 0.99928 |
| 4 | credit-card-fraud | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89540 | 0.99951 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65656 | 0.99877 |
| 7 | credit-card-fraud | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84867 | 0.99932 |
| 7 | credit-card-fraud | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84867 | 0.99932 |
| 7 | credit-card-fraud | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84867 | 0.99932 |
| 7 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73447 | 0.99909 |
| 7 | credit-card-fraud | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 7 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84867 | 0.99932 |
| 7 | credit-card-fraud | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86051 | 0.99940 |
| 7 | credit-card-fraud | knn | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86051 | 0.99940 |
| 7 | credit-card-fraud | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.06813 | -0.00021 |
| 1 | best_party | 5 | paired | -0.00586 | -0.00005 |
| 1 | cost_aware | 5 | paired | -0.00586 | -0.00005 |
| 1 | diversity_selection | 5 | paired | -0.00586 | -0.00005 |
| 1 | dynamic_selection | 5 | paired | -0.07417 | -0.00023 |
| 1 | equal_weights | 5 | paired | -0.06813 | -0.00021 |
| 1 | exhaustive_selection | 5 | paired | -0.00586 | -0.00005 |
| 1 | forward_selection | 5 | paired | -0.00586 | -0.00005 |
| 1 | learned_weights | 5 | paired | -0.00644 | -0.00002 |
| 1 | stacking | 5 | paired | -0.01634 | -0.00005 |
| 1 | threshold | 5 | paired | -0.02346 | -0.00007 |
| 1 | top_k | 5 | paired | -0.00586 | -0.00005 |
| 2 | – | 8 | paired | -0.00292 | -0.00004 |
| 4 | backward_elimination | 8 | paired | -0.00292 | -0.00004 |
| 4 | best_party | 8 | paired | -0.00292 | -0.00004 |
| 4 | cost_aware | 8 | paired | -0.00292 | -0.00004 |
| 4 | diversity_selection | 8 | paired | -0.00292 | -0.00004 |
| 4 | dynamic_selection | 8 | paired | -0.15612 | -0.00044 |
| 4 | equal_weights | 8 | paired | -0.11968 | -0.00035 |
| 4 | exhaustive_selection | 8 | paired | -0.00292 | -0.00004 |
| 4 | forward_selection | 8 | paired | -0.00292 | -0.00004 |
| 4 | learned_weights | 8 | paired | -0.00292 | -0.00004 |
| 4 | stacking | 8 | paired | -0.02346 | -0.00007 |
| 4 | threshold | 8 | paired | -0.08319 | -0.00026 |
| 4 | top_k | 8 | paired | -0.00292 | -0.00004 |
| 6 | – | 3 | paired | -0.24177 | -0.00077 |
| 7 | backward_elimination | 3 | paired | -0.04254 | -0.00014 |
| 7 | best_party | 3 | paired | -0.04966 | -0.00023 |
| 7 | cost_aware | 3 | paired | -0.04966 | -0.00023 |
| 7 | diversity_selection | 3 | paired | -0.04966 | -0.00023 |
| 7 | dynamic_selection | 3 | paired | -0.16386 | -0.00046 |
| 7 | equal_weights | 3 | paired | -0.08658 | -0.00026 |
| 7 | exhaustive_selection | 3 | paired | -0.04254 | -0.00014 |
| 7 | forward_selection | 3 | paired | -0.04966 | -0.00023 |
| 7 | learned_weights | 3 | paired | -0.03782 | -0.00014 |
| 7 | stacking | 3 | paired | -0.03782 | -0.00014 |
| 7 | threshold | 3 | paired | -0.04254 | -0.00014 |
| 7 | top_k | 3 | paired | -0.04254 | -0.00014 |
| 9 | – | 5 | paired | -0.00586 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09146 | -0.00028 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03787 | -0.00013 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01711 | -0.00008 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02587 | -0.00009 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08352 | -0.00029 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01573 | -0.00006 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01711 | -0.00008 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04973 | -0.00016 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13138 | -0.00037 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2949 | – | backward_elimination 24.3769, best_party 6.5916, cost_aware 5.9932, diversity_selection 5.5987, dynamic_selection 25.4381, equal_weights 23.5805, exhaustive_selection 5.1153, forward_selection 4.2097, learned_weights 18.0958, stacking 20.1993, threshold 9.2766, top_k 4.8091 | 10059776 | – |
| 2 | – | – | 0.2485 | 6.6484 | – | 9482240 | – |
| 3 | – | – | 0.7197 | 45.3395 | – | – | – |
| 4 | – | – | 5.9138 | – | backward_elimination 6.0586, best_party 5.9702, cost_aware 5.6263, diversity_selection 5.9248, dynamic_selection 24.1524, equal_weights 21.6103, exhaustive_selection 4.5769, forward_selection 6.0313, learned_weights 24.4465, stacking 40.6424, threshold 15.9018, top_k 5.6978 | 10514432 | – |
| 5 | – | – | 0.7330 | 49.8249 | – | – | – |
| 6 | – | – | 0.1688 | 6.0813 | – | 8138752 | – |
| 7 | – | – | 6.6408 | – | backward_elimination 26.4210, best_party 6.0477, cost_aware 6.2120, diversity_selection 6.7527, dynamic_selection 49.4594, equal_weights 52.0969, exhaustive_selection 28.8017, forward_selection 6.1210, learned_weights 39.8245, stacking 36.7387, threshold 23.7258, top_k 25.7870 | 9719808 | – |
| 8 | – | – | 0.5342 | 48.5344 | – | – | – |
| 9 | – | – | 0.2434 | 7.0913 | – | 6729728 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
