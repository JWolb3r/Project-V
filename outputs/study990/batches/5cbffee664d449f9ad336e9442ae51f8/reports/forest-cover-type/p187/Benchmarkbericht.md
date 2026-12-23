# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74019 | 0.83506 |
| 3 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76682 | 0.86006 |
| 3 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 3 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77054 | 0.85364 |
| 3 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80110 | 0.86393 |
| 3 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74019 | 0.83506 |
| 3 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77502 | 0.85906 |
| 4 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70631 | 0.78338 |
| 5 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66507 | 0.77284 |
| 7 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76644 | 0.84220 |
| 7 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80077 | 0.87312 |
| 7 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80559 | 0.86924 |
| 7 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82813 | 0.88053 |
| 7 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 7 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81079 | 0.87267 |
| 8 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74019 | 0.83506 |
| 9 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80933 | 0.87826 |
| 9 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79876 | 0.85862 |
| 9 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79876 | 0.85862 |
| 9 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80933 | 0.87826 |
| 9 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80822 | 0.88039 |
| 9 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80933 | 0.87826 |
| 9 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80933 | 0.87826 |
| 9 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80933 | 0.87826 |
| 9 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81440 | 0.87405 |
| 9 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83118 | 0.88534 |
| 9 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79876 | 0.85862 |
| 9 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80933 | 0.87826 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.08961 | -0.06302 |
| 3 | best_party | 1 | paired | -0.12444 | -0.08702 |
| 3 | cost_aware | 1 | paired | -0.08961 | -0.06302 |
| 3 | diversity_selection | 1 | paired | -0.08961 | -0.06302 |
| 3 | dynamic_selection | 1 | paired | -0.09781 | -0.06202 |
| 3 | equal_weights | 1 | paired | -0.08961 | -0.06302 |
| 3 | exhaustive_selection | 1 | paired | -0.08961 | -0.06302 |
| 3 | forward_selection | 1 | paired | -0.08961 | -0.06302 |
| 3 | learned_weights | 1 | paired | -0.09409 | -0.06843 |
| 3 | stacking | 1 | paired | -0.06352 | -0.05815 |
| 3 | threshold | 1 | paired | -0.12444 | -0.08702 |
| 3 | top_k | 1 | paired | -0.08961 | -0.06302 |
| 4 | – | 5 | paired | -0.16001 | -0.13734 |
| 6 | – | 2 | paired | -0.19950 | -0.14738 |
| 7 | backward_elimination | 5 | paired | -0.05553 | -0.04805 |
| 7 | best_party | 5 | paired | -0.09989 | -0.07852 |
| 7 | cost_aware | 5 | paired | -0.05553 | -0.04805 |
| 7 | diversity_selection | 5 | paired | -0.05553 | -0.04805 |
| 7 | dynamic_selection | 5 | paired | -0.06555 | -0.04760 |
| 7 | equal_weights | 5 | paired | -0.05553 | -0.04805 |
| 7 | exhaustive_selection | 5 | paired | -0.05553 | -0.04805 |
| 7 | forward_selection | 5 | paired | -0.05553 | -0.04805 |
| 7 | learned_weights | 5 | paired | -0.06073 | -0.05148 |
| 7 | stacking | 5 | paired | -0.03820 | -0.04019 |
| 7 | threshold | 5 | paired | -0.05553 | -0.04805 |
| 7 | top_k | 5 | paired | -0.05553 | -0.04805 |
| 8 | – | 1 | paired | -0.12444 | -0.08702 |
| 9 | backward_elimination | 2 | paired | -0.05524 | -0.04196 |
| 9 | best_party | 2 | paired | -0.06581 | -0.06160 |
| 9 | cost_aware | 2 | paired | -0.06581 | -0.06160 |
| 9 | diversity_selection | 2 | paired | -0.05524 | -0.04196 |
| 9 | dynamic_selection | 2 | paired | -0.05635 | -0.03983 |
| 9 | equal_weights | 2 | paired | -0.05524 | -0.04196 |
| 9 | exhaustive_selection | 2 | paired | -0.05524 | -0.04196 |
| 9 | forward_selection | 2 | paired | -0.05524 | -0.04196 |
| 9 | learned_weights | 2 | paired | -0.05017 | -0.04617 |
| 9 | stacking | 2 | paired | -0.03338 | -0.03488 |
| 9 | threshold | 2 | paired | -0.06581 | -0.06160 |
| 9 | top_k | 2 | paired | -0.05524 | -0.04196 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09671 | -0.07571 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07032 | -0.05755 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04504 | -0.04441 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06679 | -0.05101 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07324 | -0.04982 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08193 | -0.06555 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.16132 | -0.12391 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06833 | -0.05536 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8026 | 231.5937 | – | – | – |
| 2 | – | – | 2.9167 | 364.9584 | – | – | – |
| 3 | – | – | 2.1359 | – | backward_elimination 428.8547, best_party 202.0870, cost_aware 446.8944, diversity_selection 436.6674, dynamic_selection 448.4712, equal_weights 432.2645, exhaustive_selection 453.6019, forward_selection 452.4552, learned_weights 450.0201, stacking 454.3781, threshold 227.1552, top_k 439.7964 | 18190336 | – |
| 4 | – | – | 0.3798 | 175.5272 | – | 15745024 | – |
| 5 | – | – | 1.6305 | 225.0307 | – | – | – |
| 6 | – | – | 0.4922 | 220.5621 | – | 16318464 | – |
| 7 | – | – | 2.2764 | – | backward_elimination 452.1141, best_party 232.8901, cost_aware 446.7197, diversity_selection 439.9213, dynamic_selection 446.1517, equal_weights 464.3682, exhaustive_selection 450.3438, forward_selection 456.3623, learned_weights 422.8566, stacking 449.9344, threshold 441.2581, top_k 453.6053 | 17838080 | – |
| 8 | – | – | 0.3417 | 155.9483 | – | 15523840 | – |
| 9 | – | – | 3.3187 | – | backward_elimination 451.0412, best_party 225.0779, cost_aware 225.6393, diversity_selection 449.8521, dynamic_selection 447.0730, equal_weights 350.4542, exhaustive_selection 433.4291, forward_selection 438.9129, learned_weights 451.7344, stacking 449.0877, threshold 225.0706, top_k 440.8738 | 20475904 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
