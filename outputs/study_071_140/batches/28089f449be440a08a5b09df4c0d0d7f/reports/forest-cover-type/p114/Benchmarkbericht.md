# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18928 | 0.49538 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23083 | 0.64076 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19009 | 0.59383 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52316 | 0.71790 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.67250 |
| 4 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.10659 | 0.49057 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22877 | 0.63736 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18579 | 0.59548 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30179 | 0.66801 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50461 | 0.71619 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30180 | 0.66802 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26080 | 0.63940 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.20608 | 0.59911 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49735 | 0.71027 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31355 | 0.67073 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19239 | 0.53685 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.31174 | -0.21678 |
| 3 | backward_elimination | 2 | paired | -0.18167 | -0.04172 |
| 3 | best_party | 2 | paired | -0.18167 | -0.04172 |
| 3 | cost_aware | 2 | paired | -0.18167 | -0.04172 |
| 3 | diversity_selection | 2 | paired | -0.18167 | -0.04172 |
| 3 | dynamic_selection | 2 | paired | -0.26629 | -0.07346 |
| 3 | equal_weights | 2 | paired | -0.30703 | -0.12038 |
| 3 | exhaustive_selection | 2 | paired | -0.18167 | -0.04172 |
| 3 | forward_selection | 2 | paired | -0.18167 | -0.04172 |
| 3 | learned_weights | 2 | paired | -0.18167 | -0.04172 |
| 3 | stacking | 2 | paired | +0.02604 | +0.00368 |
| 3 | threshold | 2 | paired | -0.18167 | -0.04172 |
| 3 | top_k | 2 | paired | -0.18167 | -0.04172 |
| 4 | – | 2 | paired | -0.39053 | -0.22364 |
| 5 | backward_elimination | 8 | paired | -0.19295 | -0.04689 |
| 5 | best_party | 8 | paired | -0.19295 | -0.04689 |
| 5 | cost_aware | 8 | paired | -0.19295 | -0.04689 |
| 5 | diversity_selection | 8 | paired | -0.19295 | -0.04689 |
| 5 | dynamic_selection | 8 | paired | -0.26597 | -0.07755 |
| 5 | equal_weights | 8 | paired | -0.30895 | -0.11943 |
| 5 | exhaustive_selection | 8 | paired | -0.19295 | -0.04689 |
| 5 | forward_selection | 8 | paired | -0.19295 | -0.04689 |
| 5 | learned_weights | 8 | paired | -0.19295 | -0.04690 |
| 5 | stacking | 8 | paired | +0.00987 | +0.00127 |
| 5 | threshold | 8 | paired | -0.19295 | -0.04689 |
| 5 | top_k | 8 | paired | -0.19295 | -0.04689 |
| 6 | backward_elimination | 7 | paired | -0.18748 | -0.04143 |
| 6 | best_party | 7 | paired | -0.18748 | -0.04143 |
| 6 | cost_aware | 7 | paired | -0.18748 | -0.04143 |
| 6 | diversity_selection | 7 | paired | -0.18748 | -0.04143 |
| 6 | dynamic_selection | 7 | paired | -0.24022 | -0.07276 |
| 6 | equal_weights | 7 | paired | -0.29494 | -0.11305 |
| 6 | exhaustive_selection | 7 | paired | -0.18748 | -0.04143 |
| 6 | forward_selection | 7 | paired | -0.18748 | -0.04143 |
| 6 | learned_weights | 7 | paired | -0.18748 | -0.04143 |
| 6 | stacking | 7 | paired | -0.00367 | -0.00188 |
| 6 | threshold | 7 | paired | -0.18748 | -0.04143 |
| 6 | top_k | 7 | paired | -0.18748 | -0.04143 |
| 9 | – | 8 | paired | -0.30235 | -0.17807 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30364 | -0.11762 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.33487 | -0.20616 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25749 | -0.07459 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01074 | +0.00102 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0510 | 0.1906 | – | – | – |
| 2 | – | – | 131.6712 | 0.3080 | – | – | – |
| 3 | – | – | 38.0373 | – | backward_elimination 0.1077, best_party 0.0972, cost_aware 0.1004, diversity_selection 0.1029, dynamic_selection 0.4740, equal_weights 0.4152, exhaustive_selection 0.0902, forward_selection 0.0953, learned_weights 0.4203, stacking 0.4470, threshold 0.0893, top_k 0.0927 | – | – |
| 4 | – | – | 0.0398 | 0.2002 | – | – | – |
| 5 | – | – | 31.5040 | – | backward_elimination 0.1069, best_party 0.0960, cost_aware 0.0955, diversity_selection 0.0980, dynamic_selection 0.4426, equal_weights 0.4619, exhaustive_selection 0.0937, forward_selection 0.1155, learned_weights 0.6144, stacking 0.6139, threshold 0.1304, top_k 0.1261 | – | – |
| 6 | – | – | 36.4725 | – | backward_elimination 0.1398, best_party 0.1137, cost_aware 0.1163, diversity_selection 0.1181, dynamic_selection 0.6170, equal_weights 0.5138, exhaustive_selection 0.1022, forward_selection 0.1018, learned_weights 0.4973, stacking 0.5199, threshold 0.1049, top_k 0.1095 | – | – |
| 7 | – | – | 136.0293 | 0.2589 | – | – | – |
| 8 | – | – | 143.9934 | 0.3316 | – | – | – |
| 9 | – | – | 0.0465 | 0.1877 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
