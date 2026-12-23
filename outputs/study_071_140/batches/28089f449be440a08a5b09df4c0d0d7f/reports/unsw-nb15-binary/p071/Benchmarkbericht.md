# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89228 | 0.90057 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88309 | 0.89199 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88309 | 0.89199 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89228 | 0.90057 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89458 | 0.90425 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90428 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89228 | 0.90057 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89228 | 0.90057 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89290 | 0.90121 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89497 | 0.90337 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90428 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89228 | 0.90057 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89683 | 0.90550 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89481 | 0.90334 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89431 | 0.90272 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89561 | 0.90397 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89481 | 0.90334 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88309 | 0.89199 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89807 | 0.90617 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89946 | 0.90845 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89476 | 0.90337 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89921 | 0.90740 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89476 | 0.90337 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89469 | 0.90294 |
| 7 | unsw-nb15-binary | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89559 | 0.90433 |
| 8 | unsw-nb15-binary | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89107 | 0.89964 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.00080 | -0.00070 |
| 2 | best_party | 4 | paired | -0.00999 | -0.00928 |
| 2 | cost_aware | 4 | paired | -0.00999 | -0.00928 |
| 2 | diversity_selection | 4 | paired | -0.00080 | -0.00070 |
| 2 | dynamic_selection | 4 | paired | +0.00150 | +0.00298 |
| 2 | equal_weights | 4 | paired | +0.00223 | +0.00301 |
| 2 | exhaustive_selection | 4 | paired | -0.00080 | -0.00070 |
| 2 | forward_selection | 4 | paired | -0.00080 | -0.00070 |
| 2 | learned_weights | 4 | paired | -0.00018 | -0.00006 |
| 2 | stacking | 4 | paired | +0.00189 | +0.00210 |
| 2 | threshold | 4 | paired | +0.00223 | +0.00301 |
| 2 | top_k | 4 | paired | -0.00080 | -0.00070 |
| 3 | backward_elimination | 9 | paired | -0.00437 | -0.00377 |
| 3 | best_party | 9 | paired | -0.00437 | -0.00377 |
| 3 | cost_aware | 9 | paired | -0.00437 | -0.00377 |
| 3 | diversity_selection | 9 | paired | -0.00437 | -0.00377 |
| 3 | dynamic_selection | 9 | paired | +0.00388 | +0.00435 |
| 3 | equal_weights | 9 | paired | +0.00185 | +0.00219 |
| 3 | exhaustive_selection | 9 | paired | -0.00437 | -0.00377 |
| 3 | forward_selection | 9 | paired | -0.00437 | -0.00377 |
| 3 | learned_weights | 9 | paired | +0.00135 | +0.00157 |
| 3 | stacking | 9 | paired | +0.00265 | +0.00282 |
| 3 | threshold | 9 | paired | +0.00185 | +0.00219 |
| 3 | top_k | 9 | paired | -0.00437 | -0.00377 |
| 5 | – | 4 | paired | -0.00999 | -0.00928 |
| 6 | backward_elimination | 1 | paired | +0.00250 | +0.00261 |
| 6 | best_party | 1 | paired | +0.00250 | +0.00261 |
| 6 | cost_aware | 1 | paired | +0.00250 | +0.00261 |
| 6 | diversity_selection | 1 | paired | +0.00588 | +0.00583 |
| 6 | dynamic_selection | 1 | paired | +0.00727 | +0.00812 |
| 6 | equal_weights | 1 | paired | +0.00257 | +0.00303 |
| 6 | exhaustive_selection | 1 | paired | +0.00250 | +0.00261 |
| 6 | forward_selection | 1 | paired | +0.00250 | +0.00261 |
| 6 | learned_weights | 1 | paired | +0.00250 | +0.00261 |
| 6 | stacking | 1 | paired | +0.00702 | +0.00706 |
| 6 | threshold | 1 | paired | +0.00257 | +0.00303 |
| 6 | top_k | 1 | paired | +0.00250 | +0.00261 |
| 7 | – | 1 | paired | +0.00340 | +0.00399 |
| 8 | – | 9 | paired | -0.00189 | -0.00151 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00422 | +0.00515 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00024 | +0.00045 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00123 | +0.00137 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00395 | -0.00348 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00089 | -0.00062 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00222 | +0.00274 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00089 | -0.00062 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00283 | -0.00227 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00395 | -0.00348 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00089 | -0.00062 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00386 | +0.00399 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00222 | +0.00274 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00089 | -0.00062 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.0625 | 0.8453 | – | – | – |
| 2 | – | – | 7.0176 | – | backward_elimination 1.4189, best_party 0.7366, cost_aware 0.7312, diversity_selection 1.3792, dynamic_selection 1.9947, equal_weights 2.0137, exhaustive_selection 1.3633, forward_selection 1.3897, learned_weights 1.9807, stacking 1.9393, threshold 1.9163, top_k 1.4317 | – | – |
| 3 | – | – | 6.9224 | – | backward_elimination 0.8145, best_party 0.7341, cost_aware 0.7136, diversity_selection 0.7215, dynamic_selection 2.0452, equal_weights 2.0036, exhaustive_selection 0.7134, forward_selection 0.7352, learned_weights 2.0380, stacking 2.0285, threshold 2.0406, top_k 0.7307 | – | – |
| 4 | – | – | 3.7995 | 0.9237 | – | – | – |
| 5 | – | – | 0.0231 | 0.8160 | – | – | – |
| 6 | – | – | 7.2649 | – | backward_elimination 0.7134, best_party 0.7047, cost_aware 0.6886, diversity_selection 1.3993, dynamic_selection 2.0052, equal_weights 2.0153, exhaustive_selection 0.7037, forward_selection 0.6906, learned_weights 1.9663, stacking 1.9837, threshold 1.9752, top_k 0.6868 | – | – |
| 7 | – | – | 0.0216 | 0.7773 | – | – | – |
| 8 | – | – | 0.0214 | 0.7468 | – | – | – |
| 9 | – | – | 3.7890 | 0.8040 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
