# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.52579 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35885 | 0.52432 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35885 | 0.52432 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35885 | 0.52432 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.53822 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32794 | 0.54194 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.53822 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35885 | 0.52432 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35885 | 0.52432 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36603 | 0.53000 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32570 | 0.54854 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35872 | 0.53822 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35885 | 0.52432 |
| 4 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 5 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 6 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36059 | 0.52436 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36059 | 0.52436 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36059 | 0.52436 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32814 | 0.54213 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36367 | 0.53082 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31648 | 0.55210 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35525 | 0.53837 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.52579 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.52579 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33112 | 0.54594 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.36395 | 0.53343 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32384 | 0.55313 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35692 | 0.54091 |
| 9 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35428 | 0.51483 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00698 | -0.00911 |
| 3 | backward_elimination | 2 | paired | -0.00899 | -0.01674 |
| 3 | best_party | 2 | paired | -0.00899 | -0.01674 |
| 3 | cost_aware | 2 | paired | -0.00899 | -0.01674 |
| 3 | diversity_selection | 2 | paired | -0.00912 | -0.00284 |
| 3 | dynamic_selection | 2 | paired | -0.03990 | +0.00088 |
| 3 | equal_weights | 2 | paired | -0.00912 | -0.00284 |
| 3 | exhaustive_selection | 2 | paired | -0.00899 | -0.01674 |
| 3 | forward_selection | 2 | paired | -0.00899 | -0.01674 |
| 3 | learned_weights | 2 | paired | -0.00181 | -0.01106 |
| 3 | stacking | 2 | paired | -0.04215 | +0.00749 |
| 3 | threshold | 2 | paired | -0.00912 | -0.00284 |
| 3 | top_k | 2 | paired | -0.00899 | -0.01674 |
| 6 | – | 5 | paired | -0.01052 | -0.01510 |
| 7 | backward_elimination | 5 | paired | -0.01587 | -0.00109 |
| 7 | best_party | 5 | paired | -0.01052 | -0.01510 |
| 7 | cost_aware | 5 | paired | -0.01052 | -0.01510 |
| 7 | diversity_selection | 5 | paired | -0.01587 | -0.00109 |
| 7 | dynamic_selection | 5 | paired | -0.04297 | +0.00267 |
| 7 | equal_weights | 5 | paired | -0.01587 | -0.00109 |
| 7 | exhaustive_selection | 5 | paired | -0.01587 | -0.00109 |
| 7 | forward_selection | 5 | paired | -0.01587 | -0.00109 |
| 7 | learned_weights | 5 | paired | -0.00745 | -0.00864 |
| 7 | stacking | 5 | paired | -0.05463 | +0.01264 |
| 7 | threshold | 5 | paired | -0.01587 | -0.00109 |
| 7 | top_k | 5 | paired | -0.01587 | -0.00109 |
| 8 | backward_elimination | 4 | paired | -0.01052 | +0.00601 |
| 8 | best_party | 4 | paired | -0.00698 | -0.00911 |
| 8 | cost_aware | 4 | paired | -0.00698 | -0.00911 |
| 8 | diversity_selection | 4 | paired | -0.01052 | +0.00601 |
| 8 | dynamic_selection | 4 | paired | -0.03633 | +0.01104 |
| 8 | equal_weights | 4 | paired | -0.01052 | +0.00601 |
| 8 | exhaustive_selection | 4 | paired | -0.01052 | +0.00601 |
| 8 | forward_selection | 4 | paired | -0.01052 | +0.00601 |
| 8 | learned_weights | 4 | paired | -0.00349 | -0.00148 |
| 8 | stacking | 4 | paired | -0.04360 | +0.01823 |
| 8 | threshold | 4 | paired | -0.01052 | +0.00601 |
| 8 | top_k | 4 | paired | -0.01052 | +0.00601 |
| 9 | – | 2 | paired | -0.01356 | -0.02623 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01036 | -0.01681 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01184 | +0.00070 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01179 | -0.00394 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03973 | +0.00486 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01184 | +0.00070 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00425 | -0.00706 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00883 | -0.01365 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04679 | +0.01278 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00883 | -0.01365 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01179 | -0.00394 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01179 | -0.00394 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01184 | +0.00070 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01179 | -0.00394 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0787 | 7.0286 | – | 12591104 | – |
| 2 | – | – | 2.7256 | 57.3167 | – | – | – |
| 3 | – | – | 1.7918 | – | backward_elimination 11.1488, best_party 9.7046, cost_aware 8.4165, diversity_selection 64.3577, dynamic_selection 83.9044, equal_weights 85.2034, exhaustive_selection 11.3481, forward_selection 9.1511, learned_weights 84.1865, stacking 85.5349, threshold 81.9752, top_k 10.7183 | 102162432 | – |
| 4 | – | – | 3.3984 | 59.3841 | – | – | – |
| 5 | – | – | 3.4328 | 59.4431 | – | – | – |
| 6 | – | – | 0.1094 | 7.2760 | – | 11501568 | – |
| 7 | – | – | 1.7754 | – | backward_elimination 86.2636, best_party 7.9706, cost_aware 8.1775, diversity_selection 87.4985, dynamic_selection 87.4845, equal_weights 86.0279, exhaustive_selection 76.7299, forward_selection 84.1839, learned_weights 93.5374, stacking 90.6955, threshold 89.9875, top_k 95.0942 | 96219136 | – |
| 8 | – | – | 1.7783 | – | backward_elimination 87.6621, best_party 12.8675, cost_aware 10.7852, diversity_selection 90.3197, dynamic_selection 78.8719, equal_weights 97.6815, exhaustive_selection 89.5778, forward_selection 95.8623, learned_weights 91.8155, stacking 84.5865, threshold 90.9419, top_k 90.2674 | 97787904 | – |
| 9 | – | – | 0.6090 | 53.3705 | – | 13905920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
