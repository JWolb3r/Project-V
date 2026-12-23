# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64045 | 0.73882 |
| 3 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67271 | 0.77928 |
| 3 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65873 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65873 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67271 | 0.77928 |
| 3 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53676 | 0.75586 |
| 3 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60671 | 0.77076 |
| 3 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67271 | 0.77928 |
| 3 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65873 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66455 | 0.77928 |
| 3 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67769 | 0.78211 |
| 3 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62601 | 0.77289 |
| 3 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67271 | 0.77928 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66024 | 0.75727 |
| 6 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69272 | 0.78353 |
| 6 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 6 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 6 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69272 | 0.78353 |
| 6 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57320 | 0.76437 |
| 6 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62691 | 0.77644 |
| 6 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69272 | 0.78353 |
| 6 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 6 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67675 | 0.77786 |
| 6 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67816 | 0.77857 |
| 6 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69272 | 0.78353 |
| 6 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69272 | 0.78353 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56788 | 0.72037 |
| 9 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69583 | 0.77928 |
| 9 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69583 | 0.77928 |
| 9 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69583 | 0.77928 |
| 9 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66920 | 0.78070 |
| 9 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59942 | 0.77431 |
| 9 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67447 | 0.79631 |
| 9 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69583 | 0.77928 |
| 9 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69583 | 0.77928 |
| 9 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68961 | 0.78992 |
| 9 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69103 | 0.79063 |
| 9 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68374 | 0.78141 |
| 9 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69583 | 0.77928 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05534 | -0.02555 |
| 3 | backward_elimination | 1 | paired | -0.02308 | +0.01490 |
| 3 | best_party | 1 | paired | -0.03706 | -0.00213 |
| 3 | cost_aware | 1 | paired | -0.03706 | -0.00213 |
| 3 | diversity_selection | 1 | paired | -0.02308 | +0.01490 |
| 3 | dynamic_selection | 1 | paired | -0.15903 | -0.00852 |
| 3 | equal_weights | 1 | paired | -0.08908 | +0.00639 |
| 3 | exhaustive_selection | 1 | paired | -0.02308 | +0.01490 |
| 3 | forward_selection | 1 | paired | -0.03706 | -0.00213 |
| 3 | learned_weights | 1 | paired | -0.03124 | +0.01490 |
| 3 | stacking | 1 | paired | -0.01810 | +0.01774 |
| 3 | threshold | 1 | paired | -0.06978 | +0.00852 |
| 3 | top_k | 1 | paired | -0.02308 | +0.01490 |
| 5 | – | 4 | paired | -0.04172 | -0.01845 |
| 6 | backward_elimination | 4 | paired | -0.00924 | +0.00781 |
| 6 | best_party | 4 | paired | -0.03206 | -0.01987 |
| 6 | cost_aware | 4 | paired | -0.03206 | -0.01987 |
| 6 | diversity_selection | 4 | paired | -0.00924 | +0.00781 |
| 6 | dynamic_selection | 4 | paired | -0.12876 | -0.01136 |
| 6 | equal_weights | 4 | paired | -0.07505 | +0.00071 |
| 6 | exhaustive_selection | 4 | paired | -0.00924 | +0.00781 |
| 6 | forward_selection | 4 | paired | -0.03206 | -0.01987 |
| 6 | learned_weights | 4 | paired | -0.02520 | +0.00213 |
| 6 | stacking | 4 | paired | -0.02380 | +0.00284 |
| 6 | threshold | 4 | paired | -0.00924 | +0.00781 |
| 6 | top_k | 4 | paired | -0.00924 | +0.00781 |
| 8 | – | 7 | paired | -0.14056 | -0.05820 |
| 9 | backward_elimination | 7 | paired | -0.01261 | +0.00071 |
| 9 | best_party | 7 | paired | -0.01261 | +0.00071 |
| 9 | cost_aware | 7 | paired | -0.01261 | +0.00071 |
| 9 | diversity_selection | 7 | paired | -0.03924 | +0.00213 |
| 9 | dynamic_selection | 7 | paired | -0.10903 | -0.00426 |
| 9 | equal_weights | 7 | paired | -0.03397 | +0.01774 |
| 9 | exhaustive_selection | 7 | paired | -0.01261 | +0.00071 |
| 9 | forward_selection | 7 | paired | -0.01261 | +0.00071 |
| 9 | learned_weights | 7 | paired | -0.01883 | +0.01136 |
| 9 | stacking | 7 | paired | -0.01742 | +0.01207 |
| 9 | threshold | 7 | paired | -0.02471 | +0.00284 |
| 9 | top_k | 7 | paired | -0.01261 | +0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02724 | -0.00710 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01498 | +0.00781 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07921 | -0.03407 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01498 | +0.00781 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13227 | -0.00804 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01498 | +0.00781 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02509 | +0.00946 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02385 | +0.00828 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03458 | +0.00639 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01977 | +0.01088 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06603 | +0.00828 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02724 | -0.00710 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02724 | -0.00710 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2126 | 0.0985 | – | – | – |
| 2 | – | – | 0.0340 | 0.0270 | – | 221184 | – |
| 3 | – | – | 0.4499 | – | backward_elimination 0.0467, best_party 0.0157, cost_aware 0.0156, diversity_selection 0.0479, dynamic_selection 0.1184, equal_weights 0.1147, exhaustive_selection 0.0534, forward_selection 0.0166, learned_weights 0.1312, stacking 0.1804, threshold 0.0796, top_k 0.0445 | 6529024 | – |
| 4 | – | – | 0.2936 | 0.1517 | – | – | – |
| 5 | – | – | 0.0177 | 0.0274 | – | 45056 | – |
| 6 | – | – | 0.3558 | – | backward_elimination 0.0509, best_party 0.0178, cost_aware 0.0169, diversity_selection 0.0478, dynamic_selection 0.0935, equal_weights 0.0890, exhaustive_selection 0.0452, forward_selection 0.0163, learned_weights 0.0965, stacking 0.1388, threshold 0.0520, top_k 0.0605 | 6438912 | – |
| 7 | – | – | 0.2629 | 0.1282 | – | – | – |
| 8 | – | – | 0.0174 | 0.0455 | – | 172032 | – |
| 9 | – | – | 0.2569 | – | backward_elimination 0.0226, best_party 0.0183, cost_aware 0.0183, diversity_selection 0.0296, dynamic_selection 0.0993, equal_weights 0.0972, exhaustive_selection 0.0159, forward_selection 0.0163, learned_weights 0.1439, stacking 0.2496, threshold 0.1165, top_k 0.0385 | 6438912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
