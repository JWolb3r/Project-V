# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78116 | 0.98400 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78380 | 0.98469 |
| 4 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 5 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 6 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68513 | 0.98044 |
| 7 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82559 | 0.98744 |
| 7 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69421 | 0.98219 |
| 7 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.76471 | 0.98481 |
| 7 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84475 | 0.98850 |
| 7 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88133 | 0.99031 |
| 7 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82559 | 0.98744 |
| 7 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86666 | 0.98956 |
| 8 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 8 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 8 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 8 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 8 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71653 | 0.98294 |
| 8 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78924 | 0.98594 |
| 8 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 8 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 8 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83591 | 0.98806 |
| 8 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87459 | 0.99006 |
| 8 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98756 |
| 8 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84937 | 0.98862 |
| 9 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86028 | 0.98906 |
| 9 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86028 | 0.98906 |
| 9 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86028 | 0.98906 |
| 9 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.76489 | 0.98494 |
| 9 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80916 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86028 | 0.98906 |
| 9 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86028 | 0.98906 |
| 9 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85494 | 0.98906 |
| 9 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87557 | 0.99013 |
| 9 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82325 | 0.98738 |
| 9 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86028 | 0.98906 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.05166 | -0.00338 |
| 3 | – | 4 | paired | -0.05190 | -0.00306 |
| 6 | – | 2 | paired | -0.14700 | -0.00656 |
| 7 | backward_elimination | 5 | paired | -0.00723 | +0.00006 |
| 7 | best_party | 5 | paired | +0.03384 | +0.00219 |
| 7 | cost_aware | 5 | paired | +0.03384 | +0.00219 |
| 7 | diversity_selection | 5 | paired | +0.03384 | +0.00219 |
| 7 | dynamic_selection | 5 | paired | -0.13861 | -0.00519 |
| 7 | equal_weights | 5 | paired | -0.06811 | -0.00256 |
| 7 | exhaustive_selection | 5 | paired | +0.03384 | +0.00219 |
| 7 | forward_selection | 5 | paired | +0.03384 | +0.00219 |
| 7 | learned_weights | 5 | paired | +0.01193 | +0.00113 |
| 7 | stacking | 5 | paired | +0.04851 | +0.00294 |
| 7 | threshold | 5 | paired | -0.00723 | +0.00006 |
| 7 | top_k | 5 | paired | +0.03384 | +0.00219 |
| 8 | backward_elimination | 2 | paired | -0.00538 | -0.00013 |
| 8 | best_party | 2 | paired | -0.00538 | -0.00013 |
| 8 | cost_aware | 2 | paired | -0.00538 | -0.00013 |
| 8 | diversity_selection | 2 | paired | -0.00538 | -0.00013 |
| 8 | dynamic_selection | 2 | paired | -0.11560 | -0.00406 |
| 8 | equal_weights | 2 | paired | -0.04289 | -0.00106 |
| 8 | exhaustive_selection | 2 | paired | -0.00538 | -0.00013 |
| 8 | forward_selection | 2 | paired | -0.00538 | -0.00013 |
| 8 | learned_weights | 2 | paired | +0.00379 | +0.00106 |
| 8 | stacking | 2 | paired | +0.04246 | +0.00306 |
| 8 | threshold | 2 | paired | -0.00538 | +0.00056 |
| 8 | top_k | 2 | paired | -0.00538 | -0.00013 |
| 9 | backward_elimination | 4 | paired | +0.01368 | +0.00087 |
| 9 | best_party | 4 | paired | +0.02458 | +0.00131 |
| 9 | cost_aware | 4 | paired | +0.02458 | +0.00131 |
| 9 | diversity_selection | 4 | paired | +0.02458 | +0.00131 |
| 9 | dynamic_selection | 4 | paired | -0.07081 | -0.00281 |
| 9 | equal_weights | 4 | paired | -0.02653 | -0.00088 |
| 9 | exhaustive_selection | 4 | paired | +0.02458 | +0.00131 |
| 9 | forward_selection | 4 | paired | +0.02458 | +0.00131 |
| 9 | learned_weights | 4 | paired | +0.01924 | +0.00131 |
| 9 | stacking | 4 | paired | +0.03987 | +0.00238 |
| 9 | threshold | 4 | paired | -0.01245 | -0.00038 |
| 9 | top_k | 4 | paired | +0.02458 | +0.00131 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04362 | +0.00279 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10834 | -0.00402 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01165 | +0.00117 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00835 | +0.00008 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00036 | +0.00027 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04584 | -0.00150 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08352 | -0.00433 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3627 | 5.4186 | – | 3260416 | – |
| 2 | – | – | 1.9909 | 15.2379 | – | – | – |
| 3 | – | – | 0.1087 | 5.1656 | – | 5115904 | – |
| 4 | – | – | 3.0215 | 17.1875 | – | – | – |
| 5 | – | – | 1.3791 | 17.6478 | – | – | – |
| 6 | – | – | 0.0958 | 5.0312 | – | 5496832 | – |
| 7 | – | – | 3.8777 | – | backward_elimination 13.2244, best_party 5.3037, cost_aware 6.7115, diversity_selection 7.1429, dynamic_selection 25.2972, equal_weights 25.6997, exhaustive_selection 5.8006, forward_selection 6.6952, learned_weights 29.5071, stacking 28.0560, threshold 15.2864, top_k 5.8800 | 23523328 | – |
| 8 | – | – | 3.5279 | – | backward_elimination 7.6014, best_party 6.8065, cost_aware 6.8947, diversity_selection 4.6948, dynamic_selection 32.7403, equal_weights 30.0422, exhaustive_selection 6.8736, forward_selection 4.0881, learned_weights 28.7668, stacking 31.8001, threshold 20.7085, top_k 4.1853 | 23736320 | – |
| 9 | – | – | 3.6519 | – | backward_elimination 19.9346, best_party 6.0698, cost_aware 6.1066, diversity_selection 6.3083, dynamic_selection 31.0873, equal_weights 30.8979, exhaustive_selection 4.5749, forward_selection 4.9266, learned_weights 31.4935, stacking 31.1260, threshold 27.0399, top_k 5.9899 | 22921216 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
