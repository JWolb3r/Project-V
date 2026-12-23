# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81599 | 0.89017 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.75442 | 0.86077 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81851 | 0.89116 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81960 | 0.89108 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85153 | 0.91844 |
| 5 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72108 | 0.88850 |
| 5 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85864 | 0.91955 |
| 5 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85969 | 0.91960 |
| 5 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 5 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85815 | 0.91941 |
| 6 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38722 | 0.57426 |
| 7 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81637 | 0.89085 |
| 8 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83374 | 0.90468 |
| 8 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.80091 | 0.88421 |
| 8 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83767 | 0.90517 |
| 8 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83960 | 0.90632 |
| 8 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 8 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83610 | 0.90486 |
| 9 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.04820 | -0.02937 |
| 3 | best_party | 2 | paired | -0.04820 | -0.02937 |
| 3 | cost_aware | 2 | paired | -0.04820 | -0.02937 |
| 3 | diversity_selection | 2 | paired | -0.04820 | -0.02937 |
| 3 | dynamic_selection | 2 | paired | -0.04858 | -0.03005 |
| 3 | equal_weights | 2 | paired | -0.11015 | -0.05945 |
| 3 | exhaustive_selection | 2 | paired | -0.04820 | -0.02937 |
| 3 | forward_selection | 2 | paired | -0.04820 | -0.02937 |
| 3 | learned_weights | 2 | paired | -0.04606 | -0.02906 |
| 3 | stacking | 2 | paired | -0.04497 | -0.02914 |
| 3 | threshold | 2 | paired | -0.04820 | -0.02937 |
| 3 | top_k | 2 | paired | -0.04820 | -0.02937 |
| 4 | – | 1 | paired | -0.00648 | -0.00267 |
| 5 | backward_elimination | 1 | paired | -0.00648 | -0.00267 |
| 5 | best_party | 1 | paired | -0.00648 | -0.00267 |
| 5 | cost_aware | 1 | paired | -0.00648 | -0.00267 |
| 5 | diversity_selection | 1 | paired | -0.00648 | -0.00267 |
| 5 | dynamic_selection | 1 | paired | -0.01310 | -0.00363 |
| 5 | equal_weights | 1 | paired | -0.14355 | -0.03358 |
| 5 | exhaustive_selection | 1 | paired | -0.00648 | -0.00267 |
| 5 | forward_selection | 1 | paired | -0.00648 | -0.00267 |
| 5 | learned_weights | 1 | paired | -0.00599 | -0.00253 |
| 5 | stacking | 1 | paired | -0.00494 | -0.00248 |
| 5 | threshold | 1 | paired | -0.00648 | -0.00267 |
| 5 | top_k | 1 | paired | -0.00648 | -0.00267 |
| 6 | – | 9 | paired | -0.47910 | -0.34645 |
| 7 | – | 2 | paired | -0.04820 | -0.02937 |
| 8 | backward_elimination | 9 | paired | -0.03023 | -0.01585 |
| 8 | best_party | 9 | paired | -0.03023 | -0.01585 |
| 8 | cost_aware | 9 | paired | -0.03023 | -0.01585 |
| 8 | diversity_selection | 9 | paired | -0.03023 | -0.01585 |
| 8 | dynamic_selection | 9 | paired | -0.03258 | -0.01603 |
| 8 | equal_weights | 9 | paired | -0.06541 | -0.03651 |
| 8 | exhaustive_selection | 9 | paired | -0.03023 | -0.01585 |
| 8 | forward_selection | 9 | paired | -0.03023 | -0.01585 |
| 8 | learned_weights | 9 | paired | -0.02865 | -0.01554 |
| 8 | stacking | 9 | paired | -0.02672 | -0.01440 |
| 8 | threshold | 9 | paired | -0.03023 | -0.01585 |
| 8 | top_k | 9 | paired | -0.03023 | -0.01585 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02690 | -0.01571 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10637 | -0.04318 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.17793 | -0.12616 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02555 | -0.01534 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02830 | -0.01596 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03142 | -0.01657 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8284 | 349.0919 | – | – | – |
| 2 | – | – | 2.2502 | 227.9455 | – | – | – |
| 3 | – | – | 2.2898 | – | backward_elimination 210.5083, best_party 208.6056, cost_aware 201.2068, diversity_selection 207.5088, dynamic_selection 440.8278, equal_weights 434.2739, exhaustive_selection 214.4143, forward_selection 223.4280, learned_weights 451.8024, stacking 430.1269, threshold 219.2156, top_k 215.4785 | 21049344 | – |
| 4 | – | – | 0.6407 | 177.1231 | – | 16715776 | – |
| 5 | – | – | 2.1685 | – | backward_elimination 222.3075, best_party 226.6024, cost_aware 214.6113, diversity_selection 225.7783, dynamic_selection 441.9313, equal_weights 440.3949, exhaustive_selection 215.8078, forward_selection 224.5484, learned_weights 416.6985, stacking 434.9925, threshold 227.6685, top_k 210.8319 | 19959808 | – |
| 6 | – | – | 0.3259 | 157.9369 | – | 15683584 | – |
| 7 | – | – | 0.4130 | 274.9083 | – | 16330752 | – |
| 8 | – | – | 2.1409 | – | backward_elimination 212.6101, best_party 226.3978, cost_aware 207.3934, diversity_selection 216.2724, dynamic_selection 454.3174, equal_weights 422.4240, exhaustive_selection 214.2028, forward_selection 216.9928, learned_weights 434.5721, stacking 447.1179, threshold 217.8644, top_k 212.2849 | 19091456 | – |
| 9 | – | – | 1.6324 | 220.5269 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
