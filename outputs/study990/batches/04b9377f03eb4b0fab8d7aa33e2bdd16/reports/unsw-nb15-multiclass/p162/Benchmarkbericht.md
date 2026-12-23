# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24196 | 0.69539 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23773 | 0.68249 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23919 | 0.68736 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14864 | 0.51837 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27402 | 0.70301 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24215 | 0.69527 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23298 | 0.67003 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23792 | 0.68380 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30471 | 0.72411 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33928 | 0.72126 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30857 | 0.72476 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28793 | 0.71461 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29095 | 0.72356 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31180 | 0.72868 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32305 | 0.73880 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31108 | 0.72677 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23209 | 0.66811 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.02395 | -0.02087 |
| 3 | backward_elimination | 1 | paired | -0.09418 | -0.04169 |
| 3 | best_party | 1 | paired | -0.09418 | -0.04169 |
| 3 | cost_aware | 1 | paired | -0.09418 | -0.04169 |
| 3 | diversity_selection | 1 | paired | -0.09860 | -0.05447 |
| 3 | dynamic_selection | 1 | paired | -0.09714 | -0.04959 |
| 3 | equal_weights | 1 | paired | -0.18769 | -0.21859 |
| 3 | exhaustive_selection | 1 | paired | -0.09418 | -0.04169 |
| 3 | forward_selection | 1 | paired | -0.09418 | -0.04169 |
| 3 | learned_weights | 1 | paired | -0.09418 | -0.04169 |
| 3 | stacking | 1 | paired | -0.06231 | -0.03395 |
| 3 | threshold | 1 | paired | -0.09418 | -0.04169 |
| 3 | top_k | 1 | paired | -0.09418 | -0.04169 |
| 4 | – | 1 | paired | -0.28792 | -0.41758 |
| 5 | backward_elimination | 7 | paired | +0.06358 | +0.02379 |
| 5 | best_party | 7 | paired | +0.06358 | +0.02379 |
| 5 | cost_aware | 7 | paired | +0.06358 | +0.02379 |
| 5 | diversity_selection | 7 | paired | +0.06358 | +0.02379 |
| 5 | dynamic_selection | 7 | paired | -0.01201 | -0.03095 |
| 5 | equal_weights | 7 | paired | -0.00707 | -0.01718 |
| 5 | exhaustive_selection | 7 | paired | +0.06358 | +0.02379 |
| 5 | forward_selection | 7 | paired | +0.06358 | +0.02379 |
| 5 | learned_weights | 7 | paired | +0.05972 | +0.02313 |
| 5 | stacking | 7 | paired | +0.09429 | +0.02028 |
| 5 | threshold | 7 | paired | +0.06358 | +0.02379 |
| 5 | top_k | 7 | paired | +0.06358 | +0.02379 |
| 8 | backward_elimination | 6 | paired | +0.04517 | +0.01051 |
| 8 | best_party | 6 | paired | +0.04517 | +0.01051 |
| 8 | cost_aware | 6 | paired | +0.04517 | +0.01051 |
| 8 | diversity_selection | 6 | paired | +0.04517 | +0.01051 |
| 8 | dynamic_selection | 6 | paired | +0.02202 | -0.00165 |
| 8 | equal_weights | 6 | paired | +0.02505 | +0.00729 |
| 8 | exhaustive_selection | 6 | paired | +0.04517 | +0.01051 |
| 8 | forward_selection | 6 | paired | +0.04517 | +0.01051 |
| 8 | learned_weights | 6 | paired | +0.04590 | +0.01242 |
| 8 | stacking | 6 | paired | +0.05714 | +0.02254 |
| 8 | threshold | 6 | paired | +0.04517 | +0.01051 |
| 8 | top_k | 6 | paired | +0.04517 | +0.01051 |
| 9 | – | 7 | paired | -0.01290 | -0.03287 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02970 | +0.00296 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02905 | -0.02740 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00381 | -0.00205 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00338 | -0.00673 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05657 | -0.07616 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10825 | -0.15711 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00486 | -0.00247 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 200.6837 | 2.2955 | – | – | – |
| 2 | – | – | 0.0733 | 1.0038 | – | 3080192 | – |
| 3 | – | – | 185.5122 | – | backward_elimination 2.1186, best_party 2.2575, cost_aware 1.3475, diversity_selection 3.1341, dynamic_selection 3.5049, equal_weights 3.0059, exhaustive_selection 1.8342, forward_selection 1.5652, learned_weights 2.9938, stacking 3.4557, threshold 1.1668, top_k 1.4636 | 26853376 | – |
| 4 | – | – | 0.0748 | 0.7968 | – | 3375104 | – |
| 5 | – | – | 443.2259 | – | backward_elimination 1.0266, best_party 0.8812, cost_aware 0.8512, diversity_selection 1.0648, dynamic_selection 3.1154, equal_weights 3.0822, exhaustive_selection 0.8669, forward_selection 0.9724, learned_weights 3.6500, stacking 3.3946, threshold 0.7495, top_k 0.7659 | 23699456 | – |
| 6 | – | – | 188.3527 | 2.1756 | – | – | – |
| 7 | – | – | 185.1716 | 2.1962 | – | – | – |
| 8 | – | – | 436.0852 | – | backward_elimination 0.6867, best_party 0.4872, cost_aware 0.8714, diversity_selection 0.7551, dynamic_selection 3.1697, equal_weights 3.4087, exhaustive_selection 1.1575, forward_selection 0.9770, learned_weights 3.2780, stacking 3.1707, threshold 0.4781, top_k 0.9432 | 24698880 | – |
| 9 | – | – | 0.0703 | 0.9687 | – | 3452928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
