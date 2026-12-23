# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 4 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86719 | 0.98987 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86719 | 0.98987 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86719 | 0.98987 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88645 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86568 | 0.98994 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87870 | 0.99056 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88645 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88645 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88714 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89939 | 0.99175 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87870 | 0.99056 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88645 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83631 | 0.98787 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86366 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87230 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89573 | 0.99150 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87230 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85090 | 0.98894 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87671 | 0.99044 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85780 | 0.98913 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85780 | 0.98913 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87671 | 0.99044 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86696 | 0.98994 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87770 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87370 | 0.99025 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87671 | 0.99044 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87968 | 0.99062 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90362 | 0.99206 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87770 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87671 | 0.99044 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 4 | paired | -0.00972 | -0.00062 |
| 5 | backward_elimination | 1 | paired | -0.01906 | -0.00113 |
| 5 | best_party | 1 | paired | -0.01906 | -0.00113 |
| 5 | cost_aware | 1 | paired | -0.01906 | -0.00113 |
| 5 | diversity_selection | 1 | paired | +0.00020 | +0.00013 |
| 5 | dynamic_selection | 1 | paired | -0.02056 | -0.00106 |
| 5 | equal_weights | 1 | paired | -0.00755 | -0.00044 |
| 5 | exhaustive_selection | 1 | paired | +0.00020 | +0.00013 |
| 5 | forward_selection | 1 | paired | +0.00020 | +0.00013 |
| 5 | learned_weights | 1 | paired | +0.00090 | +0.00013 |
| 5 | stacking | 1 | paired | +0.01314 | +0.00075 |
| 5 | threshold | 1 | paired | -0.00755 | -0.00044 |
| 5 | top_k | 1 | paired | +0.00020 | +0.00013 |
| 6 | – | 2 | paired | -0.05338 | -0.00344 |
| 7 | backward_elimination | 4 | paired | -0.00972 | -0.00062 |
| 7 | best_party | 4 | paired | -0.00972 | -0.00062 |
| 7 | cost_aware | 4 | paired | -0.00972 | -0.00062 |
| 7 | diversity_selection | 4 | paired | -0.00972 | -0.00062 |
| 7 | dynamic_selection | 4 | paired | -0.02575 | -0.00156 |
| 7 | equal_weights | 4 | paired | -0.01711 | -0.00106 |
| 7 | exhaustive_selection | 4 | paired | -0.00972 | -0.00062 |
| 7 | forward_selection | 4 | paired | -0.00972 | -0.00062 |
| 7 | learned_weights | 4 | paired | -0.00972 | -0.00062 |
| 7 | stacking | 4 | paired | +0.00632 | +0.00025 |
| 7 | threshold | 4 | paired | -0.01711 | -0.00106 |
| 7 | top_k | 4 | paired | -0.00972 | -0.00062 |
| 8 | – | 1 | paired | -0.03535 | -0.00206 |
| 9 | backward_elimination | 2 | paired | -0.01299 | -0.00088 |
| 9 | best_party | 2 | paired | -0.03189 | -0.00219 |
| 9 | cost_aware | 2 | paired | -0.03189 | -0.00219 |
| 9 | diversity_selection | 2 | paired | -0.01299 | -0.00088 |
| 9 | dynamic_selection | 2 | paired | -0.02273 | -0.00138 |
| 9 | equal_weights | 2 | paired | -0.01199 | -0.00081 |
| 9 | exhaustive_selection | 2 | paired | -0.01599 | -0.00106 |
| 9 | forward_selection | 2 | paired | -0.01299 | -0.00088 |
| 9 | learned_weights | 2 | paired | -0.01001 | -0.00069 |
| 9 | stacking | 2 | paired | +0.01392 | +0.00075 |
| 9 | threshold | 2 | paired | -0.01199 | -0.00081 |
| 9 | top_k | 2 | paired | -0.01299 | -0.00088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00850 | -0.00052 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01113 | +0.00058 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00628 | -0.00040 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01222 | -0.00077 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02022 | -0.00131 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02301 | -0.00133 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01222 | -0.00077 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02022 | -0.00131 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01392 | -0.00088 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00750 | -0.00046 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00750 | -0.00046 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03282 | -0.00204 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00750 | -0.00046 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.7128 | 0.0805 | – | – | – |
| 2 | – | – | 20.2577 | 0.0797 | – | – | – |
| 3 | – | – | 0.0197 | 0.0542 | – | – | – |
| 4 | – | – | 21.6120 | 0.0871 | – | – | – |
| 5 | – | – | 43.1362 | – | backward_elimination 0.0510, best_party 0.0495, cost_aware 0.0470, diversity_selection 0.0878, dynamic_selection 0.2280, equal_weights 0.2281, exhaustive_selection 0.0966, forward_selection 0.0913, learned_weights 0.2315, stacking 0.2654, threshold 0.2734, top_k 0.1013 | – | – |
| 6 | – | – | 0.0193 | 0.0561 | – | – | – |
| 7 | – | – | 42.7567 | – | backward_elimination 0.0485, best_party 0.0502, cost_aware 0.0481, diversity_selection 0.0480, dynamic_selection 0.2484, equal_weights 0.2479, exhaustive_selection 0.0484, forward_selection 0.0517, learned_weights 0.2800, stacking 0.2949, threshold 0.2804, top_k 0.0478 | – | – |
| 8 | – | – | 0.0203 | 0.0573 | – | – | – |
| 9 | – | – | 39.1823 | – | backward_elimination 0.2164, best_party 0.0508, cost_aware 0.0494, diversity_selection 0.2048, dynamic_selection 0.2514, equal_weights 0.2568, exhaustive_selection 0.1000, forward_selection 0.1978, learned_weights 0.2771, stacking 0.3820, threshold 0.6542, top_k 0.2364 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
