# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49615 | 0.91869 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 4 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 5 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 6 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91922 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49742 | 0.91862 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48077 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48077 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48077 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48077 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48077 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50379 | 0.91861 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48077 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01130 | -0.00023 |
| 3 | backward_elimination | 2 | paired | -0.01011 | -0.00020 |
| 3 | best_party | 2 | paired | -0.01011 | -0.00020 |
| 3 | cost_aware | 2 | paired | -0.01011 | -0.00020 |
| 3 | diversity_selection | 2 | paired | -0.01011 | -0.00020 |
| 3 | dynamic_selection | 2 | paired | -0.01030 | -0.00015 |
| 3 | equal_weights | 2 | paired | -0.01030 | -0.00015 |
| 3 | exhaustive_selection | 2 | paired | -0.01011 | -0.00020 |
| 3 | forward_selection | 2 | paired | -0.01011 | -0.00020 |
| 3 | learned_weights | 2 | paired | -0.01030 | -0.00015 |
| 3 | stacking | 2 | paired | +0.00688 | -0.00073 |
| 3 | threshold | 2 | paired | -0.01030 | -0.00015 |
| 3 | top_k | 2 | paired | -0.01011 | -0.00020 |
| 4 | – | 5 | paired | -0.00823 | +0.00018 |
| 6 | – | 2 | paired | -0.01011 | -0.00020 |
| 7 | backward_elimination | 5 | paired | -0.00823 | +0.00018 |
| 7 | best_party | 5 | paired | -0.00781 | +0.00024 |
| 7 | cost_aware | 5 | paired | -0.00781 | +0.00024 |
| 7 | diversity_selection | 5 | paired | -0.00781 | +0.00024 |
| 7 | dynamic_selection | 5 | paired | -0.00822 | +0.00023 |
| 7 | equal_weights | 5 | paired | -0.00822 | +0.00023 |
| 7 | exhaustive_selection | 5 | paired | -0.00781 | +0.00024 |
| 7 | forward_selection | 5 | paired | -0.00781 | +0.00024 |
| 7 | learned_weights | 5 | paired | -0.00822 | +0.00023 |
| 7 | stacking | 5 | paired | +0.01023 | -0.00042 |
| 7 | threshold | 5 | paired | -0.00822 | +0.00023 |
| 7 | top_k | 5 | paired | -0.00781 | +0.00024 |
| 8 | backward_elimination | 9 | paired | -0.01130 | -0.00023 |
| 8 | best_party | 9 | paired | -0.00949 | -0.00023 |
| 8 | cost_aware | 9 | paired | -0.00949 | -0.00023 |
| 8 | diversity_selection | 9 | paired | -0.00949 | -0.00023 |
| 8 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 8 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 8 | exhaustive_selection | 9 | paired | -0.00949 | -0.00023 |
| 8 | forward_selection | 9 | paired | -0.00949 | -0.00023 |
| 8 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 8 | stacking | 9 | paired | +0.01352 | -0.00089 |
| 8 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 8 | top_k | 9 | paired | -0.00949 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00914 | -0.00006 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01021 | -0.00068 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00988 | -0.00008 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00914 | -0.00006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00914 | -0.00006 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00914 | -0.00006 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00914 | -0.00006 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00914 | -0.00006 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00988 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0196 | 0.1946 | – | – | – |
| 2 | – | – | 82.1178 | 0.4920 | – | – | – |
| 3 | – | – | 18.0061 | – | backward_elimination 0.1223, best_party 0.1065, cost_aware 0.1053, diversity_selection 0.1485, dynamic_selection 0.6949, equal_weights 0.5511, exhaustive_selection 0.1041, forward_selection 0.1253, learned_weights 0.5087, stacking 0.4621, threshold 0.4601, top_k 0.0995 | – | – |
| 4 | – | – | 0.0170 | 0.2340 | – | – | – |
| 5 | – | – | 85.9791 | 0.4752 | – | – | – |
| 6 | – | – | 0.0244 | 0.2289 | – | – | – |
| 7 | – | – | 17.9784 | – | backward_elimination 0.3227, best_party 0.0986, cost_aware 0.1002, diversity_selection 0.1006, dynamic_selection 0.6547, equal_weights 0.5617, exhaustive_selection 0.1103, forward_selection 0.0967, learned_weights 0.4987, stacking 0.4786, threshold 0.4564, top_k 0.0885 | – | – |
| 8 | – | – | 20.4384 | – | backward_elimination 0.0918, best_party 0.0916, cost_aware 0.0936, diversity_selection 0.0929, dynamic_selection 0.4899, equal_weights 0.4901, exhaustive_selection 0.0998, forward_selection 0.0999, learned_weights 0.5291, stacking 0.4904, threshold 0.4878, top_k 0.0940 | – | – |
| 9 | – | – | 97.9954 | 0.4323 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
