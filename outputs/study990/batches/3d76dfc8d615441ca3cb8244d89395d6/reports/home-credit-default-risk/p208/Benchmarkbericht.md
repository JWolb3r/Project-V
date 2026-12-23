# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 2 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 2 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 2 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 2 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91924 |
| 2 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 2 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 2 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91924 |
| 2 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91924 |
| 2 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50144 | 0.91246 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48608 | 0.91355 |
| 4 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 4 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 4 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 4 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 4 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 4 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 4 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50740 | 0.91111 |
| 5 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 6 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48630 | 0.91366 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 8 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 8 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 8 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 8 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 8 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 8 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91924 |
| 8 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50241 | 0.91270 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.00202 | -0.00099 |
| 2 | best_party | 9 | paired | +0.00202 | -0.00099 |
| 2 | cost_aware | 9 | paired | +0.00202 | -0.00099 |
| 2 | diversity_selection | 9 | paired | +0.00202 | -0.00099 |
| 2 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 2 | equal_weights | 9 | paired | -0.02046 | +0.00579 |
| 2 | exhaustive_selection | 9 | paired | +0.00202 | -0.00099 |
| 2 | forward_selection | 9 | paired | +0.00202 | -0.00099 |
| 2 | learned_weights | 9 | paired | -0.02046 | +0.00579 |
| 2 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 2 | threshold | 9 | paired | -0.02046 | +0.00579 |
| 2 | top_k | 9 | paired | +0.00202 | -0.00099 |
| 3 | – | 7 | paired | -0.01482 | +0.00021 |
| 4 | backward_elimination | 7 | paired | +0.00650 | -0.00223 |
| 4 | best_party | 7 | paired | +0.00650 | -0.00223 |
| 4 | cost_aware | 7 | paired | +0.00650 | -0.00223 |
| 4 | diversity_selection | 7 | paired | +0.00650 | -0.00223 |
| 4 | dynamic_selection | 7 | paired | -0.02193 | +0.00593 |
| 4 | equal_weights | 7 | paired | -0.02193 | +0.00593 |
| 4 | exhaustive_selection | 7 | paired | +0.00650 | -0.00223 |
| 4 | forward_selection | 7 | paired | +0.00650 | -0.00223 |
| 4 | learned_weights | 7 | paired | -0.02193 | +0.00593 |
| 4 | stacking | 7 | paired | -0.02172 | +0.00595 |
| 4 | threshold | 7 | paired | -0.02193 | +0.00593 |
| 4 | top_k | 7 | paired | +0.00650 | -0.00223 |
| 5 | – | 1 | paired | +0.00414 | -0.00050 |
| 6 | – | 9 | paired | -0.01312 | +0.00021 |
| 8 | backward_elimination | 1 | paired | +0.00414 | -0.00050 |
| 8 | best_party | 1 | paired | +0.00414 | -0.00050 |
| 8 | cost_aware | 1 | paired | +0.00414 | -0.00050 |
| 8 | diversity_selection | 1 | paired | +0.00414 | -0.00050 |
| 8 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 8 | equal_weights | 1 | paired | -0.01930 | +0.00606 |
| 8 | exhaustive_selection | 1 | paired | +0.00414 | -0.00050 |
| 8 | forward_selection | 1 | paired | +0.00414 | -0.00050 |
| 8 | learned_weights | 1 | paired | -0.01930 | +0.00606 |
| 8 | stacking | 1 | paired | -0.01931 | +0.00603 |
| 8 | threshold | 1 | paired | -0.01930 | +0.00606 |
| 8 | top_k | 1 | paired | +0.00414 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02050 | +0.00593 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00793 | -0.00003 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00422 | -0.00124 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.2236 | 302.5726 | – | – | – |
| 2 | – | – | 62.0201 | – | backward_elimination 79.9719, best_party 63.5564, cost_aware 80.4633, diversity_selection 77.3578, dynamic_selection 551.3407, equal_weights 507.0413, exhaustive_selection 66.3479, forward_selection 70.1541, learned_weights 477.1974, stacking 536.7165, threshold 491.5208, top_k 78.3597 | 25374720 | – |
| 3 | – | – | 1.0207 | 175.4795 | – | 7417856 | – |
| 4 | – | – | 6.5486 | – | backward_elimination 73.9539, best_party 79.5488, cost_aware 79.5094, diversity_selection 75.4776, dynamic_selection 499.3645, equal_weights 419.9893, exhaustive_selection 65.4370, forward_selection 52.8388, learned_weights 295.2335, stacking 486.3795, threshold 514.5872, top_k 82.7225 | 34590720 | – |
| 5 | – | – | 0.6206 | 81.7179 | – | 7680000 | – |
| 6 | – | – | 0.4493 | 82.9247 | – | 7794688 | – |
| 7 | – | – | 8.4279 | 351.6916 | – | – | – |
| 8 | – | – | 5.4902 | – | backward_elimination 73.1589, best_party 84.8254, cost_aware 78.6141, diversity_selection 77.3029, dynamic_selection 482.8283, equal_weights 524.7417, exhaustive_selection 74.3825, forward_selection 70.5761, learned_weights 494.9794, stacking 517.4928, threshold 487.7836, top_k 84.3257 | 34947072 | – |
| 9 | – | – | 8.0371 | 319.3221 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
