# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76902 | 0.99916 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68453 | 0.99898 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81514 | 0.99928 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69330 | 0.99900 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71851 | 0.99905 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79710 | 0.99921 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.03590 | -0.00012 |
| 1 | best_party | 9 | paired | -0.03590 | -0.00012 |
| 1 | cost_aware | 9 | paired | -0.03590 | -0.00012 |
| 1 | diversity_selection | 9 | paired | -0.03590 | -0.00012 |
| 1 | dynamic_selection | 9 | paired | -0.11037 | -0.00032 |
| 1 | equal_weights | 9 | paired | -0.10585 | -0.00032 |
| 1 | exhaustive_selection | 9 | paired | -0.03590 | -0.00012 |
| 1 | forward_selection | 9 | paired | -0.03590 | -0.00012 |
| 1 | learned_weights | 9 | paired | -0.03590 | -0.00012 |
| 1 | stacking | 9 | paired | -0.03590 | -0.00012 |
| 1 | threshold | 9 | paired | -0.03590 | -0.00012 |
| 1 | top_k | 9 | paired | -0.03590 | -0.00012 |
| 2 | – | 7 | paired | -0.01604 | -0.00005 |
| 3 | – | 9 | paired | -0.03590 | -0.00012 |
| 5 | backward_elimination | 4 | paired | -0.02208 | -0.00009 |
| 5 | best_party | 4 | paired | -0.02208 | -0.00009 |
| 5 | cost_aware | 4 | paired | -0.02208 | -0.00009 |
| 5 | diversity_selection | 4 | paired | -0.02208 | -0.00009 |
| 5 | dynamic_selection | 4 | paired | -0.19034 | -0.00049 |
| 5 | equal_weights | 4 | paired | -0.13267 | -0.00037 |
| 5 | exhaustive_selection | 4 | paired | -0.02208 | -0.00009 |
| 5 | forward_selection | 4 | paired | -0.02208 | -0.00009 |
| 5 | learned_weights | 4 | paired | -0.02208 | -0.00009 |
| 5 | stacking | 4 | paired | -0.03590 | -0.00012 |
| 5 | threshold | 4 | paired | -0.05973 | -0.00019 |
| 5 | top_k | 4 | paired | -0.02208 | -0.00009 |
| 6 | backward_elimination | 7 | paired | -0.01604 | -0.00005 |
| 6 | best_party | 7 | paired | -0.01604 | -0.00005 |
| 6 | cost_aware | 7 | paired | -0.01604 | -0.00005 |
| 6 | diversity_selection | 7 | paired | -0.01604 | -0.00005 |
| 6 | dynamic_selection | 7 | paired | -0.18157 | -0.00047 |
| 6 | equal_weights | 7 | paired | -0.15636 | -0.00042 |
| 6 | exhaustive_selection | 7 | paired | -0.01604 | -0.00005 |
| 6 | forward_selection | 7 | paired | -0.01604 | -0.00005 |
| 6 | learned_weights | 7 | paired | -0.01604 | -0.00005 |
| 6 | stacking | 7 | paired | -0.03875 | -0.00012 |
| 6 | threshold | 7 | paired | -0.01604 | -0.00005 |
| 6 | top_k | 7 | paired | -0.01604 | -0.00005 |
| 8 | – | 4 | paired | -0.07777 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03722 | -0.00012 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04324 | -0.00015 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03685 | -0.00012 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13162 | -0.00037 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16076 | -0.00043 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2235 | – | backward_elimination 0.0362, best_party 0.0356, cost_aware 0.0355, diversity_selection 0.0367, dynamic_selection 0.1068, equal_weights 0.0998, exhaustive_selection 0.0347, forward_selection 0.0364, learned_weights 0.1010, stacking 0.0977, threshold 0.0340, top_k 0.0340 | – | – |
| 2 | – | – | 0.0156 | 0.1047 | – | – | – |
| 3 | – | – | 0.0121 | 0.0846 | – | – | – |
| 4 | – | – | 1.4162 | 0.1245 | – | – | – |
| 5 | – | – | 2.7787 | – | backward_elimination 0.0363, best_party 0.0330, cost_aware 0.0345, diversity_selection 0.0343, dynamic_selection 0.1041, equal_weights 0.0982, exhaustive_selection 0.0338, forward_selection 0.0344, learned_weights 0.0967, stacking 0.0970, threshold 0.0666, top_k 0.0356 | – | – |
| 6 | – | – | 2.1129 | – | backward_elimination 0.0362, best_party 0.0340, cost_aware 0.0335, diversity_selection 0.0327, dynamic_selection 0.1128, equal_weights 0.1033, exhaustive_selection 0.0345, forward_selection 0.0356, learned_weights 0.1109, stacking 0.1111, threshold 0.0356, top_k 0.0349 | – | – |
| 7 | – | – | 1.2772 | 0.0915 | – | – | – |
| 8 | – | – | 0.0159 | 0.0937 | – | – | – |
| 9 | – | – | 1.4056 | 0.1056 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
