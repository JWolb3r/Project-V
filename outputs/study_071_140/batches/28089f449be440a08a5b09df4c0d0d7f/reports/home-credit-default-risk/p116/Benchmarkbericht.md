# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49737 | 0.91852 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49942 | 0.91893 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 3 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 4 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49747 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00822 | +0.00023 |
| 1 | best_party | 6 | paired | -0.00824 | +0.00016 |
| 1 | cost_aware | 6 | paired | -0.00824 | +0.00016 |
| 1 | diversity_selection | 6 | paired | -0.00824 | +0.00016 |
| 1 | dynamic_selection | 6 | paired | -0.00822 | +0.00023 |
| 1 | equal_weights | 6 | paired | -0.00822 | +0.00023 |
| 1 | exhaustive_selection | 6 | paired | -0.00824 | +0.00016 |
| 1 | forward_selection | 6 | paired | -0.00824 | +0.00016 |
| 1 | learned_weights | 6 | paired | -0.00822 | +0.00023 |
| 1 | stacking | 6 | paired | +0.01018 | -0.00052 |
| 1 | threshold | 6 | paired | -0.00822 | +0.00023 |
| 1 | top_k | 6 | paired | -0.00824 | +0.00016 |
| 2 | backward_elimination | 9 | paired | -0.01130 | -0.00023 |
| 2 | best_party | 9 | paired | -0.01089 | -0.00021 |
| 2 | cost_aware | 9 | paired | -0.01089 | -0.00021 |
| 2 | diversity_selection | 9 | paired | -0.01089 | -0.00021 |
| 2 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 2 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | exhaustive_selection | 9 | paired | -0.01089 | -0.00021 |
| 2 | forward_selection | 9 | paired | -0.01089 | -0.00021 |
| 2 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | stacking | 9 | paired | +0.00915 | -0.00057 |
| 2 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 2 | top_k | 9 | paired | -0.01089 | -0.00021 |
| 4 | – | 6 | paired | -0.00802 | +0.00023 |
| 5 | – | 3 | paired | -0.01030 | -0.00015 |
| 7 | – | 9 | paired | -0.01130 | -0.00024 |
| 8 | backward_elimination | 3 | paired | -0.01011 | -0.00018 |
| 8 | best_party | 3 | paired | -0.01010 | -0.00015 |
| 8 | cost_aware | 3 | paired | -0.01010 | -0.00015 |
| 8 | diversity_selection | 3 | paired | -0.01010 | -0.00015 |
| 8 | dynamic_selection | 3 | paired | -0.01030 | -0.00015 |
| 8 | equal_weights | 3 | paired | -0.01030 | -0.00015 |
| 8 | exhaustive_selection | 3 | paired | -0.01010 | -0.00015 |
| 8 | forward_selection | 3 | paired | -0.01010 | -0.00015 |
| 8 | learned_weights | 3 | paired | -0.01030 | -0.00015 |
| 8 | stacking | 3 | paired | +0.00820 | -0.00031 |
| 8 | threshold | 3 | paired | -0.01030 | -0.00015 |
| 8 | top_k | 3 | paired | -0.01010 | -0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00918 | -0.00047 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00005 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00006 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00974 | -0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.3257 | – | backward_elimination 0.1097, best_party 0.0940, cost_aware 0.0855, diversity_selection 0.0888, dynamic_selection 0.3580, equal_weights 0.3992, exhaustive_selection 0.0961, forward_selection 0.1082, learned_weights 0.4108, stacking 0.3917, threshold 0.3488, top_k 0.0803 | – | – |
| 2 | – | – | 11.4960 | – | backward_elimination 0.0731, best_party 0.0739, cost_aware 0.0734, diversity_selection 0.0715, dynamic_selection 0.4034, equal_weights 0.4291, exhaustive_selection 0.0841, forward_selection 0.0782, learned_weights 0.3376, stacking 0.3349, threshold 0.3899, top_k 0.0864 | – | – |
| 3 | – | – | 83.0222 | 0.5455 | – | – | – |
| 4 | – | – | 0.0202 | 0.1578 | – | – | – |
| 5 | – | – | 0.0311 | 0.2321 | – | – | – |
| 6 | – | – | 98.0631 | 0.3763 | – | – | – |
| 7 | – | – | 0.0154 | 0.1860 | – | – | – |
| 8 | – | – | 13.7984 | – | backward_elimination 0.0805, best_party 0.0698, cost_aware 0.0834, diversity_selection 0.0805, dynamic_selection 0.4978, equal_weights 0.3832, exhaustive_selection 0.0751, forward_selection 0.0931, learned_weights 0.3852, stacking 0.4216, threshold 0.4004, top_k 0.0670 | – | – |
| 9 | – | – | 91.2964 | 0.4066 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
