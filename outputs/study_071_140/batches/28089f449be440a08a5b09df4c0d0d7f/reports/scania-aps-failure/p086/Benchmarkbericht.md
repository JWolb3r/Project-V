# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.99044 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85780 | 0.98913 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85780 | 0.98913 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.99044 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86696 | 0.98994 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87770 | 0.99050 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87370 | 0.99025 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.99044 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90362 | 0.99206 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87770 | 0.99050 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.99044 |
| 4 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 5 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85090 | 0.98894 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86719 | 0.98987 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86719 | 0.98987 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86719 | 0.98987 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88645 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86568 | 0.98994 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87870 | 0.99056 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88645 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88645 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88714 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89939 | 0.99175 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87870 | 0.99056 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88645 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86366 | 0.98969 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87230 | 0.99019 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89573 | 0.99150 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87230 | 0.99019 |
| 8 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87968 | 0.99062 |
| 9 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83631 | 0.98787 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.01299 | -0.00088 |
| 3 | best_party | 2 | paired | -0.03189 | -0.00219 |
| 3 | cost_aware | 2 | paired | -0.03189 | -0.00219 |
| 3 | diversity_selection | 2 | paired | -0.01299 | -0.00088 |
| 3 | dynamic_selection | 2 | paired | -0.02273 | -0.00138 |
| 3 | equal_weights | 2 | paired | -0.01199 | -0.00081 |
| 3 | exhaustive_selection | 2 | paired | -0.01599 | -0.00106 |
| 3 | forward_selection | 2 | paired | -0.01299 | -0.00088 |
| 3 | learned_weights | 2 | paired | -0.01001 | -0.00069 |
| 3 | stacking | 2 | paired | +0.01392 | +0.00075 |
| 3 | threshold | 2 | paired | -0.01199 | -0.00081 |
| 3 | top_k | 2 | paired | -0.01299 | -0.00088 |
| 4 | – | 7 | paired | -0.00972 | -0.00062 |
| 5 | – | 1 | paired | -0.03535 | -0.00206 |
| 6 | backward_elimination | 1 | paired | -0.01906 | -0.00113 |
| 6 | best_party | 1 | paired | -0.01906 | -0.00113 |
| 6 | cost_aware | 1 | paired | -0.01906 | -0.00113 |
| 6 | diversity_selection | 1 | paired | +0.00020 | +0.00013 |
| 6 | dynamic_selection | 1 | paired | -0.02056 | -0.00106 |
| 6 | equal_weights | 1 | paired | -0.00755 | -0.00044 |
| 6 | exhaustive_selection | 1 | paired | +0.00020 | +0.00013 |
| 6 | forward_selection | 1 | paired | +0.00020 | +0.00013 |
| 6 | learned_weights | 1 | paired | +0.00090 | +0.00013 |
| 6 | stacking | 1 | paired | +0.01314 | +0.00075 |
| 6 | threshold | 1 | paired | -0.00755 | -0.00044 |
| 6 | top_k | 1 | paired | +0.00020 | +0.00013 |
| 8 | backward_elimination | 7 | paired | -0.00972 | -0.00062 |
| 8 | best_party | 7 | paired | -0.00972 | -0.00062 |
| 8 | cost_aware | 7 | paired | -0.00972 | -0.00062 |
| 8 | diversity_selection | 7 | paired | -0.00972 | -0.00062 |
| 8 | dynamic_selection | 7 | paired | -0.02575 | -0.00156 |
| 8 | equal_weights | 7 | paired | -0.01711 | -0.00106 |
| 8 | exhaustive_selection | 7 | paired | -0.00972 | -0.00062 |
| 8 | forward_selection | 7 | paired | -0.00972 | -0.00062 |
| 8 | learned_weights | 7 | paired | -0.00972 | -0.00062 |
| 8 | stacking | 7 | paired | +0.00632 | +0.00025 |
| 8 | threshold | 7 | paired | -0.01711 | -0.00106 |
| 8 | top_k | 7 | paired | -0.00972 | -0.00062 |
| 9 | – | 2 | paired | -0.05338 | -0.00344 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01113 | +0.00058 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01222 | -0.00077 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00628 | -0.00040 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00750 | -0.00046 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00750 | -0.00046 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00750 | -0.00046 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00850 | -0.00052 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03282 | -0.00204 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00133 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02022 | -0.00131 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01392 | -0.00088 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01222 | -0.00077 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02022 | -0.00131 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.7140 | 0.0806 | – | – | – |
| 2 | – | – | 20.2654 | 0.0806 | – | – | – |
| 3 | – | – | 39.1020 | – | backward_elimination 0.2004, best_party 0.0503, cost_aware 0.0491, diversity_selection 0.1779, dynamic_selection 0.2318, equal_weights 0.2302, exhaustive_selection 0.0964, forward_selection 0.1962, learned_weights 0.2235, stacking 0.2538, threshold 0.2508, top_k 0.1934 | – | – |
| 4 | – | – | 0.0191 | 0.0551 | – | – | – |
| 5 | – | – | 0.0223 | 0.0581 | – | – | – |
| 6 | – | – | 43.1417 | – | backward_elimination 0.0500, best_party 0.0453, cost_aware 0.0504, diversity_selection 0.0955, dynamic_selection 0.2371, equal_weights 0.2619, exhaustive_selection 0.1077, forward_selection 0.1115, learned_weights 0.2438, stacking 0.2688, threshold 0.2328, top_k 0.1067 | – | – |
| 7 | – | – | 21.5860 | 0.0875 | – | – | – |
| 8 | – | – | 42.7741 | – | backward_elimination 0.0487, best_party 0.0483, cost_aware 0.0457, diversity_selection 0.0447, dynamic_selection 0.2603, equal_weights 0.2537, exhaustive_selection 0.0484, forward_selection 0.0491, learned_weights 0.2662, stacking 0.3823, threshold 0.6559, top_k 0.0666 | – | – |
| 9 | – | – | 0.0193 | 0.0584 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
