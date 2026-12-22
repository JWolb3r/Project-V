# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49962 | 0.91826 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 4 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48058 | 0.91929 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48058 | 0.91929 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48058 | 0.91929 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48058 | 0.91929 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48058 | 0.91929 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50380 | 0.91895 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48058 | 0.91929 |
| 6 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47895 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47895 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47895 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47895 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47895 | 0.91921 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49655 | 0.91914 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47895 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00971 | -0.00020 |
| 3 | backward_elimination | 2 | paired | -0.00971 | -0.00020 |
| 3 | best_party | 2 | paired | -0.00971 | -0.00020 |
| 3 | cost_aware | 2 | paired | -0.00971 | -0.00020 |
| 3 | diversity_selection | 2 | paired | -0.00971 | -0.00020 |
| 3 | dynamic_selection | 2 | paired | -0.01030 | -0.00015 |
| 3 | equal_weights | 2 | paired | -0.01030 | -0.00015 |
| 3 | exhaustive_selection | 2 | paired | -0.00971 | -0.00020 |
| 3 | forward_selection | 2 | paired | -0.00971 | -0.00020 |
| 3 | learned_weights | 2 | paired | -0.01030 | -0.00015 |
| 3 | stacking | 2 | paired | +0.01035 | -0.00115 |
| 3 | threshold | 2 | paired | -0.01030 | -0.00015 |
| 3 | top_k | 2 | paired | -0.00971 | -0.00020 |
| 5 | backward_elimination | 9 | paired | -0.01130 | -0.00023 |
| 5 | best_party | 9 | paired | -0.00969 | -0.00021 |
| 5 | cost_aware | 9 | paired | -0.00969 | -0.00021 |
| 5 | diversity_selection | 9 | paired | -0.00969 | -0.00021 |
| 5 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 5 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 5 | exhaustive_selection | 9 | paired | -0.00969 | -0.00021 |
| 5 | forward_selection | 9 | paired | -0.00969 | -0.00021 |
| 5 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 5 | stacking | 9 | paired | +0.01354 | -0.00055 |
| 5 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 5 | top_k | 9 | paired | -0.00969 | -0.00021 |
| 6 | – | 4 | paired | -0.00802 | +0.00023 |
| 7 | backward_elimination | 4 | paired | -0.00822 | +0.00023 |
| 7 | best_party | 4 | paired | -0.00824 | +0.00016 |
| 7 | cost_aware | 4 | paired | -0.00824 | +0.00016 |
| 7 | diversity_selection | 4 | paired | -0.00824 | +0.00016 |
| 7 | dynamic_selection | 4 | paired | -0.00822 | +0.00023 |
| 7 | equal_weights | 4 | paired | -0.00822 | +0.00023 |
| 7 | exhaustive_selection | 4 | paired | -0.00824 | +0.00016 |
| 7 | forward_selection | 4 | paired | -0.00824 | +0.00016 |
| 7 | learned_weights | 4 | paired | -0.00822 | +0.00023 |
| 7 | stacking | 4 | paired | +0.00937 | +0.00010 |
| 7 | threshold | 4 | paired | -0.00822 | +0.00023 |
| 7 | top_k | 4 | paired | -0.00824 | +0.00016 |
| 8 | – | 9 | paired | -0.01130 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00921 | -0.00008 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00921 | -0.00008 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00921 | -0.00008 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00921 | -0.00008 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01109 | -0.00054 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00921 | -0.00008 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00967 | -0.00007 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00921 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0134 | 0.1242 | – | – | – |
| 2 | – | – | 80.9297 | 0.4866 | – | – | – |
| 3 | – | – | 11.9973 | – | backward_elimination 0.0562, best_party 0.0605, cost_aware 0.0653, diversity_selection 0.0620, dynamic_selection 0.3308, equal_weights 0.2891, exhaustive_selection 0.0523, forward_selection 0.0506, learned_weights 0.3317, stacking 0.2995, threshold 0.3026, top_k 0.0503 | – | – |
| 4 | – | – | 97.2207 | 0.4906 | – | – | – |
| 5 | – | – | 13.3883 | – | backward_elimination 0.0638, best_party 0.0514, cost_aware 0.0407, diversity_selection 0.0445, dynamic_selection 0.3011, equal_weights 0.3581, exhaustive_selection 0.0400, forward_selection 0.0492, learned_weights 0.3073, stacking 0.3195, threshold 0.3154, top_k 0.0438 | – | – |
| 6 | – | – | 0.0300 | 0.1541 | – | – | – |
| 7 | – | – | 13.6476 | – | backward_elimination 0.0683, best_party 0.1082, cost_aware 0.0921, diversity_selection 0.0893, dynamic_selection 0.3223, equal_weights 0.2902, exhaustive_selection 0.0900, forward_selection 0.0896, learned_weights 0.3303, stacking 0.3560, threshold 0.2974, top_k 0.1125 | – | – |
| 8 | – | – | 0.0328 | 0.2557 | – | – | – |
| 9 | – | – | 99.1074 | 0.4507 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
