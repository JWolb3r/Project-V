# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93599 | 0.93860 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93599 | 0.93860 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93599 | 0.93860 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95392 | 0.95614 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.55689 | +0.31579 |
| 1 | best_party | 4 | paired | +0.54725 | +0.30702 |
| 1 | cost_aware | 4 | paired | +0.54725 | +0.30702 |
| 1 | diversity_selection | 4 | paired | +0.55689 | +0.31579 |
| 1 | dynamic_selection | 4 | paired | +0.56448 | +0.32456 |
| 1 | equal_weights | 4 | paired | +0.55689 | +0.31579 |
| 1 | exhaustive_selection | 4 | paired | +0.55689 | +0.31579 |
| 1 | forward_selection | 4 | paired | +0.55689 | +0.31579 |
| 1 | learned_weights | 4 | paired | +0.54725 | +0.30702 |
| 1 | stacking | 4 | paired | +0.56448 | +0.32456 |
| 1 | threshold | 4 | paired | +0.55689 | +0.31579 |
| 1 | top_k | 4 | paired | +0.55689 | +0.31579 |
| 2 | – | 6 | paired | -0.59405 | -0.35088 |
| 3 | – | 7 | paired | -0.01923 | -0.01754 |
| 5 | backward_elimination | 7 | paired | +0.00026 | +0.00000 |
| 5 | best_party | 7 | paired | -0.03587 | -0.03509 |
| 5 | cost_aware | 7 | paired | -0.03587 | -0.03509 |
| 5 | diversity_selection | 7 | paired | +0.00026 | +0.00000 |
| 5 | dynamic_selection | 7 | paired | +0.00026 | +0.00000 |
| 5 | equal_weights | 7 | paired | +0.00026 | +0.00000 |
| 5 | exhaustive_selection | 7 | paired | +0.00026 | +0.00000 |
| 5 | forward_selection | 7 | paired | +0.00026 | +0.00000 |
| 5 | learned_weights | 7 | paired | -0.03587 | -0.03509 |
| 5 | stacking | 7 | paired | -0.01794 | -0.01754 |
| 5 | threshold | 7 | paired | +0.00026 | +0.00000 |
| 5 | top_k | 7 | paired | +0.00026 | +0.00000 |
| 8 | backward_elimination | 6 | paired | -0.59405 | -0.35088 |
| 8 | best_party | 6 | paired | -0.59405 | -0.35088 |
| 8 | cost_aware | 6 | paired | -0.59405 | -0.35088 |
| 8 | diversity_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | dynamic_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | equal_weights | 6 | paired | -0.59405 | -0.35088 |
| 8 | exhaustive_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | forward_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | learned_weights | 6 | paired | -0.59405 | -0.35088 |
| 8 | stacking | 6 | paired | -0.59405 | -0.35088 |
| 8 | threshold | 6 | paired | -0.59405 | -0.35088 |
| 8 | top_k | 6 | paired | -0.59405 | -0.35088 |
| 9 | – | 4 | paired | +0.54725 | +0.30702 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01584 | -0.01462 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00977 | -0.00877 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02756 | -0.02632 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02201 | -0.02047 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02756 | -0.02632 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01230 | -0.01170 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02756 | -0.02632 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0753 | – | backward_elimination 0.0097, best_party 0.0040, cost_aware 0.0029, diversity_selection 0.0049, dynamic_selection 0.0121, equal_weights 0.0112, exhaustive_selection 0.0096, forward_selection 0.0101, learned_weights 0.0101, stacking 0.0152, threshold 0.0111, top_k 0.0071 | 20480 | – |
| 2 | – | – | 0.0101 | 0.0034 | – | 24576 | – |
| 3 | – | – | 0.0132 | 0.0045 | – | 16384 | – |
| 4 | – | – | 0.0064 | 0.0022 | – | – | – |
| 5 | – | – | 0.1989 | – | backward_elimination 0.0086, best_party 0.0050, cost_aware 0.0044, diversity_selection 0.0082, dynamic_selection 0.0103, equal_weights 0.0105, exhaustive_selection 0.0084, forward_selection 0.0087, learned_weights 0.0077, stacking 0.0061, threshold 0.0056, top_k 0.0054 | 20480 | – |
| 6 | – | – | 0.0225 | 0.0023 | – | – | – |
| 7 | – | – | 0.0249 | 0.0033 | – | – | – |
| 8 | – | – | 0.0591 | – | backward_elimination 0.0066, best_party 0.0032, cost_aware 0.0031, diversity_selection 0.0036, dynamic_selection 0.0107, equal_weights 0.0088, exhaustive_selection 0.0065, forward_selection 0.0051, learned_weights 0.0067, stacking 0.0090, threshold 0.0084, top_k 0.0032 | 204800 | – |
| 9 | – | – | 0.0114 | 0.0042 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
