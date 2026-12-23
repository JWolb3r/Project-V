# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66705 | 0.78850 |
| 2 | telco-customer-churn | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 2 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 2 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 2 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47043 | 0.74308 |
| 2 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56613 | 0.76295 |
| 2 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 2 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 2 | telco-customer-churn | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68205 | 0.78921 |
| 2 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69171 | 0.79134 |
| 2 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 2 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70703 | 0.78353 |
| 3 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52909 | 0.69766 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60891 | 0.73031 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56918 | 0.70121 |
| 8 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43397 | 0.73527 |
| 8 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48700 | 0.74592 |
| 8 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66100 | 0.78495 |
| 8 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67451 | 0.78637 |
| 8 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 8 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.77715 |
| 9 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |
| 9 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |
| 9 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |
| 9 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |
| 9 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49193 | 0.74734 |
| 9 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56559 | 0.76224 |
| 9 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |
| 9 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |
| 9 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68381 | 0.78779 |
| 9 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69470 | 0.78850 |
| 9 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66992 | 0.78779 |
| 9 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69101 | 0.77147 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.03491 | +0.01278 |
| 2 | best_party | 4 | paired | +0.00508 | +0.00781 |
| 2 | cost_aware | 4 | paired | +0.00508 | +0.00781 |
| 2 | diversity_selection | 4 | paired | +0.00508 | +0.00781 |
| 2 | dynamic_selection | 4 | paired | -0.23152 | -0.03265 |
| 2 | equal_weights | 4 | paired | -0.13582 | -0.01278 |
| 2 | exhaustive_selection | 4 | paired | +0.00508 | +0.00781 |
| 2 | forward_selection | 4 | paired | +0.00508 | +0.00781 |
| 2 | learned_weights | 4 | paired | -0.01991 | +0.01348 |
| 2 | stacking | 4 | paired | -0.01025 | +0.01561 |
| 2 | threshold | 4 | paired | +0.00508 | +0.00781 |
| 2 | top_k | 4 | paired | +0.00508 | +0.00781 |
| 3 | – | 1 | paired | -0.16670 | -0.06671 |
| 5 | – | 4 | paired | -0.09304 | -0.04542 |
| 7 | – | 6 | paired | -0.13926 | -0.07736 |
| 8 | backward_elimination | 1 | paired | -0.00258 | +0.01278 |
| 8 | best_party | 1 | paired | -0.00258 | +0.01278 |
| 8 | cost_aware | 1 | paired | -0.00258 | +0.01278 |
| 8 | diversity_selection | 1 | paired | -0.00258 | +0.01278 |
| 8 | dynamic_selection | 1 | paired | -0.26182 | -0.02910 |
| 8 | equal_weights | 1 | paired | -0.20879 | -0.01845 |
| 8 | exhaustive_selection | 1 | paired | -0.00258 | +0.01278 |
| 8 | forward_selection | 1 | paired | -0.00258 | +0.01278 |
| 8 | learned_weights | 1 | paired | -0.03479 | +0.02058 |
| 8 | stacking | 1 | paired | -0.02128 | +0.02200 |
| 8 | threshold | 1 | paired | -0.00258 | +0.01278 |
| 8 | top_k | 1 | paired | -0.00258 | +0.01278 |
| 9 | backward_elimination | 6 | paired | -0.01744 | -0.00710 |
| 9 | best_party | 6 | paired | -0.01744 | -0.00710 |
| 9 | cost_aware | 6 | paired | -0.01744 | -0.00710 |
| 9 | diversity_selection | 6 | paired | -0.01744 | -0.00710 |
| 9 | dynamic_selection | 6 | paired | -0.21651 | -0.03123 |
| 9 | equal_weights | 6 | paired | -0.14285 | -0.01632 |
| 9 | exhaustive_selection | 6 | paired | -0.01744 | -0.00710 |
| 9 | forward_selection | 6 | paired | -0.01744 | -0.00710 |
| 9 | learned_weights | 6 | paired | -0.02463 | +0.00923 |
| 9 | stacking | 6 | paired | -0.01374 | +0.00994 |
| 9 | threshold | 6 | paired | -0.03853 | +0.00923 |
| 9 | top_k | 6 | paired | -0.01744 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23662 | -0.03099 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13300 | -0.06317 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16249 | -0.01585 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00498 | +0.00449 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02644 | +0.01443 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00498 | +0.00449 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00498 | +0.00449 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00498 | +0.00449 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01509 | +0.01585 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01831 | +0.00615 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00498 | +0.00449 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00498 | +0.00449 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01201 | +0.00994 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0693 | 0.0569 | – | – | – |
| 2 | – | – | 0.1992 | – | backward_elimination 0.1263, best_party 0.0306, cost_aware 0.0335, diversity_selection 0.0310, dynamic_selection 0.2457, equal_weights 0.1928, exhaustive_selection 0.0245, forward_selection 0.0253, learned_weights 0.2010, stacking 0.1414, threshold 0.0165, top_k 0.0210 | 6246400 | – |
| 3 | – | – | 0.0135 | 0.0288 | – | 172032 | – |
| 4 | – | – | 0.0786 | 0.0533 | – | – | – |
| 5 | – | – | 0.0129 | 0.0217 | – | 20480 | – |
| 6 | – | – | 0.0827 | 0.0572 | – | – | – |
| 7 | – | – | 0.0186 | 0.0173 | – | 32768 | – |
| 8 | – | – | 0.2243 | – | backward_elimination 0.0280, best_party 0.0211, cost_aware 0.0191, diversity_selection 0.0167, dynamic_selection 0.1114, equal_weights 0.1105, exhaustive_selection 0.0288, forward_selection 0.0253, learned_weights 0.2039, stacking 0.1981, threshold 0.0315, top_k 0.0348 | 6803456 | – |
| 9 | – | – | 0.2222 | – | backward_elimination 0.0325, best_party 0.0366, cost_aware 0.0239, diversity_selection 0.0250, dynamic_selection 0.1521, equal_weights 0.1648, exhaustive_selection 0.0178, forward_selection 0.0189, learned_weights 0.1133, stacking 0.1628, threshold 0.0838, top_k 0.0165 | 6270976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
