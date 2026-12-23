# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59750 | 0.99870 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61736 | 0.99886 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62763 | 0.99888 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55781 | 0.99867 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70188 | 0.99902 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70188 | 0.99902 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01604 | -0.00005 |
| 1 | best_party | 2 | paired | -0.01604 | -0.00005 |
| 1 | cost_aware | 2 | paired | -0.01604 | -0.00005 |
| 1 | diversity_selection | 2 | paired | -0.01604 | -0.00005 |
| 1 | dynamic_selection | 2 | paired | -0.03292 | -0.00011 |
| 1 | equal_weights | 2 | paired | -0.03292 | -0.00011 |
| 1 | exhaustive_selection | 2 | paired | -0.01604 | -0.00005 |
| 1 | forward_selection | 2 | paired | -0.01604 | -0.00005 |
| 1 | learned_weights | 2 | paired | -0.01604 | -0.00005 |
| 1 | stacking | 2 | paired | -0.02157 | -0.00007 |
| 1 | threshold | 2 | paired | -0.03292 | -0.00011 |
| 1 | top_k | 2 | paired | -0.01604 | -0.00005 |
| 3 | – | 6 | paired | -0.27737 | -0.00077 |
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
| 5 | – | 9 | paired | -0.31706 | -0.00081 |
| 7 | backward_elimination | 6 | paired | -0.01367 | -0.00005 |
| 7 | best_party | 6 | paired | -0.01367 | -0.00005 |
| 7 | cost_aware | 6 | paired | -0.01367 | -0.00005 |
| 7 | diversity_selection | 6 | paired | -0.01367 | -0.00005 |
| 7 | dynamic_selection | 6 | paired | -0.17299 | -0.00046 |
| 7 | equal_weights | 6 | paired | -0.17299 | -0.00046 |
| 7 | exhaustive_selection | 6 | paired | -0.01367 | -0.00005 |
| 7 | forward_selection | 6 | paired | -0.01367 | -0.00005 |
| 7 | learned_weights | 6 | paired | -0.01367 | -0.00005 |
| 7 | stacking | 6 | paired | -0.02459 | -0.00009 |
| 7 | threshold | 6 | paired | -0.01367 | -0.00005 |
| 7 | top_k | 6 | paired | -0.01367 | -0.00005 |
| 8 | – | 2 | paired | -0.03590 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.21011 | -0.00057 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01906 | -0.00006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02073 | -0.00007 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15447 | -0.00039 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15105 | -0.00039 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01344 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5361 | – | backward_elimination 0.0361, best_party 0.0347, cost_aware 0.0354, diversity_selection 0.0381, dynamic_selection 0.0722, equal_weights 0.0714, exhaustive_selection 0.0350, forward_selection 0.0339, learned_weights 0.0641, stacking 0.0705, threshold 0.0698, top_k 0.0355 | – | – |
| 2 | – | – | 1.1666 | 0.0867 | – | – | – |
| 3 | – | – | 0.0124 | 0.0775 | – | – | – |
| 4 | – | – | 1.6536 | – | backward_elimination 0.0356, best_party 0.0335, cost_aware 0.0344, diversity_selection 0.0337, dynamic_selection 0.0728, equal_weights 0.0677, exhaustive_selection 0.0346, forward_selection 0.0337, learned_weights 0.0684, stacking 0.0681, threshold 0.0352, top_k 0.0331 | – | – |
| 5 | – | – | 0.0118 | 0.0822 | – | – | – |
| 6 | – | – | 1.1977 | 0.0942 | – | – | – |
| 7 | – | – | 1.6686 | – | backward_elimination 0.0366, best_party 0.0345, cost_aware 0.0349, diversity_selection 0.0324, dynamic_selection 0.0733, equal_weights 0.0675, exhaustive_selection 0.0356, forward_selection 0.0354, learned_weights 0.0672, stacking 0.0664, threshold 0.0339, top_k 0.0357 | – | – |
| 8 | – | – | 0.0125 | 0.0776 | – | – | – |
| 9 | – | – | 1.2147 | 0.0889 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
