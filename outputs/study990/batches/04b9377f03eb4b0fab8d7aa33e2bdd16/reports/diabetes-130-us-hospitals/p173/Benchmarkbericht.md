# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23469 | 0.54326 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23611 | 0.54370 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36264 | 0.57574 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36938 | 0.57529 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36712 | 0.57554 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23721 | 0.54357 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24780 | 0.54604 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35544 | 0.56909 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36278 | 0.56914 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36893 | 0.56087 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23668 | 0.54022 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23449 | 0.53978 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29837 | 0.54923 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32456 | 0.54825 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31222 | 0.54717 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.15210 | -0.03746 |
| 3 | backward_elimination | 9 | paired | -0.01966 | -0.00518 |
| 3 | best_party | 9 | paired | -0.01966 | -0.00518 |
| 3 | cost_aware | 9 | paired | -0.01966 | -0.00518 |
| 3 | diversity_selection | 9 | paired | -0.01966 | -0.00518 |
| 3 | dynamic_selection | 9 | paired | -0.15209 | -0.03746 |
| 3 | equal_weights | 9 | paired | -0.15067 | -0.03702 |
| 3 | exhaustive_selection | 9 | paired | -0.01966 | -0.00518 |
| 3 | forward_selection | 9 | paired | -0.01966 | -0.00518 |
| 3 | learned_weights | 9 | paired | -0.02414 | -0.00498 |
| 3 | stacking | 9 | paired | -0.01740 | -0.00543 |
| 3 | threshold | 9 | paired | -0.01966 | -0.00518 |
| 3 | top_k | 9 | paired | -0.01966 | -0.00518 |
| 4 | – | 1 | paired | +0.00000 | +0.00000 |
| 6 | – | 5 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 1 | paired | +0.13445 | +0.01833 |
| 7 | best_party | 1 | paired | +0.13445 | +0.01833 |
| 7 | cost_aware | 1 | paired | +0.13445 | +0.01833 |
| 7 | diversity_selection | 1 | paired | +0.13445 | +0.01833 |
| 7 | dynamic_selection | 1 | paired | +0.00273 | +0.00103 |
| 7 | equal_weights | 1 | paired | +0.01332 | +0.00350 |
| 7 | exhaustive_selection | 1 | paired | +0.13445 | +0.01833 |
| 7 | forward_selection | 1 | paired | +0.13445 | +0.01833 |
| 7 | learned_weights | 1 | paired | +0.12096 | +0.02655 |
| 7 | stacking | 1 | paired | +0.12830 | +0.02660 |
| 7 | threshold | 1 | paired | +0.13445 | +0.01833 |
| 7 | top_k | 1 | paired | +0.13445 | +0.01833 |
| 8 | backward_elimination | 5 | paired | +0.07861 | +0.00773 |
| 8 | best_party | 5 | paired | +0.07861 | +0.00773 |
| 8 | cost_aware | 5 | paired | +0.07861 | +0.00773 |
| 8 | diversity_selection | 5 | paired | +0.07861 | +0.00773 |
| 8 | dynamic_selection | 5 | paired | +0.00307 | +0.00078 |
| 8 | equal_weights | 5 | paired | +0.00088 | +0.00034 |
| 8 | exhaustive_selection | 5 | paired | +0.07861 | +0.00773 |
| 8 | forward_selection | 5 | paired | +0.07861 | +0.00773 |
| 8 | learned_weights | 5 | paired | +0.06476 | +0.00979 |
| 8 | stacking | 5 | paired | +0.09095 | +0.00881 |
| 8 | threshold | 5 | paired | +0.07861 | +0.00773 |
| 8 | top_k | 5 | paired | +0.07861 | +0.00773 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04549 | -0.01106 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06728 | +0.00999 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04876 | -0.01188 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05070 | -0.01249 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05386 | +0.01045 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06446 | +0.00696 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3917 | 0.7305 | – | – | – |
| 2 | – | – | 0.0465 | 0.3334 | – | 28082176 | – |
| 3 | – | – | 249.5992 | – | backward_elimination 0.2704, best_party 0.3180, cost_aware 0.3016, diversity_selection 0.3174, dynamic_selection 1.4308, equal_weights 1.2824, exhaustive_selection 0.2600, forward_selection 0.2974, learned_weights 1.2440, stacking 1.5155, threshold 0.2548, top_k 0.2658 | 94986240 | – |
| 4 | – | – | 0.0439 | 0.4138 | – | 30035968 | – |
| 5 | – | – | 6.3267 | 0.5743 | – | – | – |
| 6 | – | – | 0.0631 | 0.4021 | – | 30199808 | – |
| 7 | – | – | 343.7332 | – | backward_elimination 0.2711, best_party 0.2512, cost_aware 0.3247, diversity_selection 0.2284, dynamic_selection 1.2835, equal_weights 1.3817, exhaustive_selection 0.2292, forward_selection 0.2122, learned_weights 1.3331, stacking 1.3934, threshold 0.2344, top_k 0.2478 | 98070528 | – |
| 8 | – | – | 325.3746 | – | backward_elimination 0.2746, best_party 0.2662, cost_aware 0.2340, diversity_selection 0.2460, dynamic_selection 1.4367, equal_weights 1.5125, exhaustive_selection 0.2787, forward_selection 0.3613, learned_weights 1.6588, stacking 1.4646, threshold 0.2594, top_k 0.2398 | 102502400 | – |
| 9 | – | – | 281.8994 | 0.5891 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
