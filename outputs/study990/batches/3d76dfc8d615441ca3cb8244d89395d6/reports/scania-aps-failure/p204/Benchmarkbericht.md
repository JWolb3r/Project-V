# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78116 | 0.98400 |
| 5 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84937 | 0.98862 |
| 5 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86028 | 0.98906 |
| 5 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86028 | 0.98906 |
| 5 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86028 | 0.98906 |
| 5 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76489 | 0.98494 |
| 5 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80916 | 0.98687 |
| 5 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86028 | 0.98906 |
| 5 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86028 | 0.98906 |
| 5 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85494 | 0.98906 |
| 5 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87557 | 0.99013 |
| 5 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82325 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86028 | 0.98906 |
| 6 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78380 | 0.98469 |
| 7 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82559 | 0.98744 |
| 7 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69421 | 0.98219 |
| 7 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76471 | 0.98481 |
| 7 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86666 | 0.98956 |
| 7 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84475 | 0.98850 |
| 7 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88133 | 0.99031 |
| 7 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82559 | 0.98744 |
| 7 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86666 | 0.98956 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68513 | 0.98044 |
| 9 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71653 | 0.98294 |
| 9 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78924 | 0.98594 |
| 9 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83591 | 0.98806 |
| 9 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87459 | 0.99006 |
| 9 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98756 |
| 9 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98687 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 3 | paired | -0.05166 | -0.00338 |
| 5 | backward_elimination | 2 | paired | +0.01368 | +0.00087 |
| 5 | best_party | 2 | paired | +0.02458 | +0.00131 |
| 5 | cost_aware | 2 | paired | +0.02458 | +0.00131 |
| 5 | diversity_selection | 2 | paired | +0.02458 | +0.00131 |
| 5 | dynamic_selection | 2 | paired | -0.07081 | -0.00281 |
| 5 | equal_weights | 2 | paired | -0.02653 | -0.00088 |
| 5 | exhaustive_selection | 2 | paired | +0.02458 | +0.00131 |
| 5 | forward_selection | 2 | paired | +0.02458 | +0.00131 |
| 5 | learned_weights | 2 | paired | +0.01924 | +0.00131 |
| 5 | stacking | 2 | paired | +0.03987 | +0.00238 |
| 5 | threshold | 2 | paired | -0.01245 | -0.00038 |
| 5 | top_k | 2 | paired | +0.02458 | +0.00131 |
| 6 | – | 2 | paired | -0.05190 | -0.00306 |
| 7 | backward_elimination | 3 | paired | -0.00723 | +0.00006 |
| 7 | best_party | 3 | paired | +0.03384 | +0.00219 |
| 7 | cost_aware | 3 | paired | +0.03384 | +0.00219 |
| 7 | diversity_selection | 3 | paired | +0.03384 | +0.00219 |
| 7 | dynamic_selection | 3 | paired | -0.13861 | -0.00519 |
| 7 | equal_weights | 3 | paired | -0.06811 | -0.00256 |
| 7 | exhaustive_selection | 3 | paired | +0.03384 | +0.00219 |
| 7 | forward_selection | 3 | paired | +0.03384 | +0.00219 |
| 7 | learned_weights | 3 | paired | +0.01193 | +0.00113 |
| 7 | stacking | 3 | paired | +0.04851 | +0.00294 |
| 7 | threshold | 3 | paired | -0.00723 | +0.00006 |
| 7 | top_k | 3 | paired | +0.03384 | +0.00219 |
| 8 | – | 1 | paired | -0.14700 | -0.00656 |
| 9 | backward_elimination | 1 | paired | -0.00538 | -0.00013 |
| 9 | best_party | 1 | paired | -0.00538 | -0.00013 |
| 9 | cost_aware | 1 | paired | -0.00538 | -0.00013 |
| 9 | diversity_selection | 1 | paired | -0.00538 | -0.00013 |
| 9 | dynamic_selection | 1 | paired | -0.11560 | -0.00406 |
| 9 | equal_weights | 1 | paired | -0.04289 | -0.00106 |
| 9 | exhaustive_selection | 1 | paired | -0.00538 | -0.00013 |
| 9 | forward_selection | 1 | paired | -0.00538 | -0.00013 |
| 9 | learned_weights | 1 | paired | +0.00379 | +0.00106 |
| 9 | stacking | 1 | paired | +0.04246 | +0.00306 |
| 9 | threshold | 1 | paired | -0.00538 | +0.00056 |
| 9 | top_k | 1 | paired | -0.00538 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04584 | -0.00150 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00036 | +0.00027 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04362 | +0.00279 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08352 | -0.00433 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00835 | +0.00008 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10834 | -0.00402 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01165 | +0.00117 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00112 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7818 | 17.0721 | – | – | – |
| 2 | – | – | 2.4142 | 18.3530 | – | – | – |
| 3 | – | – | 1.5753 | 19.6696 | – | – | – |
| 4 | – | – | 0.1401 | 7.7453 | – | 3936256 | – |
| 5 | – | – | 3.5358 | – | backward_elimination 16.2040, best_party 5.4046, cost_aware 4.0885, diversity_selection 3.3474, dynamic_selection 34.4080, equal_weights 28.1378, exhaustive_selection 5.0887, forward_selection 4.0679, learned_weights 31.7194, stacking 23.0983, threshold 22.7455, top_k 5.0879 | 23576576 | – |
| 6 | – | – | 0.0609 | 5.8605 | – | 4972544 | – |
| 7 | – | – | 4.0866 | – | backward_elimination 19.7725, best_party 6.2748, cost_aware 6.0481, diversity_selection 6.7063, dynamic_selection 34.2729, equal_weights 25.1758, exhaustive_selection 6.1490, forward_selection 6.6736, learned_weights 26.1175, stacking 32.8045, threshold 10.1114, top_k 7.0239 | 24215552 | – |
| 8 | – | – | 0.0955 | 7.5297 | – | 4747264 | – |
| 9 | – | – | 3.7650 | – | backward_elimination 5.6799, best_party 8.6694, cost_aware 7.6144, diversity_selection 6.0077, dynamic_selection 30.3938, equal_weights 29.0078, exhaustive_selection 4.1930, forward_selection 4.8736, learned_weights 28.9703, stacking 26.6486, threshold 18.3585, top_k 6.7235 | 23224320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
