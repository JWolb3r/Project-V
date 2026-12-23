# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49958 | 0.91342 |
| 3 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48921 | 0.91461 |
| 4 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 4 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 4 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 4 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 4 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91924 |
| 4 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 4 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 4 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91924 |
| 4 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47917 | 0.91926 |
| 4 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91924 |
| 4 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50124 | 0.91209 |
| 5 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 5 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 5 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 5 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 5 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 5 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 5 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49723 | 0.91285 |
| 6 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48905 | 0.91332 |
| 7 | home-credit-default-risk | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49357 | 0.91316 |
| 7 | home-credit-default-risk | knn | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49968 | 0.91264 |
| 7 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49968 | 0.91264 |
| 7 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49968 | 0.91264 |
| 7 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49968 | 0.91264 |
| 7 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49968 | 0.91264 |
| 7 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49968 | 0.91264 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00131 | +0.00021 |
| 3 | – | 9 | paired | -0.01021 | +0.00115 |
| 4 | backward_elimination | 9 | paired | +0.00182 | -0.00137 |
| 4 | best_party | 9 | paired | +0.00182 | -0.00137 |
| 4 | cost_aware | 9 | paired | +0.00182 | -0.00137 |
| 4 | diversity_selection | 9 | paired | +0.00182 | -0.00137 |
| 4 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 4 | equal_weights | 9 | paired | -0.02046 | +0.00579 |
| 4 | exhaustive_selection | 9 | paired | +0.00182 | -0.00137 |
| 4 | forward_selection | 9 | paired | +0.00182 | -0.00137 |
| 4 | learned_weights | 9 | paired | -0.02046 | +0.00579 |
| 4 | stacking | 9 | paired | -0.02026 | +0.00580 |
| 4 | threshold | 9 | paired | -0.02046 | +0.00579 |
| 4 | top_k | 9 | paired | +0.00182 | -0.00137 |
| 5 | backward_elimination | 1 | paired | -0.00104 | -0.00036 |
| 5 | best_party | 1 | paired | -0.00104 | -0.00036 |
| 5 | cost_aware | 1 | paired | -0.00104 | -0.00036 |
| 5 | diversity_selection | 1 | paired | -0.00104 | -0.00036 |
| 5 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 5 | equal_weights | 1 | paired | -0.01930 | +0.00606 |
| 5 | exhaustive_selection | 1 | paired | -0.00104 | -0.00036 |
| 5 | forward_selection | 1 | paired | -0.00104 | -0.00036 |
| 5 | learned_weights | 1 | paired | -0.01930 | +0.00606 |
| 5 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 5 | threshold | 1 | paired | -0.01930 | +0.00606 |
| 5 | top_k | 1 | paired | -0.00104 | -0.00036 |
| 6 | – | 8 | paired | -0.01185 | -0.00002 |
| 7 | backward_elimination | 8 | paired | -0.00733 | -0.00018 |
| 7 | best_party | 8 | paired | -0.00122 | -0.00070 |
| 7 | cost_aware | 8 | paired | -0.00122 | -0.00070 |
| 7 | diversity_selection | 8 | paired | -0.00122 | -0.00070 |
| 7 | dynamic_selection | 8 | paired | -0.02193 | +0.00593 |
| 7 | equal_weights | 8 | paired | -0.02193 | +0.00593 |
| 7 | exhaustive_selection | 8 | paired | -0.00122 | -0.00070 |
| 7 | forward_selection | 8 | paired | -0.00122 | -0.00070 |
| 7 | learned_weights | 8 | paired | -0.02193 | +0.00593 |
| 7 | stacking | 8 | paired | -0.02193 | +0.00593 |
| 7 | threshold | 8 | paired | -0.02193 | +0.00593 |
| 7 | top_k | 8 | paired | -0.00122 | -0.00070 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00015 | -0.00081 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00015 | -0.00081 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00692 | +0.00045 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00015 | -0.00081 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00218 | -0.00063 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02050 | +0.00593 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00015 | -0.00081 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00015 | -0.00081 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00015 | -0.00081 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.9778 | 338.0047 | – | – | – |
| 2 | – | – | 0.7839 | 107.7542 | – | 8683520 | – |
| 3 | – | – | 0.5804 | 115.9644 | – | 7835648 | – |
| 4 | – | – | 5.7498 | – | backward_elimination 109.6052, best_party 101.2671, cost_aware 106.3708, diversity_selection 93.7837, dynamic_selection 501.3537, equal_weights 511.0958, exhaustive_selection 113.0109, forward_selection 99.8518, learned_weights 453.4010, stacking 490.9132, threshold 503.4706, top_k 102.3900 | 22454272 | – |
| 5 | – | – | 6.7607 | – | backward_elimination 108.7459, best_party 107.5900, cost_aware 102.1650, diversity_selection 99.6249, dynamic_selection 512.7475, equal_weights 484.2013, exhaustive_selection 91.9566, forward_selection 84.9254, learned_weights 355.7474, stacking 393.1283, threshold 512.8748, top_k 104.4837 | 35815424 | – |
| 6 | – | – | 0.7863 | 90.8875 | – | 7475200 | – |
| 7 | – | – | 6.2853 | – | backward_elimination 99.5295, best_party 99.3085, cost_aware 90.2015, diversity_selection 100.5674, dynamic_selection 480.2444, equal_weights 484.2692, exhaustive_selection 101.3112, forward_selection 108.4540, learned_weights 494.9347, stacking 508.9777, threshold 503.7487, top_k 92.9335 | 15122432 | – |
| 8 | – | – | 7.9717 | 307.8953 | – | – | – |
| 9 | – | – | 5.4383 | 327.3563 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
