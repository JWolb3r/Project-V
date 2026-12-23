# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 3 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90447 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91075 | 0.99960 |
| 7 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90591 | 0.99956 |
| 8 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 9 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00758 | +0.00002 |
| 2 | – | 8 | paired | -0.05065 | -0.00016 |
| 3 | backward_elimination | 8 | paired | -0.05065 | -0.00016 |
| 3 | best_party | 8 | paired | -0.05065 | -0.00016 |
| 3 | cost_aware | 8 | paired | -0.05065 | -0.00016 |
| 3 | diversity_selection | 8 | paired | -0.05065 | -0.00016 |
| 3 | dynamic_selection | 8 | paired | -0.02871 | -0.00009 |
| 3 | equal_weights | 8 | paired | -0.02871 | -0.00009 |
| 3 | exhaustive_selection | 8 | paired | -0.05065 | -0.00016 |
| 3 | forward_selection | 8 | paired | -0.05065 | -0.00016 |
| 3 | learned_weights | 8 | paired | -0.03949 | -0.00012 |
| 3 | stacking | 8 | paired | -0.04502 | -0.00014 |
| 3 | threshold | 8 | paired | -0.02871 | -0.00009 |
| 3 | top_k | 8 | paired | -0.05065 | -0.00016 |
| 5 | – | 6 | paired | -0.03406 | -0.00011 |
| 7 | backward_elimination | 4 | paired | +0.00758 | +0.00002 |
| 7 | best_party | 4 | paired | +0.00758 | +0.00002 |
| 7 | cost_aware | 4 | paired | +0.00758 | +0.00002 |
| 7 | diversity_selection | 4 | paired | +0.00758 | +0.00002 |
| 7 | dynamic_selection | 4 | paired | -0.00820 | -0.00002 |
| 7 | equal_weights | 4 | paired | -0.00820 | -0.00002 |
| 7 | exhaustive_selection | 4 | paired | +0.00758 | +0.00002 |
| 7 | forward_selection | 4 | paired | +0.00758 | +0.00002 |
| 7 | learned_weights | 4 | paired | +0.00615 | +0.00002 |
| 7 | stacking | 4 | paired | +0.01243 | +0.00005 |
| 7 | threshold | 4 | paired | -0.00820 | -0.00002 |
| 7 | top_k | 4 | paired | +0.00758 | +0.00002 |
| 9 | backward_elimination | 6 | paired | -0.03406 | -0.00011 |
| 9 | best_party | 6 | paired | -0.03406 | -0.00011 |
| 9 | cost_aware | 6 | paired | -0.03406 | -0.00011 |
| 9 | diversity_selection | 6 | paired | -0.03406 | -0.00011 |
| 9 | dynamic_selection | 6 | paired | -0.03949 | -0.00012 |
| 9 | equal_weights | 6 | paired | -0.03949 | -0.00012 |
| 9 | exhaustive_selection | 6 | paired | -0.03406 | -0.00011 |
| 9 | forward_selection | 6 | paired | -0.03406 | -0.00011 |
| 9 | learned_weights | 6 | paired | -0.02346 | -0.00007 |
| 9 | stacking | 6 | paired | -0.03949 | -0.00012 |
| 9 | threshold | 6 | paired | -0.03949 | -0.00012 |
| 9 | top_k | 6 | paired | -0.03406 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01893 | -0.00006 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02547 | -0.00008 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02547 | -0.00008 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02403 | -0.00007 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02547 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5564 | 145.9885 | – | 9515008 | – |
| 2 | – | – | 0.4287 | 162.9618 | – | 6356992 | – |
| 3 | – | – | 6.5889 | – | backward_elimination 160.8839, best_party 165.3613, cost_aware 212.6668, diversity_selection 205.6680, dynamic_selection 389.6688, equal_weights 387.1092, exhaustive_selection 197.8423, forward_selection 199.8761, learned_weights 389.1381, stacking 377.9530, threshold 378.9521, top_k 203.6882 | 9306112 | – |
| 4 | – | – | 0.7237 | 45.5236 | – | – | – |
| 5 | – | – | 0.4570 | 160.0202 | – | 9515008 | – |
| 6 | – | – | 0.7463 | 52.6405 | – | – | – |
| 7 | – | – | 5.1173 | – | backward_elimination 179.2115, best_party 147.8779, cost_aware 124.5396, diversity_selection 153.3794, dynamic_selection 375.1937, equal_weights 380.8384, exhaustive_selection 182.3047, forward_selection 180.7729, learned_weights 373.2262, stacking 372.9401, threshold 386.6128, top_k 179.3117 | 9846784 | – |
| 8 | – | – | 0.7929 | 50.9775 | – | – | – |
| 9 | – | – | 5.5669 | – | backward_elimination 189.6985, best_party 199.5355, cost_aware 188.0365, diversity_selection 198.3926, dynamic_selection 376.5808, equal_weights 424.3522, exhaustive_selection 207.9418, forward_selection 212.0245, learned_weights 440.8267, stacking 435.1997, threshold 436.2125, top_k 211.3748 | 10248192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
