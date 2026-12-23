# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 2 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74019 | 0.83506 |
| 2 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 2 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 2 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76682 | 0.86006 |
| 2 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 2 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 2 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 2 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77054 | 0.85364 |
| 2 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80110 | 0.86393 |
| 2 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74019 | 0.83506 |
| 2 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66507 | 0.77284 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70631 | 0.78338 |
| 6 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74019 | 0.83506 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80933 | 0.87826 |
| 8 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79876 | 0.85862 |
| 8 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79876 | 0.85862 |
| 8 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80933 | 0.87826 |
| 8 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80822 | 0.88039 |
| 8 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80933 | 0.87826 |
| 8 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80933 | 0.87826 |
| 8 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80933 | 0.87826 |
| 8 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81440 | 0.87405 |
| 8 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83118 | 0.88534 |
| 8 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79876 | 0.85862 |
| 8 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80933 | 0.87826 |
| 9 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76644 | 0.84220 |
| 9 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80077 | 0.87312 |
| 9 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80559 | 0.86924 |
| 9 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82813 | 0.88053 |
| 9 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |
| 9 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81079 | 0.87267 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.08961 | -0.06302 |
| 2 | best_party | 1 | paired | -0.12444 | -0.08702 |
| 2 | cost_aware | 1 | paired | -0.08961 | -0.06302 |
| 2 | diversity_selection | 1 | paired | -0.08961 | -0.06302 |
| 2 | dynamic_selection | 1 | paired | -0.09781 | -0.06202 |
| 2 | equal_weights | 1 | paired | -0.08961 | -0.06302 |
| 2 | exhaustive_selection | 1 | paired | -0.08961 | -0.06302 |
| 2 | forward_selection | 1 | paired | -0.08961 | -0.06302 |
| 2 | learned_weights | 1 | paired | -0.09409 | -0.06843 |
| 2 | stacking | 1 | paired | -0.06352 | -0.05815 |
| 2 | threshold | 1 | paired | -0.12444 | -0.08702 |
| 2 | top_k | 1 | paired | -0.08961 | -0.06302 |
| 4 | – | 3 | paired | -0.19950 | -0.14738 |
| 5 | – | 7 | paired | -0.16001 | -0.13734 |
| 6 | – | 1 | paired | -0.12444 | -0.08702 |
| 8 | backward_elimination | 3 | paired | -0.05524 | -0.04196 |
| 8 | best_party | 3 | paired | -0.06581 | -0.06160 |
| 8 | cost_aware | 3 | paired | -0.06581 | -0.06160 |
| 8 | diversity_selection | 3 | paired | -0.05524 | -0.04196 |
| 8 | dynamic_selection | 3 | paired | -0.05635 | -0.03983 |
| 8 | equal_weights | 3 | paired | -0.05524 | -0.04196 |
| 8 | exhaustive_selection | 3 | paired | -0.05524 | -0.04196 |
| 8 | forward_selection | 3 | paired | -0.05524 | -0.04196 |
| 8 | learned_weights | 3 | paired | -0.05017 | -0.04617 |
| 8 | stacking | 3 | paired | -0.03338 | -0.03488 |
| 8 | threshold | 3 | paired | -0.06581 | -0.06160 |
| 8 | top_k | 3 | paired | -0.05524 | -0.04196 |
| 9 | backward_elimination | 7 | paired | -0.05553 | -0.04805 |
| 9 | best_party | 7 | paired | -0.09989 | -0.07852 |
| 9 | cost_aware | 7 | paired | -0.05553 | -0.04805 |
| 9 | diversity_selection | 7 | paired | -0.05553 | -0.04805 |
| 9 | dynamic_selection | 7 | paired | -0.06555 | -0.04760 |
| 9 | equal_weights | 7 | paired | -0.05553 | -0.04805 |
| 9 | exhaustive_selection | 7 | paired | -0.05553 | -0.04805 |
| 9 | forward_selection | 7 | paired | -0.05553 | -0.04805 |
| 9 | learned_weights | 7 | paired | -0.06073 | -0.05148 |
| 9 | stacking | 7 | paired | -0.03820 | -0.04019 |
| 9 | threshold | 7 | paired | -0.05553 | -0.04805 |
| 9 | top_k | 7 | paired | -0.05553 | -0.04805 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06833 | -0.05536 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.16132 | -0.12391 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04504 | -0.04441 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08193 | -0.06555 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07324 | -0.04982 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09671 | -0.07571 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07032 | -0.05755 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06679 | -0.05101 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9795 | 229.9317 | – | – | – |
| 2 | – | – | 2.1621 | – | backward_elimination 428.3960, best_party 216.6674, cost_aware 437.2873, diversity_selection 438.6848, dynamic_selection 446.5817, equal_weights 426.2749, exhaustive_selection 450.6867, forward_selection 452.7747, learned_weights 448.5233, stacking 439.9219, threshold 231.9453, top_k 438.6750 | 18329600 | – |
| 3 | – | – | 2.8754 | 365.3694 | – | – | – |
| 4 | – | – | 0.2855 | 219.8202 | – | 16461824 | – |
| 5 | – | – | 0.3058 | 176.3013 | – | 15777792 | – |
| 6 | – | – | 0.3968 | 156.7444 | – | 15159296 | – |
| 7 | – | – | 1.7858 | 224.0732 | – | – | – |
| 8 | – | – | 3.2979 | – | backward_elimination 438.9055, best_party 226.7520, cost_aware 220.0061, diversity_selection 444.6564, dynamic_selection 440.3493, equal_weights 436.5007, exhaustive_selection 440.8313, forward_selection 422.8364, learned_weights 450.5870, stacking 453.8640, threshold 226.2866, top_k 432.2691 | 20316160 | – |
| 9 | – | – | 2.2257 | – | backward_elimination 449.7225, best_party 221.2245, cost_aware 447.4331, diversity_selection 434.9137, dynamic_selection 446.7063, equal_weights 408.4679, exhaustive_selection 404.0920, forward_selection 446.9130, learned_weights 460.7273, stacking 455.0468, threshold 445.8051, top_k 445.8447 | 18767872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
