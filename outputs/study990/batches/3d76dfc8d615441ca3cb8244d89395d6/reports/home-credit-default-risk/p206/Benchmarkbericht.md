# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49896 | 0.91288 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49049 | 0.91337 |
| 4 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48767 | 0.91300 |
| 5 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48901 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 6 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 6 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 6 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 6 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 6 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 6 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91924 |
| 6 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91924 |
| 6 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49924 | 0.91212 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 8 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 8 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 8 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 8 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 8 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 8 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50105 | 0.91204 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00069 | -0.00033 |
| 2 | best_party | 1 | paired | +0.00069 | -0.00033 |
| 2 | cost_aware | 1 | paired | +0.00069 | -0.00033 |
| 2 | diversity_selection | 1 | paired | +0.00069 | -0.00033 |
| 2 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 2 | equal_weights | 1 | paired | -0.01930 | +0.00606 |
| 2 | exhaustive_selection | 1 | paired | +0.00069 | -0.00033 |
| 2 | forward_selection | 1 | paired | +0.00069 | -0.00033 |
| 2 | learned_weights | 1 | paired | -0.01930 | +0.00606 |
| 2 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 2 | threshold | 1 | paired | -0.01930 | +0.00606 |
| 2 | top_k | 1 | paired | +0.00069 | -0.00033 |
| 3 | – | 7 | paired | -0.01041 | +0.00003 |
| 4 | – | 9 | paired | -0.01176 | -0.00046 |
| 5 | – | 1 | paired | -0.00926 | -0.00041 |
| 6 | backward_elimination | 9 | paired | -0.00018 | -0.00133 |
| 6 | best_party | 9 | paired | -0.00018 | -0.00133 |
| 6 | cost_aware | 9 | paired | -0.00018 | -0.00133 |
| 6 | diversity_selection | 9 | paired | -0.00018 | -0.00133 |
| 6 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 6 | equal_weights | 9 | paired | -0.02046 | +0.00580 |
| 6 | exhaustive_selection | 9 | paired | -0.00018 | -0.00133 |
| 6 | forward_selection | 9 | paired | -0.00018 | -0.00133 |
| 6 | learned_weights | 9 | paired | -0.02046 | +0.00579 |
| 6 | stacking | 9 | paired | -0.02046 | +0.00579 |
| 6 | threshold | 9 | paired | -0.02046 | +0.00580 |
| 6 | top_k | 9 | paired | -0.00018 | -0.00133 |
| 8 | backward_elimination | 7 | paired | +0.00015 | -0.00130 |
| 8 | best_party | 7 | paired | +0.00015 | -0.00130 |
| 8 | cost_aware | 7 | paired | +0.00015 | -0.00130 |
| 8 | diversity_selection | 7 | paired | +0.00015 | -0.00130 |
| 8 | dynamic_selection | 7 | paired | -0.02193 | +0.00593 |
| 8 | equal_weights | 7 | paired | -0.02193 | +0.00593 |
| 8 | exhaustive_selection | 7 | paired | +0.00015 | -0.00130 |
| 8 | forward_selection | 7 | paired | +0.00015 | -0.00130 |
| 8 | learned_weights | 7 | paired | -0.02193 | +0.00593 |
| 8 | stacking | 7 | paired | -0.02173 | +0.00593 |
| 8 | threshold | 7 | paired | -0.02193 | +0.00593 |
| 8 | top_k | 7 | paired | +0.00015 | -0.00130 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01047 | -0.00028 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02050 | +0.00593 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | -0.00099 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.6871 | 325.3025 | – | – | – |
| 2 | – | – | 6.2660 | – | backward_elimination 117.4062, best_party 138.9290, cost_aware 132.4238, diversity_selection 136.4822, dynamic_selection 504.9376, equal_weights 501.0847, exhaustive_selection 131.7101, forward_selection 133.4483, learned_weights 440.2377, stacking 505.5712, threshold 481.7443, top_k 138.4073 | 35147776 | – |
| 3 | – | – | 0.4921 | 105.5428 | – | 7372800 | – |
| 4 | – | – | 0.4745 | 84.3112 | – | 8286208 | – |
| 5 | – | – | 0.2925 | 95.1330 | – | 7372800 | – |
| 6 | – | – | 6.0381 | – | backward_elimination 89.1306, best_party 90.1548, cost_aware 79.6816, diversity_selection 87.7679, dynamic_selection 512.7224, equal_weights 481.2814, exhaustive_selection 72.3601, forward_selection 79.4812, learned_weights 341.6809, stacking 414.9212, threshold 515.3669, top_k 83.0613 | 23080960 | – |
| 7 | – | – | 10.0726 | 339.5083 | – | – | – |
| 8 | – | – | 5.6600 | – | backward_elimination 87.5675, best_party 80.6101, cost_aware 78.2667, diversity_selection 78.5822, dynamic_selection 469.8597, equal_weights 512.3681, exhaustive_selection 78.7192, forward_selection 83.2408, learned_weights 481.5748, stacking 510.2275, threshold 496.6803, top_k 82.8758 | 13615104 | – |
| 9 | – | – | 10.8590 | 344.8461 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
