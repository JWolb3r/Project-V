# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26608 | 0.50142 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43138 | 0.66822 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41882 | 0.68180 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38330 | 0.67358 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.45928 | 0.68922 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59854 | 0.72004 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44051 | 0.66859 |
| 4 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 5 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 5 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 5 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 5 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66302 | 0.78957 |
| 5 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60555 | 0.77803 |
| 5 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48231 | 0.73614 |
| 5 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 5 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 5 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67030 | 0.77929 |
| 5 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72544 | 0.80871 |
| 5 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 5 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66014 | 0.77647 |
| 6 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68593 | 0.82009 |
| 6 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49806 | 0.74635 |
| 6 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76804 | 0.84775 |
| 6 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77958 | 0.85284 |
| 6 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76586 | 0.84693 |
| 7 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41674 | 0.60842 |
| 8 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30640 | 0.53302 |
| 9 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.59855 | -0.42066 |
| 3 | backward_elimination | 4 | paired | -0.42406 | -0.25163 |
| 3 | best_party | 4 | paired | -0.42406 | -0.25163 |
| 3 | cost_aware | 4 | paired | -0.42406 | -0.25163 |
| 3 | diversity_selection | 4 | paired | -0.43319 | -0.25200 |
| 3 | dynamic_selection | 4 | paired | -0.44575 | -0.23842 |
| 3 | equal_weights | 4 | paired | -0.48127 | -0.24664 |
| 3 | exhaustive_selection | 4 | paired | -0.42406 | -0.25163 |
| 3 | forward_selection | 4 | paired | -0.42406 | -0.25163 |
| 3 | learned_weights | 4 | paired | -0.40529 | -0.23100 |
| 3 | stacking | 4 | paired | -0.26603 | -0.20018 |
| 3 | threshold | 4 | paired | -0.42406 | -0.25163 |
| 3 | top_k | 4 | paired | -0.42406 | -0.25163 |
| 5 | backward_elimination | 9 | paired | -0.20619 | -0.14425 |
| 5 | best_party | 9 | paired | -0.20619 | -0.14425 |
| 5 | cost_aware | 9 | paired | -0.20619 | -0.14425 |
| 5 | diversity_selection | 9 | paired | -0.20330 | -0.13115 |
| 5 | dynamic_selection | 9 | paired | -0.26077 | -0.14268 |
| 5 | equal_weights | 9 | paired | -0.38401 | -0.18457 |
| 5 | exhaustive_selection | 9 | paired | -0.20619 | -0.14425 |
| 5 | forward_selection | 9 | paired | -0.20619 | -0.14425 |
| 5 | learned_weights | 9 | paired | -0.19602 | -0.14142 |
| 5 | stacking | 9 | paired | -0.14088 | -0.11200 |
| 5 | threshold | 9 | paired | -0.20619 | -0.14425 |
| 5 | top_k | 9 | paired | -0.20619 | -0.14425 |
| 6 | backward_elimination | 1 | paired | -0.09876 | -0.07514 |
| 6 | best_party | 1 | paired | -0.09876 | -0.07514 |
| 6 | cost_aware | 1 | paired | -0.09876 | -0.07514 |
| 6 | diversity_selection | 1 | paired | -0.09876 | -0.07514 |
| 6 | dynamic_selection | 1 | paired | -0.17869 | -0.10199 |
| 6 | equal_weights | 1 | paired | -0.36657 | -0.17573 |
| 6 | exhaustive_selection | 1 | paired | -0.09876 | -0.07514 |
| 6 | forward_selection | 1 | paired | -0.09876 | -0.07514 |
| 6 | learned_weights | 1 | paired | -0.09659 | -0.07433 |
| 6 | stacking | 1 | paired | -0.08505 | -0.06924 |
| 6 | threshold | 1 | paired | -0.09876 | -0.07514 |
| 6 | top_k | 1 | paired | -0.09876 | -0.07514 |
| 7 | – | 9 | paired | -0.44958 | -0.31230 |
| 8 | – | 4 | paired | -0.55817 | -0.38719 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23264 | -0.14892 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16399 | -0.12714 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24509 | -0.15276 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29507 | -0.16103 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.41062 | -0.20231 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.53543 | -0.37338 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6929 | 207.7670 | – | – | – |
| 2 | – | – | 0.2973 | 652.0298 | – | 15134720 | – |
| 3 | – | – | 5.9081 | – | backward_elimination 903.0022, best_party 920.4594, cost_aware 929.4032, diversity_selection 2055.2813, dynamic_selection 4236.6236, equal_weights 4524.2436, exhaustive_selection 938.4319, forward_selection 1174.7365, learned_weights 4240.0205, stacking 4250.2856, threshold 1184.4622, top_k 949.8048 | 20590592 | – |
| 4 | – | – | 1.4776 | 154.9752 | – | – | – |
| 5 | – | – | 6.7083 | – | backward_elimination 1139.5452, best_party 886.9545, cost_aware 911.8239, diversity_selection 1266.9254, dynamic_selection 4036.1999, equal_weights 4211.3276, exhaustive_selection 877.5869, forward_selection 1187.6678, learned_weights 3757.1134, stacking 5672.4765, threshold 1114.7625, top_k 943.3837 | 17436672 | – |
| 6 | – | – | 7.0065 | – | backward_elimination 804.4690, best_party 992.6971, cost_aware 1123.5482, diversity_selection 801.8439, dynamic_selection 4520.3839, equal_weights 4571.1751, exhaustive_selection 682.2389, forward_selection 916.0705, learned_weights 4145.4338, stacking 3135.2250, threshold 366.3721, top_k 392.3610 | 17702912 | – |
| 7 | – | – | 0.3000 | 314.5662 | – | 14999552 | – |
| 8 | – | – | 0.2838 | 651.7974 | – | 16347136 | – |
| 9 | – | – | 1.5989 | 203.3999 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
