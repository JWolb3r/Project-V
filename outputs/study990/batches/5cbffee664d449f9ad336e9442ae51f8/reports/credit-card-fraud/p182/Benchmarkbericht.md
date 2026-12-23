# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88697 | 0.99951 |
| 1 | credit-card-fraud | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74978 | 0.99912 |
| 5 | credit-card-fraud | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74978 | 0.99912 |
| 5 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 5 | credit-card-fraud | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64745 | 0.99891 |
| 8 | credit-card-fraud | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86571 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.03261 | -0.00012 |
| 1 | best_party | 6 | paired | -0.03261 | -0.00012 |
| 1 | cost_aware | 6 | paired | -0.03261 | -0.00012 |
| 1 | diversity_selection | 6 | paired | -0.03261 | -0.00012 |
| 1 | dynamic_selection | 6 | paired | -0.01829 | -0.00005 |
| 1 | equal_weights | 6 | paired | -0.01829 | -0.00005 |
| 1 | exhaustive_selection | 6 | paired | -0.03261 | -0.00012 |
| 1 | forward_selection | 6 | paired | -0.03261 | -0.00012 |
| 1 | learned_weights | 6 | paired | -0.01135 | -0.00004 |
| 1 | stacking | 6 | paired | -0.04502 | -0.00014 |
| 1 | threshold | 6 | paired | -0.01829 | -0.00005 |
| 1 | top_k | 6 | paired | -0.03261 | -0.00012 |
| 3 | backward_elimination | 4 | paired | -0.00747 | -0.00005 |
| 3 | best_party | 4 | paired | -0.00747 | -0.00005 |
| 3 | cost_aware | 4 | paired | -0.00747 | -0.00005 |
| 3 | diversity_selection | 4 | paired | -0.00747 | -0.00005 |
| 3 | dynamic_selection | 4 | paired | -0.01829 | -0.00005 |
| 3 | equal_weights | 4 | paired | -0.01829 | -0.00005 |
| 3 | exhaustive_selection | 4 | paired | -0.00747 | -0.00005 |
| 3 | forward_selection | 4 | paired | -0.00747 | -0.00005 |
| 3 | learned_weights | 4 | paired | -0.00747 | -0.00005 |
| 3 | stacking | 4 | paired | -0.02346 | -0.00007 |
| 3 | threshold | 4 | paired | -0.01829 | -0.00005 |
| 3 | top_k | 4 | paired | -0.00747 | -0.00005 |
| 5 | backward_elimination | 2 | paired | +0.00156 | +0.00000 |
| 5 | best_party | 2 | paired | +0.00156 | +0.00000 |
| 5 | cost_aware | 2 | paired | +0.00156 | +0.00000 |
| 5 | diversity_selection | 2 | paired | +0.00156 | +0.00000 |
| 5 | dynamic_selection | 2 | paired | -0.14854 | -0.00042 |
| 5 | equal_weights | 2 | paired | -0.14854 | -0.00042 |
| 5 | exhaustive_selection | 2 | paired | +0.00156 | +0.00000 |
| 5 | forward_selection | 2 | paired | +0.00156 | +0.00000 |
| 5 | learned_weights | 2 | paired | +0.00156 | +0.00000 |
| 5 | stacking | 2 | paired | -0.03261 | -0.00012 |
| 5 | threshold | 2 | paired | +0.00156 | +0.00000 |
| 5 | top_k | 2 | paired | +0.00156 | +0.00000 |
| 7 | – | 2 | paired | -0.25087 | -0.00063 |
| 8 | – | 6 | paired | -0.03261 | -0.00012 |
| 9 | – | 4 | paired | -0.00747 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00575 | -0.00003 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01167 | -0.00004 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03370 | -0.00011 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06170 | -0.00018 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06170 | -0.00018 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09699 | -0.00027 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1685 | – | backward_elimination 136.6539, best_party 123.9112, cost_aware 176.1090, diversity_selection 165.0419, dynamic_selection 375.7548, equal_weights 368.1954, exhaustive_selection 167.7244, forward_selection 160.0311, learned_weights 374.2508, stacking 378.4636, threshold 371.4621, top_k 157.9944 | 10100736 | – |
| 2 | – | – | 0.7563 | 55.5421 | – | – | – |
| 3 | – | – | 6.1396 | – | backward_elimination 251.1151, best_party 247.8561, cost_aware 201.9062, diversity_selection 205.9096, dynamic_selection 379.3576, equal_weights 363.4499, exhaustive_selection 247.6490, forward_selection 244.9937, learned_weights 359.8832, stacking 372.3605, threshold 367.3525, top_k 233.0636 | 9744384 | – |
| 4 | – | – | 0.5536 | 51.9472 | – | – | – |
| 5 | – | – | 5.8535 | – | backward_elimination 128.5062, best_party 130.7567, cost_aware 123.0921, diversity_selection 124.3294, dynamic_selection 345.7870, equal_weights 350.0335, exhaustive_selection 137.5766, forward_selection 139.9359, learned_weights 364.4427, stacking 365.3544, threshold 145.1213, top_k 139.6086 | 10035200 | – |
| 6 | – | – | 0.6919 | 47.6153 | – | – | – |
| 7 | – | – | 0.4681 | 177.8319 | – | 8196096 | – |
| 8 | – | – | 0.4264 | 145.8925 | – | 9437184 | – |
| 9 | – | – | 0.4605 | 206.7303 | – | 9359360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
