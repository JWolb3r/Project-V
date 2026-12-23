# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24313 | 0.54584 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25078 | 0.54840 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38611 | 0.58752 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24920 | 0.54770 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26638 | 0.55363 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38517 | 0.58724 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24436 | 0.54267 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25054 | 0.54502 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38818 | 0.58955 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31572 | 0.56937 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31879 | 0.56709 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33067 | 0.57412 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | +0.03502 | +0.01271 |
| 3 | best_party | 1 | paired | +0.03502 | +0.01271 |
| 3 | cost_aware | 1 | paired | +0.03502 | +0.01271 |
| 3 | diversity_selection | 1 | paired | +0.03502 | +0.01271 |
| 3 | dynamic_selection | 1 | paired | -0.05252 | -0.01557 |
| 3 | equal_weights | 1 | paired | -0.04487 | -0.01301 |
| 3 | exhaustive_selection | 1 | paired | +0.03502 | +0.01271 |
| 3 | forward_selection | 1 | paired | +0.03502 | +0.01271 |
| 3 | learned_weights | 1 | paired | +0.03502 | +0.01271 |
| 3 | stacking | 1 | paired | +0.09046 | +0.02611 |
| 3 | threshold | 1 | paired | +0.03502 | +0.01271 |
| 3 | top_k | 1 | paired | +0.03502 | +0.01271 |
| 4 | backward_elimination | 2 | paired | +0.00268 | -0.00064 |
| 4 | best_party | 2 | paired | +0.00268 | -0.00064 |
| 4 | cost_aware | 2 | paired | +0.00268 | -0.00064 |
| 4 | diversity_selection | 2 | paired | +0.00268 | -0.00064 |
| 4 | dynamic_selection | 2 | paired | -0.06384 | -0.02231 |
| 4 | equal_weights | 2 | paired | -0.04666 | -0.01639 |
| 4 | exhaustive_selection | 2 | paired | +0.00268 | -0.00064 |
| 4 | forward_selection | 2 | paired | +0.00268 | -0.00064 |
| 4 | learned_weights | 2 | paired | +0.00268 | -0.00064 |
| 4 | stacking | 2 | paired | +0.07213 | +0.01723 |
| 4 | threshold | 2 | paired | +0.00268 | -0.00064 |
| 4 | top_k | 2 | paired | +0.00268 | -0.00064 |
| 5 | backward_elimination | 7 | paired | +0.01253 | +0.00274 |
| 5 | best_party | 7 | paired | +0.01253 | +0.00274 |
| 5 | cost_aware | 7 | paired | +0.01253 | +0.00274 |
| 5 | diversity_selection | 7 | paired | +0.01253 | +0.00274 |
| 5 | dynamic_selection | 7 | paired | -0.06190 | -0.02168 |
| 5 | equal_weights | 7 | paired | -0.05572 | -0.01933 |
| 5 | exhaustive_selection | 7 | paired | +0.01253 | +0.00274 |
| 5 | forward_selection | 7 | paired | +0.01253 | +0.00274 |
| 5 | learned_weights | 7 | paired | +0.01253 | +0.00274 |
| 5 | stacking | 7 | paired | +0.08192 | +0.02520 |
| 5 | threshold | 7 | paired | +0.01253 | +0.00274 |
| 5 | top_k | 7 | paired | +0.01253 | +0.00274 |
| 6 | – | 2 | paired | +0.00268 | -0.00064 |
| 8 | – | 7 | paired | +0.01253 | +0.00274 |
| 9 | – | 1 | paired | +0.03502 | +0.01271 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05942 | -0.01985 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04908 | -0.01624 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01674 | +0.00494 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08150 | +0.02285 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.6096 | 0.8847 | – | – | – |
| 2 | – | – | 16.2448 | 0.9975 | – | – | – |
| 3 | – | – | 15.1052 | – | backward_elimination 0.7827, best_party 0.6407, cost_aware 0.6280, diversity_selection 0.6259, dynamic_selection 1.3127, equal_weights 1.3092, exhaustive_selection 0.6781, forward_selection 0.6431, learned_weights 1.1540, stacking 1.2262, threshold 0.6458, top_k 0.7937 | 89702400 | – |
| 4 | – | – | 17.0062 | – | backward_elimination 0.6219, best_party 0.6527, cost_aware 0.6874, diversity_selection 0.6048, dynamic_selection 1.3284, equal_weights 1.3793, exhaustive_selection 0.6793, forward_selection 0.5562, learned_weights 1.3354, stacking 1.2418, threshold 0.5923, top_k 0.7053 | 89427968 | – |
| 5 | – | – | 17.6429 | – | backward_elimination 0.7120, best_party 0.6900, cost_aware 0.6514, diversity_selection 0.6714, dynamic_selection 1.2526, equal_weights 1.2172, exhaustive_selection 0.6826, forward_selection 0.6493, learned_weights 1.2294, stacking 1.2068, threshold 0.7550, top_k 0.7277 | 97177600 | – |
| 6 | – | – | 0.1343 | 0.7843 | – | 28659712 | – |
| 7 | – | – | 16.9059 | 1.1669 | – | – | – |
| 8 | – | – | 0.1828 | 0.7877 | – | 31473664 | – |
| 9 | – | – | 0.2353 | 0.6491 | – | 29003776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
