# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33837 | 0.68715 |
| 2 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34300 | 0.69845 |
| 2 | forest-cover-type | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33837 | 0.68715 |
| 2 | forest-cover-type | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33837 | 0.68715 |
| 2 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34300 | 0.69845 |
| 2 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36126 | 0.69959 |
| 2 | forest-cover-type | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32278 | 0.68741 |
| 2 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34300 | 0.69845 |
| 2 | forest-cover-type | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34300 | 0.69845 |
| 2 | forest-cover-type | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33939 | 0.69171 |
| 2 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46083 | 0.71961 |
| 2 | forest-cover-type | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34300 | 0.69845 |
| 2 | forest-cover-type | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34300 | 0.69845 |
| 3 | forest-cover-type | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25468 | 0.60436 |
| 4 | forest-cover-type | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24245 | 0.58702 |
| 5 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 5 | forest-cover-type | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 5 | forest-cover-type | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 5 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38640 | 0.71996 |
| 5 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38795 | 0.72209 |
| 5 | forest-cover-type | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33489 | 0.70057 |
| 5 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 5 | forest-cover-type | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 5 | forest-cover-type | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39852 | 0.71828 |
| 5 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.43160 | 0.72774 |
| 5 | forest-cover-type | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 5 | forest-cover-type | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39860 | 0.71811 |
| 6 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 7 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 8 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37864 | 0.72302 |
| 8 | forest-cover-type | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32518 | 0.70082 |
| 8 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39454 | 0.72534 |
| 8 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42969 | 0.73349 |
| 8 | forest-cover-type | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 8 | forest-cover-type | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39527 | 0.72515 |
| 9 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.24472 | +0.19955 |
| 2 | backward_elimination | 9 | paired | +0.24935 | +0.21085 |
| 2 | best_party | 9 | paired | +0.24472 | +0.19955 |
| 2 | cost_aware | 9 | paired | +0.24472 | +0.19955 |
| 2 | diversity_selection | 9 | paired | +0.24935 | +0.21085 |
| 2 | dynamic_selection | 9 | paired | +0.26761 | +0.21198 |
| 2 | equal_weights | 9 | paired | +0.22912 | +0.19981 |
| 2 | exhaustive_selection | 9 | paired | +0.24935 | +0.21085 |
| 2 | forward_selection | 9 | paired | +0.24935 | +0.21085 |
| 2 | learned_weights | 9 | paired | +0.24574 | +0.20411 |
| 2 | stacking | 9 | paired | +0.36718 | +0.23201 |
| 2 | threshold | 9 | paired | +0.24935 | +0.21085 |
| 2 | top_k | 9 | paired | +0.24935 | +0.21085 |
| 3 | – | 6 | paired | -0.09067 | -0.14131 |
| 4 | – | 7 | paired | -0.22273 | -0.21920 |
| 5 | backward_elimination | 7 | paired | -0.06658 | -0.08812 |
| 5 | best_party | 7 | paired | -0.06658 | -0.08812 |
| 5 | cost_aware | 7 | paired | -0.06658 | -0.08812 |
| 5 | diversity_selection | 7 | paired | -0.07878 | -0.08627 |
| 5 | dynamic_selection | 7 | paired | -0.07723 | -0.08414 |
| 5 | equal_weights | 7 | paired | -0.13029 | -0.10566 |
| 5 | exhaustive_selection | 7 | paired | -0.06658 | -0.08812 |
| 5 | forward_selection | 7 | paired | -0.06658 | -0.08812 |
| 5 | learned_weights | 7 | paired | -0.06665 | -0.08795 |
| 5 | stacking | 7 | paired | -0.03358 | -0.07849 |
| 5 | threshold | 7 | paired | -0.06658 | -0.08812 |
| 5 | top_k | 7 | paired | -0.06658 | -0.08812 |
| 8 | backward_elimination | 6 | paired | +0.04991 | -0.02052 |
| 8 | best_party | 6 | paired | +0.04991 | -0.02052 |
| 8 | cost_aware | 6 | paired | +0.04991 | -0.02052 |
| 8 | diversity_selection | 6 | paired | +0.04991 | -0.02052 |
| 8 | dynamic_selection | 6 | paired | +0.03329 | -0.02265 |
| 8 | equal_weights | 6 | paired | -0.02018 | -0.04485 |
| 8 | exhaustive_selection | 6 | paired | +0.04991 | -0.02052 |
| 8 | forward_selection | 6 | paired | +0.04991 | -0.02052 |
| 8 | learned_weights | 6 | paired | +0.04919 | -0.02033 |
| 8 | stacking | 6 | paired | +0.08434 | -0.01218 |
| 8 | threshold | 6 | paired | +0.04991 | -0.02052 |
| 8 | top_k | 6 | paired | +0.04991 | -0.02052 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02289 | -0.05366 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07756 | +0.03407 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07455 | +0.03507 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07756 | +0.03407 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07349 | +0.03469 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07602 | +0.03030 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.13931 | +0.04711 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07756 | +0.03407 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02622 | +0.01643 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07609 | +0.03194 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07756 | +0.03407 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07602 | +0.03030 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07756 | +0.03407 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1561 | 0.7278 | – | 16056320 | – |
| 2 | – | – | 1598.4940 | – | backward_elimination 1.0357, best_party 0.3305, cost_aware 0.3329, diversity_selection 0.6460, dynamic_selection 1.1516, equal_weights 0.9436, exhaustive_selection 0.6897, forward_selection 0.6847, learned_weights 1.0472, stacking 1.2559, threshold 0.7014, top_k 0.7526 | 19415040 | – |
| 3 | – | – | 0.2092 | 0.6512 | – | 16310272 | – |
| 4 | – | – | 0.1550 | 0.7185 | – | 13254656 | – |
| 5 | – | – | 1633.1117 | – | backward_elimination 0.3946, best_party 0.3565, cost_aware 0.3890, diversity_selection 0.6928, dynamic_selection 1.1020, equal_weights 1.1371, exhaustive_selection 0.3586, forward_selection 0.3413, learned_weights 0.9816, stacking 1.0518, threshold 0.3068, top_k 0.3636 | 20467712 | – |
| 6 | – | – | 553.2567 | 0.7979 | – | – | – |
| 7 | – | – | 574.7538 | 0.7751 | – | – | – |
| 8 | – | – | 1596.7536 | – | backward_elimination 0.3646, best_party 0.3377, cost_aware 0.2944, diversity_selection 0.2739, dynamic_selection 0.8710, equal_weights 0.9204, exhaustive_selection 0.3097, forward_selection 0.3123, learned_weights 0.8628, stacking 1.1193, threshold 0.3220, top_k 0.3490 | 18583552 | – |
| 9 | – | – | 20.2984 | 0.8094 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
