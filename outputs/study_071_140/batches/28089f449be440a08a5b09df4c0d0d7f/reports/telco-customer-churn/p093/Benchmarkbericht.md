# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71402 | 0.79205 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71402 | 0.79205 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63450 | 0.77289 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70991 | 0.79276 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72170 | 0.79702 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69879 | 0.78921 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68278 | 0.77218 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64901 | 0.78779 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.81050 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70848 | 0.80199 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72587 | 0.80837 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.81050 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71558 | 0.79986 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69668 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69668 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69668 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69808 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67959 | 0.79702 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69808 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69668 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69668 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70085 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70153 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69808 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69668 | 0.79276 |
| 9 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67185 | 0.78353 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.02375 | -0.00923 |
| 2 | best_party | 6 | paired | -0.02516 | -0.01561 |
| 2 | cost_aware | 6 | paired | -0.02516 | -0.01561 |
| 2 | diversity_selection | 6 | paired | -0.02375 | -0.00923 |
| 2 | dynamic_selection | 6 | paired | -0.10468 | -0.03478 |
| 2 | equal_weights | 6 | paired | -0.02375 | -0.00923 |
| 2 | exhaustive_selection | 6 | paired | -0.02375 | -0.00923 |
| 2 | forward_selection | 6 | paired | -0.02375 | -0.00923 |
| 2 | learned_weights | 6 | paired | -0.02927 | -0.01490 |
| 2 | stacking | 6 | paired | -0.01748 | -0.01065 |
| 2 | threshold | 6 | paired | -0.02375 | -0.00923 |
| 2 | top_k | 6 | paired | -0.02375 | -0.00923 |
| 3 | – | 1 | paired | -0.02340 | -0.01065 |
| 5 | – | 6 | paired | -0.05640 | -0.03549 |
| 7 | backward_elimination | 4 | paired | -0.02614 | -0.01348 |
| 7 | best_party | 4 | paired | -0.02614 | -0.01348 |
| 7 | cost_aware | 4 | paired | -0.02614 | -0.01348 |
| 7 | diversity_selection | 4 | paired | -0.02614 | -0.01348 |
| 7 | dynamic_selection | 4 | paired | -0.09271 | -0.02555 |
| 7 | equal_weights | 4 | paired | -0.02614 | -0.00284 |
| 7 | exhaustive_selection | 4 | paired | -0.02614 | -0.01348 |
| 7 | forward_selection | 4 | paired | -0.02614 | -0.01348 |
| 7 | learned_weights | 4 | paired | -0.03324 | -0.01136 |
| 7 | stacking | 4 | paired | -0.01585 | -0.00497 |
| 7 | threshold | 4 | paired | -0.02614 | -0.00284 |
| 7 | top_k | 4 | paired | -0.02614 | -0.01348 |
| 8 | backward_elimination | 1 | paired | -0.02551 | -0.00710 |
| 8 | best_party | 1 | paired | -0.02551 | -0.00710 |
| 8 | cost_aware | 1 | paired | -0.02551 | -0.00710 |
| 8 | diversity_selection | 1 | paired | -0.02412 | -0.00639 |
| 8 | dynamic_selection | 1 | paired | -0.04260 | -0.00284 |
| 8 | equal_weights | 1 | paired | -0.02412 | -0.00639 |
| 8 | exhaustive_selection | 1 | paired | -0.02551 | -0.00710 |
| 8 | forward_selection | 1 | paired | -0.02551 | -0.00710 |
| 8 | learned_weights | 1 | paired | -0.02134 | -0.00639 |
| 8 | stacking | 1 | paired | -0.02066 | -0.00710 |
| 8 | threshold | 1 | paired | -0.02412 | -0.00639 |
| 8 | top_k | 1 | paired | -0.02551 | -0.00710 |
| 9 | – | 4 | paired | -0.06986 | -0.02981 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08000 | -0.02106 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02513 | -0.00994 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00615 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02513 | -0.00994 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00970 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02560 | -0.01207 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01800 | -0.00757 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02513 | -0.00994 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02560 | -0.01207 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04989 | -0.02531 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02795 | -0.01088 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02467 | -0.00615 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02513 | -0.00994 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0591 | 0.0109 | – | – | – |
| 2 | – | – | 0.0510 | – | backward_elimination 0.0140, best_party 0.0065, cost_aware 0.0070, diversity_selection 0.0129, dynamic_selection 0.0123, equal_weights 0.0120, exhaustive_selection 0.0123, forward_selection 0.0128, learned_weights 0.0118, stacking 0.0119, threshold 0.0123, top_k 0.0122 | – | – |
| 3 | – | – | 0.0028 | 0.0089 | – | – | – |
| 4 | – | – | 0.0590 | 0.0122 | – | – | – |
| 5 | – | – | 0.0024 | 0.0079 | – | – | – |
| 6 | – | – | 0.0609 | 0.0120 | – | – | – |
| 7 | – | – | 0.0543 | – | backward_elimination 0.0074, best_party 0.0075, cost_aware 0.0073, diversity_selection 0.0075, dynamic_selection 0.0140, equal_weights 0.0176, exhaustive_selection 0.0077, forward_selection 0.0075, learned_weights 0.0143, stacking 0.0140, threshold 0.0141, top_k 0.0079 | – | – |
| 8 | – | – | 0.0489 | – | backward_elimination 0.0078, best_party 0.0075, cost_aware 0.0076, diversity_selection 0.0128, dynamic_selection 0.0131, equal_weights 0.0137, exhaustive_selection 0.0072, forward_selection 0.0068, learned_weights 0.0131, stacking 0.0133, threshold 0.0131, top_k 0.0071 | – | – |
| 9 | – | – | 0.0027 | 0.0095 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
