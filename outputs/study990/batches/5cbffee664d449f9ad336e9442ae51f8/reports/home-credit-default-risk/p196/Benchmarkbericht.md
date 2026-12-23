# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 1 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 1 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 1 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 1 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47949 | 0.91900 |
| 1 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 1 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 1 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47949 | 0.91900 |
| 1 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47949 | 0.91900 |
| 1 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48995 | 0.91335 |
| 4 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 4 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 4 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50452 | 0.91261 |
| 5 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50007 | 0.91241 |
| 6 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 7 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 7 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 7 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 7 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 7 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47934 | 0.91917 |
| 7 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 7 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 7 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47934 | 0.91917 |
| 7 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47934 | 0.91917 |
| 7 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49578 | 0.91269 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49559 | 0.91301 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00065 | -0.00104 |
| 1 | best_party | 8 | paired | +0.00065 | -0.00104 |
| 1 | cost_aware | 8 | paired | +0.00065 | -0.00104 |
| 1 | diversity_selection | 8 | paired | +0.00065 | -0.00104 |
| 1 | dynamic_selection | 8 | paired | -0.02045 | +0.00582 |
| 1 | equal_weights | 8 | paired | -0.01993 | +0.00554 |
| 1 | exhaustive_selection | 8 | paired | +0.00065 | -0.00104 |
| 1 | forward_selection | 8 | paired | +0.00065 | -0.00104 |
| 1 | learned_weights | 8 | paired | -0.01993 | +0.00554 |
| 1 | stacking | 8 | paired | -0.02025 | +0.00584 |
| 1 | threshold | 8 | paired | -0.01993 | +0.00554 |
| 1 | top_k | 8 | paired | +0.00065 | -0.00104 |
| 3 | – | 6 | paired | -0.01095 | +0.00002 |
| 4 | backward_elimination | 6 | paired | +0.00362 | -0.00073 |
| 4 | best_party | 6 | paired | +0.00362 | -0.00073 |
| 4 | cost_aware | 6 | paired | +0.00362 | -0.00073 |
| 4 | diversity_selection | 6 | paired | +0.00362 | -0.00073 |
| 4 | dynamic_selection | 6 | paired | -0.02152 | +0.00595 |
| 4 | equal_weights | 6 | paired | -0.01995 | +0.00585 |
| 4 | exhaustive_selection | 6 | paired | +0.00362 | -0.00073 |
| 4 | forward_selection | 6 | paired | +0.00362 | -0.00073 |
| 4 | learned_weights | 6 | paired | -0.01995 | +0.00585 |
| 4 | stacking | 6 | paired | -0.02193 | +0.00593 |
| 4 | threshold | 6 | paired | -0.01995 | +0.00585 |
| 4 | top_k | 6 | paired | +0.00362 | -0.00073 |
| 5 | – | 8 | paired | +0.00065 | -0.00104 |
| 7 | backward_elimination | 2 | paired | -0.00249 | -0.00052 |
| 7 | best_party | 2 | paired | -0.00249 | -0.00052 |
| 7 | cost_aware | 2 | paired | -0.00249 | -0.00052 |
| 7 | diversity_selection | 2 | paired | -0.00249 | -0.00052 |
| 7 | dynamic_selection | 2 | paired | -0.01930 | +0.00606 |
| 7 | equal_weights | 2 | paired | -0.01893 | +0.00597 |
| 7 | exhaustive_selection | 2 | paired | -0.00249 | -0.00052 |
| 7 | forward_selection | 2 | paired | -0.00249 | -0.00052 |
| 7 | learned_weights | 2 | paired | -0.01893 | +0.00597 |
| 7 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 7 | threshold | 2 | paired | -0.01893 | +0.00597 |
| 7 | top_k | 2 | paired | -0.00249 | -0.00052 |
| 9 | – | 2 | paired | -0.00268 | -0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00433 | -0.00041 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01960 | +0.00579 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01960 | +0.00579 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02043 | +0.00595 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | -0.00076 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01960 | +0.00579 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.9672 | – | backward_elimination 101.5807, best_party 100.6261, cost_aware 103.8964, diversity_selection 93.0082, dynamic_selection 308.4752, equal_weights 309.7665, exhaustive_selection 107.8561, forward_selection 103.4898, learned_weights 296.2078, stacking 327.8216, threshold 311.8577, top_k 99.2573 | 25231360 | – |
| 2 | – | – | 5.7827 | 266.0929 | – | – | – |
| 3 | – | – | 0.6162 | 105.9476 | – | 7372800 | – |
| 4 | – | – | 5.2012 | – | backward_elimination 101.5658, best_party 97.5880, cost_aware 102.9443, diversity_selection 99.4852, dynamic_selection 310.5798, equal_weights 309.9643, exhaustive_selection 92.0451, forward_selection 106.1605, learned_weights 315.3723, stacking 321.1394, threshold 325.5892, top_k 89.7979 | 34332672 | – |
| 5 | – | – | 0.6129 | 108.1805 | – | 7430144 | – |
| 6 | – | – | 6.0261 | 258.7254 | – | – | – |
| 7 | – | – | 5.1929 | – | backward_elimination 103.0826, best_party 106.5995, cost_aware 105.2383, diversity_selection 97.2517, dynamic_selection 320.6701, equal_weights 316.1016, exhaustive_selection 104.0261, forward_selection 95.5471, learned_weights 314.5902, stacking 320.7696, threshold 306.5368, top_k 98.2341 | 33763328 | – |
| 8 | – | – | 4.6339 | 264.6591 | – | – | – |
| 9 | – | – | 0.6598 | 103.2569 | – | 7372800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
