# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 2 | forest-cover-type | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 2 | forest-cover-type | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 2 | forest-cover-type | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76615 | 0.85360 |
| 2 | forest-cover-type | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78720 | 0.86124 |
| 2 | forest-cover-type | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.76615 | 0.85360 |
| 2 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 2 | forest-cover-type | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 2 | forest-cover-type | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78811 | 0.84971 |
| 2 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80490 | 0.86563 |
| 2 | forest-cover-type | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 2 | forest-cover-type | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84433 | 0.89394 |
| 4 | forest-cover-type | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84428 | 0.88440 |
| 4 | forest-cover-type | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84428 | 0.88440 |
| 4 | forest-cover-type | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84433 | 0.89394 |
| 4 | forest-cover-type | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85472 | 0.89981 |
| 4 | forest-cover-type | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84433 | 0.89394 |
| 4 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84433 | 0.89394 |
| 4 | forest-cover-type | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84433 | 0.89394 |
| 4 | forest-cover-type | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84593 | 0.88500 |
| 4 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86075 | 0.89999 |
| 4 | forest-cover-type | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84428 | 0.88440 |
| 4 | forest-cover-type | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84433 | 0.89394 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67115 | 0.76894 |
| 6 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 7 | forest-cover-type | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71147 | 0.78580 |
| 8 | forest-cover-type | knn | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.77661 | 0.86153 |
| 8 | forest-cover-type | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80790 | 0.88468 |
| 8 | forest-cover-type | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80732 | 0.87909 |
| 8 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83687 | 0.88849 |
| 8 | forest-cover-type | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 8 | forest-cover-type | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81920 | 0.88429 |
| 9 | forest-cover-type | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78248 | 0.84803 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.08214 | -0.07404 |
| 2 | best_party | 1 | paired | -0.08214 | -0.07404 |
| 2 | cost_aware | 1 | paired | -0.08214 | -0.07404 |
| 2 | diversity_selection | 1 | paired | -0.09848 | -0.06847 |
| 2 | dynamic_selection | 1 | paired | -0.07743 | -0.06083 |
| 2 | equal_weights | 1 | paired | -0.09848 | -0.06847 |
| 2 | exhaustive_selection | 1 | paired | -0.08214 | -0.07404 |
| 2 | forward_selection | 1 | paired | -0.08214 | -0.07404 |
| 2 | learned_weights | 1 | paired | -0.07652 | -0.07236 |
| 2 | stacking | 1 | paired | -0.05973 | -0.05644 |
| 2 | threshold | 1 | paired | -0.08214 | -0.07404 |
| 2 | top_k | 1 | paired | -0.08214 | -0.07404 |
| 4 | backward_elimination | 6 | paired | -0.02200 | -0.02678 |
| 4 | best_party | 6 | paired | -0.02204 | -0.03632 |
| 4 | cost_aware | 6 | paired | -0.02204 | -0.03632 |
| 4 | diversity_selection | 6 | paired | -0.02200 | -0.02678 |
| 4 | dynamic_selection | 6 | paired | -0.01160 | -0.02090 |
| 4 | equal_weights | 6 | paired | -0.02200 | -0.02678 |
| 4 | exhaustive_selection | 6 | paired | -0.02200 | -0.02678 |
| 4 | forward_selection | 6 | paired | -0.02200 | -0.02678 |
| 4 | learned_weights | 6 | paired | -0.02039 | -0.03571 |
| 4 | stacking | 6 | paired | -0.00557 | -0.02072 |
| 4 | threshold | 6 | paired | -0.02204 | -0.03632 |
| 4 | top_k | 6 | paired | -0.02200 | -0.02678 |
| 5 | – | 6 | paired | -0.19518 | -0.15178 |
| 7 | – | 3 | paired | -0.15310 | -0.13442 |
| 8 | backward_elimination | 3 | paired | -0.04537 | -0.03593 |
| 8 | best_party | 3 | paired | -0.08796 | -0.05869 |
| 8 | cost_aware | 3 | paired | -0.04537 | -0.03593 |
| 8 | diversity_selection | 3 | paired | -0.04537 | -0.03593 |
| 8 | dynamic_selection | 3 | paired | -0.05667 | -0.03553 |
| 8 | equal_weights | 3 | paired | -0.04537 | -0.03593 |
| 8 | exhaustive_selection | 3 | paired | -0.04537 | -0.03593 |
| 8 | forward_selection | 3 | paired | -0.04537 | -0.03593 |
| 8 | learned_weights | 3 | paired | -0.05725 | -0.04113 |
| 8 | stacking | 3 | paired | -0.02770 | -0.03173 |
| 8 | threshold | 3 | paired | -0.04537 | -0.03593 |
| 8 | top_k | 3 | paired | -0.04537 | -0.03593 |
| 9 | – | 1 | paired | -0.08214 | -0.07404 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06405 | -0.05635 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05139 | -0.04973 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04856 | -0.03909 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04985 | -0.04876 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14347 | -0.12008 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03100 | -0.03630 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04985 | -0.04876 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05528 | -0.04373 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05528 | -0.04373 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2426 | 367.9675 | – | – | – |
| 2 | – | – | 3.7991 | – | backward_elimination 202.2075, best_party 207.3950, cost_aware 208.2656, diversity_selection 406.3238, dynamic_selection 419.6485, equal_weights 430.2868, exhaustive_selection 212.6185, forward_selection 202.1299, learned_weights 437.7881, stacking 412.0897, threshold 222.2983, top_k 232.4960 | 18907136 | – |
| 3 | – | – | 2.1236 | 267.1440 | – | – | – |
| 4 | – | – | 2.2141 | – | backward_elimination 436.2340, best_party 220.6386, cost_aware 216.9680, diversity_selection 431.6370, dynamic_selection 448.4685, equal_weights 425.8151, exhaustive_selection 427.1572, forward_selection 438.1376, learned_weights 434.9928, stacking 425.0836, threshold 220.1968, top_k 430.5127 | 18436096 | – |
| 5 | – | – | 0.3270 | 160.7009 | – | 14966784 | – |
| 6 | – | – | 2.9549 | 242.4095 | – | – | – |
| 7 | – | – | 0.3149 | 259.8564 | – | 16384000 | – |
| 8 | – | – | 2.4090 | – | backward_elimination 432.3974, best_party 218.3865, cost_aware 420.3050, diversity_selection 439.2486, dynamic_selection 439.5261, equal_weights 428.3387, exhaustive_selection 444.0443, forward_selection 424.5682, learned_weights 452.8365, stacking 414.7652, threshold 360.3253, top_k 433.4726 | 20525056 | – |
| 9 | – | – | 0.3908 | 215.3640 | – | 12075008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
