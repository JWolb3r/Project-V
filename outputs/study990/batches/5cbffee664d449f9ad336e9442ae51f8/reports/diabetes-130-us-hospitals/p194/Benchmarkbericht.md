# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36246 | 0.52461 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36945 | 0.52386 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34043 | 0.53462 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35754 | 0.52964 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36333 | 0.52495 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31877 | 0.55180 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36945 | 0.52386 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36388 | 0.54717 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36388 | 0.54717 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36388 | 0.54717 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36909 | 0.55055 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33905 | 0.55114 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35583 | 0.54830 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36388 | 0.54717 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36388 | 0.54717 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37260 | 0.55202 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34251 | 0.56337 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35583 | 0.54830 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36388 | 0.54717 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38411 | 0.55032 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38411 | 0.55032 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38411 | 0.55032 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37794 | 0.54609 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34973 | 0.54535 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37181 | 0.54554 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38411 | 0.55032 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38411 | 0.55032 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37886 | 0.54264 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35189 | 0.56722 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37794 | 0.54609 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38411 | 0.55032 |
| 8 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32911 | 0.50284 |
| 9 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37546 | 0.51602 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00499 | -0.01030 |
| 3 | backward_elimination | 6 | paired | +0.00435 | -0.02344 |
| 3 | best_party | 6 | paired | +0.00435 | -0.02344 |
| 3 | cost_aware | 6 | paired | +0.00435 | -0.02344 |
| 3 | diversity_selection | 6 | paired | -0.00167 | -0.01560 |
| 3 | dynamic_selection | 6 | paired | -0.03068 | -0.00484 |
| 3 | equal_weights | 6 | paired | -0.01358 | -0.00982 |
| 3 | exhaustive_selection | 6 | paired | +0.00435 | -0.02344 |
| 3 | forward_selection | 6 | paired | +0.00435 | -0.02344 |
| 3 | learned_weights | 6 | paired | -0.00779 | -0.01451 |
| 3 | stacking | 6 | paired | -0.05235 | +0.01234 |
| 3 | threshold | 6 | paired | -0.00167 | -0.01560 |
| 3 | top_k | 6 | paired | +0.00435 | -0.02344 |
| 4 | backward_elimination | 2 | paired | -0.00396 | +0.00612 |
| 4 | best_party | 2 | paired | -0.00396 | +0.00612 |
| 4 | cost_aware | 2 | paired | -0.00396 | +0.00612 |
| 4 | diversity_selection | 2 | paired | +0.00125 | +0.00949 |
| 4 | dynamic_selection | 2 | paired | -0.02879 | +0.01008 |
| 4 | equal_weights | 2 | paired | -0.01201 | +0.00724 |
| 4 | exhaustive_selection | 2 | paired | -0.00396 | +0.00612 |
| 4 | forward_selection | 2 | paired | -0.00396 | +0.00612 |
| 4 | learned_weights | 2 | paired | +0.00475 | +0.01096 |
| 4 | stacking | 2 | paired | -0.02533 | +0.02231 |
| 4 | threshold | 2 | paired | -0.01201 | +0.00724 |
| 4 | top_k | 2 | paired | -0.00396 | +0.00612 |
| 7 | backward_elimination | 5 | paired | +0.01666 | +0.01542 |
| 7 | best_party | 5 | paired | +0.01666 | +0.01542 |
| 7 | cost_aware | 5 | paired | +0.01666 | +0.01542 |
| 7 | diversity_selection | 5 | paired | +0.01049 | +0.01118 |
| 7 | dynamic_selection | 5 | paired | -0.01772 | +0.01044 |
| 7 | equal_weights | 5 | paired | +0.00437 | +0.01064 |
| 7 | exhaustive_selection | 5 | paired | +0.01666 | +0.01542 |
| 7 | forward_selection | 5 | paired | +0.01666 | +0.01542 |
| 7 | learned_weights | 5 | paired | +0.01141 | +0.00773 |
| 7 | stacking | 5 | paired | -0.01556 | +0.03232 |
| 7 | threshold | 5 | paired | +0.01049 | +0.01118 |
| 7 | top_k | 5 | paired | +0.01666 | +0.01542 |
| 8 | – | 2 | paired | -0.03873 | -0.03822 |
| 9 | – | 6 | paired | +0.00435 | -0.02344 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03108 | +0.02232 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00568 | -0.00064 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00568 | -0.00064 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00568 | -0.00064 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01312 | -0.02399 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00568 | -0.00064 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00336 | +0.00169 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00279 | +0.00139 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00707 | +0.00269 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00106 | +0.00094 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02573 | +0.00523 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00568 | -0.00064 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00568 | -0.00064 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6978 | 53.6993 | – | 15245312 | – |
| 2 | – | – | 2.7214 | 56.6913 | – | – | – |
| 3 | – | – | 1.8364 | – | backward_elimination 8.4526, best_party 9.1039, cost_aware 10.0217, diversity_selection 80.7412, dynamic_selection 71.0562, equal_weights 79.6921, exhaustive_selection 8.6846, forward_selection 5.9688, learned_weights 84.0192, stacking 87.4347, threshold 69.8232, top_k 7.4539 | 96485376 | – |
| 4 | – | – | 1.9004 | – | backward_elimination 8.1158, best_party 7.7104, cost_aware 7.8481, diversity_selection 79.4969, dynamic_selection 79.4020, equal_weights 81.2754, exhaustive_selection 7.7129, forward_selection 8.9004, learned_weights 76.5883, stacking 86.7777, threshold 86.8817, top_k 6.4774 | 100294656 | – |
| 5 | – | – | 3.3031 | 59.6858 | – | – | – |
| 6 | – | – | 3.4391 | 56.9452 | – | – | – |
| 7 | – | – | 1.8504 | – | backward_elimination 6.6920, best_party 7.8778, cost_aware 6.5146, diversity_selection 67.6023, dynamic_selection 85.1353, equal_weights 73.6261, exhaustive_selection 6.2620, forward_selection 7.8998, learned_weights 71.8248, stacking 73.9200, threshold 70.0397, top_k 6.1089 | 95166464 | – |
| 8 | – | – | 0.0870 | 7.5928 | – | 12926976 | – |
| 9 | – | – | 0.0682 | 6.2048 | – | 12197888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
