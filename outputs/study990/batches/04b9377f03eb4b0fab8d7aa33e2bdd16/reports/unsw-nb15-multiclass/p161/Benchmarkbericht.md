# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.15700 | 0.54242 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24752 | 0.71181 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24752 | 0.71181 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24153 | 0.69486 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24811 | 0.71332 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33832 | 0.73665 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24748 | 0.71147 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23824 | 0.68695 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24701 | 0.70763 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24903 | 0.70312 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31911 | 0.73731 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25028 | 0.70734 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25128 | 0.69061 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 6 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23382 | 0.67106 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.22738 | 0.66321 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.22059 | 0.62970 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.22562 | 0.64298 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26576 | 0.71414 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32506 | 0.74218 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26649 | 0.71432 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.10890 | -0.17384 |
| 3 | backward_elimination | 1 | paired | -0.08885 | -0.02549 |
| 3 | best_party | 1 | paired | -0.08881 | -0.02515 |
| 3 | cost_aware | 1 | paired | -0.08881 | -0.02515 |
| 3 | diversity_selection | 1 | paired | -0.08885 | -0.02549 |
| 3 | dynamic_selection | 1 | paired | -0.09480 | -0.04210 |
| 3 | equal_weights | 1 | paired | -0.08885 | -0.02549 |
| 3 | exhaustive_selection | 1 | paired | -0.08885 | -0.02549 |
| 3 | forward_selection | 1 | paired | -0.08885 | -0.02549 |
| 3 | learned_weights | 1 | paired | -0.08822 | -0.02364 |
| 3 | stacking | 1 | paired | +0.00199 | -0.00031 |
| 3 | threshold | 1 | paired | -0.08885 | -0.02549 |
| 3 | top_k | 1 | paired | -0.08885 | -0.02549 |
| 4 | backward_elimination | 7 | paired | +0.00629 | -0.01037 |
| 4 | best_party | 7 | paired | +0.00629 | -0.01037 |
| 4 | cost_aware | 7 | paired | +0.00629 | -0.01037 |
| 4 | diversity_selection | 7 | paired | +0.00629 | -0.01037 |
| 4 | dynamic_selection | 7 | paired | -0.00675 | -0.01402 |
| 4 | equal_weights | 7 | paired | +0.00202 | +0.00665 |
| 4 | exhaustive_selection | 7 | paired | +0.00629 | -0.01037 |
| 4 | forward_selection | 7 | paired | +0.00629 | -0.01037 |
| 4 | learned_weights | 7 | paired | +0.00404 | +0.00214 |
| 4 | stacking | 7 | paired | +0.07412 | +0.03633 |
| 4 | threshold | 7 | paired | +0.00529 | +0.00636 |
| 4 | top_k | 7 | paired | +0.00629 | -0.01037 |
| 6 | – | 1 | paired | -0.10251 | -0.06590 |
| 8 | – | 7 | paired | -0.01761 | -0.03777 |
| 9 | backward_elimination | 5 | paired | +0.00058 | -0.00194 |
| 9 | best_party | 5 | paired | +0.00058 | -0.00194 |
| 9 | cost_aware | 5 | paired | +0.00058 | -0.00194 |
| 9 | diversity_selection | 5 | paired | +0.00058 | -0.00194 |
| 9 | dynamic_selection | 5 | paired | -0.04532 | -0.08656 |
| 9 | equal_weights | 5 | paired | -0.04029 | -0.07329 |
| 9 | exhaustive_selection | 5 | paired | +0.00058 | -0.00194 |
| 9 | forward_selection | 5 | paired | +0.00058 | -0.00194 |
| 9 | learned_weights | 5 | paired | -0.00015 | -0.00212 |
| 9 | stacking | 5 | paired | +0.05915 | +0.02592 |
| 9 | threshold | 5 | paired | +0.00058 | -0.00194 |
| 9 | top_k | 5 | paired | +0.00058 | -0.00194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02766 | -0.00702 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07634 | -0.09250 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02733 | -0.01260 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04896 | -0.04756 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02731 | -0.01249 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02733 | -0.01260 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04238 | -0.03071 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02733 | -0.01260 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04509 | +0.02065 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02733 | -0.01260 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02811 | -0.00787 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02731 | -0.01249 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02733 | -0.01260 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 186.4552 | 1.9961 | – | – | – |
| 2 | – | – | 0.0402 | 2.0870 | – | 3403776 | – |
| 3 | – | – | 413.7894 | – | backward_elimination 4.9321, best_party 1.6970, cost_aware 2.1560, diversity_selection 4.6356, dynamic_selection 5.1188, equal_weights 5.4429, exhaustive_selection 5.1933, forward_selection 5.8310, learned_weights 4.9998, stacking 6.9569, threshold 4.6938, top_k 6.3608 | 26193920 | – |
| 4 | – | – | 416.8953 | – | backward_elimination 2.1824, best_party 1.7503, cost_aware 1.8652, diversity_selection 1.8458, dynamic_selection 5.0562, equal_weights 5.3280, exhaustive_selection 1.5976, forward_selection 1.5262, learned_weights 4.5774, stacking 4.2050, threshold 2.7651, top_k 1.3262 | 24432640 | – |
| 5 | – | – | 187.7852 | 1.9380 | – | – | – |
| 6 | – | – | 0.0417 | 1.5369 | – | 3461120 | – |
| 7 | – | – | 179.9812 | 3.1525 | – | – | – |
| 8 | – | – | 0.0415 | 1.8013 | – | 2646016 | – |
| 9 | – | – | 402.8906 | – | backward_elimination 2.5311, best_party 1.3575, cost_aware 1.7421, diversity_selection 1.7635, dynamic_selection 5.3220, equal_weights 5.8267, exhaustive_selection 1.5480, forward_selection 2.1381, learned_weights 5.8371, stacking 4.9191, threshold 1.6981, top_k 1.8626 | 24870912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
