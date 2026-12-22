# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 2 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 3 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50808 | 0.91835 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 5 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49066 | 0.91952 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51696 | 0.91844 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49181 | 0.91953 |
| 7 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48133 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48758 | 0.91906 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51061 | 0.91765 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48895 | 0.91911 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00176 | +0.00007 |
| 4 | backward_elimination | 2 | paired | -0.00794 | -0.00028 |
| 4 | best_party | 2 | paired | -0.00794 | -0.00028 |
| 4 | cost_aware | 2 | paired | -0.00794 | -0.00028 |
| 4 | diversity_selection | 2 | paired | -0.00794 | -0.00028 |
| 4 | dynamic_selection | 2 | paired | -0.01030 | -0.00015 |
| 4 | equal_weights | 2 | paired | -0.01030 | -0.00015 |
| 4 | exhaustive_selection | 2 | paired | -0.00794 | -0.00028 |
| 4 | forward_selection | 2 | paired | -0.00794 | -0.00028 |
| 4 | learned_weights | 2 | paired | -0.01010 | -0.00016 |
| 4 | stacking | 2 | paired | +0.01882 | -0.00107 |
| 4 | threshold | 2 | paired | -0.01030 | -0.00015 |
| 4 | top_k | 2 | paired | -0.00794 | -0.00028 |
| 5 | – | 9 | paired | +0.00155 | +0.00003 |
| 6 | backward_elimination | 9 | paired | +0.00155 | +0.00003 |
| 6 | best_party | 9 | paired | +0.00155 | +0.00003 |
| 6 | cost_aware | 9 | paired | +0.00155 | +0.00003 |
| 6 | diversity_selection | 9 | paired | +0.00155 | +0.00003 |
| 6 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 6 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 6 | exhaustive_selection | 9 | paired | +0.00155 | +0.00003 |
| 6 | forward_selection | 9 | paired | +0.00155 | +0.00003 |
| 6 | learned_weights | 9 | paired | +0.00039 | +0.00002 |
| 6 | stacking | 9 | paired | +0.02670 | -0.00106 |
| 6 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 6 | top_k | 9 | paired | +0.00155 | +0.00003 |
| 7 | – | 2 | paired | -0.00794 | -0.00028 |
| 8 | backward_elimination | 3 | paired | +0.00176 | +0.00007 |
| 8 | best_party | 3 | paired | +0.00176 | +0.00007 |
| 8 | cost_aware | 3 | paired | +0.00176 | +0.00007 |
| 8 | diversity_selection | 3 | paired | +0.00176 | +0.00007 |
| 8 | dynamic_selection | 3 | paired | -0.00822 | +0.00023 |
| 8 | equal_weights | 3 | paired | -0.00822 | +0.00023 |
| 8 | exhaustive_selection | 3 | paired | +0.00176 | +0.00007 |
| 8 | forward_selection | 3 | paired | +0.00176 | +0.00007 |
| 8 | learned_weights | 3 | paired | +0.00039 | +0.00002 |
| 8 | stacking | 3 | paired | +0.02342 | -0.00140 |
| 8 | threshold | 3 | paired | -0.00822 | +0.00023 |
| 8 | top_k | 3 | paired | +0.00176 | +0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02298 | -0.00118 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00311 | -0.00004 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0279 | 0.2790 | – | – | – |
| 2 | – | – | 65.8917 | 0.4225 | – | – | – |
| 3 | – | – | 74.3991 | 0.2760 | – | – | – |
| 4 | – | – | 23.8730 | – | backward_elimination 0.1401, best_party 0.1311, cost_aware 0.1303, diversity_selection 0.1329, dynamic_selection 0.2252, equal_weights 0.2185, exhaustive_selection 0.1295, forward_selection 0.1301, learned_weights 0.2164, stacking 0.2137, threshold 0.2073, top_k 0.1289 | – | – |
| 5 | – | – | 0.0302 | 0.2524 | – | – | – |
| 6 | – | – | 26.3936 | – | backward_elimination 0.1393, best_party 0.1341, cost_aware 0.1315, diversity_selection 0.1283, dynamic_selection 0.2148, equal_weights 0.2162, exhaustive_selection 0.1484, forward_selection 0.1431, learned_weights 0.2596, stacking 0.2585, threshold 0.2690, top_k 0.1590 | – | – |
| 7 | – | – | 0.0150 | 0.1983 | – | – | – |
| 8 | – | – | 27.9045 | – | backward_elimination 0.1628, best_party 0.1562, cost_aware 0.1568, diversity_selection 0.1594, dynamic_selection 0.2706, equal_weights 0.2659, exhaustive_selection 0.1580, forward_selection 0.1594, learned_weights 0.2644, stacking 0.2578, threshold 0.2608, top_k 0.1573 | – | – |
| 9 | – | – | 76.5293 | 0.3699 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
