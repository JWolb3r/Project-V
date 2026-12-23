# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69330 | 0.99900 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71851 | 0.99905 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76902 | 0.99916 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79710 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68453 | 0.99898 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81514 | 0.99928 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.01604 | -0.00005 |
| 2 | best_party | 3 | paired | -0.01604 | -0.00005 |
| 2 | cost_aware | 3 | paired | -0.01604 | -0.00005 |
| 2 | diversity_selection | 3 | paired | -0.01604 | -0.00005 |
| 2 | dynamic_selection | 3 | paired | -0.18157 | -0.00047 |
| 2 | equal_weights | 3 | paired | -0.15636 | -0.00042 |
| 2 | exhaustive_selection | 3 | paired | -0.01604 | -0.00005 |
| 2 | forward_selection | 3 | paired | -0.01604 | -0.00005 |
| 2 | learned_weights | 3 | paired | -0.01604 | -0.00005 |
| 2 | stacking | 3 | paired | -0.03875 | -0.00012 |
| 2 | threshold | 3 | paired | -0.01604 | -0.00005 |
| 2 | top_k | 3 | paired | -0.01604 | -0.00005 |
| 4 | – | 9 | paired | -0.03590 | -0.00012 |
| 5 | – | 3 | paired | -0.01604 | -0.00005 |
| 6 | backward_elimination | 9 | paired | -0.03590 | -0.00012 |
| 6 | best_party | 9 | paired | -0.03590 | -0.00012 |
| 6 | cost_aware | 9 | paired | -0.03590 | -0.00012 |
| 6 | diversity_selection | 9 | paired | -0.03590 | -0.00012 |
| 6 | dynamic_selection | 9 | paired | -0.11037 | -0.00032 |
| 6 | equal_weights | 9 | paired | -0.10585 | -0.00032 |
| 6 | exhaustive_selection | 9 | paired | -0.03590 | -0.00012 |
| 6 | forward_selection | 9 | paired | -0.03590 | -0.00012 |
| 6 | learned_weights | 9 | paired | -0.03590 | -0.00012 |
| 6 | stacking | 9 | paired | -0.03590 | -0.00012 |
| 6 | threshold | 9 | paired | -0.03590 | -0.00012 |
| 6 | top_k | 9 | paired | -0.03590 | -0.00012 |
| 7 | – | 1 | paired | -0.07777 | -0.00026 |
| 8 | backward_elimination | 1 | paired | -0.02208 | -0.00009 |
| 8 | best_party | 1 | paired | -0.02208 | -0.00009 |
| 8 | cost_aware | 1 | paired | -0.02208 | -0.00009 |
| 8 | diversity_selection | 1 | paired | -0.02208 | -0.00009 |
| 8 | dynamic_selection | 1 | paired | -0.19034 | -0.00049 |
| 8 | equal_weights | 1 | paired | -0.13267 | -0.00037 |
| 8 | exhaustive_selection | 1 | paired | -0.02208 | -0.00009 |
| 8 | forward_selection | 1 | paired | -0.02208 | -0.00009 |
| 8 | learned_weights | 1 | paired | -0.02208 | -0.00009 |
| 8 | stacking | 1 | paired | -0.03590 | -0.00012 |
| 8 | threshold | 1 | paired | -0.05973 | -0.00019 |
| 8 | top_k | 1 | paired | -0.02208 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03722 | -0.00012 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04324 | -0.00015 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13162 | -0.00037 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03685 | -0.00012 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16076 | -0.00043 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5087 | 0.1094 | – | – | – |
| 2 | – | – | 2.1708 | – | backward_elimination 0.0364, best_party 0.0346, cost_aware 0.0334, diversity_selection 0.0334, dynamic_selection 0.1047, equal_weights 0.0940, exhaustive_selection 0.0318, forward_selection 0.0318, learned_weights 0.0975, stacking 0.0942, threshold 0.0322, top_k 0.0336 | – | – |
| 3 | – | – | 1.2934 | 0.0913 | – | – | – |
| 4 | – | – | 0.0120 | 0.0817 | – | – | – |
| 5 | – | – | 0.0151 | 0.1152 | – | – | – |
| 6 | – | – | 2.2059 | – | backward_elimination 0.0355, best_party 0.0334, cost_aware 0.0339, diversity_selection 0.0336, dynamic_selection 0.1043, equal_weights 0.0984, exhaustive_selection 0.0315, forward_selection 0.0335, learned_weights 0.0974, stacking 0.0942, threshold 0.0325, top_k 0.0365 | – | – |
| 7 | – | – | 0.0151 | 0.0980 | – | – | – |
| 8 | – | – | 2.5680 | – | backward_elimination 0.0365, best_party 0.0356, cost_aware 0.0355, diversity_selection 0.0368, dynamic_selection 0.1118, equal_weights 0.1162, exhaustive_selection 0.0346, forward_selection 0.0394, learned_weights 0.0973, stacking 0.0972, threshold 0.0699, top_k 0.0371 | – | – |
| 9 | – | – | 1.3822 | 0.0965 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
