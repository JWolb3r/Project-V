# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48591 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51278 | 0.91833 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 2 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 3 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51337 | 0.91870 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48174 | 0.91919 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50437 | 0.91805 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48470 | 0.91919 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |
| 9 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48931 | 0.91953 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00279 | -0.00020 |
| 1 | best_party | 8 | paired | -0.00279 | -0.00020 |
| 1 | cost_aware | 8 | paired | -0.00279 | -0.00020 |
| 1 | diversity_selection | 8 | paired | -0.00279 | -0.00020 |
| 1 | dynamic_selection | 8 | paired | -0.01130 | -0.00023 |
| 1 | equal_weights | 8 | paired | -0.01130 | -0.00023 |
| 1 | exhaustive_selection | 8 | paired | -0.00279 | -0.00020 |
| 1 | forward_selection | 8 | paired | -0.00279 | -0.00020 |
| 1 | learned_weights | 8 | paired | -0.00435 | -0.00021 |
| 1 | stacking | 8 | paired | +0.02251 | -0.00117 |
| 1 | threshold | 8 | paired | -0.01130 | -0.00023 |
| 1 | top_k | 8 | paired | -0.00279 | -0.00020 |
| 2 | – | 8 | paired | -0.00279 | -0.00020 |
| 3 | – | 7 | paired | -0.00248 | +0.00015 |
| 4 | backward_elimination | 5 | paired | +0.00005 | +0.00011 |
| 4 | best_party | 5 | paired | +0.00005 | +0.00011 |
| 4 | cost_aware | 5 | paired | +0.00005 | +0.00011 |
| 4 | diversity_selection | 5 | paired | +0.00005 | +0.00011 |
| 4 | dynamic_selection | 5 | paired | -0.01030 | -0.00015 |
| 4 | equal_weights | 5 | paired | -0.01030 | -0.00015 |
| 4 | exhaustive_selection | 5 | paired | +0.00005 | +0.00011 |
| 4 | forward_selection | 5 | paired | +0.00005 | +0.00011 |
| 4 | learned_weights | 5 | paired | +0.00005 | +0.00011 |
| 4 | stacking | 5 | paired | +0.02410 | -0.00072 |
| 4 | threshold | 5 | paired | -0.01030 | -0.00015 |
| 4 | top_k | 5 | paired | +0.00005 | +0.00011 |
| 6 | backward_elimination | 7 | paired | -0.00248 | +0.00015 |
| 6 | best_party | 7 | paired | -0.00248 | +0.00015 |
| 6 | cost_aware | 7 | paired | -0.00248 | +0.00015 |
| 6 | diversity_selection | 7 | paired | -0.00248 | +0.00015 |
| 6 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 6 | equal_weights | 7 | paired | -0.00822 | +0.00023 |
| 6 | exhaustive_selection | 7 | paired | -0.00248 | +0.00015 |
| 6 | forward_selection | 7 | paired | -0.00248 | +0.00015 |
| 6 | learned_weights | 7 | paired | -0.00544 | +0.00015 |
| 6 | stacking | 7 | paired | +0.01718 | -0.00099 |
| 6 | threshold | 7 | paired | -0.00822 | +0.00023 |
| 6 | top_k | 7 | paired | -0.00248 | +0.00015 |
| 9 | – | 5 | paired | +0.00005 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02127 | -0.00096 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00325 | +0.00002 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00174 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.9022 | – | backward_elimination 0.1074, best_party 0.0881, cost_aware 0.0879, diversity_selection 0.0921, dynamic_selection 0.3085, equal_weights 0.2861, exhaustive_selection 0.0872, forward_selection 0.0933, learned_weights 0.3061, stacking 0.2995, threshold 0.3431, top_k 0.0884 | – | – |
| 2 | – | – | 0.0142 | 0.1486 | – | – | – |
| 3 | – | – | 0.0184 | 0.1499 | – | – | – |
| 4 | – | – | 13.6094 | – | backward_elimination 0.0944, best_party 0.0925, cost_aware 0.0923, diversity_selection 0.0906, dynamic_selection 0.3070, equal_weights 0.2925, exhaustive_selection 0.0927, forward_selection 0.0920, learned_weights 0.3532, stacking 0.2920, threshold 0.2932, top_k 0.0899 | – | – |
| 5 | – | – | 68.5287 | 0.3775 | – | – | – |
| 6 | – | – | 14.6921 | – | backward_elimination 0.0676, best_party 0.0645, cost_aware 0.0762, diversity_selection 0.0678, dynamic_selection 0.3658, equal_weights 0.2910, exhaustive_selection 0.0699, forward_selection 0.0626, learned_weights 0.2955, stacking 0.2998, threshold 0.2912, top_k 0.0619 | – | – |
| 7 | – | – | 80.0071 | 0.3358 | – | – | – |
| 8 | – | – | 80.8557 | 0.2919 | – | – | – |
| 9 | – | – | 0.0167 | 0.1991 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
