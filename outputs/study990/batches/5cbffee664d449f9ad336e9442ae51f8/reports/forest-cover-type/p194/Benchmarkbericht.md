# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72001 | 0.83259 |
| 2 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71183 | 0.79472 |
| 2 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72001 | 0.83259 |
| 2 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72001 | 0.83259 |
| 2 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71382 | 0.83578 |
| 2 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64037 | 0.81643 |
| 2 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72001 | 0.83259 |
| 2 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72001 | 0.83259 |
| 2 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74517 | 0.82932 |
| 2 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77334 | 0.84329 |
| 2 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71183 | 0.79472 |
| 2 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72001 | 0.83259 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21556 | 0.46452 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24028 | 0.46845 |
| 6 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58145 | 0.69810 |
| 6 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62915 | 0.78100 |
| 6 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58541 | 0.76635 |
| 6 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64996 | 0.78408 |
| 6 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70033 | 0.79505 |
| 6 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64466 | 0.78545 |
| 7 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58422 | 0.70085 |
| 7 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61843 | 0.77435 |
| 7 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57939 | 0.76058 |
| 7 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63881 | 0.77970 |
| 7 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69024 | 0.78810 |
| 7 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62975 | 0.77818 |
| 8 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.14261 | 0.50773 |
| 9 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.14462 | -0.08949 |
| 2 | best_party | 1 | paired | -0.15280 | -0.12735 |
| 2 | cost_aware | 1 | paired | -0.14462 | -0.08949 |
| 2 | diversity_selection | 1 | paired | -0.14462 | -0.08949 |
| 2 | dynamic_selection | 1 | paired | -0.15080 | -0.08630 |
| 2 | equal_weights | 1 | paired | -0.22426 | -0.10564 |
| 2 | exhaustive_selection | 1 | paired | -0.14462 | -0.08949 |
| 2 | forward_selection | 1 | paired | -0.14462 | -0.08949 |
| 2 | learned_weights | 1 | paired | -0.11945 | -0.09276 |
| 2 | stacking | 1 | paired | -0.09129 | -0.07878 |
| 2 | threshold | 1 | paired | -0.15280 | -0.12735 |
| 2 | top_k | 1 | paired | -0.14462 | -0.08949 |
| 4 | – | 3 | paired | -0.64901 | -0.45569 |
| 5 | – | 9 | paired | -0.62605 | -0.45227 |
| 6 | backward_elimination | 3 | paired | -0.21991 | -0.13476 |
| 6 | best_party | 3 | paired | -0.28311 | -0.22212 |
| 6 | cost_aware | 3 | paired | -0.21991 | -0.13476 |
| 6 | diversity_selection | 3 | paired | -0.21991 | -0.13476 |
| 6 | dynamic_selection | 3 | paired | -0.23542 | -0.13921 |
| 6 | equal_weights | 3 | paired | -0.27915 | -0.15387 |
| 6 | exhaustive_selection | 3 | paired | -0.21991 | -0.13476 |
| 6 | forward_selection | 3 | paired | -0.21991 | -0.13476 |
| 6 | learned_weights | 3 | paired | -0.21461 | -0.13613 |
| 6 | stacking | 3 | paired | -0.16424 | -0.12517 |
| 6 | threshold | 3 | paired | -0.21991 | -0.13476 |
| 6 | top_k | 3 | paired | -0.21991 | -0.13476 |
| 7 | backward_elimination | 9 | paired | -0.23657 | -0.14254 |
| 7 | best_party | 9 | paired | -0.28210 | -0.21987 |
| 7 | cost_aware | 9 | paired | -0.23657 | -0.14254 |
| 7 | diversity_selection | 9 | paired | -0.23657 | -0.14254 |
| 7 | dynamic_selection | 9 | paired | -0.24789 | -0.14636 |
| 7 | equal_weights | 9 | paired | -0.28694 | -0.16013 |
| 7 | exhaustive_selection | 9 | paired | -0.23657 | -0.14254 |
| 7 | forward_selection | 9 | paired | -0.23657 | -0.14254 |
| 7 | learned_weights | 9 | paired | -0.22751 | -0.14101 |
| 7 | stacking | 9 | paired | -0.17608 | -0.13261 |
| 7 | threshold | 9 | paired | -0.23657 | -0.14254 |
| 7 | top_k | 9 | paired | -0.23657 | -0.14254 |
| 8 | – | 1 | paired | -0.72202 | -0.41434 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21137 | -0.12396 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14387 | -0.11219 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18719 | -0.12330 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23934 | -0.18978 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20309 | -0.13488 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.66569 | -0.44077 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26345 | -0.13988 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6269 | 225.3254 | – | – | – |
| 2 | – | – | 3.0338 | – | backward_elimination 396.0063, best_party 198.8582, cost_aware 409.3733, diversity_selection 382.9530, dynamic_selection 577.6525, equal_weights 578.8967, exhaustive_selection 381.3917, forward_selection 392.9890, learned_weights 582.7892, stacking 597.7276, threshold 183.9133, top_k 400.5707 | 18108416 | – |
| 3 | – | – | 1.8152 | 232.3362 | – | – | – |
| 4 | – | – | 0.1912 | 139.2198 | – | 13307904 | – |
| 5 | – | – | 0.2619 | 142.1697 | – | 14917632 | – |
| 6 | – | – | 2.5023 | – | backward_elimination 376.7040, best_party 200.0813, cost_aware 393.0488, diversity_selection 396.6391, dynamic_selection 571.3252, equal_weights 580.6704, exhaustive_selection 389.3037, forward_selection 381.2153, learned_weights 579.2917, stacking 589.5511, threshold 387.3146, top_k 369.1553 | 20176896 | – |
| 7 | – | – | 2.4585 | – | backward_elimination 335.6501, best_party 188.3380, cost_aware 400.5263, diversity_selection 393.0742, dynamic_selection 568.8919, equal_weights 542.6842, exhaustive_selection 388.2102, forward_selection 369.4237, learned_weights 580.9258, stacking 566.3555, threshold 392.0711, top_k 391.1725 | 18530304 | – |
| 8 | – | – | 0.2097 | 135.8571 | – | 15134720 | – |
| 9 | – | – | 1.9567 | 222.4741 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
