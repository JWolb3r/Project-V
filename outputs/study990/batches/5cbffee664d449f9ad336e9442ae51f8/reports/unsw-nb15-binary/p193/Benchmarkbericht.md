# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86435 | 0.87351 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85209 | 0.86034 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87623 | 0.88565 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86435 | 0.87351 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87556 | 0.88502 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86401 | 0.87317 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87645 |
| 4 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86637 | 0.87551 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86668 | 0.87582 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86637 | 0.87551 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86637 | 0.87551 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86668 | 0.87582 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86712 | 0.87652 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86764 | 0.87951 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86668 | 0.87582 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86668 | 0.87582 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86637 | 0.87551 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87108 | 0.88058 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86637 | 0.87551 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86637 | 0.87551 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29701 | 0.35400 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85254 | 0.86080 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86887 | 0.87799 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85317 | 0.86145 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86780 | 0.87692 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |
| 9 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86754 | 0.87667 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00144 | +0.00146 |
| 3 | backward_elimination | 8 | paired | -0.00154 | -0.00148 |
| 3 | best_party | 8 | paired | +0.00144 | +0.00146 |
| 3 | cost_aware | 8 | paired | +0.00144 | +0.00146 |
| 3 | diversity_selection | 8 | paired | -0.01380 | -0.01465 |
| 3 | dynamic_selection | 8 | paired | +0.01034 | +0.01066 |
| 3 | equal_weights | 8 | paired | -0.00154 | -0.00148 |
| 3 | exhaustive_selection | 8 | paired | +0.00144 | +0.00146 |
| 3 | forward_selection | 8 | paired | +0.00144 | +0.00146 |
| 3 | learned_weights | 8 | paired | +0.00144 | +0.00146 |
| 3 | stacking | 8 | paired | +0.00967 | +0.01003 |
| 3 | threshold | 8 | paired | -0.00188 | -0.00182 |
| 3 | top_k | 8 | paired | +0.00144 | +0.00146 |
| 4 | – | 2 | paired | +0.00127 | +0.00130 |
| 5 | backward_elimination | 2 | paired | +0.00158 | +0.00161 |
| 5 | best_party | 2 | paired | +0.00127 | +0.00130 |
| 5 | cost_aware | 2 | paired | +0.00127 | +0.00130 |
| 5 | diversity_selection | 2 | paired | +0.00158 | +0.00161 |
| 5 | dynamic_selection | 2 | paired | +0.00202 | +0.00231 |
| 5 | equal_weights | 2 | paired | +0.00254 | +0.00530 |
| 5 | exhaustive_selection | 2 | paired | +0.00158 | +0.00161 |
| 5 | forward_selection | 2 | paired | +0.00158 | +0.00161 |
| 5 | learned_weights | 2 | paired | +0.00127 | +0.00130 |
| 5 | stacking | 2 | paired | +0.00598 | +0.00636 |
| 5 | threshold | 2 | paired | +0.00127 | +0.00130 |
| 5 | top_k | 2 | paired | +0.00127 | +0.00130 |
| 7 | – | 6 | paired | -0.56865 | -0.52077 |
| 9 | backward_elimination | 6 | paired | +0.00188 | +0.00189 |
| 9 | best_party | 6 | paired | +0.00188 | +0.00189 |
| 9 | cost_aware | 6 | paired | +0.00188 | +0.00189 |
| 9 | diversity_selection | 6 | paired | -0.01312 | -0.01397 |
| 9 | dynamic_selection | 6 | paired | +0.00322 | +0.00322 |
| 9 | equal_weights | 6 | paired | -0.01248 | -0.01333 |
| 9 | exhaustive_selection | 6 | paired | +0.00188 | +0.00189 |
| 9 | forward_selection | 6 | paired | +0.00188 | +0.00189 |
| 9 | learned_weights | 6 | paired | +0.00188 | +0.00189 |
| 9 | stacking | 6 | paired | +0.00214 | +0.00214 |
| 9 | threshold | 6 | paired | +0.00188 | +0.00189 |
| 9 | top_k | 6 | paired | +0.00188 | +0.00189 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18865 | -0.17267 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00519 | +0.00540 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00383 | -0.00317 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00163 | +0.00165 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00845 | -0.00900 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00153 | +0.00155 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00153 | +0.00155 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00593 | +0.00618 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00153 | +0.00155 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00042 | +0.00046 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00163 | +0.00165 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00064 | +0.00067 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00153 | +0.00155 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2820 | 102.3617 | – | 3604480 | – |
| 2 | – | – | 0.6440 | 206.2955 | – | – | – |
| 3 | – | – | 1.3839 | – | backward_elimination 271.2399, best_party 96.2972, cost_aware 91.1910, diversity_selection 183.0674, dynamic_selection 272.5542, equal_weights 271.7321, exhaustive_selection 82.0658, forward_selection 91.8165, learned_weights 265.6363, stacking 279.6814, threshold 178.3642, top_k 89.3802 | 24416256 | – |
| 4 | – | – | 0.2736 | 83.2978 | – | 3104768 | – |
| 5 | – | – | 1.1550 | – | backward_elimination 179.4175, best_party 81.9454, cost_aware 93.6097, diversity_selection 183.3636, dynamic_selection 268.3270, equal_weights 266.7834, exhaustive_selection 174.6708, forward_selection 185.3625, learned_weights 258.9344, stacking 284.6545, threshold 92.0438, top_k 96.2097 | 23867392 | – |
| 6 | – | – | 0.4546 | 211.5382 | – | – | – |
| 7 | – | – | 0.2433 | 94.6925 | – | 4112384 | – |
| 8 | – | – | 0.5714 | 206.0756 | – | – | – |
| 9 | – | – | 1.1807 | – | backward_elimination 88.4673, best_party 94.5770, cost_aware 89.0720, diversity_selection 189.6655, dynamic_selection 269.7895, equal_weights 263.3035, exhaustive_selection 86.0085, forward_selection 82.0869, learned_weights 273.0674, stacking 273.6419, threshold 77.2589, top_k 84.6904 | 26460160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
