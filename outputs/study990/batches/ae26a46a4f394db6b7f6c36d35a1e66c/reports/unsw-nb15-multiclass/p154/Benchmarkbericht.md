# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24369 | 0.69585 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24920 | 0.70818 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26533 | 0.71723 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31077 | 0.73204 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26591 | 0.71739 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 6 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23579 | 0.68025 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24485 | 0.70296 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24868 | 0.70839 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.25953 | 0.70964 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30916 | 0.73216 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26008 | 0.70902 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.01509 | +0.00805 |
| 3 | backward_elimination | 2 | paired | -0.28792 | -0.41758 |
| 3 | best_party | 2 | paired | -0.28792 | -0.41758 |
| 3 | cost_aware | 2 | paired | -0.28792 | -0.41758 |
| 3 | diversity_selection | 2 | paired | -0.28792 | -0.41758 |
| 3 | dynamic_selection | 2 | paired | -0.28792 | -0.41758 |
| 3 | equal_weights | 2 | paired | -0.28792 | -0.41758 |
| 3 | exhaustive_selection | 2 | paired | -0.28792 | -0.41758 |
| 3 | forward_selection | 2 | paired | -0.28792 | -0.41758 |
| 3 | learned_weights | 2 | paired | -0.28792 | -0.41758 |
| 3 | stacking | 2 | paired | -0.28792 | -0.41758 |
| 3 | threshold | 2 | paired | -0.28792 | -0.41758 |
| 3 | top_k | 2 | paired | -0.28792 | -0.41758 |
| 4 | backward_elimination | 5 | paired | +0.00000 | +0.00113 |
| 4 | best_party | 5 | paired | +0.00000 | +0.00113 |
| 4 | cost_aware | 5 | paired | +0.00000 | +0.00113 |
| 4 | diversity_selection | 5 | paired | +0.00000 | +0.00113 |
| 4 | dynamic_selection | 5 | paired | -0.02222 | -0.02041 |
| 4 | equal_weights | 5 | paired | -0.01671 | -0.00808 |
| 4 | exhaustive_selection | 5 | paired | +0.00000 | +0.00113 |
| 4 | forward_selection | 5 | paired | +0.00000 | +0.00113 |
| 4 | learned_weights | 5 | paired | -0.00057 | +0.00097 |
| 4 | stacking | 5 | paired | +0.04486 | +0.01577 |
| 4 | threshold | 5 | paired | +0.00000 | +0.00113 |
| 4 | top_k | 5 | paired | +0.00000 | +0.00113 |
| 6 | – | 2 | paired | -0.28792 | -0.41758 |
| 7 | – | 5 | paired | -0.03012 | -0.03602 |
| 9 | backward_elimination | 8 | paired | +0.01509 | +0.00805 |
| 9 | best_party | 8 | paired | +0.01509 | +0.00805 |
| 9 | cost_aware | 8 | paired | +0.01509 | +0.00805 |
| 9 | diversity_selection | 8 | paired | +0.01509 | +0.00805 |
| 9 | dynamic_selection | 8 | paired | -0.00014 | +0.00198 |
| 9 | equal_weights | 8 | paired | +0.00369 | +0.00741 |
| 9 | exhaustive_selection | 8 | paired | +0.01509 | +0.00805 |
| 9 | forward_selection | 8 | paired | +0.01509 | +0.00805 |
| 9 | learned_weights | 8 | paired | +0.01454 | +0.00866 |
| 9 | stacking | 8 | paired | +0.06417 | +0.03118 |
| 9 | threshold | 8 | paired | +0.01509 | +0.00805 |
| 9 | top_k | 8 | paired | +0.01509 | +0.00805 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10098 | -0.14852 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05963 | -0.12354 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10343 | -0.14534 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09094 | -0.13613 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10031 | -0.13942 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09132 | -0.13598 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0737 | 1.6441 | – | 4124672 | – |
| 2 | – | – | 177.3190 | 1.7129 | – | – | – |
| 3 | – | – | 15.1357 | – | backward_elimination 0.5764, best_party 0.4693, cost_aware 0.4807, diversity_selection 0.4817, dynamic_selection 1.5912, equal_weights 1.5095, exhaustive_selection 0.5205, forward_selection 0.4841, learned_weights 1.6037, stacking 1.7946, threshold 1.5220, top_k 0.4389 | 25272320 | – |
| 4 | – | – | 215.4001 | – | backward_elimination 1.0801, best_party 1.0702, cost_aware 1.0739, diversity_selection 1.1471, dynamic_selection 1.5044, equal_weights 1.4075, exhaustive_selection 1.0135, forward_selection 1.0662, learned_weights 1.4683, stacking 1.5466, threshold 1.1415, top_k 1.1237 | 24838144 | – |
| 5 | – | – | 145.1633 | 1.6232 | – | – | – |
| 6 | – | – | 0.1100 | 0.7673 | – | 4063232 | – |
| 7 | – | – | 0.0338 | 0.6560 | – | 2449408 | – |
| 8 | – | – | 166.9331 | 2.3575 | – | – | – |
| 9 | – | – | 272.7423 | – | backward_elimination 1.0718, best_party 1.0908, cost_aware 1.0518, diversity_selection 1.0961, dynamic_selection 1.6386, equal_weights 1.4382, exhaustive_selection 0.9839, forward_selection 1.0389, learned_weights 1.4867, stacking 1.5432, threshold 1.0099, top_k 1.0240 | 25305088 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
