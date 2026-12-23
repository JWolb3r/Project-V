# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87374 | 0.98894 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87374 | 0.98894 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82559 | 0.98744 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87320 | 0.98887 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82617 | 0.98750 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87107 | 0.98781 |
| 2 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81842 | 0.98444 |
| 3 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 4 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84851 | 0.98869 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85303 | 0.98881 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89571 | 0.99075 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85512 | 0.98894 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85303 | 0.98881 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89542 | 0.99075 |
| 6 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84419 | 0.98700 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84007 | 0.98850 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88755 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87888 | 0.98975 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98869 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88755 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88103 | 0.98987 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00859 | -0.00150 |
| 1 | best_party | 9 | paired | -0.00592 | -0.00038 |
| 1 | cost_aware | 9 | paired | -0.00592 | -0.00038 |
| 1 | diversity_selection | 9 | paired | -0.00859 | -0.00150 |
| 1 | dynamic_selection | 9 | paired | -0.05407 | -0.00188 |
| 1 | equal_weights | 9 | paired | -0.00859 | -0.00150 |
| 1 | exhaustive_selection | 9 | paired | -0.00859 | -0.00150 |
| 1 | forward_selection | 9 | paired | -0.00859 | -0.00150 |
| 1 | learned_weights | 9 | paired | -0.00646 | -0.00044 |
| 1 | stacking | 9 | paired | -0.05349 | -0.00181 |
| 1 | threshold | 9 | paired | -0.00859 | -0.00150 |
| 1 | top_k | 9 | paired | -0.00859 | -0.00150 |
| 2 | – | 9 | paired | -0.06124 | -0.00488 |
| 3 | – | 4 | paired | +0.02040 | +0.00162 |
| 5 | backward_elimination | 4 | paired | +0.02040 | +0.00162 |
| 5 | best_party | 4 | paired | +0.02040 | +0.00162 |
| 5 | cost_aware | 4 | paired | +0.02040 | +0.00162 |
| 5 | diversity_selection | 4 | paired | +0.02040 | +0.00162 |
| 5 | dynamic_selection | 4 | paired | -0.02652 | -0.00044 |
| 5 | equal_weights | 4 | paired | -0.02200 | -0.00031 |
| 5 | exhaustive_selection | 4 | paired | +0.02040 | +0.00162 |
| 5 | forward_selection | 4 | paired | +0.02040 | +0.00162 |
| 5 | learned_weights | 4 | paired | +0.02068 | +0.00162 |
| 5 | stacking | 4 | paired | -0.01990 | -0.00019 |
| 5 | threshold | 4 | paired | -0.02200 | -0.00031 |
| 5 | top_k | 4 | paired | +0.02040 | +0.00162 |
| 6 | – | 8 | paired | -0.03930 | -0.00300 |
| 7 | backward_elimination | 8 | paired | -0.00245 | -0.00013 |
| 7 | best_party | 8 | paired | -0.00245 | -0.00013 |
| 7 | cost_aware | 8 | paired | -0.00245 | -0.00013 |
| 7 | diversity_selection | 8 | paired | -0.00245 | -0.00013 |
| 7 | dynamic_selection | 8 | paired | -0.04341 | -0.00150 |
| 7 | equal_weights | 8 | paired | +0.00407 | +0.00000 |
| 7 | exhaustive_selection | 8 | paired | -0.00245 | -0.00013 |
| 7 | forward_selection | 8 | paired | -0.00245 | -0.00013 |
| 7 | learned_weights | 8 | paired | -0.00460 | -0.00025 |
| 7 | stacking | 8 | paired | -0.03950 | -0.00131 |
| 7 | threshold | 8 | paired | +0.00407 | +0.00000 |
| 7 | top_k | 8 | paired | -0.00245 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00037 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00321 | +0.00031 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00884 | -0.00060 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02671 | -0.00208 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03763 | -0.00110 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04133 | -0.00127 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00037 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00884 | -0.00060 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00312 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 160.3016 | – | backward_elimination 0.2395, best_party 0.0870, cost_aware 0.1629, diversity_selection 0.1781, dynamic_selection 0.2104, equal_weights 0.2722, exhaustive_selection 0.2259, forward_selection 0.2682, learned_weights 0.1959, stacking 0.2045, threshold 0.3645, top_k 0.3618 | 23400448 | – |
| 2 | – | – | 0.1115 | 0.1995 | – | 4104192 | – |
| 3 | – | – | 0.0645 | 0.2808 | – | 3940352 | – |
| 4 | – | – | 41.6231 | 0.4550 | – | – | – |
| 5 | – | – | 204.9796 | – | backward_elimination 0.2359, best_party 0.2120, cost_aware 0.1537, diversity_selection 0.1288, dynamic_selection 0.3947, equal_weights 0.3967, exhaustive_selection 0.1686, forward_selection 0.2906, learned_weights 0.3726, stacking 0.3688, threshold 0.2925, top_k 0.1596 | 23584768 | – |
| 6 | – | – | 0.1642 | 0.3450 | – | 4165632 | – |
| 7 | – | – | 160.2106 | – | backward_elimination 0.1565, best_party 0.0913, cost_aware 0.0857, diversity_selection 0.1719, dynamic_selection 0.4168, equal_weights 0.1930, exhaustive_selection 0.1043, forward_selection 0.0993, learned_weights 0.2408, stacking 0.2323, threshold 0.2460, top_k 0.0855 | 23711744 | – |
| 8 | – | – | 137.1263 | 0.2239 | – | – | – |
| 9 | – | – | 140.0028 | 0.3478 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
