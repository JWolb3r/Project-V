# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29488 | 0.55823 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31019 | 0.56136 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36746 | 0.57492 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37287 | 0.57570 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37744 | 0.56841 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31336 | 0.54727 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36959 | 0.57510 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36959 | 0.57510 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36959 | 0.57510 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35795 | 0.57116 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30747 | 0.56387 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33838 | 0.57052 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36959 | 0.57510 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36959 | 0.57510 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36061 | 0.58146 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37321 | 0.57702 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35795 | 0.57116 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36959 | 0.57510 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | +0.14384 | +0.02897 |
| 3 | best_party | 2 | paired | +0.14384 | +0.02897 |
| 3 | cost_aware | 2 | paired | +0.14384 | +0.02897 |
| 3 | diversity_selection | 2 | paired | +0.14384 | +0.02897 |
| 3 | dynamic_selection | 2 | paired | +0.06127 | +0.01879 |
| 3 | equal_weights | 2 | paired | +0.07658 | +0.02192 |
| 3 | exhaustive_selection | 2 | paired | +0.14384 | +0.02897 |
| 3 | forward_selection | 2 | paired | +0.14384 | +0.02897 |
| 3 | learned_weights | 2 | paired | +0.13385 | +0.03548 |
| 3 | stacking | 2 | paired | +0.13926 | +0.03626 |
| 3 | threshold | 2 | paired | +0.14384 | +0.02897 |
| 3 | top_k | 2 | paired | +0.14384 | +0.02897 |
| 4 | – | 1 | paired | +0.07888 | +0.00473 |
| 5 | backward_elimination | 9 | paired | -0.15210 | -0.03746 |
| 5 | best_party | 9 | paired | -0.15210 | -0.03746 |
| 5 | cost_aware | 9 | paired | -0.15210 | -0.03746 |
| 5 | diversity_selection | 9 | paired | -0.15210 | -0.03746 |
| 5 | dynamic_selection | 9 | paired | -0.15210 | -0.03746 |
| 5 | equal_weights | 9 | paired | -0.15210 | -0.03746 |
| 5 | exhaustive_selection | 9 | paired | -0.15210 | -0.03746 |
| 5 | forward_selection | 9 | paired | -0.15210 | -0.03746 |
| 5 | learned_weights | 9 | paired | -0.15210 | -0.03746 |
| 5 | stacking | 9 | paired | -0.15210 | -0.03746 |
| 5 | threshold | 9 | paired | -0.15210 | -0.03746 |
| 5 | top_k | 9 | paired | -0.15210 | -0.03746 |
| 6 | – | 9 | paired | -0.15210 | -0.03746 |
| 7 | – | 2 | paired | +0.00000 | +0.00000 |
| 8 | backward_elimination | 1 | paired | +0.13511 | +0.03256 |
| 8 | best_party | 1 | paired | +0.13511 | +0.03256 |
| 8 | cost_aware | 1 | paired | +0.13511 | +0.03256 |
| 8 | diversity_selection | 1 | paired | +0.12347 | +0.02862 |
| 8 | dynamic_selection | 1 | paired | +0.07299 | +0.02133 |
| 8 | equal_weights | 1 | paired | +0.10390 | +0.02798 |
| 8 | exhaustive_selection | 1 | paired | +0.13511 | +0.03256 |
| 8 | forward_selection | 1 | paired | +0.13511 | +0.03256 |
| 8 | learned_weights | 1 | paired | +0.12613 | +0.03892 |
| 8 | stacking | 1 | paired | +0.13873 | +0.03448 |
| 8 | threshold | 1 | paired | +0.12347 | +0.02862 |
| 8 | top_k | 1 | paired | +0.13511 | +0.03256 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03840 | +0.00671 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04228 | +0.00802 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04228 | +0.00802 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03596 | +0.01231 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02440 | -0.01091 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04228 | +0.00802 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04228 | +0.00802 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04228 | +0.00802 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04228 | +0.00802 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04197 | +0.01109 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03840 | +0.00671 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00594 | +0.00089 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00946 | +0.00415 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.9757 | 0.5876 | – | – | – |
| 2 | – | – | 6.4780 | 0.6678 | – | – | – |
| 3 | – | – | 271.6886 | – | backward_elimination 0.2985, best_party 0.3089, cost_aware 0.2873, diversity_selection 0.3247, dynamic_selection 0.9207, equal_weights 1.0583, exhaustive_selection 0.2924, forward_selection 0.3813, learned_weights 0.9527, stacking 0.8911, threshold 0.2846, top_k 0.2743 | 99028992 | – |
| 4 | – | – | 0.0416 | 0.4600 | – | 29835264 | – |
| 5 | – | – | 6.1209 | – | backward_elimination 0.3414, best_party 0.3013, cost_aware 0.3236, diversity_selection 0.3156, dynamic_selection 0.9495, equal_weights 0.9211, exhaustive_selection 0.2937, forward_selection 0.2762, learned_weights 1.0379, stacking 0.9771, threshold 0.9356, top_k 0.2741 | 93990912 | – |
| 6 | – | – | 0.0477 | 0.3483 | – | 27779072 | – |
| 7 | – | – | 0.0460 | 0.3626 | – | 26624000 | – |
| 8 | – | – | 386.9337 | – | backward_elimination 0.2703, best_party 0.2672, cost_aware 0.2588, diversity_selection 0.5965, dynamic_selection 0.9309, equal_weights 0.9432, exhaustive_selection 0.3304, forward_selection 0.2960, learned_weights 1.0641, stacking 0.9194, threshold 0.6476, top_k 0.2819 | 91996160 | – |
| 9 | – | – | 268.0387 | 0.5472 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
