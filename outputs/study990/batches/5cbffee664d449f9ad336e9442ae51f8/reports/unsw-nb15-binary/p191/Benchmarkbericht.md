# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86240 | 0.87286 |
| 2 | unsw-nb15-binary | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87475 | 0.88490 |
| 3 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85773 | 0.86688 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85773 | 0.86688 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87341 | 0.88237 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86243 | 0.87142 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88086 | 0.88989 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87891 | 0.88761 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86191 | 0.87045 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86314 | 0.87309 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86191 | 0.87045 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87885 | 0.88806 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88106 | 0.89076 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87885 | 0.88806 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86191 | 0.87045 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86191 | 0.87045 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87238 | 0.88148 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88388 | 0.89309 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87885 | 0.88806 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86191 | 0.87045 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86514 | 0.87394 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86514 | 0.87394 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86514 | 0.87394 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86829 | 0.87670 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87740 | 0.88612 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88105 | 0.88977 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86514 | 0.87394 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86514 | 0.87394 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87178 | 0.88052 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88704 | 0.89581 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88105 | 0.88977 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86514 | 0.87394 |
| 7 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 8 | unsw-nb15-binary | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84931 | 0.86022 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00270 | -0.00135 |
| 2 | – | 9 | paired | +0.00886 | +0.00992 |
| 4 | backward_elimination | 3 | paired | +0.01381 | +0.01340 |
| 4 | best_party | 3 | paired | -0.00737 | -0.00733 |
| 4 | cost_aware | 3 | paired | -0.00737 | -0.00733 |
| 4 | diversity_selection | 3 | paired | +0.01381 | +0.01340 |
| 4 | dynamic_selection | 3 | paired | +0.00831 | +0.00816 |
| 4 | equal_weights | 3 | paired | +0.01381 | +0.01340 |
| 4 | exhaustive_selection | 3 | paired | +0.01381 | +0.01340 |
| 4 | forward_selection | 3 | paired | +0.01381 | +0.01340 |
| 4 | learned_weights | 3 | paired | -0.00267 | -0.00279 |
| 4 | stacking | 3 | paired | +0.01577 | +0.01568 |
| 4 | threshold | 3 | paired | +0.01381 | +0.01340 |
| 4 | top_k | 3 | paired | +0.01381 | +0.01340 |
| 5 | backward_elimination | 7 | paired | -0.00375 | -0.00433 |
| 5 | best_party | 7 | paired | -0.00252 | -0.00169 |
| 5 | cost_aware | 7 | paired | -0.00375 | -0.00433 |
| 5 | diversity_selection | 7 | paired | +0.01320 | +0.01329 |
| 5 | dynamic_selection | 7 | paired | +0.01540 | +0.01599 |
| 5 | equal_weights | 7 | paired | +0.01320 | +0.01329 |
| 5 | exhaustive_selection | 7 | paired | -0.00375 | -0.00433 |
| 5 | forward_selection | 7 | paired | -0.00375 | -0.00433 |
| 5 | learned_weights | 7 | paired | +0.00672 | +0.00671 |
| 5 | stacking | 7 | paired | +0.01822 | +0.01831 |
| 5 | threshold | 7 | paired | +0.01320 | +0.01329 |
| 5 | top_k | 7 | paired | -0.00375 | -0.00433 |
| 6 | backward_elimination | 9 | paired | -0.00075 | -0.00105 |
| 6 | best_party | 9 | paired | -0.00075 | -0.00105 |
| 6 | cost_aware | 9 | paired | -0.00075 | -0.00105 |
| 6 | diversity_selection | 9 | paired | +0.00240 | +0.00171 |
| 6 | dynamic_selection | 9 | paired | +0.01150 | +0.01114 |
| 6 | equal_weights | 9 | paired | +0.01516 | +0.01478 |
| 6 | exhaustive_selection | 9 | paired | -0.00075 | -0.00105 |
| 6 | forward_selection | 9 | paired | -0.00075 | -0.00105 |
| 6 | learned_weights | 9 | paired | +0.00589 | +0.00554 |
| 6 | stacking | 9 | paired | +0.02115 | +0.02082 |
| 6 | threshold | 9 | paired | +0.01516 | +0.01478 |
| 6 | top_k | 9 | paired | -0.00075 | -0.00105 |
| 8 | – | 7 | paired | -0.01634 | -0.01455 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00311 | +0.00267 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00339 | -0.00199 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00980 | +0.00947 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00396 | -0.00424 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00355 | -0.00336 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00331 | +0.00315 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01406 | +0.01382 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01406 | +0.01382 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00311 | +0.00267 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00311 | +0.00267 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01838 | +0.01827 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00311 | +0.00267 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01174 | +0.01176 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2091 | 91.2859 | – | 3825664 | – |
| 2 | – | – | 0.1290 | 86.2260 | – | 3702784 | – |
| 3 | – | – | 0.6431 | 208.2111 | – | – | – |
| 4 | – | – | 1.1801 | – | backward_elimination 269.6398, best_party 92.9068, cost_aware 89.6145, diversity_selection 264.4350, dynamic_selection 263.9345, equal_weights 266.3811, exhaustive_selection 265.6394, forward_selection 268.4409, learned_weights 276.0288, stacking 265.1591, threshold 285.6853, top_k 282.0322 | 24178688 | – |
| 5 | – | – | 1.2250 | – | backward_elimination 180.1766, best_party 97.9224, cost_aware 181.4199, diversity_selection 279.5994, dynamic_selection 267.8789, equal_weights 265.4700, exhaustive_selection 181.9099, forward_selection 181.2284, learned_weights 267.1081, stacking 272.0041, threshold 279.4255, top_k 177.1635 | 26742784 | – |
| 6 | – | – | 1.3598 | – | backward_elimination 86.6585, best_party 92.6974, cost_aware 91.6898, diversity_selection 167.0830, dynamic_selection 263.4513, equal_weights 274.1186, exhaustive_selection 85.6033, forward_selection 91.8684, learned_weights 267.5914, stacking 264.1161, threshold 276.7522, top_k 93.4931 | 25104384 | – |
| 7 | – | – | 0.5147 | 209.8313 | – | – | – |
| 8 | – | – | 0.2040 | 97.5853 | – | 3444736 | – |
| 9 | – | – | 0.6712 | 203.9228 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
