# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50662 | 0.69005 |
| 2 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40283 | 0.56165 |
| 2 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50041 | 0.67623 |
| 2 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50662 | 0.69005 |
| 2 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52015 | 0.70023 |
| 2 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49283 | 0.68197 |
| 2 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50662 | 0.69005 |
| 2 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50662 | 0.69005 |
| 2 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48533 | 0.67267 |
| 2 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64875 | 0.74281 |
| 2 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46793 | 0.63276 |
| 2 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50662 | 0.69005 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49738 | 0.67954 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36290 | 0.54509 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48400 | 0.66411 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49738 | 0.67954 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53130 | 0.70588 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48860 | 0.67728 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49738 | 0.67954 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49738 | 0.67954 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44796 | 0.65603 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65293 | 0.74176 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48400 | 0.66411 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49738 | 0.67954 |
| 4 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37402 | 0.55220 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36419 | 0.54654 |
| 7 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25802 | 0.48012 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51061 | 0.68706 |
| 9 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45242 | 0.58121 |
| 9 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49273 | 0.64956 |
| 9 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51061 | 0.68706 |
| 9 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52871 | 0.70532 |
| 9 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49629 | 0.68576 |
| 9 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51061 | 0.68706 |
| 9 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51061 | 0.68706 |
| 9 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49872 | 0.67243 |
| 9 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64426 | 0.74588 |
| 9 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45242 | 0.58121 |
| 9 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51061 | 0.68706 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.15766 | -0.06214 |
| 2 | best_party | 1 | paired | -0.26145 | -0.19053 |
| 2 | cost_aware | 1 | paired | -0.16387 | -0.07595 |
| 2 | diversity_selection | 1 | paired | -0.15766 | -0.06214 |
| 2 | dynamic_selection | 1 | paired | -0.14414 | -0.05196 |
| 2 | equal_weights | 1 | paired | -0.17145 | -0.07022 |
| 2 | exhaustive_selection | 1 | paired | -0.15766 | -0.06214 |
| 2 | forward_selection | 1 | paired | -0.15766 | -0.06214 |
| 2 | learned_weights | 1 | paired | -0.17895 | -0.07951 |
| 2 | stacking | 1 | paired | -0.01553 | -0.00937 |
| 2 | threshold | 1 | paired | -0.19635 | -0.11942 |
| 2 | top_k | 1 | paired | -0.15766 | -0.06214 |
| 3 | backward_elimination | 5 | paired | -0.17348 | -0.07797 |
| 3 | best_party | 5 | paired | -0.30795 | -0.21243 |
| 3 | cost_aware | 5 | paired | -0.18685 | -0.09341 |
| 3 | diversity_selection | 5 | paired | -0.17348 | -0.07797 |
| 3 | dynamic_selection | 5 | paired | -0.13955 | -0.05163 |
| 3 | equal_weights | 5 | paired | -0.18226 | -0.08024 |
| 3 | exhaustive_selection | 5 | paired | -0.17348 | -0.07797 |
| 3 | forward_selection | 5 | paired | -0.17348 | -0.07797 |
| 3 | learned_weights | 5 | paired | -0.22289 | -0.10149 |
| 3 | stacking | 5 | paired | -0.01792 | -0.01576 |
| 3 | threshold | 5 | paired | -0.18685 | -0.09341 |
| 3 | top_k | 5 | paired | -0.17348 | -0.07797 |
| 4 | – | 1 | paired | -0.29026 | -0.19998 |
| 6 | – | 5 | paired | -0.30667 | -0.21097 |
| 7 | – | 8 | paired | -0.40429 | -0.27456 |
| 9 | backward_elimination | 8 | paired | -0.15170 | -0.06763 |
| 9 | best_party | 8 | paired | -0.20990 | -0.17348 |
| 9 | cost_aware | 8 | paired | -0.16959 | -0.10512 |
| 9 | diversity_selection | 8 | paired | -0.15170 | -0.06763 |
| 9 | dynamic_selection | 8 | paired | -0.13361 | -0.04937 |
| 9 | equal_weights | 8 | paired | -0.16603 | -0.06892 |
| 9 | exhaustive_selection | 8 | paired | -0.15170 | -0.06763 |
| 9 | forward_selection | 8 | paired | -0.15170 | -0.06763 |
| 9 | learned_weights | 8 | paired | -0.16360 | -0.08226 |
| 9 | stacking | 8 | paired | -0.01806 | -0.00881 |
| 9 | threshold | 8 | paired | -0.20990 | -0.17348 |
| 9 | top_k | 8 | paired | -0.15170 | -0.06763 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16095 | -0.06925 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.25977 | -0.19215 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16095 | -0.06925 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13910 | -0.05099 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01717 | -0.01131 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16095 | -0.06925 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.18848 | -0.08775 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17324 | -0.07313 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16095 | -0.06925 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.33374 | -0.22851 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16095 | -0.06925 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17344 | -0.09149 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.19770 | -0.12877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.2633 | 0.0431 | – | – | – |
| 2 | – | – | 6.5246 | – | backward_elimination 0.0566, best_party 0.0151, cost_aware 0.0406, diversity_selection 0.0535, dynamic_selection 0.0688, equal_weights 0.0668, exhaustive_selection 0.0539, forward_selection 0.0546, learned_weights 0.0660, stacking 0.0690, threshold 0.0275, top_k 0.0533 | – | – |
| 3 | – | – | 6.1929 | – | backward_elimination 0.0545, best_party 0.0140, cost_aware 0.0397, diversity_selection 0.0529, dynamic_selection 0.0687, equal_weights 0.0652, exhaustive_selection 0.0528, forward_selection 0.0527, learned_weights 0.0669, stacking 0.0723, threshold 0.0402, top_k 0.0532 | – | – |
| 4 | – | – | 0.0054 | 0.0269 | – | – | – |
| 5 | – | – | 12.7564 | 0.0401 | – | – | – |
| 6 | – | – | 0.0046 | 0.0238 | – | – | – |
| 7 | – | – | 0.0050 | 0.0247 | – | – | – |
| 8 | – | – | 14.2437 | 0.0424 | – | – | – |
| 9 | – | – | 6.5468 | – | backward_elimination 0.0543, best_party 0.0146, cost_aware 0.0274, diversity_selection 0.0533, dynamic_selection 0.0837, equal_weights 0.0665, exhaustive_selection 0.0529, forward_selection 0.0553, learned_weights 0.0634, stacking 0.0636, threshold 0.0134, top_k 0.0509 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
