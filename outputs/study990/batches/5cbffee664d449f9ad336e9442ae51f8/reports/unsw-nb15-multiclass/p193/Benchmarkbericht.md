# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34188 | 0.68126 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.09362 | 0.34701 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38916 | 0.71980 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36935 | 0.72522 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39281 | 0.71985 |
| 4 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.07064 | 0.33127 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42090 | 0.74259 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44154 | 0.73826 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44154 | 0.73826 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42090 | 0.74259 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40536 | 0.74158 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39102 | 0.73749 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42090 | 0.74259 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42090 | 0.74259 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43017 | 0.74820 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43138 | 0.75325 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42090 | 0.74259 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42090 | 0.74259 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.25203 | 0.60567 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34172 | 0.70168 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32203 | 0.72427 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38949 | 0.72558 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38320 | 0.73655 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38719 | 0.72067 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00152 | +0.00106 |
| 3 | backward_elimination | 1 | paired | +0.00152 | +0.00106 |
| 3 | best_party | 1 | paired | +0.00152 | +0.00106 |
| 3 | cost_aware | 1 | paired | +0.00152 | +0.00106 |
| 3 | diversity_selection | 1 | paired | +0.00152 | +0.00106 |
| 3 | dynamic_selection | 1 | paired | -0.04941 | -0.03754 |
| 3 | equal_weights | 1 | paired | -0.29767 | -0.37179 |
| 3 | exhaustive_selection | 1 | paired | +0.00152 | +0.00106 |
| 3 | forward_selection | 1 | paired | +0.00152 | +0.00106 |
| 3 | learned_weights | 1 | paired | -0.00213 | +0.00100 |
| 3 | stacking | 1 | paired | -0.02194 | +0.00642 |
| 3 | threshold | 1 | paired | +0.00152 | +0.00106 |
| 3 | top_k | 1 | paired | +0.00152 | +0.00106 |
| 4 | – | 7 | paired | -0.31391 | -0.38699 |
| 6 | backward_elimination | 7 | paired | +0.03635 | +0.02432 |
| 6 | best_party | 7 | paired | +0.05699 | +0.02000 |
| 6 | cost_aware | 7 | paired | +0.05699 | +0.02000 |
| 6 | diversity_selection | 7 | paired | +0.03635 | +0.02432 |
| 6 | dynamic_selection | 7 | paired | +0.02081 | +0.02331 |
| 6 | equal_weights | 7 | paired | +0.00647 | +0.01923 |
| 6 | exhaustive_selection | 7 | paired | +0.03635 | +0.02432 |
| 6 | forward_selection | 7 | paired | +0.03635 | +0.02432 |
| 6 | learned_weights | 7 | paired | +0.04562 | +0.02994 |
| 6 | stacking | 7 | paired | +0.04683 | +0.03499 |
| 6 | threshold | 7 | paired | +0.03635 | +0.02432 |
| 6 | top_k | 7 | paired | +0.03635 | +0.02432 |
| 8 | – | 5 | paired | -0.13465 | -0.11317 |
| 9 | backward_elimination | 5 | paired | +0.00051 | +0.00184 |
| 9 | best_party | 5 | paired | +0.00051 | +0.00184 |
| 9 | cost_aware | 5 | paired | +0.00051 | +0.00184 |
| 9 | diversity_selection | 5 | paired | +0.00051 | +0.00184 |
| 9 | dynamic_selection | 5 | paired | -0.04495 | -0.01715 |
| 9 | equal_weights | 5 | paired | -0.06464 | +0.00544 |
| 9 | exhaustive_selection | 5 | paired | +0.00051 | +0.00184 |
| 9 | forward_selection | 5 | paired | +0.00051 | +0.00184 |
| 9 | learned_weights | 5 | paired | +0.00282 | +0.00675 |
| 9 | stacking | 5 | paired | -0.00348 | +0.01772 |
| 9 | threshold | 5 | paired | +0.00051 | +0.00184 |
| 9 | top_k | 5 | paired | +0.00051 | +0.00184 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01967 | +0.00763 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01279 | +0.00907 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01279 | +0.00907 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01967 | +0.00763 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01279 | +0.00907 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11861 | -0.11571 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00714 | +0.01971 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01279 | +0.00907 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14901 | -0.16637 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01279 | +0.00907 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02452 | -0.01046 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01279 | +0.00907 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01544 | +0.01256 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6533 | 204.6380 | – | – | – |
| 2 | – | – | 0.2333 | 86.9003 | – | 3424256 | – |
| 3 | – | – | 1.2833 | – | backward_elimination 94.6134, best_party 99.1923, cost_aware 93.6025, diversity_selection 87.7802, dynamic_selection 286.4053, equal_weights 281.7917, exhaustive_selection 88.5002, forward_selection 93.2565, learned_weights 266.1617, stacking 245.5515, threshold 66.9604, top_k 67.3626 | 24199168 | – |
| 4 | – | – | 0.1369 | 92.7461 | – | 3219456 | – |
| 5 | – | – | 0.7015 | 216.1947 | – | – | – |
| 6 | – | – | 1.2705 | – | backward_elimination 145.0431, best_party 85.9430, cost_aware 86.7078, diversity_selection 171.5613, dynamic_selection 266.1876, equal_weights 267.4316, exhaustive_selection 169.4607, forward_selection 170.2674, learned_weights 253.2113, stacking 257.2827, threshold 170.7164, top_k 173.4377 | 25980928 | – |
| 7 | – | – | 0.6538 | 199.6320 | – | – | – |
| 8 | – | – | 0.1351 | 95.0011 | – | 3514368 | – |
| 9 | – | – | 1.3897 | – | backward_elimination 82.4256, best_party 85.2547, cost_aware 82.9688, diversity_selection 84.9171, dynamic_selection 225.6273, equal_weights 186.6128, exhaustive_selection 70.1585, forward_selection 83.9854, learned_weights 301.7668, stacking 223.5790, threshold 71.7881, top_k 70.6288 | 24653824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
