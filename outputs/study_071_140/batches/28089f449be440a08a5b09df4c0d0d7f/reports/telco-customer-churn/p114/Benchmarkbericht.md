# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68082 | 0.78708 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68082 | 0.78708 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42608 | 0.73456 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47336 | 0.74450 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68082 | 0.78708 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68082 | 0.78708 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66329 | 0.78070 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73305 | 0.80412 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68082 | 0.78708 |
| 2 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68082 | 0.78708 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50179 | 0.74379 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45127 | 0.74166 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69016 | 0.79205 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70344 | 0.79063 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67890 | 0.79631 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68502 | 0.78353 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42301 | 0.73314 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49474 | 0.75231 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51875 | 0.75586 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79489 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72522 | 0.80412 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69145 | 0.79418 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71182 | 0.79347 |
| 9 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49098 | 0.73172 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.05837 | -0.02058 |
| 2 | best_party | 7 | paired | -0.04715 | -0.02342 |
| 2 | cost_aware | 7 | paired | -0.04715 | -0.02342 |
| 2 | diversity_selection | 7 | paired | -0.05837 | -0.02058 |
| 2 | dynamic_selection | 7 | paired | -0.31310 | -0.07310 |
| 2 | equal_weights | 7 | paired | -0.26582 | -0.06317 |
| 2 | exhaustive_selection | 7 | paired | -0.05837 | -0.02058 |
| 2 | forward_selection | 7 | paired | -0.05837 | -0.02058 |
| 2 | learned_weights | 7 | paired | -0.07589 | -0.02697 |
| 2 | stacking | 7 | paired | -0.00613 | -0.00355 |
| 2 | threshold | 7 | paired | -0.05837 | -0.02058 |
| 2 | top_k | 7 | paired | -0.05837 | -0.02058 |
| 3 | – | 5 | paired | -0.23992 | -0.06955 |
| 4 | backward_elimination | 1 | paired | -0.03718 | -0.01632 |
| 4 | best_party | 1 | paired | -0.03718 | -0.01632 |
| 4 | cost_aware | 1 | paired | -0.03718 | -0.01632 |
| 4 | diversity_selection | 1 | paired | -0.03718 | -0.01632 |
| 4 | dynamic_selection | 1 | paired | -0.29870 | -0.06529 |
| 4 | equal_weights | 1 | paired | -0.27092 | -0.05820 |
| 4 | exhaustive_selection | 1 | paired | -0.03718 | -0.01632 |
| 4 | forward_selection | 1 | paired | -0.03718 | -0.01632 |
| 4 | learned_weights | 1 | paired | -0.03203 | -0.00781 |
| 4 | stacking | 1 | paired | -0.01875 | -0.00923 |
| 4 | threshold | 1 | paired | -0.04329 | -0.00355 |
| 4 | top_k | 1 | paired | -0.03718 | -0.01632 |
| 6 | – | 7 | paired | -0.31617 | -0.07452 |
| 8 | backward_elimination | 5 | paired | -0.02990 | -0.01987 |
| 8 | best_party | 5 | paired | -0.02990 | -0.01987 |
| 8 | cost_aware | 5 | paired | -0.02990 | -0.01987 |
| 8 | diversity_selection | 5 | paired | -0.02990 | -0.01987 |
| 8 | dynamic_selection | 5 | paired | -0.24697 | -0.06104 |
| 8 | equal_weights | 5 | paired | -0.22296 | -0.05749 |
| 8 | exhaustive_selection | 5 | paired | -0.02990 | -0.01987 |
| 8 | forward_selection | 5 | paired | -0.02990 | -0.01987 |
| 8 | learned_weights | 5 | paired | -0.04156 | -0.01845 |
| 8 | stacking | 5 | paired | -0.01649 | -0.00923 |
| 8 | threshold | 5 | paired | -0.05026 | -0.01916 |
| 8 | top_k | 5 | paired | -0.02990 | -0.01987 |
| 9 | – | 1 | paired | -0.23122 | -0.06813 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04983 | -0.01774 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03807 | -0.01987 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28626 | -0.06648 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26243 | -0.07074 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04181 | -0.01893 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04181 | -0.01893 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04181 | -0.01893 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04181 | -0.01893 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01379 | -0.00733 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04181 | -0.01893 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03807 | -0.01987 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25324 | -0.05962 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05064 | -0.01443 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0572 | 0.0108 | – | – | – |
| 2 | – | – | 0.1024 | – | backward_elimination 0.0084, best_party 0.0039, cost_aware 0.0036, diversity_selection 0.0083, dynamic_selection 0.0176, equal_weights 0.0177, exhaustive_selection 0.0074, forward_selection 0.0079, learned_weights 0.0175, stacking 0.0175, threshold 0.0070, top_k 0.0072 | – | – |
| 3 | – | – | 0.0023 | 0.0052 | – | – | – |
| 4 | – | – | 0.1192 | – | backward_elimination 0.0038, best_party 0.0035, cost_aware 0.0036, diversity_selection 0.0033, dynamic_selection 0.0174, equal_weights 0.0167, exhaustive_selection 0.0034, forward_selection 0.0040, learned_weights 0.0183, stacking 0.0170, threshold 0.0074, top_k 0.0035 | – | – |
| 5 | – | – | 0.0552 | 0.0109 | – | – | – |
| 6 | – | – | 0.0020 | 0.0049 | – | – | – |
| 7 | – | – | 0.0600 | 0.0139 | – | – | – |
| 8 | – | – | 0.1012 | – | backward_elimination 0.0039, best_party 0.0037, cost_aware 0.0035, diversity_selection 0.0035, dynamic_selection 0.0166, equal_weights 0.0165, exhaustive_selection 0.0032, forward_selection 0.0035, learned_weights 0.0174, stacking 0.0165, threshold 0.0070, top_k 0.0035 | – | – |
| 9 | – | – | 0.0023 | 0.0058 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
