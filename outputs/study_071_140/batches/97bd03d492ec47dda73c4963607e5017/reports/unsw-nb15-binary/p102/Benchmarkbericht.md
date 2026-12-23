# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68306 | 0.69379 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83164 | 0.84277 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84290 | 0.85344 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82584 | 0.83643 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82360 | 0.83490 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82804 | 0.83892 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86308 | 0.87440 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82170 | 0.83405 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.83713 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84777 | 0.86133 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84777 | 0.86133 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.83713 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82905 | 0.83906 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81257 | 0.82215 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.83713 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.83713 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84539 | 0.85833 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83670 | 0.84827 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.83713 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.83713 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83736 | 0.84840 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81501 | 0.82658 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81501 | 0.82658 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83736 | 0.84840 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82260 | 0.83222 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81605 | 0.82559 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83736 | 0.84840 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83736 | 0.84840 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83493 | 0.84580 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82754 | 0.83795 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83736 | 0.84840 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83736 | 0.84840 |
| 9 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73094 | 0.75414 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.18295 | -0.18141 |
| 3 | backward_elimination | 7 | paired | -0.00276 | -0.00074 |
| 3 | best_party | 7 | paired | -0.03420 | -0.03237 |
| 3 | cost_aware | 7 | paired | -0.00276 | -0.00074 |
| 3 | diversity_selection | 7 | paired | -0.00276 | -0.00074 |
| 3 | dynamic_selection | 7 | paired | -0.02294 | -0.02170 |
| 3 | equal_weights | 7 | paired | -0.04000 | -0.03871 |
| 3 | exhaustive_selection | 7 | paired | -0.00276 | -0.00074 |
| 3 | forward_selection | 7 | paired | -0.00276 | -0.00074 |
| 3 | learned_weights | 7 | paired | -0.04224 | -0.04024 |
| 3 | stacking | 7 | paired | -0.03780 | -0.03622 |
| 3 | threshold | 7 | paired | -0.00276 | -0.00074 |
| 3 | top_k | 7 | paired | -0.00276 | -0.00074 |
| 5 | – | 7 | paired | -0.04414 | -0.04109 |
| 6 | backward_elimination | 1 | paired | -0.03897 | -0.03826 |
| 6 | best_party | 1 | paired | -0.01841 | -0.01406 |
| 6 | cost_aware | 1 | paired | -0.01841 | -0.01406 |
| 6 | diversity_selection | 1 | paired | -0.03897 | -0.03826 |
| 6 | dynamic_selection | 1 | paired | -0.03713 | -0.03633 |
| 6 | equal_weights | 1 | paired | -0.05361 | -0.05324 |
| 6 | exhaustive_selection | 1 | paired | -0.03897 | -0.03826 |
| 6 | forward_selection | 1 | paired | -0.03897 | -0.03826 |
| 6 | learned_weights | 1 | paired | -0.02079 | -0.01706 |
| 6 | stacking | 1 | paired | -0.02948 | -0.02712 |
| 6 | threshold | 1 | paired | -0.03897 | -0.03826 |
| 6 | top_k | 1 | paired | -0.03897 | -0.03826 |
| 8 | backward_elimination | 4 | paired | -0.02865 | -0.02679 |
| 8 | best_party | 4 | paired | -0.05100 | -0.04861 |
| 8 | cost_aware | 4 | paired | -0.05100 | -0.04861 |
| 8 | diversity_selection | 4 | paired | -0.02865 | -0.02679 |
| 8 | dynamic_selection | 4 | paired | -0.04341 | -0.04297 |
| 8 | equal_weights | 4 | paired | -0.04996 | -0.04960 |
| 8 | exhaustive_selection | 4 | paired | -0.02865 | -0.02679 |
| 8 | forward_selection | 4 | paired | -0.02865 | -0.02679 |
| 8 | learned_weights | 4 | paired | -0.03108 | -0.02939 |
| 8 | stacking | 4 | paired | -0.03847 | -0.03724 |
| 8 | threshold | 4 | paired | -0.02865 | -0.02679 |
| 8 | top_k | 4 | paired | -0.02865 | -0.02679 |
| 9 | – | 1 | paired | -0.13524 | -0.12125 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12078 | -0.11458 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02346 | -0.02193 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02346 | -0.02193 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03453 | -0.03168 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02346 | -0.02193 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02346 | -0.02193 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04786 | -0.04718 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03137 | -0.02890 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03449 | -0.03367 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03525 | -0.03353 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02346 | -0.02193 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02346 | -0.02193 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02406 | -0.02114 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.6334 | 0.3733 | – | – | – |
| 2 | – | – | 0.0092 | 0.1487 | – | – | – |
| 3 | – | – | 3.4497 | – | backward_elimination 0.4962, best_party 0.2670, cost_aware 0.4010, diversity_selection 0.4136, dynamic_selection 0.5506, equal_weights 0.4963, exhaustive_selection 0.3666, forward_selection 0.3252, learned_weights 0.4718, stacking 0.5477, threshold 0.4362, top_k 0.4376 | – | – |
| 4 | – | – | 6.1595 | 0.4964 | – | – | – |
| 5 | – | – | 0.0071 | 0.1334 | – | – | – |
| 6 | – | – | 2.8820 | – | backward_elimination 0.3523, best_party 0.2837, cost_aware 0.2490, diversity_selection 0.3537, dynamic_selection 0.5215, equal_weights 0.4987, exhaustive_selection 0.3470, forward_selection 0.3260, learned_weights 0.4584, stacking 0.4995, threshold 0.3810, top_k 0.3684 | – | – |
| 7 | – | – | 9.8713 | 0.3932 | – | – | – |
| 8 | – | – | 2.5142 | – | backward_elimination 0.3646, best_party 0.1596, cost_aware 0.1538, diversity_selection 0.4253, dynamic_selection 0.4868, equal_weights 0.4494, exhaustive_selection 0.3950, forward_selection 0.4172, learned_weights 0.5073, stacking 0.5044, threshold 0.3736, top_k 0.4115 | – | – |
| 9 | – | – | 0.0109 | 0.1673 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
