# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50509 | 0.91838 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50056 | 0.91799 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91919 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50485 | 0.91826 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48071 | 0.91908 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01090 | -0.00024 |
| 2 | – | 7 | paired | -0.00823 | +0.00020 |
| 3 | backward_elimination | 5 | paired | -0.00870 | -0.00016 |
| 3 | best_party | 5 | paired | -0.00870 | -0.00016 |
| 3 | cost_aware | 5 | paired | -0.00870 | -0.00016 |
| 3 | diversity_selection | 5 | paired | -0.00870 | -0.00016 |
| 3 | dynamic_selection | 5 | paired | -0.01030 | -0.00015 |
| 3 | equal_weights | 5 | paired | -0.01030 | -0.00015 |
| 3 | exhaustive_selection | 5 | paired | -0.00870 | -0.00016 |
| 3 | forward_selection | 5 | paired | -0.00870 | -0.00016 |
| 3 | learned_weights | 5 | paired | -0.01030 | -0.00015 |
| 3 | stacking | 5 | paired | +0.01582 | -0.00104 |
| 3 | threshold | 5 | paired | -0.01030 | -0.00015 |
| 3 | top_k | 5 | paired | -0.00870 | -0.00016 |
| 4 | backward_elimination | 7 | paired | -0.00664 | +0.00015 |
| 4 | best_party | 7 | paired | -0.00664 | +0.00015 |
| 4 | cost_aware | 7 | paired | -0.00664 | +0.00015 |
| 4 | diversity_selection | 7 | paired | -0.00664 | +0.00015 |
| 4 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 4 | equal_weights | 7 | paired | -0.00822 | +0.00023 |
| 4 | exhaustive_selection | 7 | paired | -0.00664 | +0.00015 |
| 4 | forward_selection | 7 | paired | -0.00664 | +0.00015 |
| 4 | learned_weights | 7 | paired | -0.00822 | +0.00021 |
| 4 | stacking | 7 | paired | +0.01338 | -0.00106 |
| 4 | threshold | 7 | paired | -0.00822 | +0.00023 |
| 4 | top_k | 7 | paired | -0.00664 | +0.00015 |
| 6 | backward_elimination | 9 | paired | -0.00955 | -0.00042 |
| 6 | best_party | 9 | paired | -0.00955 | -0.00042 |
| 6 | cost_aware | 9 | paired | -0.00955 | -0.00042 |
| 6 | diversity_selection | 9 | paired | -0.00955 | -0.00042 |
| 6 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 6 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 6 | exhaustive_selection | 9 | paired | -0.00955 | -0.00042 |
| 6 | forward_selection | 9 | paired | -0.00955 | -0.00042 |
| 6 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 6 | stacking | 9 | paired | +0.01458 | -0.00124 |
| 6 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 6 | top_k | 9 | paired | -0.00955 | -0.00042 |
| 8 | – | 5 | paired | -0.00870 | -0.00016 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01459 | -0.00111 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00007 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00830 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0246 | 0.2119 | – | – | – |
| 2 | – | – | 0.0259 | 0.2531 | – | – | – |
| 3 | – | – | 20.7465 | – | backward_elimination 0.1130, best_party 0.1040, cost_aware 0.1073, diversity_selection 0.1086, dynamic_selection 0.3435, equal_weights 0.3210, exhaustive_selection 0.1022, forward_selection 0.1066, learned_weights 0.3190, stacking 0.3060, threshold 0.3285, top_k 0.1071 | – | – |
| 4 | – | – | 23.6384 | – | backward_elimination 0.1277, best_party 0.1180, cost_aware 0.1128, diversity_selection 0.1257, dynamic_selection 0.3543, equal_weights 0.3730, exhaustive_selection 0.1236, forward_selection 0.1034, learned_weights 0.3801, stacking 0.4603, threshold 0.4103, top_k 0.1286 | – | – |
| 5 | – | – | 66.1951 | 0.3441 | – | – | – |
| 6 | – | – | 20.0001 | – | backward_elimination 0.1431, best_party 0.1234, cost_aware 0.1304, diversity_selection 0.1399, dynamic_selection 0.4286, equal_weights 0.4189, exhaustive_selection 0.1373, forward_selection 0.1229, learned_weights 0.4168, stacking 0.4321, threshold 0.4279, top_k 0.1038 | – | – |
| 7 | – | – | 72.0312 | 0.3392 | – | – | – |
| 8 | – | – | 0.0298 | 0.2129 | – | – | – |
| 9 | – | – | 77.1985 | 0.3462 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
