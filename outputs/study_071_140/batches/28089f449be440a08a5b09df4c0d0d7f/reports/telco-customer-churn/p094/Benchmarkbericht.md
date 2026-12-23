# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65786 | 0.77573 |
| 3 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70702 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61919 | 0.77147 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70702 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70154 | 0.79418 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72978 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70702 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63691 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68828 | 0.79489 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68924 | 0.79347 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71488 | 0.79915 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68828 | 0.79489 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 8 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68738 | 0.77786 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62008 | 0.77786 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70550 | 0.80696 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71762 | 0.80979 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73863 | 0.81689 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70550 | 0.80696 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02091 | -0.01348 |
| 2 | – | 4 | paired | -0.08385 | -0.03762 |
| 5 | backward_elimination | 6 | paired | -0.05180 | -0.02981 |
| 5 | best_party | 6 | paired | -0.05180 | -0.02981 |
| 5 | cost_aware | 6 | paired | -0.05180 | -0.02981 |
| 5 | diversity_selection | 6 | paired | -0.03216 | -0.00994 |
| 5 | dynamic_selection | 6 | paired | -0.11999 | -0.03620 |
| 5 | equal_weights | 6 | paired | -0.03216 | -0.00994 |
| 5 | exhaustive_selection | 6 | paired | -0.05180 | -0.02981 |
| 5 | forward_selection | 6 | paired | -0.05180 | -0.02981 |
| 5 | learned_weights | 6 | paired | -0.03764 | -0.01348 |
| 5 | stacking | 6 | paired | -0.00940 | -0.00355 |
| 5 | threshold | 6 | paired | -0.03216 | -0.00994 |
| 5 | top_k | 6 | paired | -0.05180 | -0.02981 |
| 7 | backward_elimination | 3 | paired | -0.02091 | -0.01348 |
| 7 | best_party | 3 | paired | -0.02091 | -0.01348 |
| 7 | cost_aware | 3 | paired | -0.02091 | -0.01348 |
| 7 | diversity_selection | 3 | paired | -0.02091 | -0.01348 |
| 7 | dynamic_selection | 3 | paired | -0.08528 | -0.01348 |
| 7 | equal_weights | 3 | paired | -0.03391 | -0.00497 |
| 7 | exhaustive_selection | 3 | paired | -0.02091 | -0.01348 |
| 7 | forward_selection | 3 | paired | -0.02091 | -0.01348 |
| 7 | learned_weights | 3 | paired | -0.03295 | -0.00639 |
| 7 | stacking | 3 | paired | -0.00731 | -0.00071 |
| 7 | threshold | 3 | paired | -0.03391 | -0.00497 |
| 7 | top_k | 3 | paired | -0.02091 | -0.01348 |
| 8 | – | 6 | paired | -0.05180 | -0.02981 |
| 9 | backward_elimination | 4 | paired | -0.03699 | -0.02271 |
| 9 | best_party | 4 | paired | -0.03699 | -0.02271 |
| 9 | cost_aware | 4 | paired | -0.03699 | -0.02271 |
| 9 | diversity_selection | 4 | paired | -0.03699 | -0.02271 |
| 9 | dynamic_selection | 4 | paired | -0.12163 | -0.03549 |
| 9 | equal_weights | 4 | paired | -0.03621 | -0.00639 |
| 9 | exhaustive_selection | 4 | paired | -0.03699 | -0.02271 |
| 9 | forward_selection | 4 | paired | -0.03699 | -0.02271 |
| 9 | learned_weights | 4 | paired | -0.02409 | -0.00355 |
| 9 | stacking | 4 | paired | -0.00308 | +0.00355 |
| 9 | threshold | 4 | paired | -0.03621 | -0.00639 |
| 9 | top_k | 4 | paired | -0.03699 | -0.02271 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03156 | -0.00781 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10897 | -0.02839 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05219 | -0.02697 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03657 | -0.02200 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03409 | -0.00710 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03657 | -0.02200 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03657 | -0.02200 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03409 | -0.00710 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03657 | -0.02200 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03657 | -0.02200 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03657 | -0.02200 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00660 | -0.00024 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03002 | -0.01538 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0030 | 0.0089 | – | – | – |
| 2 | – | – | 0.0027 | 0.0090 | – | – | – |
| 3 | – | – | 0.0593 | 0.0113 | – | – | – |
| 4 | – | – | 0.0591 | 0.0116 | – | – | – |
| 5 | – | – | 0.0472 | – | backward_elimination 0.0078, best_party 0.0070, cost_aware 0.0070, diversity_selection 0.0120, dynamic_selection 0.0120, equal_weights 0.0123, exhaustive_selection 0.0065, forward_selection 0.0066, learned_weights 0.0121, stacking 0.0113, threshold 0.0119, top_k 0.0065 | – | – |
| 6 | – | – | 0.0784 | 0.0119 | – | – | – |
| 7 | – | – | 0.0453 | – | backward_elimination 0.0069, best_party 0.0064, cost_aware 0.0065, diversity_selection 0.0067, dynamic_selection 0.0130, equal_weights 0.0128, exhaustive_selection 0.0067, forward_selection 0.0069, learned_weights 0.0120, stacking 0.0121, threshold 0.0120, top_k 0.0072 | – | – |
| 8 | – | – | 0.0026 | 0.0081 | – | – | – |
| 9 | – | – | 0.0480 | – | backward_elimination 0.0060, best_party 0.0060, cost_aware 0.0054, diversity_selection 0.0056, dynamic_selection 0.0118, equal_weights 0.0114, exhaustive_selection 0.0059, forward_selection 0.0055, learned_weights 0.0113, stacking 0.0119, threshold 0.0121, top_k 0.0056 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
