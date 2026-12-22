# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72668 | 0.80979 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67175 | 0.79347 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72668 | 0.80979 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72284 | 0.80412 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73518 | 0.81121 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72668 | 0.80979 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69812 | 0.78992 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64881 | 0.78424 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71578 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73460 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73201 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71578 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73808 | 0.80199 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66258 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69938 | 0.79702 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71804 | 0.79986 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71865 | 0.79986 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69938 | 0.79702 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72265 | 0.79915 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00045 | -0.00071 |
| 3 | backward_elimination | 6 | paired | -0.02844 | -0.01774 |
| 3 | best_party | 6 | paired | -0.02844 | -0.01774 |
| 3 | cost_aware | 6 | paired | -0.02844 | -0.01774 |
| 3 | diversity_selection | 6 | paired | -0.01504 | -0.00355 |
| 3 | dynamic_selection | 6 | paired | -0.06996 | -0.01987 |
| 3 | equal_weights | 6 | paired | -0.01504 | -0.00355 |
| 3 | exhaustive_selection | 6 | paired | -0.02844 | -0.01774 |
| 3 | forward_selection | 6 | paired | -0.02844 | -0.01774 |
| 3 | learned_weights | 6 | paired | -0.01887 | -0.00923 |
| 3 | stacking | 6 | paired | -0.00654 | -0.00213 |
| 3 | threshold | 6 | paired | -0.01504 | -0.00355 |
| 3 | top_k | 6 | paired | -0.02844 | -0.01774 |
| 4 | – | 6 | paired | -0.04360 | -0.02342 |
| 5 | backward_elimination | 7 | paired | -0.00110 | -0.00568 |
| 5 | best_party | 7 | paired | -0.00110 | -0.00568 |
| 5 | cost_aware | 7 | paired | -0.00110 | -0.00568 |
| 5 | diversity_selection | 7 | paired | -0.00110 | -0.00568 |
| 5 | dynamic_selection | 7 | paired | -0.09037 | -0.02342 |
| 5 | equal_weights | 7 | paired | -0.02340 | -0.00568 |
| 5 | exhaustive_selection | 7 | paired | -0.00110 | -0.00568 |
| 5 | forward_selection | 7 | paired | -0.00110 | -0.00568 |
| 5 | learned_weights | 7 | paired | -0.00458 | -0.00568 |
| 5 | stacking | 7 | paired | -0.00717 | -0.00568 |
| 5 | threshold | 7 | paired | -0.02340 | -0.00568 |
| 5 | top_k | 7 | paired | -0.00110 | -0.00568 |
| 8 | – | 7 | paired | -0.00110 | -0.00568 |
| 9 | backward_elimination | 1 | paired | +0.00045 | -0.00071 |
| 9 | best_party | 1 | paired | +0.00045 | -0.00071 |
| 9 | cost_aware | 1 | paired | +0.00045 | -0.00071 |
| 9 | diversity_selection | 1 | paired | +0.00045 | -0.00071 |
| 9 | dynamic_selection | 1 | paired | -0.05961 | -0.00923 |
| 9 | equal_weights | 1 | paired | -0.02281 | -0.00284 |
| 9 | exhaustive_selection | 1 | paired | +0.00045 | -0.00071 |
| 9 | forward_selection | 1 | paired | +0.00045 | -0.00071 |
| 9 | learned_weights | 1 | paired | -0.00415 | +0.00000 |
| 9 | stacking | 1 | paired | -0.00355 | +0.00000 |
| 9 | threshold | 1 | paired | -0.02281 | -0.00284 |
| 9 | top_k | 1 | paired | +0.00045 | -0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02042 | -0.00402 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00804 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00575 | -0.00260 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00804 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01475 | -0.00994 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00804 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00920 | -0.00497 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00804 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00523 | -0.00331 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07332 | -0.01751 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00804 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02042 | -0.00402 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00804 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0580 | 0.0108 | – | – | – |
| 2 | – | – | 0.0025 | 0.0074 | – | – | – |
| 3 | – | – | 0.0473 | – | backward_elimination 0.0067, best_party 0.0054, cost_aware 0.0057, diversity_selection 0.0124, dynamic_selection 0.0123, equal_weights 0.0119, exhaustive_selection 0.0054, forward_selection 0.0058, learned_weights 0.0116, stacking 0.0115, threshold 0.0116, top_k 0.0058 | – | – |
| 4 | – | – | 0.0026 | 0.0078 | – | – | – |
| 5 | – | – | 0.0491 | – | backward_elimination 0.0067, best_party 0.0063, cost_aware 0.0059, diversity_selection 0.0064, dynamic_selection 0.0112, equal_weights 0.0114, exhaustive_selection 0.0061, forward_selection 0.0067, learned_weights 0.0115, stacking 0.0111, threshold 0.0109, top_k 0.0063 | – | – |
| 6 | – | – | 0.0592 | 0.0117 | – | – | – |
| 7 | – | – | 0.0725 | 0.0115 | – | – | – |
| 8 | – | – | 0.0025 | 0.0076 | – | – | – |
| 9 | – | – | 0.0484 | – | backward_elimination 0.0062, best_party 0.0057, cost_aware 0.0058, diversity_selection 0.0058, dynamic_selection 0.0118, equal_weights 0.0111, exhaustive_selection 0.0061, forward_selection 0.0065, learned_weights 0.0120, stacking 0.0110, threshold 0.0222, top_k 0.0068 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
