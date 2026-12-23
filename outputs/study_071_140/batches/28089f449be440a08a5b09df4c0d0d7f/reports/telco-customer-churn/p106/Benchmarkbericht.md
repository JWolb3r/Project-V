# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70153 | 0.79276 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71835 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71835 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66792 | 0.78566 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69263 | 0.78779 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72011 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72144 | 0.79560 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69263 | 0.78779 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69233 | 0.79276 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68003 | 0.78708 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68003 | 0.78708 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69233 | 0.79276 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66390 | 0.78708 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68916 | 0.79418 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69233 | 0.79276 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69233 | 0.79276 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69784 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72124 | 0.80128 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68916 | 0.79418 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69233 | 0.79276 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70845 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65309 | 0.78779 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70985 | 0.80908 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71050 | 0.80128 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71718 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70845 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71726 | 0.79844 |
| 9 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71835 | 0.79773 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02066 | -0.00710 |
| 3 | – | 4 | paired | -0.02446 | -0.01490 |
| 5 | backward_elimination | 6 | paired | -0.02024 | -0.00994 |
| 5 | best_party | 6 | paired | -0.02083 | -0.00994 |
| 5 | cost_aware | 6 | paired | -0.02083 | -0.00994 |
| 5 | diversity_selection | 6 | paired | -0.02024 | -0.00994 |
| 5 | dynamic_selection | 6 | paired | -0.07126 | -0.02200 |
| 5 | equal_weights | 6 | paired | -0.04655 | -0.01987 |
| 5 | exhaustive_selection | 6 | paired | -0.02024 | -0.00994 |
| 5 | forward_selection | 6 | paired | -0.02024 | -0.00994 |
| 5 | learned_weights | 6 | paired | -0.01907 | -0.00994 |
| 5 | stacking | 6 | paired | -0.01774 | -0.01207 |
| 5 | threshold | 6 | paired | -0.04655 | -0.01987 |
| 5 | top_k | 6 | paired | -0.02024 | -0.00994 |
| 7 | backward_elimination | 1 | paired | -0.02986 | -0.00710 |
| 7 | best_party | 1 | paired | -0.04216 | -0.01278 |
| 7 | cost_aware | 1 | paired | -0.04216 | -0.01278 |
| 7 | diversity_selection | 1 | paired | -0.02986 | -0.00710 |
| 7 | dynamic_selection | 1 | paired | -0.05829 | -0.01278 |
| 7 | equal_weights | 1 | paired | -0.03303 | -0.00568 |
| 7 | exhaustive_selection | 1 | paired | -0.02986 | -0.00710 |
| 7 | forward_selection | 1 | paired | -0.02986 | -0.00710 |
| 7 | learned_weights | 1 | paired | -0.02435 | -0.00142 |
| 7 | stacking | 1 | paired | -0.00095 | +0.00142 |
| 7 | threshold | 1 | paired | -0.03303 | -0.00568 |
| 7 | top_k | 1 | paired | -0.02986 | -0.00710 |
| 8 | backward_elimination | 4 | paired | -0.02446 | -0.01490 |
| 8 | best_party | 4 | paired | -0.02446 | -0.01490 |
| 8 | cost_aware | 4 | paired | -0.02446 | -0.01490 |
| 8 | diversity_selection | 4 | paired | -0.03326 | -0.01278 |
| 8 | dynamic_selection | 4 | paired | -0.08863 | -0.02555 |
| 8 | equal_weights | 4 | paired | -0.03186 | -0.00426 |
| 8 | exhaustive_selection | 4 | paired | -0.02446 | -0.01490 |
| 8 | forward_selection | 4 | paired | -0.02446 | -0.01490 |
| 8 | learned_weights | 4 | paired | -0.03121 | -0.01207 |
| 8 | stacking | 4 | paired | -0.02454 | -0.00994 |
| 8 | threshold | 4 | paired | -0.03326 | -0.01278 |
| 8 | top_k | 4 | paired | -0.02446 | -0.01490 |
| 9 | – | 6 | paired | -0.02083 | -0.00994 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02488 | -0.00781 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07273 | -0.02011 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02915 | -0.01254 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03715 | -0.00994 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02485 | -0.01065 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02485 | -0.01065 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02915 | -0.01254 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03762 | -0.01278 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01441 | -0.00686 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02485 | -0.01065 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02485 | -0.01065 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02198 | -0.01065 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02779 | -0.00994 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0579 | 0.0107 | – | – | – |
| 2 | – | – | 0.0025 | 0.0069 | – | – | – |
| 3 | – | – | 0.0027 | 0.0072 | – | – | – |
| 4 | – | – | 0.0578 | 0.0117 | – | – | – |
| 5 | – | – | 0.0714 | – | backward_elimination 0.0105, best_party 0.0054, cost_aware 0.0049, diversity_selection 0.0099, dynamic_selection 0.0139, equal_weights 0.0143, exhaustive_selection 0.0091, forward_selection 0.0089, learned_weights 0.0137, stacking 0.0136, threshold 0.0133, top_k 0.0086 | – | – |
| 6 | – | – | 0.0599 | 0.0119 | – | – | – |
| 7 | – | – | 0.0619 | – | backward_elimination 0.0100, best_party 0.0044, cost_aware 0.0046, diversity_selection 0.0098, dynamic_selection 0.0142, equal_weights 0.0142, exhaustive_selection 0.0096, forward_selection 0.0094, learned_weights 0.0137, stacking 0.0135, threshold 0.0138, top_k 0.0089 | – | – |
| 8 | – | – | 0.0675 | – | backward_elimination 0.0052, best_party 0.0049, cost_aware 0.0048, diversity_selection 0.0091, dynamic_selection 0.0138, equal_weights 0.0137, exhaustive_selection 0.0048, forward_selection 0.0047, learned_weights 0.0131, stacking 0.0149, threshold 0.0091, top_k 0.0050 | – | – |
| 9 | – | – | 0.0024 | 0.0067 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
