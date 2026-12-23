# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44488 | 0.60003 |
| 3 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 3 | otto-group | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53836 | 0.60100 |
| 3 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 3 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 3 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61447 | 0.72826 |
| 3 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 3 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 3 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 3 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62977 | 0.73352 |
| 3 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68376 | 0.75614 |
| 3 | otto-group | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62009 | 0.69174 |
| 3 | otto-group | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64185 | 0.73699 |
| 4 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 5 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63141 | 0.73093 |
| 5 | otto-group | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54956 | 0.61538 |
| 5 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61846 | 0.69724 |
| 5 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63141 | 0.73093 |
| 5 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61597 | 0.72778 |
| 5 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63141 | 0.73093 |
| 5 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63141 | 0.73093 |
| 5 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63141 | 0.73093 |
| 5 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63230 | 0.72899 |
| 5 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67465 | 0.75154 |
| 5 | otto-group | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61846 | 0.69724 |
| 5 | otto-group | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63141 | 0.73093 |
| 6 | otto-group | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41199 | 0.56868 |
| 7 | otto-group | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42247 | 0.57999 |
| 8 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |
| 9 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |
| 9 | otto-group | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49901 | 0.56529 |
| 9 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |
| 9 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |
| 9 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60436 | 0.72010 |
| 9 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |
| 9 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |
| 9 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |
| 9 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62569 | 0.73101 |
| 9 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68300 | 0.75703 |
| 9 | otto-group | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60058 | 0.66637 |
| 9 | otto-group | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62564 | 0.72697 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.26267 | -0.16750 |
| 3 | backward_elimination | 8 | paired | -0.06570 | -0.03054 |
| 3 | best_party | 8 | paired | -0.16919 | -0.16653 |
| 3 | cost_aware | 8 | paired | -0.06570 | -0.03054 |
| 3 | diversity_selection | 8 | paired | -0.06570 | -0.03054 |
| 3 | dynamic_selection | 8 | paired | -0.09308 | -0.03927 |
| 3 | equal_weights | 8 | paired | -0.06570 | -0.03054 |
| 3 | exhaustive_selection | 8 | paired | -0.06570 | -0.03054 |
| 3 | forward_selection | 8 | paired | -0.06570 | -0.03054 |
| 3 | learned_weights | 8 | paired | -0.07778 | -0.03402 |
| 3 | stacking | 8 | paired | -0.02379 | -0.01139 |
| 3 | threshold | 8 | paired | -0.08746 | -0.07579 |
| 3 | top_k | 8 | paired | -0.06570 | -0.03054 |
| 5 | backward_elimination | 4 | paired | -0.07672 | -0.03660 |
| 5 | best_party | 4 | paired | -0.15857 | -0.15215 |
| 5 | cost_aware | 4 | paired | -0.08967 | -0.07030 |
| 5 | diversity_selection | 4 | paired | -0.07672 | -0.03660 |
| 5 | dynamic_selection | 4 | paired | -0.09216 | -0.03975 |
| 5 | equal_weights | 4 | paired | -0.07672 | -0.03660 |
| 5 | exhaustive_selection | 4 | paired | -0.07672 | -0.03660 |
| 5 | forward_selection | 4 | paired | -0.07672 | -0.03660 |
| 5 | learned_weights | 4 | paired | -0.07583 | -0.03854 |
| 5 | stacking | 4 | paired | -0.03348 | -0.01600 |
| 5 | threshold | 4 | paired | -0.08967 | -0.07030 |
| 5 | top_k | 4 | paired | -0.07672 | -0.03660 |
| 6 | – | 4 | paired | -0.29614 | -0.19885 |
| 7 | – | 1 | paired | -0.28437 | -0.18730 |
| 9 | backward_elimination | 1 | paired | -0.08121 | -0.04032 |
| 9 | best_party | 1 | paired | -0.20784 | -0.20200 |
| 9 | cost_aware | 1 | paired | -0.08121 | -0.04032 |
| 9 | diversity_selection | 1 | paired | -0.08121 | -0.04032 |
| 9 | dynamic_selection | 1 | paired | -0.10248 | -0.04719 |
| 9 | equal_weights | 1 | paired | -0.08121 | -0.04032 |
| 9 | exhaustive_selection | 1 | paired | -0.08121 | -0.04032 |
| 9 | forward_selection | 1 | paired | -0.08121 | -0.04032 |
| 9 | learned_weights | 1 | paired | -0.08116 | -0.03628 |
| 9 | stacking | 1 | paired | -0.02385 | -0.01026 |
| 9 | threshold | 1 | paired | -0.10627 | -0.10092 |
| 9 | top_k | 1 | paired | -0.08121 | -0.04032 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07826 | -0.03628 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09447 | -0.08234 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17853 | -0.17356 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09591 | -0.04207 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28106 | -0.18455 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02704 | -0.01255 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07886 | -0.04705 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3952 | 3.8486 | – | – | – |
| 2 | – | – | 0.0644 | 2.0250 | – | 1703936 | – |
| 3 | – | – | 0.5768 | – | backward_elimination 7.7818, best_party 3.1144, cost_aware 7.8184, diversity_selection 7.4816, dynamic_selection 7.4951, equal_weights 9.3189, exhaustive_selection 8.5523, forward_selection 8.9272, learned_weights 6.3232, stacking 6.0475, threshold 4.2415, top_k 9.1478 | 11845632 | – |
| 4 | – | – | 0.3808 | 5.3355 | – | – | – |
| 5 | – | – | 0.5600 | – | backward_elimination 6.4161, best_party 2.1891, cost_aware 4.0635, diversity_selection 7.6398, dynamic_selection 6.6161, equal_weights 7.4967, exhaustive_selection 7.4829, forward_selection 6.2937, learned_weights 6.5943, stacking 9.3030, threshold 5.4993, top_k 8.4380 | 11100160 | – |
| 6 | – | – | 0.0559 | 2.2497 | – | 1155072 | – |
| 7 | – | – | 0.0579 | 2.1174 | – | 1282048 | – |
| 8 | – | – | 0.3450 | 4.6857 | – | – | – |
| 9 | – | – | 0.6057 | – | backward_elimination 9.4474, best_party 2.9242, cost_aware 7.8602, diversity_selection 7.1881, dynamic_selection 7.4097, equal_weights 7.2855, exhaustive_selection 9.2453, forward_selection 7.6744, learned_weights 6.9644, stacking 7.7364, threshold 4.4028, top_k 8.2849 | 10932224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
