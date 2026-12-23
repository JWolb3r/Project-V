# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53427 | 0.68811 |
| 2 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27195 | 0.58549 |
| 3 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.04593 | 0.26050 |
| 4 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35704 | 0.60698 |
| 4 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35704 | 0.60698 |
| 4 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36750 | 0.61603 |
| 4 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38118 | 0.62702 |
| 4 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 4 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36834 | 0.61660 |
| 5 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 6 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 7 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55251 | 0.70095 |
| 7 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55317 | 0.72568 |
| 7 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58325 | 0.74152 |
| 7 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65907 | 0.75517 |
| 7 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 7 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58525 | 0.74273 |
| 8 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30933 | 0.61094 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29717 | 0.61708 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30268 | 0.62039 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.45297 | 0.67954 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33663 | 0.58516 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.06873 | +0.00533 |
| 2 | – | 6 | paired | -0.24669 | -0.12298 |
| 3 | – | 8 | paired | -0.00000 | +0.00000 |
| 4 | backward_elimination | 8 | paired | +0.32241 | +0.35609 |
| 4 | best_party | 8 | paired | +0.32241 | +0.35609 |
| 4 | cost_aware | 8 | paired | +0.32241 | +0.35609 |
| 4 | diversity_selection | 8 | paired | +0.31111 | +0.34648 |
| 4 | dynamic_selection | 8 | paired | +0.32241 | +0.35609 |
| 4 | equal_weights | 8 | paired | +0.31111 | +0.34648 |
| 4 | exhaustive_selection | 8 | paired | +0.32241 | +0.35609 |
| 4 | forward_selection | 8 | paired | +0.32241 | +0.35609 |
| 4 | learned_weights | 8 | paired | +0.32158 | +0.35553 |
| 4 | stacking | 8 | paired | +0.33525 | +0.36652 |
| 4 | threshold | 8 | paired | +0.32241 | +0.35609 |
| 4 | top_k | 8 | paired | +0.32241 | +0.35609 |
| 7 | backward_elimination | 5 | paired | +0.11971 | +0.05995 |
| 7 | best_party | 5 | paired | +0.08697 | +0.01818 |
| 7 | cost_aware | 5 | paired | +0.11971 | +0.05995 |
| 7 | diversity_selection | 5 | paired | +0.11971 | +0.05995 |
| 7 | dynamic_selection | 5 | paired | +0.08763 | +0.04291 |
| 7 | equal_weights | 5 | paired | +0.11971 | +0.05995 |
| 7 | exhaustive_selection | 5 | paired | +0.11971 | +0.05995 |
| 7 | forward_selection | 5 | paired | +0.11971 | +0.05995 |
| 7 | learned_weights | 5 | paired | +0.11771 | +0.05874 |
| 7 | stacking | 5 | paired | +0.19352 | +0.07240 |
| 7 | threshold | 5 | paired | +0.11971 | +0.05995 |
| 7 | top_k | 5 | paired | +0.11971 | +0.05995 |
| 9 | backward_elimination | 6 | paired | -0.18200 | -0.12330 |
| 9 | best_party | 6 | paired | -0.18200 | -0.12330 |
| 9 | cost_aware | 6 | paired | -0.18200 | -0.12330 |
| 9 | diversity_selection | 6 | paired | -0.18200 | -0.12330 |
| 9 | dynamic_selection | 6 | paired | -0.20930 | -0.09753 |
| 9 | equal_weights | 6 | paired | -0.22146 | -0.09139 |
| 9 | exhaustive_selection | 6 | paired | -0.18200 | -0.12330 |
| 9 | forward_selection | 6 | paired | -0.18200 | -0.12330 |
| 9 | learned_weights | 6 | paired | -0.21596 | -0.08807 |
| 9 | stacking | 6 | paired | -0.06566 | -0.02893 |
| 9 | threshold | 6 | paired | -0.18200 | -0.12330 |
| 9 | top_k | 6 | paired | -0.18200 | -0.12330 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08294 | +0.09438 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.06979 | +0.10502 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.07444 | +0.10873 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.07579 | +0.08366 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.06691 | +0.10049 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.15437 | +0.13666 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05932 | -0.03922 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.08671 | +0.09758 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0502 | 0.1263 | – | 1433600 | – |
| 2 | – | – | 0.0610 | 0.1673 | – | 1515520 | – |
| 3 | – | – | 0.0551 | 0.2015 | – | 1282048 | – |
| 4 | – | – | 86.6394 | – | backward_elimination 0.0809, best_party 0.0815, cost_aware 0.0790, diversity_selection 0.1144, dynamic_selection 0.1365, equal_weights 0.2253, exhaustive_selection 0.0899, forward_selection 0.0953, learned_weights 0.1308, stacking 0.1848, threshold 0.1477, top_k 0.1049 | 10690560 | – |
| 5 | – | – | 95.0092 | 0.1671 | – | – | – |
| 6 | – | – | 95.7356 | 0.1356 | – | – | – |
| 7 | – | – | 158.1559 | – | backward_elimination 0.1946, best_party 0.0921, cost_aware 0.1839, diversity_selection 0.1861, dynamic_selection 0.1880, equal_weights 0.1785, exhaustive_selection 0.1738, forward_selection 0.1492, learned_weights 0.1311, stacking 0.1324, threshold 0.2184, top_k 0.1832 | 11542528 | – |
| 8 | – | – | 2.4985 | 0.3230 | – | – | – |
| 9 | – | – | 188.3077 | – | backward_elimination 0.0796, best_party 0.1005, cost_aware 0.0967, diversity_selection 0.0691, dynamic_selection 0.1835, equal_weights 0.1681, exhaustive_selection 0.0906, forward_selection 0.0882, learned_weights 0.1859, stacking 0.1944, threshold 0.0728, top_k 0.0827 | 11186176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
