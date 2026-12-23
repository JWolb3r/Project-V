# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 2 | home-credit-default-risk | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 2 | home-credit-default-risk | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 2 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 2 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 2 | home-credit-default-risk | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 2 | home-credit-default-risk | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 3 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 3 | home-credit-default-risk | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 3 | home-credit-default-risk | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 3 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 3 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 3 | home-credit-default-risk | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 3 | home-credit-default-risk | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 3 | home-credit-default-risk | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91368 |
| 4 | home-credit-default-risk | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48990 | 0.91409 |
| 5 | home-credit-default-risk | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48703 | 0.91413 |
| 5 | home-credit-default-risk | knn | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.91290 |
| 5 | home-credit-default-risk | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.91290 |
| 5 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.91290 |
| 5 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 5 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.91290 |
| 5 | home-credit-default-risk | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.91290 |
| 5 | home-credit-default-risk | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 5 | home-credit-default-risk | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 5 | home-credit-default-risk | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.91290 |
| 6 | home-credit-default-risk | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50936 | 0.91274 |
| 7 | home-credit-default-risk | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49594 | 0.91301 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.01109 | -0.00047 |
| 2 | best_party | 1 | paired | +0.01109 | -0.00047 |
| 2 | cost_aware | 1 | paired | +0.01109 | -0.00047 |
| 2 | diversity_selection | 1 | paired | +0.01109 | -0.00047 |
| 2 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 2 | equal_weights | 1 | paired | -0.01930 | +0.00606 |
| 2 | exhaustive_selection | 1 | paired | +0.01109 | -0.00047 |
| 2 | forward_selection | 1 | paired | +0.01109 | -0.00047 |
| 2 | learned_weights | 1 | paired | -0.01930 | +0.00606 |
| 2 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 2 | threshold | 1 | paired | -0.01930 | +0.00606 |
| 2 | top_k | 1 | paired | +0.01109 | -0.00047 |
| 3 | backward_elimination | 9 | paired | -0.00195 | +0.00023 |
| 3 | best_party | 9 | paired | -0.00195 | +0.00023 |
| 3 | cost_aware | 9 | paired | -0.00195 | +0.00023 |
| 3 | diversity_selection | 9 | paired | -0.00195 | +0.00023 |
| 3 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 3 | equal_weights | 9 | paired | -0.02045 | +0.00582 |
| 3 | exhaustive_selection | 9 | paired | -0.00195 | +0.00023 |
| 3 | forward_selection | 9 | paired | -0.00195 | +0.00023 |
| 3 | learned_weights | 9 | paired | -0.02045 | +0.00582 |
| 3 | stacking | 9 | paired | -0.02046 | +0.00580 |
| 3 | threshold | 9 | paired | -0.02045 | +0.00582 |
| 3 | top_k | 9 | paired | -0.00195 | +0.00023 |
| 4 | – | 8 | paired | -0.01100 | +0.00075 |
| 5 | backward_elimination | 8 | paired | -0.01387 | +0.00080 |
| 5 | best_party | 8 | paired | +0.00229 | -0.00044 |
| 5 | cost_aware | 8 | paired | +0.00229 | -0.00044 |
| 5 | diversity_selection | 8 | paired | +0.00229 | -0.00044 |
| 5 | dynamic_selection | 8 | paired | -0.02193 | +0.00593 |
| 5 | equal_weights | 8 | paired | -0.02172 | +0.00595 |
| 5 | exhaustive_selection | 8 | paired | +0.00229 | -0.00044 |
| 5 | forward_selection | 8 | paired | +0.00229 | -0.00044 |
| 5 | learned_weights | 8 | paired | -0.02172 | +0.00595 |
| 5 | stacking | 8 | paired | -0.02173 | +0.00592 |
| 5 | threshold | 8 | paired | -0.02172 | +0.00595 |
| 5 | top_k | 8 | paired | +0.00229 | -0.00044 |
| 6 | – | 1 | paired | +0.01109 | -0.00047 |
| 7 | – | 9 | paired | -0.00349 | -0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00023 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00023 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00023 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00023 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02050 | +0.00593 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00113 | -0.00005 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00158 | +0.00018 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00023 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.4697 | 321.7502 | – | – | – |
| 2 | – | – | 6.6308 | – | backward_elimination 153.4908, best_party 139.9980, cost_aware 154.0550, diversity_selection 155.1998, dynamic_selection 517.8723, equal_weights 515.1544, exhaustive_selection 166.3536, forward_selection 148.0075, learned_weights 516.2635, stacking 472.9524, threshold 510.4521, top_k 159.6807 | 34312192 | – |
| 3 | – | – | 5.5489 | – | backward_elimination 94.3397, best_party 103.6879, cost_aware 108.7744, diversity_selection 86.7970, dynamic_selection 533.9003, equal_weights 542.9807, exhaustive_selection 94.9756, forward_selection 94.2365, learned_weights 505.3038, stacking 480.2667, threshold 326.6467, top_k 105.3889 | 24924160 | – |
| 4 | – | – | 0.2996 | 85.2479 | – | 7372800 | – |
| 5 | – | – | 6.5039 | – | backward_elimination 120.1669, best_party 94.0387, cost_aware 101.6068, diversity_selection 95.3474, dynamic_selection 518.1296, equal_weights 501.7664, exhaustive_selection 95.6310, forward_selection 95.6436, learned_weights 470.1028, stacking 489.4106, threshold 536.9182, top_k 99.2325 | 34394112 | – |
| 6 | – | – | 0.5684 | 152.6181 | – | 7405568 | – |
| 7 | – | – | 0.3888 | 82.6421 | – | 7393280 | – |
| 8 | – | – | 9.2064 | 316.9545 | – | – | – |
| 9 | – | – | 9.5192 | 316.9521 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
