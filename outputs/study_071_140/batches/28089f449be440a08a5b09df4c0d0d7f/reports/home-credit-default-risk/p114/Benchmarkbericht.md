# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.91934 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.91934 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.91934 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.91934 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.91934 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50547 | 0.91872 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.91934 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49653 | 0.91870 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 3 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 4 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48270 | 0.91909 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48270 | 0.91909 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48270 | 0.91909 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48270 | 0.91909 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48270 | 0.91909 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50100 | 0.91813 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48270 | 0.91909 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01090 | -0.00026 |
| 1 | best_party | 9 | paired | -0.00887 | -0.00016 |
| 1 | cost_aware | 9 | paired | -0.00887 | -0.00016 |
| 1 | diversity_selection | 9 | paired | -0.00887 | -0.00016 |
| 1 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 1 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | exhaustive_selection | 9 | paired | -0.00887 | -0.00016 |
| 1 | forward_selection | 9 | paired | -0.00887 | -0.00016 |
| 1 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | stacking | 9 | paired | +0.01520 | -0.00078 |
| 1 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 1 | top_k | 9 | paired | -0.00887 | -0.00016 |
| 2 | backward_elimination | 5 | paired | -0.00989 | -0.00013 |
| 2 | best_party | 5 | paired | -0.00989 | -0.00013 |
| 2 | cost_aware | 5 | paired | -0.00989 | -0.00013 |
| 2 | diversity_selection | 5 | paired | -0.00989 | -0.00013 |
| 2 | dynamic_selection | 5 | paired | -0.01030 | -0.00015 |
| 2 | equal_weights | 5 | paired | -0.01030 | -0.00015 |
| 2 | exhaustive_selection | 5 | paired | -0.00989 | -0.00013 |
| 2 | forward_selection | 5 | paired | -0.00989 | -0.00013 |
| 2 | learned_weights | 5 | paired | -0.01030 | -0.00015 |
| 2 | stacking | 5 | paired | +0.00726 | -0.00072 |
| 2 | threshold | 5 | paired | -0.01030 | -0.00015 |
| 2 | top_k | 5 | paired | -0.00989 | -0.00013 |
| 3 | – | 7 | paired | -0.00822 | +0.00021 |
| 4 | – | 9 | paired | -0.01090 | -0.00026 |
| 6 | – | 5 | paired | -0.00989 | -0.00013 |
| 8 | backward_elimination | 7 | paired | -0.00824 | +0.00016 |
| 8 | best_party | 7 | paired | -0.00448 | +0.00005 |
| 8 | cost_aware | 7 | paired | -0.00448 | +0.00005 |
| 8 | diversity_selection | 7 | paired | -0.00448 | +0.00005 |
| 8 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 8 | equal_weights | 7 | paired | -0.00822 | +0.00023 |
| 8 | exhaustive_selection | 7 | paired | -0.00448 | +0.00005 |
| 8 | forward_selection | 7 | paired | -0.00448 | +0.00005 |
| 8 | learned_weights | 7 | paired | -0.00782 | +0.00021 |
| 8 | stacking | 7 | paired | +0.01382 | -0.00091 |
| 8 | threshold | 7 | paired | -0.00822 | +0.00023 |
| 8 | top_k | 7 | paired | -0.00448 | +0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00008 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00008 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00968 | -0.00008 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00008 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00008 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01209 | -0.00080 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00008 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00980 | -0.00005 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00967 | -0.00006 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00775 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.5662 | – | backward_elimination 0.2425, best_party 0.0778, cost_aware 0.0502, diversity_selection 0.0462, dynamic_selection 0.4005, equal_weights 0.3789, exhaustive_selection 0.0411, forward_selection 0.0438, learned_weights 0.3557, stacking 0.3168, threshold 0.3195, top_k 0.0403 | – | – |
| 2 | – | – | 14.9748 | – | backward_elimination 0.1572, best_party 0.1564, cost_aware 0.1520, diversity_selection 0.1709, dynamic_selection 0.4742, equal_weights 0.4098, exhaustive_selection 0.1701, forward_selection 0.1717, learned_weights 0.3395, stacking 0.3269, threshold 0.3379, top_k 0.1459 | – | – |
| 3 | – | – | 0.0359 | 0.2423 | – | – | – |
| 4 | – | – | 0.0193 | 0.2162 | – | – | – |
| 5 | – | – | 84.6140 | 0.3813 | – | – | – |
| 6 | – | – | 0.0188 | 0.2409 | – | – | – |
| 7 | – | – | 89.0041 | 0.4722 | – | – | – |
| 8 | – | – | 12.1203 | – | backward_elimination 0.1490, best_party 0.0488, cost_aware 0.0503, diversity_selection 0.0590, dynamic_selection 0.3522, equal_weights 0.3843, exhaustive_selection 0.0506, forward_selection 0.0538, learned_weights 0.3545, stacking 0.3542, threshold 0.3194, top_k 0.0542 | – | – |
| 9 | – | – | 98.6883 | 0.4293 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
