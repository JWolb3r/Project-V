# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33648 | 0.49529 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 4 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36436 | 0.51480 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35953 | 0.52988 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36436 | 0.51480 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36436 | 0.51480 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35953 | 0.52988 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31173 | 0.54535 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33931 | 0.54244 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35953 | 0.52988 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35953 | 0.52988 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34573 | 0.54210 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32117 | 0.55525 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33931 | 0.54244 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35497 | 0.53323 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34831 | 0.53768 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31606 | 0.54698 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34453 | 0.54624 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34725 | 0.54614 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32503 | 0.55099 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34453 | 0.54624 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35179 | 0.52310 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34747 | 0.52969 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35532 | 0.51434 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35532 | 0.51434 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34747 | 0.52969 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30950 | 0.54785 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33280 | 0.54084 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34747 | 0.52969 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34747 | 0.52969 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33781 | 0.54148 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31082 | 0.55269 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33280 | 0.54084 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34747 | 0.52969 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.03463 | -0.04417 |
| 3 | – | 2 | paired | -0.01605 | -0.01796 |
| 4 | – | 6 | paired | -0.00308 | -0.02010 |
| 5 | backward_elimination | 6 | paired | -0.00791 | -0.00502 |
| 5 | best_party | 6 | paired | -0.00308 | -0.02010 |
| 5 | cost_aware | 6 | paired | -0.00308 | -0.02010 |
| 5 | diversity_selection | 6 | paired | -0.00791 | -0.00502 |
| 5 | dynamic_selection | 6 | paired | -0.05572 | +0.01044 |
| 5 | equal_weights | 6 | paired | -0.02813 | +0.00754 |
| 5 | exhaustive_selection | 6 | paired | -0.00791 | -0.00502 |
| 5 | forward_selection | 6 | paired | -0.00791 | -0.00502 |
| 5 | learned_weights | 6 | paired | -0.02171 | +0.00719 |
| 5 | stacking | 6 | paired | -0.04628 | +0.02035 |
| 5 | threshold | 6 | paired | -0.02813 | +0.00754 |
| 5 | top_k | 6 | paired | -0.01247 | -0.00167 |
| 7 | backward_elimination | 2 | paired | -0.01605 | -0.01796 |
| 7 | best_party | 2 | paired | -0.01605 | -0.01796 |
| 7 | cost_aware | 2 | paired | -0.01605 | -0.01796 |
| 7 | diversity_selection | 2 | paired | -0.01954 | -0.00338 |
| 7 | dynamic_selection | 2 | paired | -0.05179 | +0.00592 |
| 7 | equal_weights | 2 | paired | -0.02331 | +0.00519 |
| 7 | exhaustive_selection | 2 | paired | -0.01605 | -0.01796 |
| 7 | forward_selection | 2 | paired | -0.01605 | -0.01796 |
| 7 | learned_weights | 2 | paired | -0.02059 | +0.00509 |
| 7 | stacking | 2 | paired | -0.04282 | +0.00993 |
| 7 | threshold | 2 | paired | -0.02331 | +0.00519 |
| 7 | top_k | 2 | paired | -0.01605 | -0.01796 |
| 9 | backward_elimination | 8 | paired | -0.02364 | -0.00977 |
| 9 | best_party | 8 | paired | -0.01579 | -0.02512 |
| 9 | cost_aware | 8 | paired | -0.01579 | -0.02512 |
| 9 | diversity_selection | 8 | paired | -0.02364 | -0.00977 |
| 9 | dynamic_selection | 8 | paired | -0.06162 | +0.00839 |
| 9 | equal_weights | 8 | paired | -0.03832 | +0.00138 |
| 9 | exhaustive_selection | 8 | paired | -0.02364 | -0.00977 |
| 9 | forward_selection | 8 | paired | -0.02364 | -0.00977 |
| 9 | learned_weights | 8 | paired | -0.03330 | +0.00202 |
| 9 | stacking | 8 | paired | -0.06030 | +0.01323 |
| 9 | threshold | 8 | paired | -0.03832 | +0.00138 |
| 9 | top_k | 8 | paired | -0.02364 | -0.00977 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05637 | +0.00825 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04980 | +0.01450 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01587 | -0.01092 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01587 | -0.01092 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02992 | +0.00470 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01587 | -0.01092 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01792 | -0.02741 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01164 | -0.02106 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01164 | -0.02106 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01703 | -0.00606 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01739 | -0.00980 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02520 | +0.00477 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02992 | +0.00470 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1718 | 14.7026 | – | 29507584 | – |
| 2 | – | – | 2.7868 | 57.0187 | – | – | – |
| 3 | – | – | 0.1865 | 14.3940 | – | 29282304 | – |
| 4 | – | – | 0.1737 | 14.8851 | – | 30973952 | – |
| 5 | – | – | 2.1856 | – | backward_elimination 42.3899, best_party 23.2995, cost_aware 23.2573, diversity_selection 36.3076, dynamic_selection 92.2796, equal_weights 105.9155, exhaustive_selection 44.0559, forward_selection 44.1088, learned_weights 118.9460, stacking 100.1480, threshold 108.8652, top_k 67.3275 | 97447936 | – |
| 6 | – | – | 3.2561 | 57.0668 | – | – | – |
| 7 | – | – | 2.1085 | – | backward_elimination 26.2807, best_party 24.1278, cost_aware 22.2215, diversity_selection 43.7066, dynamic_selection 103.9847, equal_weights 104.2751, exhaustive_selection 19.5363, forward_selection 22.2533, learned_weights 109.8781, stacking 106.7868, threshold 102.5098, top_k 17.7831 | 102207488 | – |
| 8 | – | – | 3.2507 | 57.4512 | – | – | – |
| 9 | – | – | 2.1388 | – | backward_elimination 43.2931, best_party 22.8904, cost_aware 21.6288, diversity_selection 37.4256, dynamic_selection 103.0581, equal_weights 126.2723, exhaustive_selection 49.2714, forward_selection 51.1028, learned_weights 94.8705, stacking 107.1248, threshold 114.5255, top_k 43.7953 | 92811264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
