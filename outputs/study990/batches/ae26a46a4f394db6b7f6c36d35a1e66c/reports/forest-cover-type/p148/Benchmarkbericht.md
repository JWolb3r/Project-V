# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27889 | 0.54049 |
| 2 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25021 | 0.53385 |
| 3 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 4 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 5 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33842 | 0.67432 |
| 6 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39941 | 0.61931 |
| 6 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33848 | 0.58721 |
| 6 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39941 | 0.61931 |
| 6 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39941 | 0.61931 |
| 6 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40636 | 0.71414 |
| 6 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31907 | 0.68178 |
| 6 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39941 | 0.61931 |
| 6 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39941 | 0.61931 |
| 6 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34448 | 0.67913 |
| 6 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63866 | 0.74889 |
| 6 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35279 | 0.68022 |
| 6 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35357 | 0.69559 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37080 | 0.68843 |
| 8 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35919 | 0.58688 |
| 8 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39547 | 0.62586 |
| 8 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39547 | 0.62586 |
| 8 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40597 | 0.70878 |
| 8 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30112 | 0.67783 |
| 8 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39547 | 0.62586 |
| 8 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39547 | 0.62586 |
| 8 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34109 | 0.68139 |
| 8 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63823 | 0.74494 |
| 8 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35189 | 0.69958 |
| 8 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35919 | 0.58688 |
| 9 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41477 | 0.62432 |
| 9 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37917 | 0.58756 |
| 9 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41477 | 0.62432 |
| 9 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41477 | 0.62432 |
| 9 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43183 | 0.70829 |
| 9 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30174 | 0.67281 |
| 9 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41477 | 0.62432 |
| 9 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41477 | 0.62432 |
| 9 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34923 | 0.68154 |
| 9 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63945 | 0.74329 |
| 9 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37075 | 0.69897 |
| 9 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38871 | 0.68669 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.47368 | -0.26794 |
| 2 | – | 3 | paired | -0.49765 | -0.27888 |
| 5 | – | 7 | paired | -0.41242 | -0.13676 |
| 6 | backward_elimination | 7 | paired | -0.35143 | -0.19177 |
| 6 | best_party | 7 | paired | -0.41236 | -0.22388 |
| 6 | cost_aware | 7 | paired | -0.35143 | -0.19177 |
| 6 | diversity_selection | 7 | paired | -0.35143 | -0.19177 |
| 6 | dynamic_selection | 7 | paired | -0.34448 | -0.09694 |
| 6 | equal_weights | 7 | paired | -0.43177 | -0.12930 |
| 6 | exhaustive_selection | 7 | paired | -0.35143 | -0.19177 |
| 6 | forward_selection | 7 | paired | -0.35143 | -0.19177 |
| 6 | learned_weights | 7 | paired | -0.40636 | -0.13195 |
| 6 | stacking | 7 | paired | -0.11218 | -0.06219 |
| 6 | threshold | 7 | paired | -0.39804 | -0.13086 |
| 6 | top_k | 7 | paired | -0.39726 | -0.11549 |
| 8 | backward_elimination | 3 | paired | -0.37706 | -0.12430 |
| 8 | best_party | 3 | paired | -0.38867 | -0.22585 |
| 8 | cost_aware | 3 | paired | -0.35239 | -0.18687 |
| 8 | diversity_selection | 3 | paired | -0.35239 | -0.18687 |
| 8 | dynamic_selection | 3 | paired | -0.34188 | -0.10396 |
| 8 | equal_weights | 3 | paired | -0.44674 | -0.13490 |
| 8 | exhaustive_selection | 3 | paired | -0.35239 | -0.18687 |
| 8 | forward_selection | 3 | paired | -0.35239 | -0.18687 |
| 8 | learned_weights | 3 | paired | -0.40677 | -0.13134 |
| 8 | stacking | 3 | paired | -0.10963 | -0.06780 |
| 8 | threshold | 3 | paired | -0.39597 | -0.11316 |
| 8 | top_k | 3 | paired | -0.38867 | -0.22585 |
| 9 | backward_elimination | 4 | paired | -0.33780 | -0.18410 |
| 9 | best_party | 4 | paired | -0.37340 | -0.22086 |
| 9 | cost_aware | 4 | paired | -0.33780 | -0.18410 |
| 9 | diversity_selection | 4 | paired | -0.33780 | -0.18410 |
| 9 | dynamic_selection | 4 | paired | -0.32074 | -0.10013 |
| 9 | equal_weights | 4 | paired | -0.45083 | -0.13562 |
| 9 | exhaustive_selection | 4 | paired | -0.33780 | -0.18410 |
| 9 | forward_selection | 4 | paired | -0.33780 | -0.18410 |
| 9 | learned_weights | 4 | paired | -0.40334 | -0.12688 |
| 9 | stacking | 4 | paired | -0.11312 | -0.06513 |
| 9 | threshold | 4 | paired | -0.38182 | -0.10946 |
| 9 | top_k | 4 | paired | -0.36386 | -0.12174 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.35543 | -0.16672 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.44311 | -0.13327 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39195 | -0.11782 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.38326 | -0.15436 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.46125 | -0.22786 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11164 | -0.06504 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.39148 | -0.22353 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.33570 | -0.10034 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.40549 | -0.13006 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34721 | -0.18758 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1733 | 2.2375 | – | 15593472 | – |
| 2 | – | – | 0.1721 | 2.0407 | – | 12689408 | – |
| 3 | – | – | 44.1001 | 2.2728 | – | – | – |
| 4 | – | – | 42.3204 | 1.8950 | – | – | – |
| 5 | – | – | 0.2145 | 1.8695 | – | 14393344 | – |
| 6 | – | – | 117.1575 | – | backward_elimination 2.8673, best_party 1.6577, cost_aware 3.0263, diversity_selection 2.8755, dynamic_selection 7.0548, equal_weights 6.2143, exhaustive_selection 2.7280, forward_selection 2.7347, learned_weights 7.1703, stacking 7.0703, threshold 5.2336, top_k 2.8772 | 19636224 | – |
| 7 | – | – | 44.1384 | 2.3295 | – | – | – |
| 8 | – | – | 124.2737 | – | backward_elimination 2.6697, best_party 1.5431, cost_aware 2.8242, diversity_selection 2.8385, dynamic_selection 7.1455, equal_weights 7.3067, exhaustive_selection 2.8503, forward_selection 2.5893, learned_weights 6.7982, stacking 6.0557, threshold 2.7855, top_k 1.3961 | 18751488 | – |
| 9 | – | – | 137.5796 | – | backward_elimination 3.2424, best_party 1.3162, cost_aware 2.4572, diversity_selection 2.7374, dynamic_selection 6.5209, equal_weights 7.1071, exhaustive_selection 2.9848, forward_selection 2.8488, learned_weights 6.8080, stacking 7.0021, threshold 3.0538, top_k 4.2841 | 18718720 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
