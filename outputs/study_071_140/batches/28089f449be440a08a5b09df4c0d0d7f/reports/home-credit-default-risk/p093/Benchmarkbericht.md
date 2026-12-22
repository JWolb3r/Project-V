# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50009 | 0.91812 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50686 | 0.91836 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48036 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47914 | 0.91916 |
| 4 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47957 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50653 | 0.91841 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48154 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00662 | +0.00023 |
| 1 | best_party | 6 | paired | -0.00662 | +0.00023 |
| 1 | cost_aware | 6 | paired | -0.00662 | +0.00023 |
| 1 | diversity_selection | 6 | paired | -0.00662 | +0.00023 |
| 1 | dynamic_selection | 6 | paired | -0.00823 | +0.00018 |
| 1 | equal_weights | 6 | paired | -0.00823 | +0.00018 |
| 1 | exhaustive_selection | 6 | paired | -0.00662 | +0.00023 |
| 1 | forward_selection | 6 | paired | -0.00662 | +0.00023 |
| 1 | learned_weights | 6 | paired | -0.00823 | +0.00018 |
| 1 | stacking | 6 | paired | +0.01290 | -0.00093 |
| 1 | threshold | 6 | paired | -0.00823 | +0.00018 |
| 1 | top_k | 6 | paired | -0.00662 | +0.00023 |
| 2 | backward_elimination | 5 | paired | -0.00891 | -0.00020 |
| 2 | best_party | 5 | paired | -0.00891 | -0.00020 |
| 2 | cost_aware | 5 | paired | -0.00891 | -0.00020 |
| 2 | diversity_selection | 5 | paired | -0.00891 | -0.00020 |
| 2 | dynamic_selection | 5 | paired | -0.01009 | -0.00013 |
| 2 | equal_weights | 5 | paired | -0.00989 | -0.00011 |
| 2 | exhaustive_selection | 5 | paired | -0.00891 | -0.00020 |
| 2 | forward_selection | 5 | paired | -0.00891 | -0.00020 |
| 2 | learned_weights | 5 | paired | -0.00989 | -0.00011 |
| 2 | stacking | 5 | paired | +0.01759 | -0.00106 |
| 2 | threshold | 5 | paired | -0.00989 | -0.00011 |
| 2 | top_k | 5 | paired | -0.00891 | -0.00020 |
| 3 | – | 6 | paired | -0.00805 | +0.00011 |
| 4 | – | 9 | paired | -0.01089 | -0.00023 |
| 7 | – | 5 | paired | -0.00970 | -0.00016 |
| 8 | backward_elimination | 9 | paired | -0.00872 | -0.00031 |
| 8 | best_party | 9 | paired | -0.00872 | -0.00031 |
| 8 | cost_aware | 9 | paired | -0.00872 | -0.00031 |
| 8 | diversity_selection | 9 | paired | -0.00872 | -0.00031 |
| 8 | dynamic_selection | 9 | paired | -0.01109 | -0.00021 |
| 8 | equal_weights | 9 | paired | -0.01089 | -0.00021 |
| 8 | exhaustive_selection | 9 | paired | -0.00872 | -0.00031 |
| 8 | forward_selection | 9 | paired | -0.00872 | -0.00031 |
| 8 | learned_weights | 9 | paired | -0.01089 | -0.00021 |
| 8 | stacking | 9 | paired | +0.01627 | -0.00109 |
| 8 | threshold | 9 | paired | -0.01089 | -0.00021 |
| 8 | top_k | 9 | paired | -0.00872 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00980 | -0.00005 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00967 | -0.00005 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00967 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00967 | -0.00005 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00955 | -0.00009 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01559 | -0.00102 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 39.0722 | – | backward_elimination 0.1535, best_party 0.1419, cost_aware 0.1410, diversity_selection 0.1224, dynamic_selection 0.2822, equal_weights 0.2749, exhaustive_selection 0.1325, forward_selection 0.1135, learned_weights 0.2640, stacking 0.2620, threshold 0.2619, top_k 0.1147 | – | – |
| 2 | – | – | 36.8481 | – | backward_elimination 0.1205, best_party 0.1181, cost_aware 0.1193, diversity_selection 0.1164, dynamic_selection 0.2704, equal_weights 0.2641, exhaustive_selection 0.1162, forward_selection 0.1176, learned_weights 0.2817, stacking 0.2693, threshold 0.2582, top_k 0.1215 | – | – |
| 3 | – | – | 0.0188 | 0.2453 | – | – | – |
| 4 | – | – | 0.0322 | 0.2902 | – | – | – |
| 5 | – | – | 63.9074 | 0.3846 | – | – | – |
| 6 | – | – | 67.9837 | 0.3351 | – | – | – |
| 7 | – | – | 0.0308 | 0.2823 | – | – | – |
| 8 | – | – | 43.5580 | – | backward_elimination 0.1191, best_party 0.1204, cost_aware 0.1128, diversity_selection 0.1161, dynamic_selection 0.2745, equal_weights 0.2676, exhaustive_selection 0.1151, forward_selection 0.1177, learned_weights 0.2686, stacking 0.2839, threshold 0.2681, top_k 0.1145 | – | – |
| 9 | – | – | 74.2765 | 0.3507 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
