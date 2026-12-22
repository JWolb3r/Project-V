# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27005 | 0.54761 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23714 | 0.54425 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23760 | 0.54440 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27557 | 0.55580 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37887 | 0.58314 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28157 | 0.55590 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23559 | 0.54264 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23627 | 0.54318 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27355 | 0.55500 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38548 | 0.58550 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28079 | 0.55510 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31713 | 0.56441 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23436 | 0.53954 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23486 | 0.53978 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39044 | 0.58578 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32047 | 0.56767 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24476 | 0.54362 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32062 | 0.56424 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.03635 | -0.01693 |
| 3 | backward_elimination | 5 | paired | +0.00818 | -0.00573 |
| 3 | best_party | 5 | paired | +0.00818 | -0.00573 |
| 3 | cost_aware | 5 | paired | +0.00818 | -0.00573 |
| 3 | diversity_selection | 5 | paired | +0.00818 | -0.00573 |
| 3 | dynamic_selection | 5 | paired | -0.07529 | -0.02571 |
| 3 | equal_weights | 5 | paired | -0.07484 | -0.02557 |
| 3 | exhaustive_selection | 5 | paired | +0.00818 | -0.00573 |
| 3 | forward_selection | 5 | paired | +0.00818 | -0.00573 |
| 3 | learned_weights | 5 | paired | -0.03687 | -0.01417 |
| 3 | stacking | 5 | paired | +0.06643 | +0.01318 |
| 3 | threshold | 5 | paired | -0.03087 | -0.01407 |
| 3 | top_k | 5 | paired | +0.00818 | -0.00573 |
| 4 | backward_elimination | 1 | paired | +0.02082 | +0.00256 |
| 4 | best_party | 1 | paired | +0.02082 | +0.00256 |
| 4 | cost_aware | 1 | paired | +0.02082 | +0.00256 |
| 4 | diversity_selection | 1 | paired | +0.02082 | +0.00256 |
| 4 | dynamic_selection | 1 | paired | -0.06072 | -0.01921 |
| 4 | equal_weights | 1 | paired | -0.06004 | -0.01867 |
| 4 | exhaustive_selection | 1 | paired | +0.02082 | +0.00256 |
| 4 | forward_selection | 1 | paired | +0.02082 | +0.00256 |
| 4 | learned_weights | 1 | paired | -0.02276 | -0.00685 |
| 4 | stacking | 1 | paired | +0.08917 | +0.02365 |
| 4 | threshold | 1 | paired | -0.01551 | -0.00675 |
| 4 | top_k | 1 | paired | +0.02082 | +0.00256 |
| 6 | backward_elimination | 7 | paired | +0.01407 | +0.00313 |
| 6 | best_party | 7 | paired | +0.01407 | +0.00313 |
| 6 | cost_aware | 7 | paired | +0.01407 | +0.00313 |
| 6 | diversity_selection | 7 | paired | +0.01407 | +0.00313 |
| 6 | dynamic_selection | 7 | paired | -0.07204 | -0.02500 |
| 6 | equal_weights | 7 | paired | -0.07154 | -0.02476 |
| 6 | exhaustive_selection | 7 | paired | +0.01407 | +0.00313 |
| 6 | forward_selection | 7 | paired | +0.01407 | +0.00313 |
| 6 | learned_weights | 7 | paired | +0.01407 | +0.00313 |
| 6 | stacking | 7 | paired | +0.08404 | +0.02124 |
| 6 | threshold | 7 | paired | +0.01407 | +0.00313 |
| 6 | top_k | 7 | paired | +0.01407 | +0.00313 |
| 8 | – | 1 | paired | -0.05155 | -0.01823 |
| 9 | – | 5 | paired | +0.00818 | -0.00573 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06881 | -0.02300 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01077 | -0.00589 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06935 | -0.02331 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01519 | -0.00596 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01436 | -0.00001 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02658 | -0.01363 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07988 | +0.01935 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7336 | 0.4194 | – | – | – |
| 2 | – | – | 0.0671 | 0.2064 | – | – | – |
| 3 | – | – | 14.1675 | – | backward_elimination 0.1837, best_party 0.1739, cost_aware 0.1526, diversity_selection 0.1772, dynamic_selection 0.7116, equal_weights 0.7065, exhaustive_selection 0.1515, forward_selection 0.1507, learned_weights 0.6980, stacking 0.6995, threshold 0.2870, top_k 0.1513 | – | – |
| 4 | – | – | 14.7863 | – | backward_elimination 0.1109, best_party 0.1051, cost_aware 0.1044, diversity_selection 0.1049, dynamic_selection 0.6911, equal_weights 0.6801, exhaustive_selection 0.1055, forward_selection 0.1070, learned_weights 0.6864, stacking 0.6858, threshold 0.2495, top_k 0.1070 | – | – |
| 5 | – | – | 8.3801 | 0.4188 | – | – | – |
| 6 | – | – | 14.7012 | – | backward_elimination 0.1396, best_party 0.1363, cost_aware 0.1375, diversity_selection 0.1367, dynamic_selection 0.6950, equal_weights 0.7845, exhaustive_selection 0.1538, forward_selection 0.1495, learned_weights 0.7959, stacking 0.7887, threshold 0.1568, top_k 0.1563 | – | – |
| 7 | – | – | 7.9404 | 0.3916 | – | – | – |
| 8 | – | – | 0.0344 | 0.1937 | – | – | – |
| 9 | – | – | 0.0453 | 0.2208 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
