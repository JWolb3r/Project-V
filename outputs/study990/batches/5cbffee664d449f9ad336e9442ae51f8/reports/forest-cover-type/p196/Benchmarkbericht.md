# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80212 |
| 3 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67115 | 0.77602 |
| 3 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80212 |
| 3 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80212 |
| 3 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70106 | 0.81178 |
| 3 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70209 | 0.80738 |
| 3 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80212 |
| 3 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80212 |
| 3 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71027 | 0.80289 |
| 3 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.75689 | 0.82222 |
| 3 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67115 | 0.77602 |
| 3 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80212 |
| 4 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37542 | 0.56018 |
| 5 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.45304 | 0.60311 |
| 6 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73121 | 0.83884 |
| 6 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71702 | 0.82688 |
| 6 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71702 | 0.82688 |
| 6 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73121 | 0.83884 |
| 6 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73015 | 0.84140 |
| 6 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70651 | 0.82626 |
| 6 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73121 | 0.83884 |
| 6 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73121 | 0.83884 |
| 6 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73091 | 0.83542 |
| 6 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77484 | 0.85102 |
| 6 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71702 | 0.82688 |
| 6 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73121 | 0.83884 |
| 7 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74741 | 0.84193 |
| 7 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73553 | 0.84110 |
| 7 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73553 | 0.84110 |
| 7 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74741 | 0.84193 |
| 7 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74969 | 0.84694 |
| 7 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71439 | 0.82394 |
| 7 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74741 | 0.84193 |
| 7 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74741 | 0.84193 |
| 7 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74295 | 0.84291 |
| 7 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78580 | 0.85833 |
| 7 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73553 | 0.84110 |
| 7 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74741 | 0.84193 |
| 8 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54435 | 0.64520 |
| 9 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.15756 | -0.11995 |
| 3 | best_party | 1 | paired | -0.19348 | -0.14605 |
| 3 | cost_aware | 1 | paired | -0.15756 | -0.11995 |
| 3 | diversity_selection | 1 | paired | -0.15756 | -0.11995 |
| 3 | dynamic_selection | 1 | paired | -0.16357 | -0.11030 |
| 3 | equal_weights | 1 | paired | -0.16253 | -0.11470 |
| 3 | exhaustive_selection | 1 | paired | -0.15756 | -0.11995 |
| 3 | forward_selection | 1 | paired | -0.15756 | -0.11995 |
| 3 | learned_weights | 1 | paired | -0.15436 | -0.11919 |
| 3 | stacking | 1 | paired | -0.10774 | -0.09985 |
| 3 | threshold | 1 | paired | -0.19348 | -0.14605 |
| 3 | top_k | 1 | paired | -0.15756 | -0.11995 |
| 4 | – | 9 | paired | -0.49091 | -0.36053 |
| 5 | – | 1 | paired | -0.41159 | -0.31897 |
| 6 | backward_elimination | 9 | paired | -0.13511 | -0.08187 |
| 6 | best_party | 9 | paired | -0.14930 | -0.09384 |
| 6 | cost_aware | 9 | paired | -0.14930 | -0.09384 |
| 6 | diversity_selection | 9 | paired | -0.13511 | -0.08187 |
| 6 | dynamic_selection | 9 | paired | -0.13617 | -0.07932 |
| 6 | equal_weights | 9 | paired | -0.15981 | -0.09446 |
| 6 | exhaustive_selection | 9 | paired | -0.13511 | -0.08187 |
| 6 | forward_selection | 9 | paired | -0.13511 | -0.08187 |
| 6 | learned_weights | 9 | paired | -0.13541 | -0.08530 |
| 6 | stacking | 9 | paired | -0.09148 | -0.06970 |
| 6 | threshold | 9 | paired | -0.14930 | -0.09384 |
| 6 | top_k | 9 | paired | -0.13511 | -0.08187 |
| 7 | backward_elimination | 2 | paired | -0.11716 | -0.07829 |
| 7 | best_party | 2 | paired | -0.12904 | -0.07912 |
| 7 | cost_aware | 2 | paired | -0.12904 | -0.07912 |
| 7 | diversity_selection | 2 | paired | -0.11716 | -0.07829 |
| 7 | dynamic_selection | 2 | paired | -0.11488 | -0.07328 |
| 7 | equal_weights | 2 | paired | -0.15018 | -0.09628 |
| 7 | exhaustive_selection | 2 | paired | -0.11716 | -0.07829 |
| 7 | forward_selection | 2 | paired | -0.11716 | -0.07829 |
| 7 | learned_weights | 2 | paired | -0.12162 | -0.07730 |
| 7 | stacking | 2 | paired | -0.07877 | -0.06188 |
| 7 | threshold | 2 | paired | -0.12904 | -0.07912 |
| 7 | top_k | 2 | paired | -0.11716 | -0.07829 |
| 8 | – | 2 | paired | -0.32022 | -0.27502 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13821 | -0.08763 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09266 | -0.07714 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15751 | -0.10181 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14530 | -0.09764 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.40757 | -0.31817 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15727 | -0.10634 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13713 | -0.09393 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15727 | -0.10634 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6930 | 234.4119 | – | – | – |
| 2 | – | – | 1.7456 | 258.0960 | – | – | – |
| 3 | – | – | 2.7207 | – | backward_elimination 372.2768, best_party 198.1326, cost_aware 363.8462, diversity_selection 360.3981, dynamic_selection 477.7893, equal_weights 575.7216, exhaustive_selection 386.1431, forward_selection 376.3105, learned_weights 542.1600, stacking 559.5076, threshold 182.6582, top_k 368.7675 | 18198528 | – |
| 4 | – | – | 0.2174 | 144.2983 | – | 12443648 | – |
| 5 | – | – | 0.3109 | 142.4050 | – | 15204352 | – |
| 6 | – | – | 2.5658 | – | backward_elimination 380.5060, best_party 184.3686, cost_aware 177.8718, diversity_selection 369.9278, dynamic_selection 553.0335, equal_weights 536.7027, exhaustive_selection 366.1751, forward_selection 346.8968, learned_weights 552.7861, stacking 531.8237, threshold 172.4473, top_k 364.0148 | 18460672 | – |
| 7 | – | – | 2.5318 | – | backward_elimination 390.9242, best_party 179.2515, cost_aware 181.2824, diversity_selection 386.2252, dynamic_selection 558.5267, equal_weights 545.9618, exhaustive_selection 371.8188, forward_selection 390.7029, learned_weights 524.4254, stacking 531.9877, threshold 178.0919, top_k 345.1763 | 20566016 | – |
| 8 | – | – | 0.2361 | 141.7714 | – | 13443072 | – |
| 9 | – | – | 2.0623 | 217.7619 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
