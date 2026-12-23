# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49385 | 0.91339 |
| 3 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48947 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49943 | 0.91280 |
| 5 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 5 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 5 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 5 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 5 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47914 | 0.91916 |
| 5 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 5 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 5 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47914 | 0.91916 |
| 5 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47914 | 0.91916 |
| 5 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49679 | 0.91161 |
| 6 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47954 | 0.91914 |
| 6 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 6 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47953 | 0.91913 |
| 6 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47954 | 0.91914 |
| 6 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50242 | 0.91334 |
| 7 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 7 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 7 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 7 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 7 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 7 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 7 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 7 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 7 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47976 | 0.91924 |
| 7 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49697 | 0.91335 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.00557 | -0.00007 |
| 3 | – | 1 | paired | -0.00880 | -0.00060 |
| 4 | – | 8 | paired | -0.00147 | -0.00054 |
| 5 | backward_elimination | 9 | paired | -0.00263 | -0.00184 |
| 5 | best_party | 9 | paired | -0.00263 | -0.00184 |
| 5 | cost_aware | 9 | paired | -0.00263 | -0.00184 |
| 5 | diversity_selection | 9 | paired | -0.00263 | -0.00184 |
| 5 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 5 | equal_weights | 9 | paired | -0.02028 | +0.00571 |
| 5 | exhaustive_selection | 9 | paired | -0.00263 | -0.00184 |
| 5 | forward_selection | 9 | paired | -0.00263 | -0.00184 |
| 5 | learned_weights | 9 | paired | -0.02028 | +0.00571 |
| 5 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 5 | threshold | 9 | paired | -0.02028 | +0.00571 |
| 5 | top_k | 9 | paired | -0.00263 | -0.00184 |
| 6 | backward_elimination | 8 | paired | +0.00152 | +0.00000 |
| 6 | best_party | 8 | paired | +0.00152 | +0.00000 |
| 6 | cost_aware | 8 | paired | +0.00152 | +0.00000 |
| 6 | diversity_selection | 8 | paired | +0.00152 | +0.00000 |
| 6 | dynamic_selection | 8 | paired | -0.02193 | +0.00592 |
| 6 | equal_weights | 8 | paired | -0.02136 | +0.00580 |
| 6 | exhaustive_selection | 8 | paired | +0.00152 | +0.00000 |
| 6 | forward_selection | 8 | paired | +0.00152 | +0.00000 |
| 6 | learned_weights | 8 | paired | -0.02137 | +0.00579 |
| 6 | stacking | 8 | paired | -0.02193 | +0.00592 |
| 6 | threshold | 8 | paired | -0.02136 | +0.00580 |
| 6 | top_k | 8 | paired | +0.00152 | +0.00000 |
| 7 | backward_elimination | 1 | paired | -0.00130 | +0.00015 |
| 7 | best_party | 1 | paired | -0.00130 | +0.00015 |
| 7 | cost_aware | 1 | paired | -0.00130 | +0.00015 |
| 7 | diversity_selection | 1 | paired | -0.00130 | +0.00015 |
| 7 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 7 | equal_weights | 1 | paired | -0.01851 | +0.00603 |
| 7 | exhaustive_selection | 1 | paired | -0.00130 | +0.00015 |
| 7 | forward_selection | 1 | paired | -0.00130 | +0.00015 |
| 7 | learned_weights | 1 | paired | -0.01851 | +0.00603 |
| 7 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 7 | threshold | 1 | paired | -0.01851 | +0.00603 |
| 7 | top_k | 1 | paired | -0.00130 | +0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02005 | +0.00585 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02005 | +0.00585 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00080 | -0.00056 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02005 | +0.00584 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00528 | -0.00040 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6599 | 271.7550 | – | – | – |
| 2 | – | – | 0.6823 | 108.6139 | – | 9060352 | – |
| 3 | – | – | 0.6681 | 107.3251 | – | 7966720 | – |
| 4 | – | – | 0.6333 | 115.7413 | – | 8015872 | – |
| 5 | – | – | 4.5201 | – | backward_elimination 105.6343, best_party 110.0879, cost_aware 105.2447, diversity_selection 110.8249, dynamic_selection 328.8700, equal_weights 311.1800, exhaustive_selection 105.7324, forward_selection 106.6421, learned_weights 313.3648, stacking 316.8892, threshold 313.5963, top_k 106.0619 | 22761472 | – |
| 6 | – | – | 4.7840 | – | backward_elimination 107.2818, best_party 109.0729, cost_aware 108.7950, diversity_selection 102.6376, dynamic_selection 325.2596, equal_weights 314.3514, exhaustive_selection 109.9425, forward_selection 104.2907, learned_weights 317.3596, stacking 309.4700, threshold 300.6456, top_k 104.4818 | 36618240 | – |
| 7 | – | – | 4.8672 | – | backward_elimination 113.3410, best_party 108.5712, cost_aware 107.0942, diversity_selection 111.4461, dynamic_selection 329.2879, equal_weights 306.6334, exhaustive_selection 113.0394, forward_selection 108.1725, learned_weights 317.3352, stacking 312.3116, threshold 324.1177, top_k 95.2444 | 35012608 | – |
| 8 | – | – | 6.2746 | 253.5706 | – | – | – |
| 9 | – | – | 5.1430 | 264.5017 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
