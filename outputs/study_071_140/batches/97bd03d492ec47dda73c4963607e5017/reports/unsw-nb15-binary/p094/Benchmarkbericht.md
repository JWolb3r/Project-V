# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86220 | 0.87152 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87938 | 0.89000 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85961 | 0.86891 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86163 | 0.87091 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85925 | 0.86854 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87637 | 0.88663 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88832 | 0.89993 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86052 | 0.86995 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.87432 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85962 | 0.86903 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86379 | 0.87318 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88023 | 0.89093 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86026 | 0.86957 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86401 | 0.87341 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85967 | 0.86899 |
| 8 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84633 | 0.86508 |
| 9 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81343 | 0.84211 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00676 | -0.00666 |
| 4 | backward_elimination | 3 | paired | -0.00676 | -0.00666 |
| 4 | best_party | 3 | paired | -0.00676 | -0.00666 |
| 4 | cost_aware | 3 | paired | -0.00676 | -0.00666 |
| 4 | diversity_selection | 3 | paired | -0.00676 | -0.00666 |
| 4 | dynamic_selection | 3 | paired | -0.00381 | -0.00367 |
| 4 | equal_weights | 3 | paired | +0.01337 | +0.01481 |
| 4 | exhaustive_selection | 3 | paired | -0.00676 | -0.00666 |
| 4 | forward_selection | 3 | paired | -0.00676 | -0.00666 |
| 4 | learned_weights | 3 | paired | -0.00640 | -0.00628 |
| 4 | stacking | 3 | paired | -0.00438 | -0.00428 |
| 4 | threshold | 3 | paired | -0.00676 | -0.00666 |
| 4 | top_k | 3 | paired | -0.00676 | -0.00666 |
| 5 | backward_elimination | 6 | paired | -0.00622 | -0.00611 |
| 5 | best_party | 6 | paired | -0.00622 | -0.00611 |
| 5 | cost_aware | 6 | paired | -0.00622 | -0.00611 |
| 5 | diversity_selection | 6 | paired | -0.00622 | -0.00611 |
| 5 | dynamic_selection | 6 | paired | +0.01053 | +0.01149 |
| 5 | equal_weights | 6 | paired | +0.02248 | +0.02479 |
| 5 | exhaustive_selection | 6 | paired | -0.00622 | -0.00611 |
| 5 | forward_selection | 6 | paired | -0.00622 | -0.00611 |
| 5 | learned_weights | 6 | paired | -0.00532 | -0.00519 |
| 5 | stacking | 6 | paired | -0.00101 | -0.00082 |
| 5 | threshold | 6 | paired | -0.00622 | -0.00611 |
| 5 | top_k | 6 | paired | -0.00622 | -0.00611 |
| 7 | backward_elimination | 2 | paired | -0.00650 | -0.00640 |
| 7 | best_party | 2 | paired | -0.00650 | -0.00640 |
| 7 | cost_aware | 2 | paired | -0.00650 | -0.00640 |
| 7 | diversity_selection | 2 | paired | -0.00650 | -0.00640 |
| 7 | dynamic_selection | 2 | paired | -0.00239 | -0.00221 |
| 7 | equal_weights | 2 | paired | +0.01405 | +0.01554 |
| 7 | exhaustive_selection | 2 | paired | -0.00650 | -0.00640 |
| 7 | forward_selection | 2 | paired | -0.00650 | -0.00640 |
| 7 | learned_weights | 2 | paired | -0.00592 | -0.00582 |
| 7 | stacking | 2 | paired | -0.00217 | -0.00198 |
| 7 | threshold | 2 | paired | -0.00650 | -0.00640 |
| 7 | top_k | 2 | paired | -0.00650 | -0.00640 |
| 8 | – | 6 | paired | -0.01951 | -0.01006 |
| 9 | – | 2 | paired | -0.05275 | -0.03328 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00252 | -0.00236 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01663 | +0.01838 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02634 | -0.01667 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00588 | -0.00576 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00145 | +0.00187 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00650 | -0.00639 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0077 | 0.3237 | – | – | – |
| 2 | – | – | 6.9390 | 0.3959 | – | – | – |
| 3 | – | – | 6.9461 | 0.4321 | – | – | – |
| 4 | – | – | 3.5963 | – | backward_elimination 0.3626, best_party 0.2685, cost_aware 0.2654, diversity_selection 0.2631, dynamic_selection 0.3808, equal_weights 0.4134, exhaustive_selection 0.2990, forward_selection 0.4043, learned_weights 0.4310, stacking 0.3793, threshold 0.3014, top_k 0.3162 | – | – |
| 5 | – | – | 3.2211 | – | backward_elimination 0.4141, best_party 0.2847, cost_aware 0.2619, diversity_selection 0.2657, dynamic_selection 0.3929, equal_weights 0.3769, exhaustive_selection 0.3253, forward_selection 0.3488, learned_weights 0.4062, stacking 0.4033, threshold 0.2889, top_k 0.2577 | – | – |
| 6 | – | – | 11.2851 | 0.3739 | – | – | – |
| 7 | – | – | 3.5150 | – | backward_elimination 0.2922, best_party 0.3559, cost_aware 0.3215, diversity_selection 0.2796, dynamic_selection 0.4053, equal_weights 0.4434, exhaustive_selection 0.3221, forward_selection 0.2840, learned_weights 0.3655, stacking 0.4145, threshold 0.2886, top_k 0.3031 | – | – |
| 8 | – | – | 0.0065 | 0.1190 | – | – | – |
| 9 | – | – | 0.0098 | 0.1478 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
