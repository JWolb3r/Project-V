# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96299 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96299 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.01876 | -0.01754 |
| 1 | best_party | 5 | paired | -0.00888 | -0.00877 |
| 1 | cost_aware | 5 | paired | -0.00888 | -0.00877 |
| 1 | diversity_selection | 5 | paired | +0.00026 | +0.00000 |
| 1 | dynamic_selection | 5 | paired | -0.01876 | -0.01754 |
| 1 | equal_weights | 5 | paired | +0.00026 | +0.00000 |
| 1 | exhaustive_selection | 5 | paired | -0.01876 | -0.01754 |
| 1 | forward_selection | 5 | paired | -0.01876 | -0.01754 |
| 1 | learned_weights | 5 | paired | +0.00909 | +0.00877 |
| 1 | stacking | 5 | paired | +0.00026 | +0.00000 |
| 1 | threshold | 5 | paired | +0.00026 | +0.00000 |
| 1 | top_k | 5 | paired | +0.00026 | +0.00000 |
| 2 | – | 3 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 4 | paired | -0.03892 | -0.03509 |
| 6 | best_party | 4 | paired | -0.03892 | -0.03509 |
| 6 | cost_aware | 4 | paired | -0.03892 | -0.03509 |
| 6 | diversity_selection | 4 | paired | -0.03892 | -0.03509 |
| 6 | dynamic_selection | 4 | paired | -0.03892 | -0.03509 |
| 6 | equal_weights | 4 | paired | -0.04894 | -0.04386 |
| 6 | exhaustive_selection | 4 | paired | -0.03892 | -0.03509 |
| 6 | forward_selection | 4 | paired | -0.03892 | -0.03509 |
| 6 | learned_weights | 4 | paired | -0.03892 | -0.03509 |
| 6 | stacking | 4 | paired | -0.03892 | -0.03509 |
| 6 | threshold | 4 | paired | -0.00957 | -0.00877 |
| 6 | top_k | 4 | paired | -0.03892 | -0.03509 |
| 7 | – | 5 | paired | -0.02787 | -0.02632 |
| 8 | – | 4 | paired | -0.59405 | -0.35088 |
| 9 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.01170 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00310 | -0.00292 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01923 | -0.01754 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.01170 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01623 | -0.01462 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01593 | -0.01462 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.01170 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00877 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20731 | -0.12573 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01923 | -0.01754 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01923 | -0.01754 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01593 | -0.01462 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01923 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2732 | – | backward_elimination 0.0079, best_party 0.0042, cost_aware 0.0047, diversity_selection 0.0126, dynamic_selection 0.0111, equal_weights 0.0072, exhaustive_selection 0.0131, forward_selection 0.0052, learned_weights 0.0094, stacking 0.0088, threshold 0.0095, top_k 0.0328 | 20480 | – |
| 2 | – | – | 0.0128 | 0.0037 | – | 16384 | – |
| 3 | – | – | 0.0083 | 0.0028 | – | – | – |
| 4 | – | – | 0.0221 | 0.0024 | – | – | – |
| 5 | – | – | 0.0228 | 0.0036 | – | – | – |
| 6 | – | – | 0.3096 | – | backward_elimination 0.0093, best_party 0.0044, cost_aware 0.0033, diversity_selection 0.0046, dynamic_selection 0.0097, equal_weights 0.0100, exhaustive_selection 0.0071, forward_selection 0.0071, learned_weights 0.0115, stacking 0.0101, threshold 0.0047, top_k 0.0029 | 200704 | – |
| 7 | – | – | 0.0101 | 0.0029 | – | 16384 | – |
| 8 | – | – | 0.0100 | 0.0039 | – | 24576 | – |
| 9 | – | – | 0.0996 | – | backward_elimination 0.0030, best_party 0.0028, cost_aware 0.0031, diversity_selection 0.0066, dynamic_selection 0.0104, equal_weights 0.0098, exhaustive_selection 0.0052, forward_selection 0.0040, learned_weights 0.0088, stacking 0.0079, threshold 0.0065, top_k 0.0030 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
