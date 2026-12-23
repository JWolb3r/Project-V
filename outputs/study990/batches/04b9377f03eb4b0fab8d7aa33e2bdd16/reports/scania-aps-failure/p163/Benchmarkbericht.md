# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81563 | 0.98475 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80816 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81685 | 0.98450 |
| 2 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 3 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84939 | 0.98675 |
| 4 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87454 | 0.98919 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87454 | 0.98919 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80974 | 0.98694 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89512 | 0.99144 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90023 | 0.99169 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90554 | 0.99206 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89428 | 0.99081 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89428 | 0.99081 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79706 | 0.98631 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88154 | 0.99019 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89032 | 0.99087 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88287 | 0.99044 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86412 | 0.98806 |
| 6 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88154 | 0.99019 |
| 7 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83396 | 0.98494 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.06281 | -0.00481 |
| 1 | best_party | 9 | paired | -0.06281 | -0.00481 |
| 1 | cost_aware | 9 | paired | -0.06281 | -0.00481 |
| 1 | diversity_selection | 9 | paired | -0.06281 | -0.00481 |
| 1 | dynamic_selection | 9 | paired | -0.38559 | -0.01275 |
| 1 | equal_weights | 9 | paired | -0.38559 | -0.01275 |
| 1 | exhaustive_selection | 9 | paired | -0.06281 | -0.00481 |
| 1 | forward_selection | 9 | paired | -0.06281 | -0.00481 |
| 1 | learned_weights | 9 | paired | -0.06403 | -0.00456 |
| 1 | stacking | 9 | paired | -0.07149 | -0.00481 |
| 1 | threshold | 9 | paired | -0.06281 | -0.00481 |
| 1 | top_k | 9 | paired | -0.06281 | -0.00481 |
| 3 | – | 8 | paired | -0.03409 | -0.00325 |
| 4 | – | 9 | paired | -0.38559 | -0.01275 |
| 5 | backward_elimination | 2 | paired | +0.03051 | +0.00294 |
| 5 | best_party | 2 | paired | -0.00049 | +0.00006 |
| 5 | cost_aware | 2 | paired | -0.00049 | +0.00006 |
| 5 | diversity_selection | 2 | paired | +0.03051 | +0.00294 |
| 5 | dynamic_selection | 2 | paired | -0.06529 | -0.00219 |
| 5 | equal_weights | 2 | paired | +0.03051 | +0.00294 |
| 5 | exhaustive_selection | 2 | paired | +0.03051 | +0.00294 |
| 5 | forward_selection | 2 | paired | +0.03051 | +0.00294 |
| 5 | learned_weights | 2 | paired | +0.02009 | +0.00231 |
| 5 | stacking | 2 | paired | +0.02520 | +0.00256 |
| 5 | threshold | 2 | paired | +0.03051 | +0.00294 |
| 5 | top_k | 2 | paired | +0.03051 | +0.00294 |
| 6 | backward_elimination | 8 | paired | -0.00194 | +0.00019 |
| 6 | best_party | 8 | paired | +0.01079 | +0.00081 |
| 6 | cost_aware | 8 | paired | +0.01079 | +0.00081 |
| 6 | diversity_selection | 8 | paired | -0.00194 | +0.00019 |
| 6 | dynamic_selection | 8 | paired | -0.08642 | -0.00369 |
| 6 | equal_weights | 8 | paired | -0.00194 | +0.00019 |
| 6 | exhaustive_selection | 8 | paired | -0.00194 | +0.00019 |
| 6 | forward_selection | 8 | paired | -0.00194 | +0.00019 |
| 6 | learned_weights | 8 | paired | +0.00683 | +0.00087 |
| 6 | stacking | 8 | paired | -0.00062 | +0.00044 |
| 6 | threshold | 8 | paired | -0.01936 | -0.00194 |
| 6 | top_k | 8 | paired | -0.00194 | +0.00019 |
| 7 | – | 2 | paired | -0.04106 | -0.00419 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11901 | -0.00321 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01564 | -0.00060 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15358 | -0.00673 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01750 | -0.00131 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01722 | -0.00127 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01750 | -0.00131 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | -0.00056 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01237 | -0.00046 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17910 | -0.00621 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 90.0803 | – | backward_elimination 0.1925, best_party 0.0970, cost_aware 0.1022, diversity_selection 0.1427, dynamic_selection 0.4349, equal_weights 0.2502, exhaustive_selection 0.1192, forward_selection 0.1719, learned_weights 0.4105, stacking 0.3247, threshold 0.1140, top_k 0.1610 | 23248896 | – |
| 2 | – | – | 43.9836 | 0.4108 | – | – | – |
| 3 | – | – | 0.0482 | 0.1750 | – | 4898816 | – |
| 4 | – | – | 0.0651 | 0.1643 | – | 4374528 | – |
| 5 | – | – | 252.2783 | – | backward_elimination 0.4317, best_party 0.0634, cost_aware 0.0604, diversity_selection 0.4369, dynamic_selection 0.4728, equal_weights 0.4311, exhaustive_selection 0.4932, forward_selection 0.5248, learned_weights 0.4939, stacking 0.4847, threshold 0.4908, top_k 0.2424 | 23212032 | – |
| 6 | – | – | 258.0421 | – | backward_elimination 0.5077, best_party 0.0568, cost_aware 0.0555, diversity_selection 0.4410, dynamic_selection 0.1912, equal_weights 0.3178, exhaustive_selection 0.4339, forward_selection 0.3295, learned_weights 0.4493, stacking 0.5891, threshold 0.3225, top_k 0.2679 | 23924736 | – |
| 7 | – | – | 0.0673 | 0.1654 | – | 5009408 | – |
| 8 | – | – | 136.4355 | 0.5285 | – | – | – |
| 9 | – | – | 127.7753 | 0.3870 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
