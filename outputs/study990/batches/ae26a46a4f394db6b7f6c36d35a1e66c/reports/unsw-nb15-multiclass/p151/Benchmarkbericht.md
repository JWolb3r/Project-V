# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24634 | 0.70416 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24747 | 0.70768 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24634 | 0.70416 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24841 | 0.71101 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31009 | 0.73403 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24843 | 0.71105 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.00344 | +0.01008 |
| 4 | – | 1 | paired | -0.28792 | -0.41758 |
| 5 | backward_elimination | 6 | paired | +0.00344 | +0.01008 |
| 5 | best_party | 6 | paired | +0.00344 | +0.01008 |
| 5 | cost_aware | 6 | paired | +0.00344 | +0.01008 |
| 5 | diversity_selection | 6 | paired | +0.00135 | +0.00318 |
| 5 | dynamic_selection | 6 | paired | +0.00248 | +0.00670 |
| 5 | equal_weights | 6 | paired | +0.00135 | +0.00318 |
| 5 | exhaustive_selection | 6 | paired | +0.00344 | +0.01008 |
| 5 | forward_selection | 6 | paired | +0.00344 | +0.01008 |
| 5 | learned_weights | 6 | paired | +0.00342 | +0.01003 |
| 5 | stacking | 6 | paired | +0.06510 | +0.03306 |
| 5 | threshold | 6 | paired | +0.00344 | +0.01008 |
| 5 | top_k | 6 | paired | +0.00344 | +0.01008 |
| 7 | – | 3 | paired | -0.21749 | -0.39688 |
| 8 | backward_elimination | 1 | paired | -0.28792 | -0.41758 |
| 8 | best_party | 1 | paired | -0.28792 | -0.41758 |
| 8 | cost_aware | 1 | paired | -0.28792 | -0.41758 |
| 8 | diversity_selection | 1 | paired | -0.28792 | -0.41758 |
| 8 | dynamic_selection | 1 | paired | -0.28792 | -0.41758 |
| 8 | equal_weights | 1 | paired | -0.28792 | -0.41758 |
| 8 | exhaustive_selection | 1 | paired | -0.28792 | -0.41758 |
| 8 | forward_selection | 1 | paired | -0.28792 | -0.41758 |
| 8 | learned_weights | 1 | paired | -0.28792 | -0.41758 |
| 8 | stacking | 1 | paired | -0.28792 | -0.41758 |
| 8 | threshold | 1 | paired | -0.28792 | -0.41758 |
| 8 | top_k | 1 | paired | -0.28792 | -0.41758 |
| 9 | backward_elimination | 3 | paired | -0.21749 | -0.39688 |
| 9 | best_party | 3 | paired | -0.21749 | -0.39688 |
| 9 | cost_aware | 3 | paired | -0.21749 | -0.39688 |
| 9 | diversity_selection | 3 | paired | -0.21749 | -0.39688 |
| 9 | dynamic_selection | 3 | paired | -0.21749 | -0.39688 |
| 9 | equal_weights | 3 | paired | -0.21749 | -0.39688 |
| 9 | exhaustive_selection | 3 | paired | -0.21749 | -0.39688 |
| 9 | forward_selection | 3 | paired | -0.21749 | -0.39688 |
| 9 | learned_weights | 3 | paired | -0.21749 | -0.39688 |
| 9 | stacking | 3 | paired | -0.21749 | -0.39688 |
| 9 | threshold | 3 | paired | -0.21749 | -0.39688 |
| 9 | top_k | 3 | paired | -0.21749 | -0.39688 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16764 | -0.26925 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16802 | -0.27043 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.14677 | -0.26047 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16802 | -0.27043 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16732 | -0.26813 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16733 | -0.26814 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 178.6404 | 2.4549 | – | – | – |
| 2 | – | – | 0.1145 | 1.6719 | – | 2682880 | – |
| 3 | – | – | 175.8517 | 2.6706 | – | – | – |
| 4 | – | – | 0.1270 | 2.4218 | – | 3551232 | – |
| 5 | – | – | 150.5552 | – | backward_elimination 1.7008, best_party 1.5103, cost_aware 1.8095, diversity_selection 2.9602, dynamic_selection 3.0733, equal_weights 3.0485, exhaustive_selection 1.6826, forward_selection 1.6906, learned_weights 2.8456, stacking 3.0157, threshold 1.8969, top_k 1.4712 | 24756224 | – |
| 6 | – | – | 179.0662 | 2.4778 | – | – | – |
| 7 | – | – | 0.0837 | 1.4903 | – | 3055616 | – |
| 8 | – | – | 12.7680 | – | backward_elimination 1.5272, best_party 1.6549, cost_aware 1.4077, diversity_selection 1.6110, dynamic_selection 3.0228, equal_weights 2.7987, exhaustive_selection 1.4821, forward_selection 1.5178, learned_weights 2.7435, stacking 2.9070, threshold 2.9670, top_k 1.4793 | 25288704 | – |
| 9 | – | – | 13.3370 | – | backward_elimination 1.6516, best_party 1.7862, cost_aware 1.5762, diversity_selection 1.5634, dynamic_selection 2.9892, equal_weights 2.7985, exhaustive_selection 1.4243, forward_selection 1.6201, learned_weights 2.8648, stacking 2.7501, threshold 2.4447, top_k 1.6301 | 24940544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
