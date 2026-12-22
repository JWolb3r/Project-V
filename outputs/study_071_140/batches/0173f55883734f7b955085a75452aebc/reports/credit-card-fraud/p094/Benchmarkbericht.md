# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59750 | 0.99870 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70188 | 0.99902 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70188 | 0.99902 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61736 | 0.99886 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62763 | 0.99888 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55781 | 0.99867 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.27737 | -0.00077 |
| 3 | backward_elimination | 6 | paired | -0.01367 | -0.00005 |
| 3 | best_party | 6 | paired | -0.01367 | -0.00005 |
| 3 | cost_aware | 6 | paired | -0.01367 | -0.00005 |
| 3 | diversity_selection | 6 | paired | -0.01367 | -0.00005 |
| 3 | dynamic_selection | 6 | paired | -0.17299 | -0.00046 |
| 3 | equal_weights | 6 | paired | -0.17299 | -0.00046 |
| 3 | exhaustive_selection | 6 | paired | -0.01367 | -0.00005 |
| 3 | forward_selection | 6 | paired | -0.01367 | -0.00005 |
| 3 | learned_weights | 6 | paired | -0.01367 | -0.00005 |
| 3 | stacking | 6 | paired | -0.02459 | -0.00009 |
| 3 | threshold | 6 | paired | -0.01367 | -0.00005 |
| 3 | top_k | 6 | paired | -0.01367 | -0.00005 |
| 4 | backward_elimination | 9 | paired | -0.01060 | -0.00004 |
| 4 | best_party | 9 | paired | -0.01060 | -0.00004 |
| 4 | cost_aware | 9 | paired | -0.01060 | -0.00004 |
| 4 | diversity_selection | 9 | paired | -0.01060 | -0.00004 |
| 4 | dynamic_selection | 9 | paired | -0.25751 | -0.00061 |
| 4 | equal_weights | 9 | paired | -0.24724 | -0.00060 |
| 4 | exhaustive_selection | 9 | paired | -0.01060 | -0.00004 |
| 4 | forward_selection | 9 | paired | -0.01060 | -0.00004 |
| 4 | learned_weights | 9 | paired | -0.01060 | -0.00004 |
| 4 | stacking | 9 | paired | -0.01604 | -0.00005 |
| 4 | threshold | 9 | paired | -0.01060 | -0.00004 |
| 4 | top_k | 9 | paired | -0.01060 | -0.00004 |
| 5 | backward_elimination | 1 | paired | -0.01604 | -0.00005 |
| 5 | best_party | 1 | paired | -0.01604 | -0.00005 |
| 5 | cost_aware | 1 | paired | -0.01604 | -0.00005 |
| 5 | diversity_selection | 1 | paired | -0.01604 | -0.00005 |
| 5 | dynamic_selection | 1 | paired | -0.03292 | -0.00011 |
| 5 | equal_weights | 1 | paired | -0.03292 | -0.00011 |
| 5 | exhaustive_selection | 1 | paired | -0.01604 | -0.00005 |
| 5 | forward_selection | 1 | paired | -0.01604 | -0.00005 |
| 5 | learned_weights | 1 | paired | -0.01604 | -0.00005 |
| 5 | stacking | 1 | paired | -0.02157 | -0.00007 |
| 5 | threshold | 1 | paired | -0.03292 | -0.00011 |
| 5 | top_k | 1 | paired | -0.01604 | -0.00005 |
| 7 | – | 1 | paired | -0.03590 | -0.00012 |
| 8 | – | 9 | paired | -0.31706 | -0.00081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21011 | -0.00057 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01906 | -0.00006 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15105 | -0.00039 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15447 | -0.00039 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02073 | -0.00007 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2530 | 0.0995 | – | – | – |
| 2 | – | – | 0.0131 | 0.0858 | – | – | – |
| 3 | – | – | 1.6951 | – | backward_elimination 0.0397, best_party 0.0349, cost_aware 0.0358, diversity_selection 0.0346, dynamic_selection 0.0756, equal_weights 0.0687, exhaustive_selection 0.0348, forward_selection 0.0358, learned_weights 0.0691, stacking 0.0678, threshold 0.0354, top_k 0.0336 | – | – |
| 4 | – | – | 1.7410 | – | backward_elimination 0.0362, best_party 0.0345, cost_aware 0.0335, diversity_selection 0.0340, dynamic_selection 0.0695, equal_weights 0.0675, exhaustive_selection 0.0338, forward_selection 0.0341, learned_weights 0.0671, stacking 0.0695, threshold 0.0346, top_k 0.0336 | – | – |
| 5 | – | – | 1.6007 | – | backward_elimination 0.0359, best_party 0.0331, cost_aware 0.0343, diversity_selection 0.0342, dynamic_selection 0.0723, equal_weights 0.0670, exhaustive_selection 0.0335, forward_selection 0.0349, learned_weights 0.0682, stacking 0.0677, threshold 0.0669, top_k 0.0385 | – | – |
| 6 | – | – | 1.2540 | 0.0894 | – | – | – |
| 7 | – | – | 0.0106 | 0.0828 | – | – | – |
| 8 | – | – | 0.0109 | 0.0817 | – | – | – |
| 9 | – | – | 1.2779 | 0.1016 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
