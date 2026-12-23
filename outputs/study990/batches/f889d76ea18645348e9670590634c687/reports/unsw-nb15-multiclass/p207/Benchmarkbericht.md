# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36711 | 0.68793 |
| 3 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 4 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29757 | 0.64223 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39483 | 0.72008 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37069 | 0.68905 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39483 | 0.72008 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39483 | 0.72008 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34575 | 0.69118 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38658 | 0.72275 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39483 | 0.72008 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39483 | 0.72008 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40759 | 0.72739 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41647 | 0.74573 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40405 | 0.71941 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39513 | 0.72126 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38029 | 0.71741 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37711 | 0.70740 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37711 | 0.70740 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38029 | 0.71741 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32900 | 0.69747 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36610 | 0.72543 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38029 | 0.71741 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38029 | 0.71741 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37675 | 0.72523 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40965 | 0.74521 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38074 | 0.71026 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37730 | 0.72852 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40256 | 0.72965 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33152 | 0.70897 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36443 | 0.72822 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39808 | 0.72515 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41672 | 0.74695 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38155 | 0.69928 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38697 | 0.71901 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02418 | -0.03087 |
| 4 | – | 8 | paired | -0.08699 | -0.07603 |
| 5 | backward_elimination | 1 | paired | +0.00354 | +0.00128 |
| 5 | best_party | 1 | paired | -0.02061 | -0.02975 |
| 5 | cost_aware | 1 | paired | +0.00354 | +0.00128 |
| 5 | diversity_selection | 1 | paired | +0.00354 | +0.00128 |
| 5 | dynamic_selection | 1 | paired | -0.04555 | -0.02761 |
| 5 | equal_weights | 1 | paired | -0.00471 | +0.00395 |
| 5 | exhaustive_selection | 1 | paired | +0.00354 | +0.00128 |
| 5 | forward_selection | 1 | paired | +0.00354 | +0.00128 |
| 5 | learned_weights | 1 | paired | +0.01630 | +0.00859 |
| 5 | stacking | 1 | paired | +0.02517 | +0.02693 |
| 5 | threshold | 1 | paired | +0.01275 | +0.00061 |
| 5 | top_k | 1 | paired | +0.00384 | +0.00246 |
| 6 | backward_elimination | 8 | paired | -0.00426 | -0.00086 |
| 6 | best_party | 8 | paired | -0.00744 | -0.01086 |
| 6 | cost_aware | 8 | paired | -0.00744 | -0.01086 |
| 6 | diversity_selection | 8 | paired | -0.00426 | -0.00086 |
| 6 | dynamic_selection | 8 | paired | -0.05555 | -0.02079 |
| 6 | equal_weights | 8 | paired | -0.01845 | +0.00717 |
| 6 | exhaustive_selection | 8 | paired | -0.00426 | -0.00086 |
| 6 | forward_selection | 8 | paired | -0.00426 | -0.00086 |
| 6 | learned_weights | 8 | paired | -0.00780 | +0.00696 |
| 6 | stacking | 8 | paired | +0.02509 | +0.02694 |
| 6 | threshold | 8 | paired | -0.00381 | -0.00801 |
| 6 | top_k | 8 | paired | -0.00725 | +0.01025 |
| 7 | backward_elimination | 3 | paired | -0.00512 | -0.01956 |
| 7 | best_party | 3 | paired | -0.00512 | -0.01956 |
| 7 | cost_aware | 3 | paired | -0.00512 | -0.01956 |
| 7 | diversity_selection | 3 | paired | +0.01589 | +0.01082 |
| 7 | dynamic_selection | 3 | paired | -0.05515 | -0.00987 |
| 7 | equal_weights | 3 | paired | -0.02225 | +0.00939 |
| 7 | exhaustive_selection | 3 | paired | -0.00512 | -0.01956 |
| 7 | forward_selection | 3 | paired | -0.00512 | -0.01956 |
| 7 | learned_weights | 3 | paired | +0.01141 | +0.00632 |
| 7 | stacking | 3 | paired | +0.03005 | +0.02812 |
| 7 | threshold | 3 | paired | -0.00512 | -0.01956 |
| 7 | top_k | 3 | paired | -0.00512 | -0.01956 |
| 9 | – | 3 | paired | +0.00030 | +0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00664 | +0.00729 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00127 | -0.00898 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00301 | -0.00971 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00195 | -0.00638 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00195 | -0.00638 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00506 | +0.00375 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01106 | -0.02006 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03696 | -0.03557 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00195 | -0.00638 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00284 | -0.00228 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02677 | +0.02733 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01513 | +0.00683 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05208 | -0.01943 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4401 | 146.3213 | – | – | – |
| 2 | – | – | 0.0735 | 50.8101 | – | 4222976 | – |
| 3 | – | – | 0.7343 | 267.4887 | – | – | – |
| 4 | – | – | 0.2102 | 118.4823 | – | 3559424 | – |
| 5 | – | – | 1.1562 | – | backward_elimination 273.2618, best_party 91.5875, cost_aware 272.6805, diversity_selection 272.5833, dynamic_selection 433.9095, equal_weights 419.1082, exhaustive_selection 303.1491, forward_selection 273.7174, learned_weights 446.3417, stacking 449.9191, threshold 263.3792, top_k 361.8349 | 24326144 | – |
| 6 | – | – | 3.4647 | – | backward_elimination 268.2986, best_party 90.3741, cost_aware 89.4126, diversity_selection 250.6082, dynamic_selection 430.8936, equal_weights 482.3366, exhaustive_selection 274.1545, forward_selection 338.1475, learned_weights 569.8906, stacking 468.1510, threshold 87.0559, top_k 168.7138 | 24834048 | – |
| 7 | – | – | 1.9178 | – | backward_elimination 42.3082, best_party 42.1517, cost_aware 45.2711, diversity_selection 120.4272, dynamic_selection 294.1055, equal_weights 292.3589, exhaustive_selection 57.9996, forward_selection 57.2069, learned_weights 291.3907, stacking 278.3514, threshold 50.1429, top_k 50.0748 | 26718208 | – |
| 8 | – | – | 0.9594 | 322.7596 | – | – | – |
| 9 | – | – | 0.1137 | 91.3654 | – | 3354624 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
