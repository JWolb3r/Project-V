# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36230 | 0.52540 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36230 | 0.52540 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36230 | 0.52540 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36532 | 0.54580 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33720 | 0.54913 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35696 | 0.54624 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36230 | 0.52540 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36230 | 0.52540 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36345 | 0.54600 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33363 | 0.55681 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35696 | 0.54624 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36230 | 0.52540 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35858 | 0.54395 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36214 | 0.52796 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36214 | 0.52796 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35858 | 0.54395 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33878 | 0.55061 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35755 | 0.54617 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35858 | 0.54395 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35858 | 0.54395 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36397 | 0.54474 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32292 | 0.55594 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35755 | 0.54617 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35858 | 0.54395 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34463 | 0.51069 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35371 | 0.51850 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35371 | 0.51850 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35371 | 0.51850 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35911 | 0.54086 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33096 | 0.54825 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35335 | 0.54712 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35371 | 0.51850 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35371 | 0.51850 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36056 | 0.54476 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33267 | 0.55392 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35335 | 0.54712 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35371 | 0.51850 |
| 6 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35723 | 0.51909 |
| 7 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35528 | 0.51444 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00554 | -0.01566 |
| 2 | best_party | 1 | paired | -0.00554 | -0.01566 |
| 2 | cost_aware | 1 | paired | -0.00554 | -0.01566 |
| 2 | diversity_selection | 1 | paired | -0.00253 | +0.00475 |
| 2 | dynamic_selection | 1 | paired | -0.03064 | +0.00807 |
| 2 | equal_weights | 1 | paired | -0.01088 | +0.00519 |
| 2 | exhaustive_selection | 1 | paired | -0.00554 | -0.01566 |
| 2 | forward_selection | 1 | paired | -0.00554 | -0.01566 |
| 2 | learned_weights | 1 | paired | -0.00439 | +0.00494 |
| 2 | stacking | 1 | paired | -0.03422 | +0.01576 |
| 2 | threshold | 1 | paired | -0.01088 | +0.00519 |
| 2 | top_k | 1 | paired | -0.00554 | -0.01566 |
| 3 | backward_elimination | 8 | paired | -0.01253 | +0.00449 |
| 3 | best_party | 8 | paired | -0.00897 | -0.01150 |
| 3 | cost_aware | 8 | paired | -0.00897 | -0.01150 |
| 3 | diversity_selection | 8 | paired | -0.01253 | +0.00449 |
| 3 | dynamic_selection | 8 | paired | -0.03234 | +0.01115 |
| 3 | equal_weights | 8 | paired | -0.01356 | +0.00671 |
| 3 | exhaustive_selection | 8 | paired | -0.01253 | +0.00449 |
| 3 | forward_selection | 8 | paired | -0.01253 | +0.00449 |
| 3 | learned_weights | 8 | paired | -0.00714 | +0.00528 |
| 3 | stacking | 8 | paired | -0.04820 | +0.01648 |
| 3 | threshold | 8 | paired | -0.01356 | +0.00671 |
| 3 | top_k | 8 | paired | -0.01253 | +0.00449 |
| 4 | – | 8 | paired | -0.02649 | -0.02877 |
| 5 | backward_elimination | 7 | paired | -0.01373 | -0.01640 |
| 5 | best_party | 7 | paired | -0.01373 | -0.01640 |
| 5 | cost_aware | 7 | paired | -0.01373 | -0.01640 |
| 5 | diversity_selection | 7 | paired | -0.00833 | +0.00596 |
| 5 | dynamic_selection | 7 | paired | -0.03649 | +0.01335 |
| 5 | equal_weights | 7 | paired | -0.01410 | +0.01222 |
| 5 | exhaustive_selection | 7 | paired | -0.01373 | -0.01640 |
| 5 | forward_selection | 7 | paired | -0.01373 | -0.01640 |
| 5 | learned_weights | 7 | paired | -0.00689 | +0.00985 |
| 5 | stacking | 7 | paired | -0.03477 | +0.01902 |
| 5 | threshold | 7 | paired | -0.01410 | +0.01222 |
| 5 | top_k | 7 | paired | -0.01373 | -0.01640 |
| 6 | – | 7 | paired | -0.01021 | -0.01581 |
| 9 | – | 1 | paired | -0.01256 | -0.02662 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01060 | -0.00919 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00942 | -0.01452 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01060 | -0.00919 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | +0.00804 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01060 | -0.00919 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | +0.00804 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01642 | -0.02374 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03906 | +0.01709 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03316 | +0.01086 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00614 | +0.00669 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00942 | -0.01452 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00780 | +0.00507 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01060 | -0.00919 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3092 | 57.9438 | – | – | – |
| 2 | – | – | 2.2985 | – | backward_elimination 19.0294, best_party 27.7928, cost_aware 29.2921, diversity_selection 54.9391, dynamic_selection 84.9135, equal_weights 86.6321, exhaustive_selection 25.3551, forward_selection 27.4590, learned_weights 86.7618, stacking 84.4193, threshold 88.9395, top_k 31.7721 | 104026112 | – |
| 3 | – | – | 1.8948 | – | backward_elimination 58.6541, best_party 27.2424, cost_aware 31.9611, diversity_selection 59.9577, dynamic_selection 83.7032, equal_weights 84.5620, exhaustive_selection 54.7528, forward_selection 53.9656, learned_weights 73.4756, stacking 79.1029, threshold 66.3008, top_k 50.0973 | 93913088 | – |
| 4 | – | – | 0.2526 | 20.8403 | – | 12906496 | – |
| 5 | – | – | 1.8874 | – | backward_elimination 25.9682, best_party 26.1109, cost_aware 28.2833, diversity_selection 50.3215, dynamic_selection 75.6088, equal_weights 82.6076, exhaustive_selection 28.0127, forward_selection 24.5254, learned_weights 79.3268, stacking 81.5967, threshold 69.5558, top_k 27.3349 | 99467264 | – |
| 6 | – | – | 0.2094 | 22.2207 | – | 13221888 | – |
| 7 | – | – | 3.2302 | 59.2121 | – | – | – |
| 8 | – | – | 3.3441 | 57.9718 | – | – | – |
| 9 | – | – | 0.2680 | 21.5342 | – | 12939264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
