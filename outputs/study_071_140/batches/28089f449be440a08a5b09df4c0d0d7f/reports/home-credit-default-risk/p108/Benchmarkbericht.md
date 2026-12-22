# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47937 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50035 | 0.91861 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 4 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49982 | 0.91865 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91937 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50052 | 0.91859 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47957 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47917 | 0.91926 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01090 | -0.00024 |
| 2 | backward_elimination | 3 | paired | -0.01010 | -0.00016 |
| 2 | best_party | 3 | paired | -0.00970 | -0.00016 |
| 2 | cost_aware | 3 | paired | -0.00970 | -0.00016 |
| 2 | diversity_selection | 3 | paired | -0.00970 | -0.00016 |
| 2 | dynamic_selection | 3 | paired | -0.01030 | -0.00015 |
| 2 | equal_weights | 3 | paired | -0.01030 | -0.00015 |
| 2 | exhaustive_selection | 3 | paired | -0.00970 | -0.00016 |
| 2 | forward_selection | 3 | paired | -0.00970 | -0.00016 |
| 2 | learned_weights | 3 | paired | -0.01030 | -0.00015 |
| 2 | stacking | 3 | paired | +0.01108 | -0.00081 |
| 2 | threshold | 3 | paired | -0.01030 | -0.00015 |
| 2 | top_k | 3 | paired | -0.00970 | -0.00016 |
| 5 | backward_elimination | 4 | paired | -0.00639 | +0.00033 |
| 5 | best_party | 4 | paired | -0.00639 | +0.00033 |
| 5 | cost_aware | 4 | paired | -0.00639 | +0.00033 |
| 5 | diversity_selection | 4 | paired | -0.00639 | +0.00033 |
| 5 | dynamic_selection | 4 | paired | -0.00822 | +0.00023 |
| 5 | equal_weights | 4 | paired | -0.00822 | +0.00023 |
| 5 | exhaustive_selection | 4 | paired | -0.00639 | +0.00033 |
| 5 | forward_selection | 4 | paired | -0.00639 | +0.00033 |
| 5 | learned_weights | 4 | paired | -0.00822 | +0.00023 |
| 5 | stacking | 4 | paired | +0.01263 | -0.00039 |
| 5 | threshold | 4 | paired | -0.00822 | +0.00023 |
| 5 | top_k | 4 | paired | -0.00639 | +0.00033 |
| 6 | backward_elimination | 9 | paired | -0.01070 | -0.00024 |
| 6 | best_party | 9 | paired | -0.01070 | -0.00024 |
| 6 | cost_aware | 9 | paired | -0.01070 | -0.00024 |
| 6 | diversity_selection | 9 | paired | -0.01070 | -0.00024 |
| 6 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 6 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 6 | exhaustive_selection | 9 | paired | -0.01070 | -0.00024 |
| 6 | forward_selection | 9 | paired | -0.01070 | -0.00024 |
| 6 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 6 | stacking | 9 | paired | +0.01025 | -0.00091 |
| 6 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 6 | top_k | 9 | paired | -0.01070 | -0.00024 |
| 7 | – | 4 | paired | -0.00822 | +0.00021 |
| 8 | – | 3 | paired | -0.01010 | -0.00016 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00893 | -0.00003 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00974 | -0.00007 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00893 | -0.00003 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00893 | -0.00003 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00893 | -0.00003 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00906 | -0.00003 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01132 | -0.00070 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00893 | -0.00003 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00893 | -0.00003 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0271 | 0.1992 | – | – | – |
| 2 | – | – | 17.6498 | – | backward_elimination 0.1003, best_party 0.0979, cost_aware 0.0935, diversity_selection 0.0920, dynamic_selection 0.2607, equal_weights 0.2586, exhaustive_selection 0.0913, forward_selection 0.0912, learned_weights 0.2436, stacking 0.2416, threshold 0.2470, top_k 0.0882 | – | – |
| 3 | – | – | 69.4288 | 0.3762 | – | – | – |
| 4 | – | – | 79.2767 | 0.3438 | – | – | – |
| 5 | – | – | 17.1448 | – | backward_elimination 0.0907, best_party 0.0876, cost_aware 0.0870, diversity_selection 0.0833, dynamic_selection 0.2658, equal_weights 0.2442, exhaustive_selection 0.0804, forward_selection 0.0836, learned_weights 0.2542, stacking 0.2916, threshold 0.3114, top_k 0.1033 | – | – |
| 6 | – | – | 23.7773 | – | backward_elimination 0.1050, best_party 0.0917, cost_aware 0.0954, diversity_selection 0.0920, dynamic_selection 0.3199, equal_weights 0.3132, exhaustive_selection 0.0926, forward_selection 0.0912, learned_weights 0.3035, stacking 0.3209, threshold 0.3028, top_k 0.0913 | – | – |
| 7 | – | – | 0.0294 | 0.1677 | – | – | – |
| 8 | – | – | 0.0142 | 0.1584 | – | – | – |
| 9 | – | – | 80.0307 | 0.3754 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
