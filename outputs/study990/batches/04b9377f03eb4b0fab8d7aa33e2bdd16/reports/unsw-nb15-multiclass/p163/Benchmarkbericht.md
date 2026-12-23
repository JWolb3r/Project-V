# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.13051 | 0.49810 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22328 | 0.65771 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.17742 | 0.57966 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26865 | 0.71948 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27349 | 0.71996 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26875 | 0.71952 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24378 | 0.69129 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23374 | 0.66988 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27052 | 0.71664 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31969 | 0.73742 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27072 | 0.71672 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.25074 | 0.71009 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.18488 | 0.57289 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26720 | 0.71987 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26908 | 0.72034 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26730 | 0.71993 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.00139 | +0.00367 |
| 3 | – | 8 | paired | -0.19658 | -0.38160 |
| 4 | – | 1 | paired | -0.20582 | -0.23885 |
| 5 | backward_elimination | 8 | paired | +0.02376 | +0.01854 |
| 5 | best_party | 8 | paired | +0.02376 | +0.01854 |
| 5 | cost_aware | 8 | paired | +0.02376 | +0.01854 |
| 5 | diversity_selection | 8 | paired | +0.02376 | +0.01854 |
| 5 | dynamic_selection | 8 | paired | -0.02170 | -0.04327 |
| 5 | equal_weights | 8 | paired | -0.06757 | -0.12131 |
| 5 | exhaustive_selection | 8 | paired | +0.02376 | +0.01854 |
| 5 | forward_selection | 8 | paired | +0.02376 | +0.01854 |
| 5 | learned_weights | 8 | paired | +0.02366 | +0.01851 |
| 5 | stacking | 8 | paired | +0.02850 | +0.01899 |
| 5 | threshold | 8 | paired | +0.02376 | +0.01854 |
| 5 | top_k | 8 | paired | +0.02376 | +0.01854 |
| 7 | backward_elimination | 1 | paired | -0.06561 | -0.02024 |
| 7 | best_party | 1 | paired | -0.06561 | -0.02024 |
| 7 | cost_aware | 1 | paired | -0.06561 | -0.02024 |
| 7 | diversity_selection | 1 | paired | -0.06561 | -0.02024 |
| 7 | dynamic_selection | 1 | paired | -0.09255 | -0.04567 |
| 7 | equal_weights | 1 | paired | -0.10259 | -0.06708 |
| 7 | exhaustive_selection | 1 | paired | -0.06561 | -0.02024 |
| 7 | forward_selection | 1 | paired | -0.06561 | -0.02024 |
| 7 | learned_weights | 1 | paired | -0.06581 | -0.02031 |
| 7 | stacking | 1 | paired | -0.01665 | +0.00046 |
| 7 | threshold | 1 | paired | -0.06561 | -0.02024 |
| 7 | top_k | 1 | paired | -0.06561 | -0.02024 |
| 9 | backward_elimination | 6 | paired | +0.00139 | +0.00367 |
| 9 | best_party | 6 | paired | +0.00139 | +0.00367 |
| 9 | cost_aware | 6 | paired | +0.00139 | +0.00367 |
| 9 | diversity_selection | 6 | paired | +0.00139 | +0.00367 |
| 9 | dynamic_selection | 6 | paired | -0.01517 | -0.00617 |
| 9 | equal_weights | 6 | paired | -0.08103 | -0.14337 |
| 9 | exhaustive_selection | 6 | paired | +0.00139 | +0.00367 |
| 9 | forward_selection | 6 | paired | +0.00139 | +0.00367 |
| 9 | learned_weights | 6 | paired | +0.00129 | +0.00360 |
| 9 | stacking | 6 | paired | +0.00317 | +0.00408 |
| 9 | threshold | 6 | paired | +0.00139 | +0.00367 |
| 9 | top_k | 6 | paired | +0.00139 | +0.00367 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04314 | -0.03170 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01362 | +0.00060 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08373 | -0.11059 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13367 | -0.20560 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00501 | +0.00784 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01349 | +0.00066 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 197.1781 | 2.7672 | – | – | – |
| 2 | – | – | 0.0858 | 2.7763 | – | 3428352 | – |
| 3 | – | – | 0.0570 | 2.0222 | – | 3510272 | – |
| 4 | – | – | 0.0556 | 1.7728 | – | 5148672 | – |
| 5 | – | – | 316.9761 | – | backward_elimination 1.5515, best_party 2.6977, cost_aware 2.7260, diversity_selection 2.1891, dynamic_selection 4.8066, equal_weights 4.5694, exhaustive_selection 2.2514, forward_selection 1.5089, learned_weights 3.7028, stacking 4.2200, threshold 2.7570, top_k 2.0804 | 24875008 | – |
| 6 | – | – | 192.8958 | 2.6310 | – | – | – |
| 7 | – | – | 344.7038 | – | backward_elimination 2.8728, best_party 1.3435, cost_aware 2.1259, diversity_selection 2.5306, dynamic_selection 4.4842, equal_weights 4.9419, exhaustive_selection 1.9759, forward_selection 1.3893, learned_weights 5.6914, stacking 4.5418, threshold 1.7698, top_k 1.5571 | 25382912 | – |
| 8 | – | – | 188.7420 | 1.9785 | – | – | – |
| 9 | – | – | 337.1192 | – | backward_elimination 1.9839, best_party 2.7965, cost_aware 1.4702, diversity_selection 1.2275, dynamic_selection 5.7492, equal_weights 5.9843, exhaustive_selection 1.9231, forward_selection 1.5526, learned_weights 4.3115, stacking 4.9998, threshold 1.6810, top_k 1.9240 | 25010176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
