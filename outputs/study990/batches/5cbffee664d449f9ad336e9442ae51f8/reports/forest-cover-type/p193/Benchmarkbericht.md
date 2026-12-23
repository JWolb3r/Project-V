# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24028 | 0.46845 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.14261 | 0.50773 |
| 5 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 5 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58145 | 0.69810 |
| 5 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 5 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 5 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62915 | 0.78100 |
| 5 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58541 | 0.76635 |
| 5 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 5 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 5 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64996 | 0.78408 |
| 5 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70033 | 0.79505 |
| 5 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 5 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64466 | 0.78545 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21556 | 0.46452 |
| 7 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58422 | 0.70085 |
| 7 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61843 | 0.77435 |
| 7 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57939 | 0.76058 |
| 7 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63881 | 0.77970 |
| 7 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69024 | 0.78810 |
| 7 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 7 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62975 | 0.77818 |
| 8 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72001 | 0.83259 |
| 8 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71183 | 0.79472 |
| 8 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72001 | 0.83259 |
| 8 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72001 | 0.83259 |
| 8 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71382 | 0.83578 |
| 8 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64037 | 0.81643 |
| 8 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72001 | 0.83259 |
| 8 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72001 | 0.83259 |
| 8 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.74517 | 0.82932 |
| 8 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77334 | 0.84329 |
| 8 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71183 | 0.79472 |
| 8 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72001 | 0.83259 |
| 9 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.62605 | -0.45227 |
| 4 | – | 1 | paired | -0.72202 | -0.41434 |
| 5 | backward_elimination | 3 | paired | -0.21991 | -0.13476 |
| 5 | best_party | 3 | paired | -0.28311 | -0.22212 |
| 5 | cost_aware | 3 | paired | -0.21991 | -0.13476 |
| 5 | diversity_selection | 3 | paired | -0.21991 | -0.13476 |
| 5 | dynamic_selection | 3 | paired | -0.23542 | -0.13921 |
| 5 | equal_weights | 3 | paired | -0.27915 | -0.15387 |
| 5 | exhaustive_selection | 3 | paired | -0.21991 | -0.13476 |
| 5 | forward_selection | 3 | paired | -0.21991 | -0.13476 |
| 5 | learned_weights | 3 | paired | -0.21461 | -0.13613 |
| 5 | stacking | 3 | paired | -0.16424 | -0.12517 |
| 5 | threshold | 3 | paired | -0.21991 | -0.13476 |
| 5 | top_k | 3 | paired | -0.21991 | -0.13476 |
| 6 | – | 3 | paired | -0.64901 | -0.45569 |
| 7 | backward_elimination | 9 | paired | -0.23657 | -0.14254 |
| 7 | best_party | 9 | paired | -0.28210 | -0.21987 |
| 7 | cost_aware | 9 | paired | -0.23657 | -0.14254 |
| 7 | diversity_selection | 9 | paired | -0.23657 | -0.14254 |
| 7 | dynamic_selection | 9 | paired | -0.24789 | -0.14636 |
| 7 | equal_weights | 9 | paired | -0.28694 | -0.16013 |
| 7 | exhaustive_selection | 9 | paired | -0.23657 | -0.14254 |
| 7 | forward_selection | 9 | paired | -0.23657 | -0.14254 |
| 7 | learned_weights | 9 | paired | -0.22751 | -0.14101 |
| 7 | stacking | 9 | paired | -0.17608 | -0.13261 |
| 7 | threshold | 9 | paired | -0.23657 | -0.14254 |
| 7 | top_k | 9 | paired | -0.23657 | -0.14254 |
| 8 | backward_elimination | 1 | paired | -0.14462 | -0.08949 |
| 8 | best_party | 1 | paired | -0.15280 | -0.12735 |
| 8 | cost_aware | 1 | paired | -0.14462 | -0.08949 |
| 8 | diversity_selection | 1 | paired | -0.14462 | -0.08949 |
| 8 | dynamic_selection | 1 | paired | -0.15080 | -0.08630 |
| 8 | equal_weights | 1 | paired | -0.22426 | -0.10564 |
| 8 | exhaustive_selection | 1 | paired | -0.14462 | -0.08949 |
| 8 | forward_selection | 1 | paired | -0.14462 | -0.08949 |
| 8 | learned_weights | 1 | paired | -0.11945 | -0.09276 |
| 8 | stacking | 1 | paired | -0.09129 | -0.07878 |
| 8 | threshold | 1 | paired | -0.15280 | -0.12735 |
| 8 | top_k | 1 | paired | -0.14462 | -0.08949 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21137 | -0.12396 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.26345 | -0.13988 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.66569 | -0.44077 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20037 | -0.12226 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20309 | -0.13488 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18719 | -0.12330 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.23934 | -0.18978 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14387 | -0.11219 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5844 | 223.8973 | – | – | – |
| 2 | – | – | 0.1975 | 145.8888 | – | 15749120 | – |
| 3 | – | – | 1.4972 | 231.3066 | – | – | – |
| 4 | – | – | 0.2633 | 137.6504 | – | 15314944 | – |
| 5 | – | – | 2.7142 | – | backward_elimination 391.3185, best_party 171.9023, cost_aware 391.2448, diversity_selection 368.3835, dynamic_selection 569.8578, equal_weights 560.8072, exhaustive_selection 356.8571, forward_selection 386.8697, learned_weights 556.4504, stacking 564.0101, threshold 395.5101, top_k 386.7858 | 20701184 | – |
| 6 | – | – | 0.2207 | 139.5479 | – | 13500416 | – |
| 7 | – | – | 2.5128 | – | backward_elimination 374.6643, best_party 184.3963, cost_aware 389.1285, diversity_selection 384.4296, dynamic_selection 541.5579, equal_weights 556.4513, exhaustive_selection 373.7048, forward_selection 363.5808, learned_weights 561.9981, stacking 558.6655, threshold 367.9533, top_k 378.3762 | 20688896 | – |
| 8 | – | – | 2.9133 | – | backward_elimination 392.5749, best_party 193.7203, cost_aware 312.9800, diversity_selection 346.9799, dynamic_selection 556.6496, equal_weights 569.7081, exhaustive_selection 371.9702, forward_selection 373.7483, learned_weights 555.8252, stacking 556.9740, threshold 196.6634, top_k 380.2838 | 20750336 | – |
| 9 | – | – | 1.5808 | 224.2891 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
