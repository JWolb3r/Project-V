# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81563 | 0.98475 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80816 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98450 |
| 2 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83396 | 0.98494 |
| 3 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84939 | 0.98675 |
| 4 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87454 | 0.98919 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87454 | 0.98919 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80974 | 0.98694 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89512 | 0.99144 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90023 | 0.99169 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90554 | 0.99206 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89428 | 0.99081 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89428 | 0.99081 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79706 | 0.98631 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89032 | 0.99087 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88287 | 0.99044 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.98806 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99019 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.06281 | -0.00481 |
| 1 | best_party | 8 | paired | -0.06281 | -0.00481 |
| 1 | cost_aware | 8 | paired | -0.06281 | -0.00481 |
| 1 | diversity_selection | 8 | paired | -0.06281 | -0.00481 |
| 1 | dynamic_selection | 8 | paired | -0.38559 | -0.01275 |
| 1 | equal_weights | 8 | paired | -0.38559 | -0.01275 |
| 1 | exhaustive_selection | 8 | paired | -0.06281 | -0.00481 |
| 1 | forward_selection | 8 | paired | -0.06281 | -0.00481 |
| 1 | learned_weights | 8 | paired | -0.06403 | -0.00456 |
| 1 | stacking | 8 | paired | -0.07149 | -0.00481 |
| 1 | threshold | 8 | paired | -0.06281 | -0.00481 |
| 1 | top_k | 8 | paired | -0.06281 | -0.00481 |
| 2 | – | 4 | paired | -0.04106 | -0.00419 |
| 3 | – | 7 | paired | -0.03409 | -0.00325 |
| 5 | backward_elimination | 4 | paired | +0.03051 | +0.00294 |
| 5 | best_party | 4 | paired | -0.00049 | +0.00006 |
| 5 | cost_aware | 4 | paired | -0.00049 | +0.00006 |
| 5 | diversity_selection | 4 | paired | +0.03051 | +0.00294 |
| 5 | dynamic_selection | 4 | paired | -0.06529 | -0.00219 |
| 5 | equal_weights | 4 | paired | +0.03051 | +0.00294 |
| 5 | exhaustive_selection | 4 | paired | +0.03051 | +0.00294 |
| 5 | forward_selection | 4 | paired | +0.03051 | +0.00294 |
| 5 | learned_weights | 4 | paired | +0.02009 | +0.00231 |
| 5 | stacking | 4 | paired | +0.02520 | +0.00256 |
| 5 | threshold | 4 | paired | +0.03051 | +0.00294 |
| 5 | top_k | 4 | paired | +0.03051 | +0.00294 |
| 6 | backward_elimination | 7 | paired | -0.00194 | +0.00019 |
| 6 | best_party | 7 | paired | +0.01079 | +0.00081 |
| 6 | cost_aware | 7 | paired | +0.01079 | +0.00081 |
| 6 | diversity_selection | 7 | paired | -0.00194 | +0.00019 |
| 6 | dynamic_selection | 7 | paired | -0.08642 | -0.00369 |
| 6 | equal_weights | 7 | paired | -0.00194 | +0.00019 |
| 6 | exhaustive_selection | 7 | paired | -0.00194 | +0.00019 |
| 6 | forward_selection | 7 | paired | -0.00194 | +0.00019 |
| 6 | learned_weights | 7 | paired | +0.00683 | +0.00087 |
| 6 | stacking | 7 | paired | -0.00062 | +0.00044 |
| 6 | threshold | 7 | paired | -0.01936 | -0.00194 |
| 6 | top_k | 7 | paired | -0.00194 | +0.00019 |
| 9 | – | 8 | paired | -0.38559 | -0.01275 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01722 | -0.00127 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01564 | -0.00060 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01237 | -0.00046 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01750 | -0.00131 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01750 | -0.00131 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11901 | -0.00321 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15358 | -0.00673 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17910 | -0.00621 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 87.1991 | – | backward_elimination 0.3452, best_party 0.1738, cost_aware 0.1418, diversity_selection 0.0849, dynamic_selection 0.2401, equal_weights 0.3028, exhaustive_selection 0.1340, forward_selection 0.1329, learned_weights 0.4740, stacking 0.2566, threshold 0.1608, top_k 0.1236 | 22929408 | – |
| 2 | – | – | 0.0532 | 0.1623 | – | 4489216 | – |
| 3 | – | – | 0.0476 | 0.1538 | – | 4919296 | – |
| 4 | – | – | 45.7644 | 0.2912 | – | – | – |
| 5 | – | – | 250.5459 | – | backward_elimination 0.1884, best_party 0.0608, cost_aware 0.0608, diversity_selection 0.2240, dynamic_selection 0.2003, equal_weights 0.3570, exhaustive_selection 0.3099, forward_selection 0.2971, learned_weights 0.3014, stacking 0.4800, threshold 0.2380, top_k 0.2828 | 22843392 | – |
| 6 | – | – | 262.7247 | – | backward_elimination 0.2271, best_party 0.1524, cost_aware 0.1010, diversity_selection 0.2850, dynamic_selection 0.4514, equal_weights 0.3542, exhaustive_selection 0.4295, forward_selection 0.2096, learned_weights 0.1741, stacking 0.1840, threshold 0.1549, top_k 0.3123 | 22847488 | – |
| 7 | – | – | 129.2202 | 0.4485 | – | – | – |
| 8 | – | – | 133.9516 | 0.4392 | – | – | – |
| 9 | – | – | 0.0658 | 0.2064 | – | 5079040 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
