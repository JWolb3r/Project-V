# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86242 | 0.87131 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84051 | 0.84952 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84051 | 0.84952 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89098 | 0.90046 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87633 | 0.88517 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88819 | 0.89729 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 3 | unsw-nb15-binary | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88131 | 0.89017 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84051 | 0.84952 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87612 | 0.88502 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87404 | 0.88287 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87404 | 0.88287 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87612 | 0.88502 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87736 | 0.88627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87612 | 0.88502 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87404 | 0.88287 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87404 | 0.88287 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87593 | 0.88475 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88086 | 0.88987 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87612 | 0.88502 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87404 | 0.88287 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87797 | 0.88696 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86242 | 0.87131 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86242 | 0.87131 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87797 | 0.88696 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87605 | 0.88506 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87797 | 0.88696 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87797 | 0.88696 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86242 | 0.87131 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86936 | 0.87820 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88271 | 0.89170 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87797 | 0.88696 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87797 | 0.88696 |
| 8 | unsw-nb15-binary | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85172 | 0.86166 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00324 | -0.00347 |
| 3 | backward_elimination | 9 | paired | +0.01542 | +0.01518 |
| 3 | best_party | 9 | paired | -0.02538 | -0.02547 |
| 3 | cost_aware | 9 | paired | -0.02538 | -0.02547 |
| 3 | diversity_selection | 9 | paired | +0.01542 | +0.01518 |
| 3 | dynamic_selection | 9 | paired | +0.02509 | +0.02548 |
| 3 | equal_weights | 9 | paired | +0.01542 | +0.01518 |
| 3 | exhaustive_selection | 9 | paired | +0.01542 | +0.01518 |
| 3 | forward_selection | 9 | paired | +0.01542 | +0.01518 |
| 3 | learned_weights | 9 | paired | +0.01044 | +0.01018 |
| 3 | stacking | 9 | paired | +0.02230 | +0.02230 |
| 3 | threshold | 9 | paired | +0.01542 | +0.01518 |
| 3 | top_k | 9 | paired | +0.01542 | +0.01518 |
| 5 | – | 9 | paired | -0.02538 | -0.02547 |
| 6 | backward_elimination | 1 | paired | +0.01102 | +0.01081 |
| 6 | best_party | 1 | paired | +0.00894 | +0.00866 |
| 6 | cost_aware | 1 | paired | +0.00894 | +0.00866 |
| 6 | diversity_selection | 1 | paired | +0.01102 | +0.01081 |
| 6 | dynamic_selection | 1 | paired | +0.01226 | +0.01206 |
| 6 | equal_weights | 1 | paired | +0.01102 | +0.01081 |
| 6 | exhaustive_selection | 1 | paired | +0.00894 | +0.00866 |
| 6 | forward_selection | 1 | paired | +0.00894 | +0.00866 |
| 6 | learned_weights | 1 | paired | +0.01083 | +0.01054 |
| 6 | stacking | 1 | paired | +0.01576 | +0.01566 |
| 6 | threshold | 1 | paired | +0.01102 | +0.01081 |
| 6 | top_k | 1 | paired | +0.00894 | +0.00866 |
| 7 | backward_elimination | 4 | paired | +0.01231 | +0.01219 |
| 7 | best_party | 4 | paired | -0.00324 | -0.00347 |
| 7 | cost_aware | 4 | paired | -0.00324 | -0.00347 |
| 7 | diversity_selection | 4 | paired | +0.01231 | +0.01219 |
| 7 | dynamic_selection | 4 | paired | +0.01039 | +0.01029 |
| 7 | equal_weights | 4 | paired | +0.01231 | +0.01219 |
| 7 | exhaustive_selection | 4 | paired | +0.01231 | +0.01219 |
| 7 | forward_selection | 4 | paired | -0.00324 | -0.00347 |
| 7 | learned_weights | 4 | paired | +0.00370 | +0.00342 |
| 7 | stacking | 4 | paired | +0.01705 | +0.01693 |
| 7 | threshold | 4 | paired | +0.01231 | +0.01219 |
| 7 | top_k | 4 | paired | +0.01231 | +0.01219 |
| 8 | – | 1 | paired | -0.01338 | -0.01255 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01292 | +0.01273 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01292 | +0.01273 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01222 | +0.01201 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01222 | +0.01201 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01292 | +0.01273 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01292 | +0.01273 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00656 | -0.00676 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01400 | -0.01383 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00704 | +0.00679 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01591 | +0.01594 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00832 | +0.00805 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01837 | +0.01829 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00656 | -0.00676 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5111 | 197.9504 | – | – | – |
| 2 | – | – | 0.1408 | 11.6716 | – | 3973120 | – |
| 3 | – | – | 1.4148 | – | backward_elimination 256.2022, best_party 24.4065, cost_aware 24.0168, diversity_selection 248.2477, dynamic_selection 257.7848, equal_weights 236.9685, exhaustive_selection 251.2987, forward_selection 253.8208, learned_weights 243.7858, stacking 250.8901, threshold 237.9100, top_k 236.4925 | 24100864 | – |
| 4 | – | – | 0.4803 | 210.9973 | – | – | – |
| 5 | – | – | 0.1188 | 22.8983 | – | 3465216 | – |
| 6 | – | – | 1.3663 | – | backward_elimination 243.6594, best_party 30.5927, cost_aware 30.5501, diversity_selection 254.0463, dynamic_selection 241.5083, equal_weights 262.5936, exhaustive_selection 26.0354, forward_selection 31.0053, learned_weights 246.9203, stacking 262.0659, threshold 245.3552, top_k 28.0999 | 24350720 | – |
| 7 | – | – | 1.3212 | – | backward_elimination 243.0695, best_party 11.8881, cost_aware 15.2238, diversity_selection 243.7797, dynamic_selection 233.6290, equal_weights 246.2702, exhaustive_selection 246.9990, forward_selection 12.4530, learned_weights 237.2822, stacking 245.2514, threshold 233.9981, top_k 244.4802 | 24989696 | – |
| 8 | – | – | 0.1145 | 62.3185 | – | 3485696 | – |
| 9 | – | – | 0.5811 | 204.9845 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
