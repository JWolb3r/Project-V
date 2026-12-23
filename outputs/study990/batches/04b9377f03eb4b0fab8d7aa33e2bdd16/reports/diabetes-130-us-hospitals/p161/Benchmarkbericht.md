# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23648 | 0.54385 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27370 | 0.54899 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31595 | 0.55106 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31656 | 0.55106 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35411 | 0.54790 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36367 | 0.57023 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32689 | 0.56875 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35419 | 0.57471 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35735 | 0.57702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37258 | 0.57757 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35419 | 0.57471 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37332 | 0.56042 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23392 | 0.53949 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26270 | 0.54869 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34437 | 0.56557 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35072 | 0.56601 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.56518 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.13884 | +0.01788 |
| 3 | backward_elimination | 8 | paired | -0.03267 | -0.03282 |
| 3 | best_party | 8 | paired | -0.03267 | -0.03282 |
| 3 | cost_aware | 8 | paired | -0.03267 | -0.03282 |
| 3 | diversity_selection | 8 | paired | -0.03267 | -0.03282 |
| 3 | dynamic_selection | 8 | paired | -0.15030 | -0.03687 |
| 3 | equal_weights | 8 | paired | -0.11308 | -0.03174 |
| 3 | exhaustive_selection | 8 | paired | -0.03267 | -0.03282 |
| 3 | forward_selection | 8 | paired | -0.03267 | -0.03282 |
| 3 | learned_weights | 8 | paired | -0.07083 | -0.02966 |
| 3 | stacking | 8 | paired | -0.07021 | -0.02966 |
| 3 | threshold | 8 | paired | -0.03267 | -0.03282 |
| 3 | top_k | 8 | paired | -0.03267 | -0.03282 |
| 4 | – | 8 | paired | -0.03267 | -0.03282 |
| 6 | backward_elimination | 1 | paired | +0.13884 | +0.01788 |
| 6 | best_party | 1 | paired | +0.13884 | +0.01788 |
| 6 | cost_aware | 1 | paired | +0.13884 | +0.01788 |
| 6 | diversity_selection | 1 | paired | +0.12919 | +0.02769 |
| 6 | dynamic_selection | 1 | paired | +0.09241 | +0.02621 |
| 6 | equal_weights | 1 | paired | +0.11971 | +0.03217 |
| 6 | exhaustive_selection | 1 | paired | +0.13884 | +0.01788 |
| 6 | forward_selection | 1 | paired | +0.13884 | +0.01788 |
| 6 | learned_weights | 1 | paired | +0.12287 | +0.03448 |
| 6 | stacking | 1 | paired | +0.13810 | +0.03503 |
| 6 | threshold | 1 | paired | +0.11971 | +0.03217 |
| 6 | top_k | 1 | paired | +0.13884 | +0.01788 |
| 7 | – | 5 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 5 | paired | +0.12868 | +0.02574 |
| 9 | best_party | 5 | paired | +0.12868 | +0.02574 |
| 9 | cost_aware | 5 | paired | +0.12868 | +0.02574 |
| 9 | diversity_selection | 5 | paired | +0.12868 | +0.02574 |
| 9 | dynamic_selection | 5 | paired | +0.00031 | +0.00005 |
| 9 | equal_weights | 5 | paired | +0.02909 | +0.00925 |
| 9 | exhaustive_selection | 5 | paired | +0.12868 | +0.02574 |
| 9 | forward_selection | 5 | paired | +0.12868 | +0.02574 |
| 9 | learned_weights | 5 | paired | +0.11076 | +0.02613 |
| 9 | stacking | 5 | paired | +0.11711 | +0.02657 |
| 9 | threshold | 5 | paired | +0.12868 | +0.02574 |
| 9 | top_k | 5 | paired | +0.12868 | +0.02574 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03539 | -0.00498 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07191 | +0.00836 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01919 | -0.00354 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07828 | +0.00360 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07828 | +0.00360 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05427 | +0.01032 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07828 | +0.00360 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01191 | +0.00323 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07828 | +0.00360 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06166 | +0.01064 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07828 | +0.00360 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07828 | +0.00360 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07507 | +0.00687 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0422 | 0.6465 | – | – | – |
| 2 | – | – | 0.0578 | 0.4347 | – | 12894208 | – |
| 3 | – | – | 138.4747 | – | backward_elimination 0.4053, best_party 0.2805, cost_aware 0.3368, diversity_selection 0.3418, dynamic_selection 1.0769, equal_weights 1.0783, exhaustive_selection 0.3682, forward_selection 0.3495, learned_weights 1.0596, stacking 1.0296, threshold 0.3179, top_k 0.3753 | 94310400 | – |
| 4 | – | – | 0.0587 | 0.4469 | – | 14176256 | – |
| 5 | – | – | 7.1494 | 0.5789 | – | – | – |
| 6 | – | – | 396.3039 | – | backward_elimination 0.3873, best_party 0.4536, cost_aware 0.3891, diversity_selection 0.7525, dynamic_selection 1.1015, equal_weights 1.0237, exhaustive_selection 0.3530, forward_selection 0.3365, learned_weights 1.0618, stacking 1.0465, threshold 0.9004, top_k 0.2962 | 94642176 | – |
| 7 | – | – | 0.0446 | 0.4114 | – | 12591104 | – |
| 8 | – | – | 269.3681 | 0.5374 | – | – | – |
| 9 | – | – | 133.9168 | – | backward_elimination 0.3934, best_party 0.4174, cost_aware 0.3266, diversity_selection 0.3257, dynamic_selection 1.2524, equal_weights 1.2202, exhaustive_selection 0.3229, forward_selection 0.3169, learned_weights 1.0160, stacking 1.0254, threshold 0.3216, top_k 0.3508 | 100990976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
