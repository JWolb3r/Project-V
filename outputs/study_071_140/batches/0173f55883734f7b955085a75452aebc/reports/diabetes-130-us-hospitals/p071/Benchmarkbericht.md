# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28464 | 0.55303 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24107 | 0.54179 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24486 | 0.54360 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29364 | 0.55862 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38608 | 0.58637 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56283 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24034 | 0.54548 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24421 | 0.54612 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31633 | 0.56577 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38266 | 0.58714 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32079 | 0.56675 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24182 | 0.54505 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24489 | 0.54633 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31777 | 0.56658 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39043 | 0.58968 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26839 | 0.54732 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32174 | 0.56747 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02780 | -0.01693 |
| 3 | backward_elimination | 8 | paired | +0.00447 | -0.00171 |
| 3 | best_party | 8 | paired | +0.00447 | -0.00171 |
| 3 | cost_aware | 8 | paired | +0.00447 | -0.00171 |
| 3 | diversity_selection | 8 | paired | +0.00447 | -0.00171 |
| 3 | dynamic_selection | 8 | paired | -0.06533 | -0.02275 |
| 3 | equal_weights | 8 | paired | -0.06154 | -0.02094 |
| 3 | exhaustive_selection | 8 | paired | +0.00447 | -0.00171 |
| 3 | forward_selection | 8 | paired | +0.00447 | -0.00171 |
| 3 | learned_weights | 8 | paired | -0.01276 | -0.00592 |
| 3 | stacking | 8 | paired | +0.07968 | +0.02182 |
| 3 | threshold | 8 | paired | +0.00447 | -0.00171 |
| 3 | top_k | 8 | paired | +0.00447 | -0.00171 |
| 5 | backward_elimination | 4 | paired | +0.00835 | -0.00321 |
| 5 | best_party | 4 | paired | +0.00835 | -0.00321 |
| 5 | cost_aware | 4 | paired | +0.00835 | -0.00321 |
| 5 | diversity_selection | 4 | paired | +0.00835 | -0.00321 |
| 5 | dynamic_selection | 4 | paired | -0.07210 | -0.02448 |
| 5 | equal_weights | 4 | paired | -0.06823 | -0.02384 |
| 5 | exhaustive_selection | 4 | paired | +0.00835 | -0.00321 |
| 5 | forward_selection | 4 | paired | +0.00835 | -0.00321 |
| 5 | learned_weights | 4 | paired | +0.00389 | -0.00420 |
| 5 | stacking | 4 | paired | +0.07022 | +0.01718 |
| 5 | threshold | 4 | paired | +0.00835 | -0.00321 |
| 5 | top_k | 4 | paired | +0.00835 | -0.00321 |
| 6 | backward_elimination | 1 | paired | +0.02544 | +0.00562 |
| 6 | best_party | 1 | paired | +0.02544 | +0.00562 |
| 6 | cost_aware | 1 | paired | +0.02544 | +0.00562 |
| 6 | diversity_selection | 1 | paired | +0.02544 | +0.00562 |
| 6 | dynamic_selection | 1 | paired | -0.05449 | -0.01680 |
| 6 | equal_weights | 1 | paired | -0.05142 | -0.01552 |
| 6 | exhaustive_selection | 1 | paired | +0.02544 | +0.00562 |
| 6 | forward_selection | 1 | paired | +0.02544 | +0.00562 |
| 6 | learned_weights | 1 | paired | +0.02147 | +0.00473 |
| 6 | stacking | 1 | paired | +0.09413 | +0.02783 |
| 6 | threshold | 1 | paired | +0.02544 | +0.00562 |
| 6 | top_k | 1 | paired | +0.02544 | +0.00562 |
| 7 | – | 8 | paired | -0.03801 | -0.01722 |
| 9 | – | 1 | paired | +0.02544 | +0.00562 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01346 | -0.00951 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06040 | -0.02010 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08134 | +0.02228 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00420 | -0.00180 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06397 | -0.02134 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01275 | +0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.6294 | 0.4414 | – | – | – |
| 2 | – | – | 0.0448 | 0.2871 | – | – | – |
| 3 | – | – | 12.5239 | – | backward_elimination 0.2632, best_party 0.2449, cost_aware 0.2468, diversity_selection 0.2437, dynamic_selection 0.7747, equal_weights 0.8067, exhaustive_selection 0.3344, forward_selection 0.2793, learned_weights 0.9643, stacking 0.8817, threshold 0.2811, top_k 0.2759 | – | – |
| 4 | – | – | 8.5033 | 0.4412 | – | – | – |
| 5 | – | – | 11.3971 | – | backward_elimination 0.3004, best_party 0.3122, cost_aware 0.3056, diversity_selection 0.3008, dynamic_selection 0.8151, equal_weights 0.7982, exhaustive_selection 0.2985, forward_selection 0.3103, learned_weights 0.7962, stacking 0.7947, threshold 0.2968, top_k 0.2948 | – | – |
| 6 | – | – | 10.6418 | – | backward_elimination 0.2774, best_party 0.2720, cost_aware 0.2717, diversity_selection 0.2691, dynamic_selection 0.8169, equal_weights 0.8309, exhaustive_selection 0.3025, forward_selection 0.2803, learned_weights 0.8091, stacking 0.8164, threshold 0.2861, top_k 0.2775 | – | – |
| 7 | – | – | 0.0494 | 0.3546 | – | – | – |
| 8 | – | – | 11.5208 | 0.6638 | – | – | – |
| 9 | – | – | 0.0434 | 0.2812 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
