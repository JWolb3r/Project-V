# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83374 | 0.90468 |
| 2 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80091 | 0.88421 |
| 2 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83767 | 0.90517 |
| 2 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83960 | 0.90632 |
| 2 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 2 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83610 | 0.90486 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 5 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 6 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38722 | 0.57426 |
| 7 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85153 | 0.91844 |
| 7 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72108 | 0.88850 |
| 7 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85864 | 0.91955 |
| 7 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85969 | 0.91960 |
| 7 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 7 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85815 | 0.91941 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81599 | 0.89017 |
| 9 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.75442 | 0.86077 |
| 9 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81851 | 0.89116 |
| 9 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81960 | 0.89108 |
| 9 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |
| 9 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81637 | 0.89085 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.03023 | -0.01585 |
| 2 | best_party | 8 | paired | -0.03023 | -0.01585 |
| 2 | cost_aware | 8 | paired | -0.03023 | -0.01585 |
| 2 | diversity_selection | 8 | paired | -0.03023 | -0.01585 |
| 2 | dynamic_selection | 8 | paired | -0.03258 | -0.01603 |
| 2 | equal_weights | 8 | paired | -0.06541 | -0.03651 |
| 2 | exhaustive_selection | 8 | paired | -0.03023 | -0.01585 |
| 2 | forward_selection | 8 | paired | -0.03023 | -0.01585 |
| 2 | learned_weights | 8 | paired | -0.02865 | -0.01554 |
| 2 | stacking | 8 | paired | -0.02672 | -0.01440 |
| 2 | threshold | 8 | paired | -0.03023 | -0.01585 |
| 2 | top_k | 8 | paired | -0.03023 | -0.01585 |
| 4 | – | 3 | paired | -0.04820 | -0.02937 |
| 5 | – | 1 | paired | -0.00648 | -0.00267 |
| 6 | – | 8 | paired | -0.47910 | -0.34645 |
| 7 | backward_elimination | 1 | paired | -0.00648 | -0.00267 |
| 7 | best_party | 1 | paired | -0.00648 | -0.00267 |
| 7 | cost_aware | 1 | paired | -0.00648 | -0.00267 |
| 7 | diversity_selection | 1 | paired | -0.00648 | -0.00267 |
| 7 | dynamic_selection | 1 | paired | -0.01310 | -0.00363 |
| 7 | equal_weights | 1 | paired | -0.14355 | -0.03358 |
| 7 | exhaustive_selection | 1 | paired | -0.00648 | -0.00267 |
| 7 | forward_selection | 1 | paired | -0.00648 | -0.00267 |
| 7 | learned_weights | 1 | paired | -0.00599 | -0.00253 |
| 7 | stacking | 1 | paired | -0.00494 | -0.00248 |
| 7 | threshold | 1 | paired | -0.00648 | -0.00267 |
| 7 | top_k | 1 | paired | -0.00648 | -0.00267 |
| 9 | backward_elimination | 3 | paired | -0.04820 | -0.02937 |
| 9 | best_party | 3 | paired | -0.04820 | -0.02937 |
| 9 | cost_aware | 3 | paired | -0.04820 | -0.02937 |
| 9 | diversity_selection | 3 | paired | -0.04820 | -0.02937 |
| 9 | dynamic_selection | 3 | paired | -0.04858 | -0.03005 |
| 9 | equal_weights | 3 | paired | -0.11015 | -0.05945 |
| 9 | exhaustive_selection | 3 | paired | -0.04820 | -0.02937 |
| 9 | forward_selection | 3 | paired | -0.04820 | -0.02937 |
| 9 | learned_weights | 3 | paired | -0.04606 | -0.02906 |
| 9 | stacking | 3 | paired | -0.04497 | -0.02914 |
| 9 | threshold | 3 | paired | -0.04820 | -0.02937 |
| 9 | top_k | 3 | paired | -0.04820 | -0.02937 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10637 | -0.04318 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17793 | -0.12616 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02690 | -0.01571 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03142 | -0.01657 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02555 | -0.01534 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5301 | 302.8999 | – | – | – |
| 2 | – | – | 2.1070 | – | backward_elimination 203.7923, best_party 228.1320, cost_aware 208.4862, diversity_selection 210.3854, dynamic_selection 464.0633, equal_weights 436.4799, exhaustive_selection 220.5294, forward_selection 208.8956, learned_weights 453.2059, stacking 434.2150, threshold 225.0295, top_k 223.9306 | 18239488 | – |
| 3 | – | – | 2.1385 | 229.0575 | – | – | – |
| 4 | – | – | 0.5149 | 256.4036 | – | 16445440 | – |
| 5 | – | – | 0.5982 | 164.7298 | – | 13688832 | – |
| 6 | – | – | 0.3160 | 162.2012 | – | 15876096 | – |
| 7 | – | – | 3.3672 | – | backward_elimination 220.6169, best_party 227.2639, cost_aware 225.3551, diversity_selection 222.9488, dynamic_selection 446.6345, equal_weights 440.0849, exhaustive_selection 211.6610, forward_selection 222.1926, learned_weights 460.2930, stacking 431.9179, threshold 226.7896, top_k 217.1478 | 18317312 | – |
| 8 | – | – | 1.7095 | 217.3975 | – | – | – |
| 9 | – | – | 3.6574 | – | backward_elimination 231.8614, best_party 227.0925, cost_aware 210.6255, diversity_selection 230.2765, dynamic_selection 450.9105, equal_weights 461.2987, exhaustive_selection 230.0048, forward_selection 217.0295, learned_weights 455.9248, stacking 434.4938, threshold 219.6784, top_k 230.5601 | 20500480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
