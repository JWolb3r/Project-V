# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 2 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 2 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 2 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 2 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91924 |
| 2 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 2 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 2 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47915 | 0.91921 |
| 2 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91924 |
| 2 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49769 | 0.91274 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49793 | 0.91287 |
| 4 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 4 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 4 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 4 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 4 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 4 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 4 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47975 | 0.91921 |
| 4 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 5 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50886 | 0.91272 |
| 6 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48466 | 0.91417 |
| 7 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 7 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 7 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 7 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 7 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 7 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 7 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 7 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91924 |
| 7 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 7 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49935 | 0.91298 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00321 | -0.00060 |
| 2 | best_party | 8 | paired | -0.00321 | -0.00060 |
| 2 | cost_aware | 8 | paired | -0.00321 | -0.00060 |
| 2 | diversity_selection | 8 | paired | -0.00321 | -0.00060 |
| 2 | dynamic_selection | 8 | paired | -0.02193 | +0.00593 |
| 2 | equal_weights | 8 | paired | -0.02174 | +0.00590 |
| 2 | exhaustive_selection | 8 | paired | -0.00321 | -0.00060 |
| 2 | forward_selection | 8 | paired | -0.00321 | -0.00060 |
| 2 | learned_weights | 8 | paired | -0.02175 | +0.00587 |
| 2 | stacking | 8 | paired | -0.02193 | +0.00593 |
| 2 | threshold | 8 | paired | -0.02174 | +0.00590 |
| 2 | top_k | 8 | paired | -0.00321 | -0.00060 |
| 3 | – | 8 | paired | -0.00297 | -0.00047 |
| 4 | backward_elimination | 9 | paired | +0.00944 | -0.00073 |
| 4 | best_party | 9 | paired | +0.00944 | -0.00073 |
| 4 | cost_aware | 9 | paired | +0.00944 | -0.00073 |
| 4 | diversity_selection | 9 | paired | +0.00944 | -0.00073 |
| 4 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 4 | equal_weights | 9 | paired | -0.01985 | +0.00582 |
| 4 | exhaustive_selection | 9 | paired | +0.00944 | -0.00073 |
| 4 | forward_selection | 9 | paired | +0.00944 | -0.00073 |
| 4 | learned_weights | 9 | paired | -0.01967 | +0.00576 |
| 4 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 4 | threshold | 9 | paired | -0.01985 | +0.00582 |
| 4 | top_k | 9 | paired | +0.00944 | -0.00073 |
| 5 | – | 9 | paired | +0.00944 | -0.00073 |
| 6 | – | 1 | paired | -0.01361 | +0.00096 |
| 7 | backward_elimination | 1 | paired | +0.00108 | -0.00023 |
| 7 | best_party | 1 | paired | +0.00108 | -0.00023 |
| 7 | cost_aware | 1 | paired | +0.00108 | -0.00023 |
| 7 | diversity_selection | 1 | paired | +0.00108 | -0.00023 |
| 7 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 7 | equal_weights | 1 | paired | -0.01910 | +0.00605 |
| 7 | exhaustive_selection | 1 | paired | +0.00108 | -0.00023 |
| 7 | forward_selection | 1 | paired | +0.00108 | -0.00023 |
| 7 | learned_weights | 1 | paired | -0.01911 | +0.00603 |
| 7 | stacking | 1 | paired | -0.01910 | +0.00608 |
| 7 | threshold | 1 | paired | -0.01910 | +0.00605 |
| 7 | top_k | 1 | paired | +0.00108 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02018 | +0.00589 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00238 | -0.00008 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02023 | +0.00592 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02023 | +0.00592 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00244 | -0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7104 | 264.1224 | – | – | – |
| 2 | – | – | 4.5852 | – | backward_elimination 172.6860, best_party 174.9273, cost_aware 169.8751, diversity_selection 170.7384, dynamic_selection 328.4510, equal_weights 322.0167, exhaustive_selection 176.6539, forward_selection 171.3047, learned_weights 320.6825, stacking 332.9786, threshold 312.3717, top_k 175.6615 | 34500608 | – |
| 3 | – | – | 0.3659 | 81.4623 | – | 7897088 | – |
| 4 | – | – | 4.2576 | – | backward_elimination 74.2366, best_party 71.9933, cost_aware 67.7519, diversity_selection 65.7967, dynamic_selection 327.0474, equal_weights 319.7560, exhaustive_selection 74.5863, forward_selection 65.7247, learned_weights 327.4082, stacking 329.4700, threshold 316.1598, top_k 64.4867 | 25341952 | – |
| 5 | – | – | 0.4033 | 64.8223 | – | 6868992 | – |
| 6 | – | – | 0.3778 | 74.1197 | – | 6909952 | – |
| 7 | – | – | 4.9963 | – | backward_elimination 190.9356, best_party 187.9923, cost_aware 189.6646, diversity_selection 172.4172, dynamic_selection 331.8244, equal_weights 336.8397, exhaustive_selection 170.5499, forward_selection 178.8567, learned_weights 316.4279, stacking 319.8651, threshold 316.1436, top_k 189.8077 | 35418112 | – |
| 8 | – | – | 5.9104 | 248.8634 | – | – | – |
| 9 | – | – | 4.8274 | 250.8061 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
