# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20103 | 0.61360 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.15655 | 0.54186 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26328 | 0.71344 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31265 | 0.73129 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26334 | 0.71348 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20402 | 0.62055 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.15595 | 0.55610 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26562 | 0.71375 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34167 | 0.72764 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26565 | 0.71376 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22455 | 0.64868 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.15520 | 0.54253 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26654 | 0.71574 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33363 | 0.73619 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26663 | 0.71580 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.00257 | -0.00278 |
| 2 | best_party | 6 | paired | -0.00257 | -0.00278 |
| 2 | cost_aware | 6 | paired | -0.00257 | -0.00278 |
| 2 | diversity_selection | 6 | paired | -0.00257 | -0.00278 |
| 2 | dynamic_selection | 6 | paired | -0.06488 | -0.10266 |
| 2 | equal_weights | 6 | paired | -0.10935 | -0.17440 |
| 2 | exhaustive_selection | 6 | paired | -0.00257 | -0.00278 |
| 2 | forward_selection | 6 | paired | -0.00257 | -0.00278 |
| 2 | learned_weights | 6 | paired | -0.00263 | -0.00282 |
| 2 | stacking | 6 | paired | +0.04674 | +0.01503 |
| 2 | threshold | 6 | paired | -0.00257 | -0.00278 |
| 2 | top_k | 6 | paired | -0.00257 | -0.00278 |
| 3 | – | 8 | paired | -0.19658 | -0.38160 |
| 4 | backward_elimination | 8 | paired | +0.02066 | +0.01278 |
| 4 | best_party | 8 | paired | +0.02066 | +0.01278 |
| 4 | cost_aware | 8 | paired | +0.02066 | +0.01278 |
| 4 | diversity_selection | 8 | paired | +0.02066 | +0.01278 |
| 4 | dynamic_selection | 8 | paired | -0.04097 | -0.08043 |
| 4 | equal_weights | 8 | paired | -0.08904 | -0.14487 |
| 4 | exhaustive_selection | 8 | paired | +0.02066 | +0.01278 |
| 4 | forward_selection | 8 | paired | +0.02066 | +0.01278 |
| 4 | learned_weights | 8 | paired | +0.02063 | +0.01277 |
| 4 | stacking | 8 | paired | +0.09668 | +0.02666 |
| 4 | threshold | 8 | paired | +0.02066 | +0.01278 |
| 4 | top_k | 8 | paired | +0.02066 | +0.01278 |
| 5 | – | 1 | paired | -0.28792 | -0.41758 |
| 7 | backward_elimination | 1 | paired | -0.06970 | -0.02116 |
| 7 | best_party | 1 | paired | -0.06970 | -0.02116 |
| 7 | cost_aware | 1 | paired | -0.06970 | -0.02116 |
| 7 | diversity_selection | 1 | paired | -0.06970 | -0.02116 |
| 7 | dynamic_selection | 1 | paired | -0.11178 | -0.08827 |
| 7 | equal_weights | 1 | paired | -0.18113 | -0.19443 |
| 7 | exhaustive_selection | 1 | paired | -0.06970 | -0.02116 |
| 7 | forward_selection | 1 | paired | -0.06970 | -0.02116 |
| 7 | learned_weights | 1 | paired | -0.06979 | -0.02122 |
| 7 | stacking | 1 | paired | -0.00270 | -0.00076 |
| 7 | threshold | 1 | paired | -0.06970 | -0.02116 |
| 7 | top_k | 1 | paired | -0.06970 | -0.02116 |
| 9 | – | 6 | paired | -0.21749 | -0.39688 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07254 | -0.09045 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12651 | -0.17123 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23400 | -0.39869 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01721 | -0.00372 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01726 | -0.00376 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04690 | +0.01364 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 184.5147 | 3.3942 | – | – | – |
| 2 | – | – | 272.8797 | – | backward_elimination 1.2581, best_party 1.1859, cost_aware 1.2370, diversity_selection 1.1856, dynamic_selection 5.3148, equal_weights 5.0143, exhaustive_selection 1.2446, forward_selection 1.1595, learned_weights 5.0679, stacking 5.0655, threshold 1.1611, top_k 1.2176 | 24178688 | – |
| 3 | – | – | 0.0246 | 1.2105 | – | 4395008 | – |
| 4 | – | – | 382.9543 | – | backward_elimination 1.2207, best_party 1.3013, cost_aware 1.1898, diversity_selection 1.0752, dynamic_selection 5.3545, equal_weights 5.4332, exhaustive_selection 1.2966, forward_selection 1.3638, learned_weights 5.2418, stacking 5.4014, threshold 1.1452, top_k 1.2628 | 24293376 | – |
| 5 | – | – | 0.0462 | 1.1457 | – | 3379200 | – |
| 6 | – | – | 147.1541 | 1.6567 | – | – | – |
| 7 | – | – | 268.2474 | – | backward_elimination 1.2035, best_party 1.1824, cost_aware 1.1054, diversity_selection 1.1708, dynamic_selection 5.2465, equal_weights 4.8973, exhaustive_selection 1.1135, forward_selection 1.1668, learned_weights 5.2879, stacking 5.2272, threshold 1.2055, top_k 1.1154 | 25894912 | – |
| 8 | – | – | 198.6646 | 2.3598 | – | – | – |
| 9 | – | – | 0.0632 | 1.3549 | – | 4132864 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
