# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27889 | 0.54049 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37080 | 0.68843 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35919 | 0.58688 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39547 | 0.62586 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39547 | 0.62586 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40597 | 0.70878 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30112 | 0.67783 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39547 | 0.62586 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39547 | 0.62586 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34109 | 0.68139 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63823 | 0.74494 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35189 | 0.69958 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35919 | 0.58688 |
| 5 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41477 | 0.62432 |
| 5 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37917 | 0.58756 |
| 5 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41477 | 0.62432 |
| 5 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41477 | 0.62432 |
| 5 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43183 | 0.70829 |
| 5 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30174 | 0.67281 |
| 5 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41477 | 0.62432 |
| 5 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41477 | 0.62432 |
| 5 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34923 | 0.68154 |
| 5 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63945 | 0.74329 |
| 5 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37075 | 0.69897 |
| 5 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38871 | 0.68669 |
| 6 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33842 | 0.67432 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39941 | 0.61931 |
| 8 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33848 | 0.58721 |
| 8 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39941 | 0.61931 |
| 8 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39941 | 0.61931 |
| 8 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40636 | 0.71414 |
| 8 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31907 | 0.68178 |
| 8 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39941 | 0.61931 |
| 8 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39941 | 0.61931 |
| 8 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34448 | 0.67913 |
| 8 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63866 | 0.74889 |
| 8 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35279 | 0.68022 |
| 8 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35357 | 0.69559 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25021 | 0.53385 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.47368 | -0.26794 |
| 4 | backward_elimination | 1 | paired | -0.37706 | -0.12430 |
| 4 | best_party | 1 | paired | -0.38867 | -0.22585 |
| 4 | cost_aware | 1 | paired | -0.35239 | -0.18687 |
| 4 | diversity_selection | 1 | paired | -0.35239 | -0.18687 |
| 4 | dynamic_selection | 1 | paired | -0.34188 | -0.10396 |
| 4 | equal_weights | 1 | paired | -0.44674 | -0.13490 |
| 4 | exhaustive_selection | 1 | paired | -0.35239 | -0.18687 |
| 4 | forward_selection | 1 | paired | -0.35239 | -0.18687 |
| 4 | learned_weights | 1 | paired | -0.40677 | -0.13134 |
| 4 | stacking | 1 | paired | -0.10963 | -0.06780 |
| 4 | threshold | 1 | paired | -0.39597 | -0.11316 |
| 4 | top_k | 1 | paired | -0.38867 | -0.22585 |
| 5 | backward_elimination | 3 | paired | -0.33780 | -0.18410 |
| 5 | best_party | 3 | paired | -0.37340 | -0.22086 |
| 5 | cost_aware | 3 | paired | -0.33780 | -0.18410 |
| 5 | diversity_selection | 3 | paired | -0.33780 | -0.18410 |
| 5 | dynamic_selection | 3 | paired | -0.32074 | -0.10013 |
| 5 | equal_weights | 3 | paired | -0.45083 | -0.13562 |
| 5 | exhaustive_selection | 3 | paired | -0.33780 | -0.18410 |
| 5 | forward_selection | 3 | paired | -0.33780 | -0.18410 |
| 5 | learned_weights | 3 | paired | -0.40334 | -0.12688 |
| 5 | stacking | 3 | paired | -0.11312 | -0.06513 |
| 5 | threshold | 3 | paired | -0.38182 | -0.10946 |
| 5 | top_k | 3 | paired | -0.36386 | -0.12174 |
| 6 | – | 7 | paired | -0.41242 | -0.13676 |
| 8 | backward_elimination | 7 | paired | -0.35143 | -0.19177 |
| 8 | best_party | 7 | paired | -0.41236 | -0.22388 |
| 8 | cost_aware | 7 | paired | -0.35143 | -0.19177 |
| 8 | diversity_selection | 7 | paired | -0.35143 | -0.19177 |
| 8 | dynamic_selection | 7 | paired | -0.34448 | -0.09694 |
| 8 | equal_weights | 7 | paired | -0.43177 | -0.12930 |
| 8 | exhaustive_selection | 7 | paired | -0.35143 | -0.19177 |
| 8 | forward_selection | 7 | paired | -0.35143 | -0.19177 |
| 8 | learned_weights | 7 | paired | -0.40636 | -0.13195 |
| 8 | stacking | 7 | paired | -0.11218 | -0.06219 |
| 8 | threshold | 7 | paired | -0.39804 | -0.13086 |
| 8 | top_k | 7 | paired | -0.39726 | -0.11549 |
| 9 | – | 1 | paired | -0.49765 | -0.27888 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39195 | -0.11782 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.39148 | -0.22353 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.44311 | -0.13327 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.33570 | -0.10034 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.46125 | -0.22786 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.38326 | -0.15436 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.35543 | -0.16672 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34721 | -0.18758 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.40549 | -0.13006 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11164 | -0.06504 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.0184 | 2.5314 | – | – | – |
| 2 | – | – | 0.2548 | 2.1299 | – | 15581184 | – |
| 3 | – | – | 47.8089 | 2.0614 | – | – | – |
| 4 | – | – | 120.3980 | – | backward_elimination 2.7790, best_party 1.4531, cost_aware 3.1555, diversity_selection 2.7492, dynamic_selection 7.4646, equal_weights 6.7337, exhaustive_selection 2.3910, forward_selection 2.4437, learned_weights 7.0097, stacking 7.0181, threshold 2.8715, top_k 1.3542 | 18690048 | – |
| 5 | – | – | 118.1664 | – | backward_elimination 2.7304, best_party 1.3262, cost_aware 2.8969, diversity_selection 3.1042, dynamic_selection 7.1936, equal_weights 7.2690, exhaustive_selection 2.6533, forward_selection 2.3389, learned_weights 6.5392, stacking 6.2850, threshold 2.6306, top_k 3.9179 | 18870272 | – |
| 6 | – | – | 0.3677 | 2.0593 | – | 15126528 | – |
| 7 | – | – | 44.2079 | 2.3606 | – | – | – |
| 8 | – | – | 123.7656 | – | backward_elimination 2.5609, best_party 1.2790, cost_aware 3.1102, diversity_selection 2.8912, dynamic_selection 6.9112, equal_weights 6.5806, exhaustive_selection 3.5347, forward_selection 2.9628, learned_weights 6.2546, stacking 6.8752, threshold 5.4692, top_k 3.0355 | 17920000 | – |
| 9 | – | – | 0.2560 | 2.0579 | – | 15183872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
