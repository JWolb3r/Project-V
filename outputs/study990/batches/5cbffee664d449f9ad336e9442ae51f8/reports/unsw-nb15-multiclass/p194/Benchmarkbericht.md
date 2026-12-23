# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30200 | 0.67568 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35598 | 0.71599 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38891 | 0.72920 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41344 | 0.72328 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40788 | 0.74982 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41475 | 0.71120 |
| 4 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40894 | 0.72962 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36727 | 0.72577 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40894 | 0.72962 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36727 | 0.72577 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36727 | 0.72577 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33500 | 0.71784 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.73074 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36727 | 0.72577 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36727 | 0.72577 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36925 | 0.73469 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39650 | 0.74426 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.73074 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36727 | 0.72577 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28897 | 0.64733 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34509 | 0.70066 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37467 | 0.72153 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43634 | 0.75036 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42123 | 0.75251 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45864 | 0.74582 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.08929 | -0.04312 |
| 3 | backward_elimination | 1 | paired | +0.02345 | -0.00760 |
| 3 | best_party | 1 | paired | +0.02345 | -0.00760 |
| 3 | cost_aware | 1 | paired | +0.02345 | -0.00760 |
| 3 | diversity_selection | 1 | paired | +0.02345 | -0.00760 |
| 3 | dynamic_selection | 1 | paired | -0.03532 | -0.00281 |
| 3 | equal_weights | 1 | paired | -0.00238 | +0.01040 |
| 3 | exhaustive_selection | 1 | paired | +0.02345 | -0.00760 |
| 3 | forward_selection | 1 | paired | +0.02345 | -0.00760 |
| 3 | learned_weights | 1 | paired | +0.02215 | +0.00448 |
| 3 | stacking | 1 | paired | +0.01659 | +0.03102 |
| 3 | threshold | 1 | paired | +0.02345 | -0.00760 |
| 3 | top_k | 1 | paired | +0.02345 | -0.00760 |
| 4 | – | 5 | paired | +0.02227 | +0.01079 |
| 6 | backward_elimination | 5 | paired | -0.01940 | +0.00694 |
| 6 | best_party | 5 | paired | +0.02227 | +0.01079 |
| 6 | cost_aware | 5 | paired | -0.01940 | +0.00694 |
| 6 | diversity_selection | 5 | paired | -0.01940 | +0.00694 |
| 6 | dynamic_selection | 5 | paired | -0.05167 | -0.00099 |
| 6 | equal_weights | 5 | paired | -0.02621 | +0.01190 |
| 6 | exhaustive_selection | 5 | paired | -0.01940 | +0.00694 |
| 6 | forward_selection | 5 | paired | -0.01940 | +0.00694 |
| 6 | learned_weights | 5 | paired | -0.01743 | +0.01585 |
| 6 | stacking | 5 | paired | +0.00983 | +0.02542 |
| 6 | threshold | 5 | paired | -0.02621 | +0.01190 |
| 6 | top_k | 5 | paired | -0.01940 | +0.00694 |
| 8 | – | 7 | paired | -0.09558 | -0.07094 |
| 9 | backward_elimination | 7 | paired | +0.07409 | +0.02756 |
| 9 | best_party | 7 | paired | +0.07409 | +0.02756 |
| 9 | cost_aware | 7 | paired | +0.07409 | +0.02756 |
| 9 | diversity_selection | 7 | paired | +0.07409 | +0.02756 |
| 9 | dynamic_selection | 7 | paired | -0.03946 | -0.01761 |
| 9 | equal_weights | 7 | paired | -0.00988 | +0.00327 |
| 9 | exhaustive_selection | 7 | paired | +0.07409 | +0.02756 |
| 9 | forward_selection | 7 | paired | +0.07409 | +0.02756 |
| 9 | learned_weights | 7 | paired | +0.05179 | +0.03210 |
| 9 | stacking | 7 | paired | +0.03668 | +0.03424 |
| 9 | threshold | 7 | paired | +0.07409 | +0.02756 |
| 9 | top_k | 7 | paired | +0.07409 | +0.02756 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05420 | -0.03442 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.00897 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.00897 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02378 | +0.01062 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02103 | +0.03023 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01884 | +0.01748 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.00897 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04215 | -0.00714 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.00897 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03994 | +0.01025 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.00897 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.00897 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01282 | +0.00852 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6161 | 201.8631 | – | – | – |
| 2 | – | – | 0.2644 | 178.1874 | – | 3948544 | – |
| 3 | – | – | 1.7133 | – | backward_elimination 24.8617, best_party 28.5233, cost_aware 27.6750, diversity_selection 22.2964, dynamic_selection 224.3046, equal_weights 218.2193, exhaustive_selection 29.1444, forward_selection 22.5257, learned_weights 208.4304, stacking 224.5214, threshold 24.9968, top_k 24.2261 | 24371200 | – |
| 4 | – | – | 0.1184 | 23.8549 | – | 3534848 | – |
| 5 | – | – | 0.6107 | 204.0717 | – | – | – |
| 6 | – | – | 1.8511 | – | backward_elimination 189.4990, best_party 22.2036, cost_aware 172.5867, diversity_selection 150.0067, dynamic_selection 175.6827, equal_weights 207.8963, exhaustive_selection 189.4701, forward_selection 201.0462, learned_weights 202.8784, stacking 202.7373, threshold 208.5086, top_k 188.2957 | 26783744 | – |
| 7 | – | – | 0.6175 | 200.4582 | – | – | – |
| 8 | – | – | 0.1110 | 36.2436 | – | 2711552 | – |
| 9 | – | – | 2.0134 | – | backward_elimination 8.3928, best_party 9.2987, cost_aware 9.0493, diversity_selection 8.7971, dynamic_selection 211.2377, equal_weights 206.7729, exhaustive_selection 8.3140, forward_selection 8.4337, learned_weights 206.9893, stacking 206.0986, threshold 8.6760, top_k 8.5667 | 23027712 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
