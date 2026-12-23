# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39816 | 0.71378 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39816 | 0.71378 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37372 | 0.71368 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39854 | 0.72427 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38388 | 0.73491 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39284 | 0.72280 |
| 3 | unsw-nb15-multiclass | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39196 | 0.71733 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39196 | 0.71733 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39196 | 0.71733 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33137 | 0.69270 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38672 | 0.71916 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37059 | 0.71934 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36329 | 0.70152 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36445 | 0.70755 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36445 | 0.70755 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33916 | 0.70911 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37071 | 0.72372 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37705 | 0.73652 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36634 | 0.72194 |
| 8 | unsw-nb15-multiclass | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36445 | 0.70755 |
| 9 | unsw-nb15-multiclass | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39816 | 0.71378 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00155 | +0.00400 |
| 2 | best_party | 1 | paired | +0.00687 | -0.00502 |
| 2 | cost_aware | 1 | paired | +0.00687 | -0.00502 |
| 2 | diversity_selection | 1 | paired | +0.00155 | +0.00400 |
| 2 | dynamic_selection | 1 | paired | -0.01757 | -0.00512 |
| 2 | equal_weights | 1 | paired | +0.00155 | +0.00400 |
| 2 | exhaustive_selection | 1 | paired | +0.00155 | +0.00400 |
| 2 | forward_selection | 1 | paired | +0.00155 | +0.00400 |
| 2 | learned_weights | 1 | paired | +0.00725 | +0.00548 |
| 2 | stacking | 1 | paired | -0.00741 | +0.01611 |
| 2 | threshold | 1 | paired | +0.00155 | +0.00400 |
| 2 | top_k | 1 | paired | +0.00155 | +0.00400 |
| 3 | – | 4 | paired | +0.00529 | -0.00151 |
| 6 | backward_elimination | 4 | paired | -0.02338 | -0.01731 |
| 6 | best_party | 4 | paired | +0.00529 | -0.00151 |
| 6 | cost_aware | 4 | paired | +0.00529 | -0.00151 |
| 6 | diversity_selection | 4 | paired | -0.02338 | -0.01731 |
| 6 | dynamic_selection | 4 | paired | -0.05531 | -0.02614 |
| 6 | equal_weights | 4 | paired | -0.02338 | -0.01731 |
| 6 | exhaustive_selection | 4 | paired | -0.02338 | -0.01731 |
| 6 | forward_selection | 4 | paired | -0.02338 | -0.01731 |
| 6 | learned_weights | 4 | paired | +0.00005 | +0.00033 |
| 6 | stacking | 4 | paired | -0.01608 | +0.00051 |
| 6 | threshold | 4 | paired | -0.02338 | -0.01731 |
| 6 | top_k | 4 | paired | -0.02338 | -0.01731 |
| 7 | backward_elimination | 5 | paired | -0.01821 | +0.00367 |
| 7 | best_party | 5 | paired | -0.02010 | -0.01072 |
| 7 | cost_aware | 5 | paired | -0.02010 | -0.01072 |
| 7 | diversity_selection | 5 | paired | -0.01821 | +0.00367 |
| 7 | dynamic_selection | 5 | paired | -0.04540 | -0.00915 |
| 7 | equal_weights | 5 | paired | -0.01821 | +0.00367 |
| 7 | exhaustive_selection | 5 | paired | -0.01821 | +0.00367 |
| 7 | forward_selection | 5 | paired | -0.01821 | +0.00367 |
| 7 | learned_weights | 5 | paired | -0.01384 | +0.00545 |
| 7 | stacking | 5 | paired | -0.00751 | +0.01826 |
| 7 | threshold | 5 | paired | -0.01821 | +0.00367 |
| 7 | top_k | 5 | paired | -0.01821 | +0.00367 |
| 8 | – | 5 | paired | -0.02010 | -0.01072 |
| 9 | – | 1 | paired | +0.00687 | -0.00502 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03943 | -0.01347 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00218 | +0.00375 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00265 | -0.00575 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00265 | -0.00575 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01033 | +0.01162 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00265 | -0.00575 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01335 | -0.00321 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6423 | 217.4320 | – | – | – |
| 2 | – | – | 1.3709 | – | backward_elimination 252.1617, best_party 168.6784, cost_aware 180.7708, diversity_selection 236.4227, dynamic_selection 237.7456, equal_weights 236.6293, exhaustive_selection 231.4570, forward_selection 249.4278, learned_weights 220.7050, stacking 201.3040, threshold 243.7148, top_k 244.6498 | 22962176 | – |
| 3 | – | – | 0.2811 | 188.9850 | – | 3387392 | – |
| 4 | – | – | 0.5643 | 207.1887 | – | – | – |
| 5 | – | – | 0.6990 | 205.3808 | – | – | – |
| 6 | – | – | 1.3402 | – | backward_elimination 247.1554, best_party 194.0738, cost_aware 180.5593, diversity_selection 241.7600, dynamic_selection 241.4889, equal_weights 246.5304, exhaustive_selection 243.0248, forward_selection 251.0861, learned_weights 249.6720, stacking 240.1004, threshold 229.5606, top_k 242.8319 | 26607616 | – |
| 7 | – | – | 1.2181 | – | backward_elimination 246.2631, best_party 54.4402, cost_aware 52.4450, diversity_selection 242.5895, dynamic_selection 252.8356, equal_weights 249.4897, exhaustive_selection 243.9329, forward_selection 255.6034, learned_weights 255.1337, stacking 257.7009, threshold 250.9576, top_k 239.9365 | 23592960 | – |
| 8 | – | – | 0.1327 | 56.7878 | – | 2572288 | – |
| 9 | – | – | 0.3181 | 188.1403 | – | 4468736 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
