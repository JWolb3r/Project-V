# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70218 | 0.79205 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70220 | 0.79276 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70220 | 0.79276 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69239 | 0.79205 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66124 | 0.78921 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67534 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70218 | 0.79205 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70220 | 0.79276 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68865 | 0.79205 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70264 | 0.78779 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68497 | 0.79063 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70220 | 0.79276 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70656 | 0.78992 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71756 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70656 | 0.78992 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70656 | 0.78992 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.64885 | 0.78211 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68014 | 0.78637 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70656 | 0.78992 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70656 | 0.78992 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70824 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.73271 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68014 | 0.78637 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70656 | 0.78992 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65704 | 0.76650 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70499 | 0.79844 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70484 | 0.79276 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70484 | 0.79276 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65969 | 0.79063 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69320 | 0.79915 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71027 | 0.79702 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72545 | 0.80554 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69199 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71004 | 0.79418 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68451 | 0.78070 |
| 9 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66121 | 0.76934 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.02001 | -0.00781 |
| 2 | best_party | 1 | paired | -0.01999 | -0.00710 |
| 2 | cost_aware | 1 | paired | -0.01999 | -0.00710 |
| 2 | diversity_selection | 1 | paired | -0.02980 | -0.00781 |
| 2 | dynamic_selection | 1 | paired | -0.06095 | -0.01065 |
| 2 | equal_weights | 1 | paired | -0.04685 | -0.01348 |
| 2 | exhaustive_selection | 1 | paired | -0.02001 | -0.00781 |
| 2 | forward_selection | 1 | paired | -0.01999 | -0.00710 |
| 2 | learned_weights | 1 | paired | -0.03355 | -0.00781 |
| 2 | stacking | 1 | paired | -0.01955 | -0.01207 |
| 2 | threshold | 1 | paired | -0.03722 | -0.00923 |
| 2 | top_k | 1 | paired | -0.01999 | -0.00710 |
| 3 | backward_elimination | 7 | paired | -0.03262 | -0.01774 |
| 3 | best_party | 7 | paired | -0.02162 | -0.01136 |
| 3 | cost_aware | 7 | paired | -0.03262 | -0.01774 |
| 3 | diversity_selection | 7 | paired | -0.03262 | -0.01774 |
| 3 | dynamic_selection | 7 | paired | -0.09033 | -0.02555 |
| 3 | equal_weights | 7 | paired | -0.05904 | -0.02129 |
| 3 | exhaustive_selection | 7 | paired | -0.03262 | -0.01774 |
| 3 | forward_selection | 7 | paired | -0.03262 | -0.01774 |
| 3 | learned_weights | 7 | paired | -0.03094 | -0.01207 |
| 3 | stacking | 7 | paired | -0.00647 | -0.00497 |
| 3 | threshold | 7 | paired | -0.05904 | -0.02129 |
| 3 | top_k | 7 | paired | -0.03262 | -0.01774 |
| 5 | – | 7 | paired | -0.08214 | -0.04116 |
| 6 | backward_elimination | 4 | paired | -0.03672 | -0.01490 |
| 6 | best_party | 4 | paired | -0.03687 | -0.02058 |
| 6 | cost_aware | 4 | paired | -0.03687 | -0.02058 |
| 6 | diversity_selection | 4 | paired | -0.03167 | -0.01916 |
| 6 | dynamic_selection | 4 | paired | -0.08202 | -0.02271 |
| 6 | equal_weights | 4 | paired | -0.04851 | -0.01419 |
| 6 | exhaustive_selection | 4 | paired | -0.03167 | -0.01916 |
| 6 | forward_selection | 4 | paired | -0.03167 | -0.01916 |
| 6 | learned_weights | 4 | paired | -0.03145 | -0.01632 |
| 6 | stacking | 4 | paired | -0.01627 | -0.00781 |
| 6 | threshold | 4 | paired | -0.04973 | -0.01703 |
| 6 | top_k | 4 | paired | -0.03167 | -0.01916 |
| 8 | – | 1 | paired | -0.03769 | -0.01916 |
| 9 | – | 4 | paired | -0.08050 | -0.04400 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02810 | -0.01490 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02983 | -0.01514 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03198 | -0.01207 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04866 | -0.01585 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02616 | -0.01301 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03137 | -0.01490 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07777 | -0.01964 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01410 | -0.00828 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02810 | -0.01467 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06677 | -0.03478 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05147 | -0.01632 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02978 | -0.01348 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02810 | -0.01467 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0569 | 0.0111 | – | – | – |
| 2 | – | – | 0.1062 | – | backward_elimination 0.0184, best_party 0.0065, cost_aware 0.0057, diversity_selection 0.0117, dynamic_selection 0.0284, equal_weights 0.0282, exhaustive_selection 0.0163, forward_selection 0.0057, learned_weights 0.0281, stacking 0.0276, threshold 0.0222, top_k 0.0058 | – | – |
| 3 | – | – | 0.1096 | – | backward_elimination 0.0110, best_party 0.0064, cost_aware 0.0116, diversity_selection 0.0111, dynamic_selection 0.0273, equal_weights 0.0275, exhaustive_selection 0.0103, forward_selection 0.0110, learned_weights 0.0275, stacking 0.0267, threshold 0.0271, top_k 0.0105 | – | – |
| 4 | – | – | 0.0585 | 0.0132 | – | – | – |
| 5 | – | – | 0.0025 | 0.0083 | – | – | – |
| 6 | – | – | 0.1146 | – | backward_elimination 0.0107, best_party 0.0054, cost_aware 0.0052, diversity_selection 0.0103, dynamic_selection 0.0292, equal_weights 0.0272, exhaustive_selection 0.0231, forward_selection 0.0101, learned_weights 0.0255, stacking 0.0249, threshold 0.0208, top_k 0.0096 | – | – |
| 7 | – | – | 0.0566 | 0.0117 | – | – | – |
| 8 | – | – | 0.0028 | 0.0088 | – | – | – |
| 9 | – | – | 0.0026 | 0.0084 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
