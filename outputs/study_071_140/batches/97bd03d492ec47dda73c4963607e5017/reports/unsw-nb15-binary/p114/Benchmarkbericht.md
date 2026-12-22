# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51687 | 0.67725 |
| 3 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69793 | 0.70361 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76366 | 0.76940 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84098 | 0.85189 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84483 | 0.85760 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77855 | 0.78589 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84859 | 0.86006 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84159 | 0.85280 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86407 | 0.87520 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81999 | 0.82794 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81999 | 0.82794 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86671 | 0.87865 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88388 | 0.89604 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87225 | 0.88407 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86407 | 0.87520 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86407 | 0.87520 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81999 | 0.82794 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86103 | 0.87148 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81999 | 0.82794 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86407 | 0.87520 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86735 | 0.87961 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81890 | 0.82682 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81890 | 0.82682 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83691 | 0.84652 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89451 | 0.90974 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88187 | 0.89580 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83691 | 0.84652 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81890 | 0.82682 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81890 | 0.82682 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84626 | 0.85615 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81959 | 0.82862 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86735 | 0.87961 |
| 9 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78408 | 0.79548 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.34897 | -0.19789 |
| 3 | – | 1 | paired | -0.16825 | -0.17179 |
| 6 | backward_elimination | 4 | paired | -0.02442 | -0.02239 |
| 6 | best_party | 4 | paired | -0.10235 | -0.10579 |
| 6 | cost_aware | 4 | paired | -0.02442 | -0.02239 |
| 6 | diversity_selection | 4 | paired | -0.02442 | -0.02239 |
| 6 | dynamic_selection | 4 | paired | -0.02503 | -0.02330 |
| 6 | equal_weights | 4 | paired | -0.02118 | -0.01759 |
| 6 | exhaustive_selection | 4 | paired | -0.02442 | -0.02239 |
| 6 | forward_selection | 4 | paired | -0.02442 | -0.02239 |
| 6 | learned_weights | 4 | paired | -0.08746 | -0.08931 |
| 6 | stacking | 4 | paired | -0.01742 | -0.01514 |
| 6 | threshold | 4 | paired | -0.02442 | -0.02239 |
| 6 | top_k | 4 | paired | -0.02442 | -0.02239 |
| 7 | backward_elimination | 1 | paired | -0.00211 | -0.00019 |
| 7 | best_party | 1 | paired | -0.04619 | -0.04745 |
| 7 | cost_aware | 1 | paired | -0.04619 | -0.04745 |
| 7 | diversity_selection | 1 | paired | +0.00053 | +0.00326 |
| 7 | dynamic_selection | 1 | paired | +0.01770 | +0.02065 |
| 7 | equal_weights | 1 | paired | +0.00607 | +0.00868 |
| 7 | exhaustive_selection | 1 | paired | -0.00211 | -0.00019 |
| 7 | forward_selection | 1 | paired | -0.00211 | -0.00019 |
| 7 | learned_weights | 1 | paired | -0.04619 | -0.04745 |
| 7 | stacking | 1 | paired | -0.00515 | -0.00391 |
| 7 | threshold | 1 | paired | -0.04619 | -0.04745 |
| 7 | top_k | 1 | paired | -0.00211 | -0.00019 |
| 8 | backward_elimination | 5 | paired | +0.00151 | +0.00447 |
| 8 | best_party | 5 | paired | -0.04694 | -0.04832 |
| 8 | cost_aware | 5 | paired | -0.04694 | -0.04832 |
| 8 | diversity_selection | 5 | paired | -0.02893 | -0.02862 |
| 8 | dynamic_selection | 5 | paired | +0.02867 | +0.03460 |
| 8 | equal_weights | 5 | paired | +0.01603 | +0.02066 |
| 8 | exhaustive_selection | 5 | paired | -0.02893 | -0.02862 |
| 8 | forward_selection | 5 | paired | -0.04694 | -0.04832 |
| 8 | learned_weights | 5 | paired | -0.04694 | -0.04832 |
| 8 | stacking | 5 | paired | -0.01958 | -0.01899 |
| 8 | threshold | 5 | paired | -0.04625 | -0.04652 |
| 8 | top_k | 5 | paired | +0.00151 | +0.00447 |
| 9 | – | 4 | paired | -0.08193 | -0.07971 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00834 | -0.00604 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00031 | +0.00392 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.03879 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03918 | -0.03939 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01761 | -0.01592 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01849 | -0.01707 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19972 | -0.14980 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00834 | -0.00604 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06516 | -0.06719 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00711 | +0.01065 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02449 | -0.02364 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01405 | -0.01268 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06019 | -0.06169 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.8345 | 0.4374 | – | – | – |
| 2 | – | – | 0.0076 | 0.1328 | – | – | – |
| 3 | – | – | 0.0109 | 0.1511 | – | – | – |
| 4 | – | – | 5.9423 | 0.4818 | – | – | – |
| 5 | – | – | 12.4388 | 0.5555 | – | – | – |
| 6 | – | – | 3.3777 | – | backward_elimination 0.5954, best_party 0.3044, cost_aware 0.5209, diversity_selection 0.5048, dynamic_selection 0.7477, equal_weights 0.7357, exhaustive_selection 0.6094, forward_selection 0.5029, learned_weights 0.7498, stacking 0.6704, threshold 0.4922, top_k 0.4576 | – | – |
| 7 | – | – | 6.6995 | – | backward_elimination 0.6143, best_party 0.2771, cost_aware 0.2662, diversity_selection 0.4581, dynamic_selection 0.7120, equal_weights 0.7092, exhaustive_selection 0.5583, forward_selection 0.5504, learned_weights 0.6583, stacking 0.7451, threshold 0.2558, top_k 0.5194 | – | – |
| 8 | – | – | 6.9659 | – | backward_elimination 0.5582, best_party 0.2546, cost_aware 0.2655, diversity_selection 0.4795, dynamic_selection 0.7220, equal_weights 0.6929, exhaustive_selection 0.4992, forward_selection 0.2828, learned_weights 0.6811, stacking 0.6677, threshold 0.3442, top_k 0.5684 | – | – |
| 9 | – | – | 0.0113 | 0.1460 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
