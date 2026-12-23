# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84007 | 0.98850 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88755 | 0.99000 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87888 | 0.98975 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84399 | 0.98869 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88755 | 0.99000 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88103 | 0.98987 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87374 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87374 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82559 | 0.98744 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87320 | 0.98887 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82617 | 0.98750 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87107 | 0.98781 |
| 3 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81842 | 0.98444 |
| 4 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84419 | 0.98700 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84851 | 0.98869 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85303 | 0.98881 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89571 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85512 | 0.98894 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85303 | 0.98881 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89542 | 0.99075 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00245 | -0.00013 |
| 1 | best_party | 7 | paired | -0.00245 | -0.00013 |
| 1 | cost_aware | 7 | paired | -0.00245 | -0.00013 |
| 1 | diversity_selection | 7 | paired | -0.00245 | -0.00013 |
| 1 | dynamic_selection | 7 | paired | -0.04341 | -0.00150 |
| 1 | equal_weights | 7 | paired | +0.00407 | +0.00000 |
| 1 | exhaustive_selection | 7 | paired | -0.00245 | -0.00013 |
| 1 | forward_selection | 7 | paired | -0.00245 | -0.00013 |
| 1 | learned_weights | 7 | paired | -0.00460 | -0.00025 |
| 1 | stacking | 7 | paired | -0.03950 | -0.00131 |
| 1 | threshold | 7 | paired | +0.00407 | +0.00000 |
| 1 | top_k | 7 | paired | -0.00245 | -0.00013 |
| 2 | backward_elimination | 8 | paired | -0.00859 | -0.00150 |
| 2 | best_party | 8 | paired | -0.00592 | -0.00038 |
| 2 | cost_aware | 8 | paired | -0.00592 | -0.00038 |
| 2 | diversity_selection | 8 | paired | -0.00859 | -0.00150 |
| 2 | dynamic_selection | 8 | paired | -0.05407 | -0.00188 |
| 2 | equal_weights | 8 | paired | -0.00859 | -0.00150 |
| 2 | exhaustive_selection | 8 | paired | -0.00859 | -0.00150 |
| 2 | forward_selection | 8 | paired | -0.00859 | -0.00150 |
| 2 | learned_weights | 8 | paired | -0.00646 | -0.00044 |
| 2 | stacking | 8 | paired | -0.05349 | -0.00181 |
| 2 | threshold | 8 | paired | -0.00859 | -0.00150 |
| 2 | top_k | 8 | paired | -0.00859 | -0.00150 |
| 3 | – | 8 | paired | -0.06124 | -0.00488 |
| 4 | – | 7 | paired | -0.03930 | -0.00300 |
| 6 | backward_elimination | 5 | paired | +0.02040 | +0.00162 |
| 6 | best_party | 5 | paired | +0.02040 | +0.00162 |
| 6 | cost_aware | 5 | paired | +0.02040 | +0.00162 |
| 6 | diversity_selection | 5 | paired | +0.02040 | +0.00162 |
| 6 | dynamic_selection | 5 | paired | -0.02652 | -0.00044 |
| 6 | equal_weights | 5 | paired | -0.02200 | -0.00031 |
| 6 | exhaustive_selection | 5 | paired | +0.02040 | +0.00162 |
| 6 | forward_selection | 5 | paired | +0.02040 | +0.00162 |
| 6 | learned_weights | 5 | paired | +0.02068 | +0.00162 |
| 6 | stacking | 5 | paired | -0.01990 | -0.00019 |
| 6 | threshold | 5 | paired | -0.02200 | -0.00031 |
| 6 | top_k | 5 | paired | +0.02040 | +0.00162 |
| 9 | – | 5 | paired | +0.02040 | +0.00162 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02671 | -0.00208 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00884 | -0.00060 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03763 | -0.00110 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00321 | +0.00031 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00401 | +0.00037 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00884 | -0.00060 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04133 | -0.00127 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00401 | +0.00037 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 170.9862 | – | backward_elimination 0.1036, best_party 0.1386, cost_aware 0.1178, diversity_selection 0.1191, dynamic_selection 0.2481, equal_weights 0.3616, exhaustive_selection 0.1403, forward_selection 0.1352, learned_weights 0.2923, stacking 0.2758, threshold 0.3702, top_k 0.1323 | 23715840 | – |
| 2 | – | – | 160.2847 | – | backward_elimination 0.2458, best_party 0.1149, cost_aware 0.1859, diversity_selection 0.3116, dynamic_selection 0.3820, equal_weights 0.2931, exhaustive_selection 0.1920, forward_selection 0.5187, learned_weights 0.1914, stacking 0.2823, threshold 0.2060, top_k 0.3779 | 23654400 | – |
| 3 | – | – | 0.1372 | 0.2732 | – | 4833280 | – |
| 4 | – | – | 0.1422 | 0.2334 | – | 3981312 | – |
| 5 | – | – | 44.5606 | 0.4437 | – | – | – |
| 6 | – | – | 199.6747 | – | backward_elimination 0.2265, best_party 0.1337, cost_aware 0.1554, diversity_selection 0.0956, dynamic_selection 0.2091, equal_weights 0.4196, exhaustive_selection 0.1599, forward_selection 0.1062, learned_weights 0.1989, stacking 0.2176, threshold 0.3987, top_k 0.1434 | 23482368 | – |
| 7 | – | – | 135.1105 | 0.2800 | – | – | – |
| 8 | – | – | 140.6438 | 0.5254 | – | – | – |
| 9 | – | – | 0.1741 | 0.2521 | – | 5025792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
