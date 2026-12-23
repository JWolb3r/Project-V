# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49846 | 0.91290 |
| 1 | home-credit-default-risk | knn | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.91262 |
| 1 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.91262 |
| 1 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.91262 |
| 1 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.91262 |
| 1 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.91262 |
| 1 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 1 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 1 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.91262 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49846 | 0.91290 |
| 4 | home-credit-default-risk | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49419 | 0.91337 |
| 4 | home-credit-default-risk | knn | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49618 | 0.91244 |
| 4 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49618 | 0.91244 |
| 4 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49618 | 0.91244 |
| 4 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49618 | 0.91244 |
| 4 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49618 | 0.91244 |
| 4 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49618 | 0.91244 |
| 5 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48885 | 0.91371 |
| 6 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 6 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 6 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 6 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 6 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 6 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 6 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 6 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50839 | 0.91088 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49178 | 0.91348 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00097 | -0.00055 |
| 1 | best_party | 9 | paired | +0.01197 | -0.00083 |
| 1 | cost_aware | 9 | paired | +0.01197 | -0.00083 |
| 1 | diversity_selection | 9 | paired | +0.01197 | -0.00083 |
| 1 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 1 | equal_weights | 9 | paired | -0.02045 | +0.00582 |
| 1 | exhaustive_selection | 9 | paired | +0.01197 | -0.00083 |
| 1 | forward_selection | 9 | paired | +0.01197 | -0.00083 |
| 1 | learned_weights | 9 | paired | -0.02046 | +0.00580 |
| 1 | stacking | 9 | paired | -0.02046 | +0.00580 |
| 1 | threshold | 9 | paired | -0.02045 | +0.00582 |
| 1 | top_k | 9 | paired | +0.01197 | -0.00083 |
| 3 | – | 9 | paired | -0.00097 | -0.00055 |
| 4 | backward_elimination | 2 | paired | -0.00408 | +0.00016 |
| 4 | best_party | 2 | paired | -0.00209 | -0.00076 |
| 4 | cost_aware | 2 | paired | -0.00209 | -0.00076 |
| 4 | diversity_selection | 2 | paired | -0.00209 | -0.00076 |
| 4 | dynamic_selection | 2 | paired | -0.01930 | +0.00606 |
| 4 | equal_weights | 2 | paired | -0.01930 | +0.00606 |
| 4 | exhaustive_selection | 2 | paired | -0.00209 | -0.00076 |
| 4 | forward_selection | 2 | paired | -0.00209 | -0.00076 |
| 4 | learned_weights | 2 | paired | -0.01930 | +0.00606 |
| 4 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 4 | threshold | 2 | paired | -0.01930 | +0.00606 |
| 4 | top_k | 2 | paired | -0.00209 | -0.00076 |
| 5 | – | 2 | paired | -0.00942 | +0.00050 |
| 6 | backward_elimination | 7 | paired | +0.00749 | -0.00246 |
| 6 | best_party | 7 | paired | +0.00749 | -0.00246 |
| 6 | cost_aware | 7 | paired | +0.00749 | -0.00246 |
| 6 | diversity_selection | 7 | paired | +0.00749 | -0.00246 |
| 6 | dynamic_selection | 7 | paired | -0.02193 | +0.00593 |
| 6 | equal_weights | 7 | paired | -0.02193 | +0.00593 |
| 6 | exhaustive_selection | 7 | paired | +0.00749 | -0.00246 |
| 6 | forward_selection | 7 | paired | +0.00749 | -0.00246 |
| 6 | learned_weights | 7 | paired | -0.02193 | +0.00593 |
| 6 | stacking | 7 | paired | -0.02194 | +0.00589 |
| 6 | threshold | 7 | paired | -0.02193 | +0.00593 |
| 6 | top_k | 7 | paired | +0.00749 | -0.00246 |
| 8 | – | 7 | paired | -0.00912 | +0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00579 | -0.00135 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00081 | -0.00095 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00579 | -0.00135 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00579 | -0.00135 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02057 | +0.00592 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00579 | -0.00135 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | +0.00003 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00579 | -0.00135 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00579 | -0.00135 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7759 | – | backward_elimination 77.2206, best_party 74.3359, cost_aware 77.8712, diversity_selection 75.1702, dynamic_selection 517.8984, equal_weights 543.6880, exhaustive_selection 70.0623, forward_selection 76.2405, learned_weights 498.5090, stacking 486.5738, threshold 568.7403, top_k 74.8266 | 24100864 | – |
| 2 | – | – | 7.0531 | 324.5488 | – | – | – |
| 3 | – | – | 0.3668 | 72.1283 | – | 7372800 | – |
| 4 | – | – | 6.1784 | – | backward_elimination 79.3127, best_party 87.1711, cost_aware 72.5554, diversity_selection 71.9162, dynamic_selection 527.6467, equal_weights 513.7697, exhaustive_selection 74.9994, forward_selection 72.6160, learned_weights 521.8601, stacking 451.3892, threshold 358.8537, top_k 76.0504 | 35639296 | – |
| 5 | – | – | 1.2518 | 218.7919 | – | 7413760 | – |
| 6 | – | – | 5.4515 | – | backward_elimination 77.7109, best_party 85.6699, cost_aware 74.3040, diversity_selection 80.0844, dynamic_selection 522.3345, equal_weights 511.2354, exhaustive_selection 76.5252, forward_selection 78.6216, learned_weights 500.3966, stacking 485.7822, threshold 535.0272, top_k 70.2383 | 34562048 | – |
| 7 | – | – | 6.7249 | 336.6048 | – | – | – |
| 8 | – | – | 0.7498 | 213.9172 | – | 7376896 | – |
| 9 | – | – | 8.5682 | 337.8389 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
