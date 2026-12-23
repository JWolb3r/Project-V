# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29232 | 0.54086 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.30208 | 0.54013 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.53636 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36109 | 0.58052 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31736 | 0.56967 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36109 | 0.58052 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36262 | 0.58353 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37922 | 0.58531 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36109 | 0.58052 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36283 | 0.57613 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24794 | 0.54485 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35301 | 0.56963 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36394 | 0.57037 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.36769 | 0.56796 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37747 | 0.56412 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.08683 | -0.00308 |
| 1 | best_party | 5 | paired | +0.08683 | -0.00308 |
| 1 | cost_aware | 5 | paired | +0.08683 | -0.00308 |
| 1 | diversity_selection | 5 | paired | +0.08683 | -0.00308 |
| 1 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 5 | paired | +0.08683 | -0.00308 |
| 1 | forward_selection | 5 | paired | +0.08683 | -0.00308 |
| 1 | learned_weights | 5 | paired | +0.05871 | +0.00142 |
| 1 | stacking | 5 | paired | +0.06847 | +0.00069 |
| 1 | threshold | 5 | paired | +0.08683 | -0.00308 |
| 1 | top_k | 5 | paired | +0.08683 | -0.00308 |
| 3 | – | 5 | paired | +0.00000 | +0.00000 |
| 4 | – | 2 | paired | +0.14299 | +0.02158 |
| 6 | backward_elimination | 8 | paired | -0.02395 | -0.00459 |
| 6 | best_party | 8 | paired | -0.02395 | -0.00459 |
| 6 | cost_aware | 8 | paired | -0.02395 | -0.00459 |
| 6 | diversity_selection | 8 | paired | -0.02568 | -0.00020 |
| 6 | dynamic_selection | 8 | paired | -0.06941 | -0.01106 |
| 6 | equal_weights | 8 | paired | -0.02568 | -0.00020 |
| 6 | exhaustive_selection | 8 | paired | -0.02395 | -0.00459 |
| 6 | forward_selection | 8 | paired | -0.02395 | -0.00459 |
| 6 | learned_weights | 8 | paired | -0.02416 | +0.00281 |
| 6 | stacking | 8 | paired | -0.00756 | +0.00459 |
| 6 | threshold | 8 | paired | -0.02568 | -0.00020 |
| 6 | top_k | 8 | paired | -0.02395 | -0.00459 |
| 7 | – | 8 | paired | -0.02395 | -0.00459 |
| 9 | backward_elimination | 2 | paired | +0.14299 | +0.02158 |
| 9 | best_party | 2 | paired | +0.14299 | +0.02158 |
| 9 | cost_aware | 2 | paired | +0.14299 | +0.02158 |
| 9 | diversity_selection | 2 | paired | +0.14299 | +0.02158 |
| 9 | dynamic_selection | 2 | paired | +0.01346 | +0.00232 |
| 9 | equal_weights | 2 | paired | +0.11853 | +0.02709 |
| 9 | exhaustive_selection | 2 | paired | +0.14299 | +0.02158 |
| 9 | forward_selection | 2 | paired | +0.14299 | +0.02158 |
| 9 | learned_weights | 2 | paired | +0.12946 | +0.02783 |
| 9 | stacking | 2 | paired | +0.13321 | +0.02542 |
| 9 | threshold | 2 | paired | +0.14299 | +0.02158 |
| 9 | top_k | 2 | paired | +0.14299 | +0.02158 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03095 | +0.00897 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06471 | +0.01023 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06862 | +0.00463 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06862 | +0.00463 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05467 | +0.01069 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01865 | -0.00291 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06862 | +0.00463 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06862 | +0.00463 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06805 | +0.00610 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06862 | +0.00463 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06862 | +0.00463 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06805 | +0.00610 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03968 | +0.00566 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 141.4225 | – | backward_elimination 0.4535, best_party 0.4604, cost_aware 0.4080, diversity_selection 0.3660, dynamic_selection 0.8276, equal_weights 0.9338, exhaustive_selection 0.4076, forward_selection 0.4516, learned_weights 0.8055, stacking 1.0606, threshold 0.3841, top_k 0.4295 | 100642816 | – |
| 2 | – | – | 6.1953 | 0.5298 | – | – | – |
| 3 | – | – | 0.1384 | 0.4435 | – | 28082176 | – |
| 4 | – | – | 0.0443 | 0.4742 | – | 29306880 | – |
| 5 | – | – | 5.7819 | 0.4766 | – | – | – |
| 6 | – | – | 283.3202 | – | backward_elimination 0.4078, best_party 0.2991, cost_aware 0.3163, diversity_selection 0.7288, dynamic_selection 0.7773, equal_weights 0.8137, exhaustive_selection 0.4060, forward_selection 0.4278, learned_weights 1.1384, stacking 0.7404, threshold 0.6385, top_k 0.3024 | 94953472 | – |
| 7 | – | – | 0.0528 | 0.5034 | – | 29646848 | – |
| 8 | – | – | 260.2635 | 0.6679 | – | – | – |
| 9 | – | – | 161.2823 | – | backward_elimination 0.3530, best_party 0.3570, cost_aware 0.4983, diversity_selection 0.3409, dynamic_selection 0.8177, equal_weights 0.9798, exhaustive_selection 0.3709, forward_selection 0.3547, learned_weights 0.7840, stacking 0.7870, threshold 0.3073, top_k 0.3581 | 96038912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
