# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 1 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 1 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 1 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 1 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74978 | 0.99912 |
| 1 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 1 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 1 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 1 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91529 | 0.99961 |
| 1 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92096 | 0.99963 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83604 | 0.99933 |
| 5 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56708 | 0.99865 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 7 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 7 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69330 | 0.99900 |
| 7 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 7 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 8 | credit-card-fraud | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69330 | 0.99900 |
| 8 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 8 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 8 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91976 | 0.99963 |
| 9 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.02264 | +0.00009 |
| 1 | best_party | 2 | paired | +0.02264 | +0.00009 |
| 1 | cost_aware | 2 | paired | +0.02264 | +0.00009 |
| 1 | diversity_selection | 2 | paired | +0.02264 | +0.00009 |
| 1 | dynamic_selection | 2 | paired | -0.14854 | -0.00042 |
| 1 | equal_weights | 2 | paired | -0.11281 | -0.00033 |
| 1 | exhaustive_selection | 2 | paired | +0.02264 | +0.00009 |
| 1 | forward_selection | 2 | paired | +0.02264 | +0.00009 |
| 1 | learned_weights | 2 | paired | +0.01696 | +0.00007 |
| 1 | stacking | 2 | paired | -0.00161 | +0.00000 |
| 1 | threshold | 2 | paired | -0.00474 | -0.00002 |
| 1 | top_k | 2 | paired | +0.02264 | +0.00009 |
| 4 | – | 3 | paired | -0.06228 | -0.00021 |
| 5 | – | 2 | paired | -0.33125 | -0.00090 |
| 7 | backward_elimination | 6 | paired | -0.00820 | -0.00002 |
| 7 | best_party | 6 | paired | -0.03420 | -0.00021 |
| 7 | cost_aware | 6 | paired | -0.03420 | -0.00021 |
| 7 | diversity_selection | 6 | paired | -0.00820 | -0.00002 |
| 7 | dynamic_selection | 6 | paired | -0.20503 | -0.00054 |
| 7 | equal_weights | 6 | paired | -0.10606 | -0.00032 |
| 7 | exhaustive_selection | 6 | paired | -0.00820 | -0.00002 |
| 7 | forward_selection | 6 | paired | -0.00820 | -0.00002 |
| 7 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 6 | paired | -0.00328 | +0.00000 |
| 7 | threshold | 6 | paired | -0.00328 | +0.00000 |
| 7 | top_k | 6 | paired | -0.00820 | -0.00002 |
| 8 | backward_elimination | 3 | paired | -0.04502 | -0.00014 |
| 8 | best_party | 3 | paired | +0.02143 | +0.00009 |
| 8 | cost_aware | 3 | paired | +0.02143 | +0.00009 |
| 8 | diversity_selection | 3 | paired | +0.02143 | +0.00009 |
| 8 | dynamic_selection | 3 | paired | -0.20503 | -0.00054 |
| 8 | equal_weights | 3 | paired | -0.11281 | -0.00033 |
| 8 | exhaustive_selection | 3 | paired | +0.02143 | +0.00009 |
| 8 | forward_selection | 3 | paired | +0.02143 | +0.00009 |
| 8 | learned_weights | 3 | paired | +0.02143 | +0.00009 |
| 8 | stacking | 3 | paired | -0.00328 | +0.00000 |
| 8 | threshold | 3 | paired | +0.02143 | +0.00009 |
| 8 | top_k | 3 | paired | +0.02143 | +0.00009 |
| 9 | – | 6 | paired | -0.03420 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00329 | -0.00001 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18620 | -0.00050 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00272 | +0.00000 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00002 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00329 | -0.00001 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11056 | -0.00033 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01280 | +0.00005 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00447 | +0.00002 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01196 | +0.00005 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14258 | -0.00044 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.6591 | – | backward_elimination 1.7889, best_party 2.1069, cost_aware 3.3687, diversity_selection 3.4145, dynamic_selection 20.7429, equal_weights 25.3169, exhaustive_selection 3.5682, forward_selection 4.0420, learned_weights 20.5672, stacking 17.0667, threshold 7.7634, top_k 4.8158 | 9576448 | – |
| 2 | – | – | 0.7132 | 46.2351 | – | – | – |
| 3 | – | – | 0.6632 | 45.2378 | – | – | – |
| 4 | – | – | 0.2129 | 5.0281 | – | 6770688 | – |
| 5 | – | – | 0.2531 | 5.5841 | – | 8798208 | – |
| 6 | – | – | 0.5478 | 46.3803 | – | – | – |
| 7 | – | – | 6.5517 | – | backward_elimination 13.5695, best_party 3.1566, cost_aware 4.3972, diversity_selection 8.1968, dynamic_selection 27.9020, equal_weights 23.9097, exhaustive_selection 13.7762, forward_selection 13.7415, learned_weights 22.9116, stacking 25.6562, threshold 14.6564, top_k 19.9298 | 8335360 | – |
| 8 | – | – | 6.1997 | – | backward_elimination 20.1682, best_party 5.8146, cost_aware 7.3536, diversity_selection 6.4384, dynamic_selection 35.0457, equal_weights 28.3454, exhaustive_selection 6.4876, forward_selection 5.8317, learned_weights 30.5698, stacking 29.8398, threshold 6.7052, top_k 9.1234 | 9596928 | – |
| 9 | – | – | 0.2335 | 5.1494 | – | 6148096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
