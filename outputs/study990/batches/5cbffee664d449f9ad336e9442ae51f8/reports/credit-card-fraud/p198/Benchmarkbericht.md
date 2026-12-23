# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81801 | 0.99930 |
| 2 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 2 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89989 | 0.99954 |
| 2 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 3 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77864 | 0.99919 |
| 4 | credit-card-fraud | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80537 | 0.99926 |
| 4 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 5 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89218 | 0.99951 |
| 9 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83019 | 0.99933 |
| 9 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89505 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02051 | -0.00009 |
| 2 | backward_elimination | 7 | paired | -0.01445 | -0.00005 |
| 2 | best_party | 7 | paired | -0.04889 | -0.00019 |
| 2 | cost_aware | 7 | paired | -0.04889 | -0.00019 |
| 2 | diversity_selection | 7 | paired | -0.01445 | -0.00005 |
| 2 | dynamic_selection | 7 | paired | -0.08032 | -0.00025 |
| 2 | equal_weights | 7 | paired | -0.03406 | -0.00011 |
| 2 | exhaustive_selection | 7 | paired | -0.01445 | -0.00005 |
| 2 | forward_selection | 7 | paired | -0.01445 | -0.00005 |
| 2 | learned_weights | 7 | paired | +0.00156 | +0.00000 |
| 2 | stacking | 7 | paired | -0.01829 | -0.00005 |
| 2 | threshold | 7 | paired | -0.01445 | -0.00005 |
| 2 | top_k | 7 | paired | -0.01445 | -0.00005 |
| 3 | – | 5 | paired | -0.11968 | -0.00035 |
| 4 | backward_elimination | 6 | paired | -0.01829 | -0.00005 |
| 4 | best_party | 6 | paired | -0.02051 | -0.00009 |
| 4 | cost_aware | 6 | paired | -0.02051 | -0.00009 |
| 4 | diversity_selection | 6 | paired | -0.01829 | -0.00005 |
| 4 | dynamic_selection | 6 | paired | -0.09295 | -0.00028 |
| 4 | equal_weights | 6 | paired | -0.02871 | -0.00009 |
| 4 | exhaustive_selection | 6 | paired | -0.01829 | -0.00005 |
| 4 | forward_selection | 6 | paired | -0.01829 | -0.00005 |
| 4 | learned_weights | 6 | paired | -0.00328 | +0.00000 |
| 4 | stacking | 6 | paired | -0.02346 | -0.00007 |
| 4 | threshold | 6 | paired | -0.01829 | -0.00005 |
| 4 | top_k | 6 | paired | -0.01829 | -0.00005 |
| 8 | – | 7 | paired | -0.00614 | -0.00004 |
| 9 | backward_elimination | 5 | paired | -0.00328 | +0.00000 |
| 9 | best_party | 5 | paired | -0.00161 | +0.00000 |
| 9 | cost_aware | 5 | paired | -0.00161 | +0.00000 |
| 9 | diversity_selection | 5 | paired | -0.00328 | +0.00000 |
| 9 | dynamic_selection | 5 | paired | -0.06813 | -0.00021 |
| 9 | equal_weights | 5 | paired | -0.03406 | -0.00011 |
| 9 | exhaustive_selection | 5 | paired | -0.00328 | +0.00000 |
| 9 | forward_selection | 5 | paired | -0.00328 | +0.00000 |
| 9 | learned_weights | 5 | paired | -0.00161 | +0.00000 |
| 9 | stacking | 5 | paired | -0.02346 | -0.00007 |
| 9 | threshold | 5 | paired | -0.00328 | +0.00000 |
| 9 | top_k | 5 | paired | -0.00328 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02173 | -0.00006 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03228 | -0.00010 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00111 | +0.00000 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04877 | -0.00016 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08047 | -0.00025 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02367 | -0.00009 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02367 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2610 | 48.8197 | – | 7876608 | – |
| 2 | – | – | 5.6605 | – | backward_elimination 96.3744, best_party 29.9962, cost_aware 30.5130, diversity_selection 117.1796, dynamic_selection 161.2333, equal_weights 165.1862, exhaustive_selection 119.9841, forward_selection 109.2572, learned_weights 170.4769, stacking 170.5526, threshold 123.9722, top_k 118.7034 | 10027008 | – |
| 3 | – | – | 0.3458 | 52.5277 | – | 6508544 | – |
| 4 | – | – | 6.2254 | – | backward_elimination 125.4282, best_party 59.6668, cost_aware 55.3562, diversity_selection 122.6976, dynamic_selection 177.2040, equal_weights 183.8974, exhaustive_selection 125.3390, forward_selection 120.2838, learned_weights 177.0732, stacking 186.4749, threshold 124.9743, top_k 122.5522 | 9097216 | – |
| 5 | – | – | 0.7566 | 51.6052 | – | – | – |
| 6 | – | – | 0.7144 | 48.2551 | – | – | – |
| 7 | – | – | 0.5148 | 42.4584 | – | – | – |
| 8 | – | – | 0.3271 | 58.4044 | – | 5947392 | – |
| 9 | – | – | 5.6459 | – | backward_elimination 112.8493, best_party 65.3227, cost_aware 63.4206, diversity_selection 124.4572, dynamic_selection 177.8722, equal_weights 165.9644, exhaustive_selection 137.7426, forward_selection 139.4658, learned_weights 198.7360, stacking 188.4891, threshold 122.5762, top_k 142.7351 | 9957376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
