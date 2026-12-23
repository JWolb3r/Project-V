# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25538 | 0.54331 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25466 | 0.54595 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34501 | 0.57017 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36923 | 0.57453 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36761 | 0.56126 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32642 | 0.53939 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32642 | 0.53939 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32642 | 0.53939 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31986 | 0.54776 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24058 | 0.54412 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25098 | 0.54599 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32642 | 0.53939 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32642 | 0.53939 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30293 | 0.55017 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31500 | 0.55219 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31986 | 0.54776 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32642 | 0.53939 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28406 | 0.54765 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28821 | 0.54696 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32445 | 0.54519 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.13400 | +0.02182 |
| 1 | best_party | 4 | paired | +0.13400 | +0.02182 |
| 1 | cost_aware | 4 | paired | +0.13400 | +0.02182 |
| 1 | diversity_selection | 4 | paired | +0.13400 | +0.02182 |
| 1 | dynamic_selection | 4 | paired | +0.02177 | +0.00387 |
| 1 | equal_weights | 4 | paired | +0.02105 | +0.00651 |
| 1 | exhaustive_selection | 4 | paired | +0.13400 | +0.02182 |
| 1 | forward_selection | 4 | paired | +0.13400 | +0.02182 |
| 1 | learned_weights | 4 | paired | +0.11140 | +0.03073 |
| 1 | stacking | 4 | paired | +0.13562 | +0.03509 |
| 1 | threshold | 4 | paired | +0.13400 | +0.02182 |
| 1 | top_k | 4 | paired | +0.13400 | +0.02182 |
| 3 | – | 4 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 2 | paired | +0.09194 | -0.00315 |
| 5 | best_party | 2 | paired | +0.09194 | -0.00315 |
| 5 | cost_aware | 2 | paired | +0.09194 | -0.00315 |
| 5 | diversity_selection | 2 | paired | +0.08539 | +0.00522 |
| 5 | dynamic_selection | 2 | paired | +0.00610 | +0.00158 |
| 5 | equal_weights | 2 | paired | +0.01651 | +0.00345 |
| 5 | exhaustive_selection | 2 | paired | +0.09194 | -0.00315 |
| 5 | forward_selection | 2 | paired | +0.09194 | -0.00315 |
| 5 | learned_weights | 2 | paired | +0.06845 | +0.00764 |
| 5 | stacking | 2 | paired | +0.08052 | +0.00966 |
| 5 | threshold | 2 | paired | +0.08539 | +0.00522 |
| 5 | top_k | 2 | paired | +0.09194 | -0.00315 |
| 6 | – | 9 | paired | -0.15210 | -0.03746 |
| 7 | – | 2 | paired | +0.00000 | +0.00000 |
| 8 | backward_elimination | 9 | paired | -0.06233 | -0.03554 |
| 8 | best_party | 9 | paired | -0.06233 | -0.03554 |
| 8 | cost_aware | 9 | paired | -0.06233 | -0.03554 |
| 8 | diversity_selection | 9 | paired | -0.06233 | -0.03554 |
| 8 | dynamic_selection | 9 | paired | -0.15210 | -0.03746 |
| 8 | equal_weights | 9 | paired | -0.15210 | -0.03746 |
| 8 | exhaustive_selection | 9 | paired | -0.06233 | -0.03554 |
| 8 | forward_selection | 9 | paired | -0.06233 | -0.03554 |
| 8 | learned_weights | 9 | paired | -0.10271 | -0.03307 |
| 8 | stacking | 9 | paired | -0.09857 | -0.03376 |
| 8 | threshold | 9 | paired | -0.06233 | -0.03554 |
| 8 | top_k | 9 | paired | -0.06233 | -0.03554 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05453 | -0.00562 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03919 | +0.00366 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05453 | -0.00562 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02571 | +0.00177 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05235 | -0.00283 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05453 | -0.00562 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03818 | -0.00917 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05453 | -0.00562 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05070 | -0.01249 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05453 | -0.00562 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05453 | -0.00562 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04141 | -0.01067 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05235 | -0.00283 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 313.5341 | – | backward_elimination 0.3292, best_party 0.2946, cost_aware 0.3149, diversity_selection 0.3286, dynamic_selection 1.6319, equal_weights 1.7368, exhaustive_selection 0.3911, forward_selection 0.3576, learned_weights 1.5259, stacking 1.5130, threshold 0.2882, top_k 0.2820 | 102453248 | – |
| 2 | – | – | 8.3688 | 0.5869 | – | – | – |
| 3 | – | – | 0.0428 | 0.4399 | – | 15196160 | – |
| 4 | – | – | 5.7117 | 0.5233 | – | – | – |
| 5 | – | – | 327.5364 | – | backward_elimination 0.3019, best_party 0.3833, cost_aware 0.2983, diversity_selection 0.7027, dynamic_selection 1.5982, equal_weights 1.4618, exhaustive_selection 0.2849, forward_selection 0.2983, learned_weights 1.4299, stacking 1.6034, threshold 0.7628, top_k 0.3449 | 94146560 | – |
| 6 | – | – | 0.0439 | 0.4429 | – | 12652544 | – |
| 7 | – | – | 0.0409 | 0.3727 | – | 15142912 | – |
| 8 | – | – | 123.3070 | – | backward_elimination 0.2992, best_party 0.3044, cost_aware 0.3274, diversity_selection 0.3073, dynamic_selection 1.5862, equal_weights 1.8076, exhaustive_selection 0.2669, forward_selection 0.3280, learned_weights 1.6162, stacking 1.5103, threshold 0.4656, top_k 0.3527 | 97665024 | – |
| 9 | – | – | 259.9962 | 0.7642 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
