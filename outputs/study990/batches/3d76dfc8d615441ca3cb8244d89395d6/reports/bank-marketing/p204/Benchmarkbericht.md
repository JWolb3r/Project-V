# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47559 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48118 | 0.88378 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52339 | 0.88732 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59446 | 0.89163 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55284 | 0.88997 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61455 | 0.88345 |
| 3 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59723 | 0.88864 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51422 | 0.86807 |
| 7 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 8 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 8 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 8 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 8 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 8 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47559 | 0.88345 |
| 8 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48405 | 0.88422 |
| 8 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 8 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 8 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53534 | 0.88709 |
| 8 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58900 | 0.88986 |
| 8 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56634 | 0.88997 |
| 8 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59261 | 0.88798 |
| 9 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |
| 9 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |
| 9 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |
| 9 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |
| 9 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 9 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47274 | 0.88322 |
| 9 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |
| 9 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |
| 9 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49316 | 0.88488 |
| 9 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59977 | 0.89085 |
| 9 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54126 | 0.88809 |
| 9 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59858 | 0.87869 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.00064 | -0.00310 |
| 2 | best_party | 7 | paired | +0.00064 | -0.00310 |
| 2 | cost_aware | 7 | paired | +0.00064 | -0.00310 |
| 2 | diversity_selection | 7 | paired | +0.00064 | -0.00310 |
| 2 | dynamic_selection | 7 | paired | -0.13832 | -0.00310 |
| 2 | equal_weights | 7 | paired | -0.13274 | -0.00276 |
| 2 | exhaustive_selection | 7 | paired | +0.00064 | -0.00310 |
| 2 | forward_selection | 7 | paired | +0.00064 | -0.00310 |
| 2 | learned_weights | 7 | paired | -0.09052 | +0.00077 |
| 2 | stacking | 7 | paired | -0.01945 | +0.00509 |
| 2 | threshold | 7 | paired | -0.06107 | +0.00343 |
| 2 | top_k | 7 | paired | +0.00064 | -0.00310 |
| 3 | – | 4 | paired | -0.02917 | +0.00155 |
| 5 | – | 1 | paired | -0.14590 | -0.00188 |
| 6 | – | 7 | paired | -0.09969 | -0.01847 |
| 8 | backward_elimination | 1 | paired | -0.02222 | +0.00310 |
| 8 | best_party | 1 | paired | -0.02222 | +0.00310 |
| 8 | cost_aware | 1 | paired | -0.02222 | +0.00310 |
| 8 | diversity_selection | 1 | paired | -0.02222 | +0.00310 |
| 8 | dynamic_selection | 1 | paired | -0.13924 | -0.00144 |
| 8 | equal_weights | 1 | paired | -0.13078 | -0.00066 |
| 8 | exhaustive_selection | 1 | paired | -0.02222 | +0.00310 |
| 8 | forward_selection | 1 | paired | -0.02222 | +0.00310 |
| 8 | learned_weights | 1 | paired | -0.07949 | +0.00221 |
| 8 | stacking | 1 | paired | -0.02583 | +0.00498 |
| 8 | threshold | 1 | paired | -0.04849 | +0.00509 |
| 8 | top_k | 1 | paired | -0.02222 | +0.00310 |
| 9 | backward_elimination | 4 | paired | -0.02781 | -0.00840 |
| 9 | best_party | 4 | paired | -0.02781 | -0.00840 |
| 9 | cost_aware | 4 | paired | -0.02781 | -0.00840 |
| 9 | diversity_selection | 4 | paired | -0.02781 | -0.00840 |
| 9 | dynamic_selection | 4 | paired | -0.15649 | -0.00398 |
| 9 | equal_weights | 4 | paired | -0.15365 | -0.00387 |
| 9 | exhaustive_selection | 4 | paired | -0.02781 | -0.00840 |
| 9 | forward_selection | 4 | paired | -0.02781 | -0.00840 |
| 9 | learned_weights | 4 | paired | -0.13324 | -0.00221 |
| 9 | stacking | 4 | paired | -0.02662 | +0.00376 |
| 9 | threshold | 4 | paired | -0.08514 | +0.00100 |
| 9 | top_k | 4 | paired | -0.02781 | -0.00840 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06490 | +0.00317 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09158 | -0.00627 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01646 | -0.00280 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14469 | -0.00284 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13906 | -0.00243 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10108 | +0.00026 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02397 | +0.00461 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1586 | 1.6774 | – | – | – |
| 2 | – | – | 0.3819 | – | backward_elimination 0.8602, best_party 0.8625, cost_aware 0.7676, diversity_selection 0.8073, dynamic_selection 3.0836, equal_weights 2.6585, exhaustive_selection 0.8095, forward_selection 0.7807, learned_weights 3.2038, stacking 3.1313, threshold 2.0547, top_k 0.9071 | 5447680 | – |
| 3 | – | – | 0.0259 | 1.4696 | – | 434176 | – |
| 4 | – | – | 0.1864 | 1.5704 | – | – | – |
| 5 | – | – | 0.0313 | 1.2098 | – | 471040 | – |
| 6 | – | – | 0.0256 | 0.1882 | – | 32768 | – |
| 7 | – | – | 0.1957 | 1.6666 | – | – | – |
| 8 | – | – | 0.5144 | – | backward_elimination 0.9715, best_party 0.8583, cost_aware 0.6567, diversity_selection 0.6423, dynamic_selection 1.6175, equal_weights 1.8358, exhaustive_selection 0.7078, forward_selection 0.6840, learned_weights 1.6817, stacking 1.7763, threshold 1.1032, top_k 0.8907 | 6426624 | – |
| 9 | – | – | 0.4970 | – | backward_elimination 0.9336, best_party 1.4453, cost_aware 1.2583, diversity_selection 1.2104, dynamic_selection 3.7572, equal_weights 3.9877, exhaustive_selection 1.1714, forward_selection 1.1881, learned_weights 3.9193, stacking 3.8465, threshold 2.6701, top_k 0.9004 | 5509120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
