# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59743 | 0.88267 |
| 3 | bank-marketing | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 4 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 4 | bank-marketing | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 4 | bank-marketing | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 4 | bank-marketing | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 4 | bank-marketing | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52184 | 0.88621 |
| 4 | bank-marketing | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55691 | 0.88698 |
| 4 | bank-marketing | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 4 | bank-marketing | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 4 | bank-marketing | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59176 | 0.88621 |
| 4 | bank-marketing | knn | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59176 | 0.88621 |
| 4 | bank-marketing | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55691 | 0.88698 |
| 4 | bank-marketing | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62780 | 0.88035 |
| 5 | bank-marketing | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 6 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 7 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 7 | bank-marketing | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 7 | bank-marketing | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 7 | bank-marketing | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 7 | bank-marketing | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52761 | 0.88676 |
| 7 | bank-marketing | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56460 | 0.88953 |
| 7 | bank-marketing | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 7 | bank-marketing | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 7 | bank-marketing | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58403 | 0.88743 |
| 7 | bank-marketing | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56460 | 0.88953 |
| 7 | bank-marketing | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56460 | 0.88953 |
| 7 | bank-marketing | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60213 | 0.88101 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 9 | bank-marketing | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 9 | bank-marketing | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 9 | bank-marketing | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 9 | bank-marketing | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49706 | 0.88411 |
| 9 | bank-marketing | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52474 | 0.88488 |
| 9 | bank-marketing | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 9 | bank-marketing | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |
| 9 | bank-marketing | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55655 | 0.88588 |
| 9 | bank-marketing | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53062 | 0.88477 |
| 9 | bank-marketing | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52474 | 0.88488 |
| 9 | bank-marketing | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59138 | 0.88190 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01740 | -0.00221 |
| 3 | – | 8 | paired | -0.01178 | -0.00553 |
| 4 | backward_elimination | 1 | paired | +0.01297 | -0.00453 |
| 4 | best_party | 1 | paired | +0.01297 | -0.00453 |
| 4 | cost_aware | 1 | paired | +0.01297 | -0.00453 |
| 4 | diversity_selection | 1 | paired | +0.01297 | -0.00453 |
| 4 | dynamic_selection | 1 | paired | -0.09299 | +0.00133 |
| 4 | equal_weights | 1 | paired | -0.05792 | +0.00210 |
| 4 | exhaustive_selection | 1 | paired | +0.01297 | -0.00453 |
| 4 | forward_selection | 1 | paired | +0.01297 | -0.00453 |
| 4 | learned_weights | 1 | paired | -0.02307 | +0.00133 |
| 4 | stacking | 1 | paired | -0.02307 | +0.00133 |
| 4 | threshold | 1 | paired | -0.05792 | +0.00210 |
| 4 | top_k | 1 | paired | +0.01297 | -0.00453 |
| 5 | – | 6 | paired | -0.03502 | -0.00520 |
| 7 | backward_elimination | 8 | paired | -0.01178 | -0.00553 |
| 7 | best_party | 8 | paired | -0.01178 | -0.00553 |
| 7 | cost_aware | 8 | paired | -0.01178 | -0.00553 |
| 7 | diversity_selection | 8 | paired | -0.01178 | -0.00553 |
| 7 | dynamic_selection | 8 | paired | -0.08630 | +0.00022 |
| 7 | equal_weights | 8 | paired | -0.04931 | +0.00299 |
| 7 | exhaustive_selection | 8 | paired | -0.01178 | -0.00553 |
| 7 | forward_selection | 8 | paired | -0.01178 | -0.00553 |
| 7 | learned_weights | 8 | paired | -0.02988 | +0.00088 |
| 7 | stacking | 8 | paired | -0.04931 | +0.00299 |
| 7 | threshold | 8 | paired | -0.04931 | +0.00299 |
| 7 | top_k | 8 | paired | -0.01178 | -0.00553 |
| 9 | backward_elimination | 6 | paired | -0.03502 | -0.00520 |
| 9 | best_party | 6 | paired | -0.03502 | -0.00520 |
| 9 | cost_aware | 6 | paired | -0.03502 | -0.00520 |
| 9 | diversity_selection | 6 | paired | -0.03502 | -0.00520 |
| 9 | dynamic_selection | 6 | paired | -0.12933 | -0.00299 |
| 9 | equal_weights | 6 | paired | -0.10166 | -0.00221 |
| 9 | exhaustive_selection | 6 | paired | -0.03502 | -0.00520 |
| 9 | forward_selection | 6 | paired | -0.03502 | -0.00520 |
| 9 | learned_weights | 6 | paired | -0.06984 | -0.00122 |
| 9 | stacking | 6 | paired | -0.09578 | -0.00232 |
| 9 | threshold | 6 | paired | -0.10166 | -0.00221 |
| 9 | top_k | 6 | paired | -0.03502 | -0.00520 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06963 | +0.00096 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04093 | +0.00033 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06963 | +0.00096 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02140 | -0.00431 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10287 | -0.00048 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05606 | +0.00066 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01128 | -0.00509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1672 | 1.3380 | – | – | – |
| 2 | – | – | 0.0302 | 0.9786 | – | 704512 | – |
| 3 | – | – | 0.0268 | 0.9017 | – | 20480 | – |
| 4 | – | – | 0.1472 | – | backward_elimination 0.6479, best_party 0.9663, cost_aware 0.9262, diversity_selection 0.9399, dynamic_selection 1.8642, equal_weights 1.9443, exhaustive_selection 0.9203, forward_selection 0.9399, learned_weights 1.4449, stacking 1.2592, threshold 1.4358, top_k 0.6008 | 5746688 | – |
| 5 | – | – | 0.0291 | 0.8947 | – | 811008 | – |
| 6 | – | – | 0.1385 | 1.3486 | – | – | – |
| 7 | – | – | 0.1646 | – | backward_elimination 0.6448, best_party 0.6259, cost_aware 0.6097, diversity_selection 0.6152, dynamic_selection 1.2622, equal_weights 1.2607, exhaustive_selection 0.6323, forward_selection 0.6309, learned_weights 1.2901, stacking 1.2675, threshold 1.2939, top_k 0.6386 | 5730304 | – |
| 8 | – | – | 0.1714 | 1.4469 | – | – | – |
| 9 | – | – | 0.1546 | – | backward_elimination 0.6034, best_party 0.5720, cost_aware 0.5820, diversity_selection 0.6183, dynamic_selection 1.7310, equal_weights 2.0064, exhaustive_selection 0.9046, forward_selection 1.1087, learned_weights 2.4944, stacking 2.5362, threshold 2.2890, top_k 0.9149 | 6000640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
