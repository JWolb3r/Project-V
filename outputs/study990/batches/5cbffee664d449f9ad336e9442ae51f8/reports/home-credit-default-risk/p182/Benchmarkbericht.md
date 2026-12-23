# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 3 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 3 | home-credit-default-risk | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 3 | home-credit-default-risk | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 3 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 3 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48017 | 0.91926 |
| 3 | home-credit-default-risk | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48155 | 0.91921 |
| 3 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 3 | home-credit-default-risk | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 3 | home-credit-default-risk | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48564 | 0.91852 |
| 3 | home-credit-default-risk | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48155 | 0.91921 |
| 3 | home-credit-default-risk | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50176 | 0.91368 |
| 4 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 4 | home-credit-default-risk | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 4 | home-credit-default-risk | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 4 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 4 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91922 |
| 4 | home-credit-default-risk | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48014 | 0.91914 |
| 4 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 4 | home-credit-default-risk | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 4 | home-credit-default-risk | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48366 | 0.91841 |
| 4 | home-credit-default-risk | knn | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48014 | 0.91914 |
| 4 | home-credit-default-risk | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50481 | 0.91340 |
| 5 | home-credit-default-risk | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49746 | 0.91261 |
| 6 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48034 | 0.91916 |
| 6 | home-credit-default-risk | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48047 | 0.91893 |
| 6 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48443 | 0.91838 |
| 6 | home-credit-default-risk | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48047 | 0.91893 |
| 6 | home-credit-default-risk | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49512 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49594 | 0.91230 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00654 | +0.00020 |
| 3 | backward_elimination | 8 | paired | +0.00086 | +0.00034 |
| 3 | best_party | 8 | paired | +0.00086 | +0.00034 |
| 3 | cost_aware | 8 | paired | +0.00086 | +0.00034 |
| 3 | diversity_selection | 8 | paired | +0.00086 | +0.00034 |
| 3 | dynamic_selection | 8 | paired | -0.02073 | +0.00592 |
| 3 | equal_weights | 8 | paired | -0.01935 | +0.00587 |
| 3 | exhaustive_selection | 8 | paired | +0.00086 | +0.00034 |
| 3 | forward_selection | 8 | paired | +0.00086 | +0.00034 |
| 3 | learned_weights | 8 | paired | -0.01526 | +0.00519 |
| 3 | stacking | 8 | paired | -0.02193 | +0.00593 |
| 3 | threshold | 8 | paired | -0.01935 | +0.00587 |
| 3 | top_k | 8 | paired | +0.00086 | +0.00034 |
| 4 | backward_elimination | 1 | paired | +0.00654 | +0.00020 |
| 4 | best_party | 1 | paired | +0.00654 | +0.00020 |
| 4 | cost_aware | 1 | paired | +0.00654 | +0.00020 |
| 4 | diversity_selection | 1 | paired | +0.00654 | +0.00020 |
| 4 | dynamic_selection | 1 | paired | -0.01891 | +0.00602 |
| 4 | equal_weights | 1 | paired | -0.01813 | +0.00593 |
| 4 | exhaustive_selection | 1 | paired | +0.00654 | +0.00020 |
| 4 | forward_selection | 1 | paired | +0.00654 | +0.00020 |
| 4 | learned_weights | 1 | paired | -0.01461 | +0.00520 |
| 4 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 4 | threshold | 1 | paired | -0.01813 | +0.00593 |
| 4 | top_k | 1 | paired | +0.00654 | +0.00020 |
| 5 | – | 9 | paired | -0.00197 | -0.00085 |
| 6 | backward_elimination | 9 | paired | -0.00430 | -0.00070 |
| 6 | best_party | 9 | paired | -0.00430 | -0.00070 |
| 6 | cost_aware | 9 | paired | -0.00430 | -0.00070 |
| 6 | diversity_selection | 9 | paired | -0.00430 | -0.00070 |
| 6 | dynamic_selection | 9 | paired | -0.01908 | +0.00571 |
| 6 | equal_weights | 9 | paired | -0.01895 | +0.00548 |
| 6 | exhaustive_selection | 9 | paired | -0.00430 | -0.00070 |
| 6 | forward_selection | 9 | paired | -0.00430 | -0.00070 |
| 6 | learned_weights | 9 | paired | -0.01500 | +0.00493 |
| 6 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 6 | threshold | 9 | paired | -0.01895 | +0.00548 |
| 6 | top_k | 9 | paired | -0.00430 | -0.00070 |
| 7 | – | 8 | paired | -0.00496 | -0.00104 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01881 | +0.00576 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01958 | +0.00588 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01495 | +0.00511 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01881 | +0.00576 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00013 | -0.00056 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00103 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4048 | 262.7398 | – | – | – |
| 2 | – | – | 0.9040 | 161.5958 | – | 7372800 | – |
| 3 | – | – | 4.5477 | – | backward_elimination 177.3223, best_party 183.9912, cost_aware 184.8645, diversity_selection 189.1654, dynamic_selection 292.3464, equal_weights 292.0201, exhaustive_selection 171.6402, forward_selection 183.8324, learned_weights 301.6554, stacking 284.5832, threshold 289.9530, top_k 173.1342 | 13701120 | – |
| 4 | – | – | 4.2724 | – | backward_elimination 163.0035, best_party 169.8090, cost_aware 164.6611, diversity_selection 162.4012, dynamic_selection 291.4300, equal_weights 300.4802, exhaustive_selection 162.8175, forward_selection 157.5576, learned_weights 303.6274, stacking 289.4538, threshold 281.5125, top_k 167.2661 | 33923072 | – |
| 5 | – | – | 0.7534 | 121.0162 | – | 5971968 | – |
| 6 | – | – | 4.3571 | – | backward_elimination 159.8809, best_party 157.8388, cost_aware 170.6459, diversity_selection 175.5618, dynamic_selection 303.3146, equal_weights 288.5795, exhaustive_selection 179.5158, forward_selection 155.5551, learned_weights 286.9241, stacking 288.0654, threshold 288.6737, top_k 160.7115 | 25169920 | – |
| 7 | – | – | 0.5678 | 110.6258 | – | 6426624 | – |
| 8 | – | – | 4.8115 | 267.1006 | – | – | – |
| 9 | – | – | 4.0957 | 241.2481 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
