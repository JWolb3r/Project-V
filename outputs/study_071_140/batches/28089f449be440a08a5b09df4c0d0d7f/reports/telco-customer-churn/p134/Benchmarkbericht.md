# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60396 | 0.77502 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64173 | 0.78211 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68565 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70085 | 0.79489 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68691 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67076 | 0.76579 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66152 | 0.76366 |
| 6 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71036 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70472 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71036 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66661 | 0.78708 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70430 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71036 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71036 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70974 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72074 | 0.80199 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70430 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70430 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68321 | 0.79986 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71826 | 0.80908 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73184 | 0.81192 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74043 | 0.81476 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70952 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72088 | 0.79560 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01051 | -0.00213 |
| 1 | best_party | 9 | paired | -0.01051 | -0.00213 |
| 1 | cost_aware | 9 | paired | -0.01051 | -0.00213 |
| 1 | diversity_selection | 9 | paired | -0.01051 | -0.00213 |
| 1 | dynamic_selection | 9 | paired | -0.09858 | -0.01136 |
| 1 | equal_weights | 9 | paired | -0.06081 | -0.00426 |
| 1 | exhaustive_selection | 9 | paired | -0.01051 | -0.00213 |
| 1 | forward_selection | 9 | paired | -0.01051 | -0.00213 |
| 1 | learned_weights | 9 | paired | -0.01689 | +0.00497 |
| 1 | stacking | 9 | paired | -0.00169 | +0.00852 |
| 1 | threshold | 9 | paired | -0.01563 | +0.00710 |
| 1 | top_k | 9 | paired | -0.01051 | -0.00213 |
| 3 | – | 2 | paired | -0.05165 | -0.02910 |
| 5 | – | 9 | paired | -0.04102 | -0.02271 |
| 6 | – | 4 | paired | -0.02520 | -0.01845 |
| 7 | backward_elimination | 2 | paired | -0.01205 | +0.00355 |
| 7 | best_party | 2 | paired | -0.01768 | -0.00426 |
| 7 | cost_aware | 2 | paired | -0.01768 | -0.00426 |
| 7 | diversity_selection | 2 | paired | -0.01205 | +0.00355 |
| 7 | dynamic_selection | 2 | paired | -0.05580 | -0.00781 |
| 7 | equal_weights | 2 | paired | -0.01810 | +0.00355 |
| 7 | exhaustive_selection | 2 | paired | -0.01205 | +0.00355 |
| 7 | forward_selection | 2 | paired | -0.01205 | +0.00355 |
| 7 | learned_weights | 2 | paired | -0.01266 | +0.00426 |
| 7 | stacking | 2 | paired | -0.00166 | +0.00710 |
| 7 | threshold | 2 | paired | -0.01810 | +0.00355 |
| 7 | top_k | 2 | paired | -0.01810 | +0.00355 |
| 8 | backward_elimination | 4 | paired | -0.02520 | -0.01845 |
| 8 | best_party | 4 | paired | -0.02520 | -0.01845 |
| 8 | cost_aware | 4 | paired | -0.02520 | -0.01845 |
| 8 | diversity_selection | 4 | paired | -0.02520 | -0.01845 |
| 8 | dynamic_selection | 4 | paired | -0.06287 | -0.01419 |
| 8 | equal_weights | 4 | paired | -0.02782 | -0.00497 |
| 8 | exhaustive_selection | 4 | paired | -0.02520 | -0.01845 |
| 8 | forward_selection | 4 | paired | -0.02520 | -0.01845 |
| 8 | learned_weights | 4 | paired | -0.01424 | -0.00213 |
| 8 | stacking | 4 | paired | -0.00565 | +0.00071 |
| 8 | threshold | 4 | paired | -0.03656 | -0.01845 |
| 8 | top_k | 4 | paired | -0.02520 | -0.01845 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01592 | -0.00568 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01592 | -0.00568 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01592 | -0.00568 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00300 | +0.00544 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01794 | -0.00568 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07242 | -0.01112 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01592 | -0.00568 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03558 | -0.00189 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03929 | -0.02342 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01780 | -0.00828 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02343 | -0.00260 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01460 | +0.00237 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01780 | -0.00828 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1195 | – | backward_elimination 0.0058, best_party 0.0050, cost_aware 0.0051, diversity_selection 0.0050, dynamic_selection 0.0153, equal_weights 0.0151, exhaustive_selection 0.0047, forward_selection 0.0048, learned_weights 0.0153, stacking 0.0152, threshold 0.0102, top_k 0.0046 | – | – |
| 2 | – | – | 0.0846 | 0.0129 | – | – | – |
| 3 | – | – | 0.0035 | 0.0075 | – | – | – |
| 4 | – | – | 0.0878 | 0.0135 | – | – | – |
| 5 | – | – | 0.0034 | 0.0076 | – | – | – |
| 6 | – | – | 0.0032 | 0.0068 | – | – | – |
| 7 | – | – | 0.0983 | – | backward_elimination 0.0093, best_party 0.0049, cost_aware 0.0045, diversity_selection 0.0091, dynamic_selection 0.0152, equal_weights 0.0149, exhaustive_selection 0.0090, forward_selection 0.0091, learned_weights 0.0144, stacking 0.0145, threshold 0.0144, top_k 0.0148 | – | – |
| 8 | – | – | 0.1022 | – | backward_elimination 0.0053, best_party 0.0054, cost_aware 0.0053, diversity_selection 0.0052, dynamic_selection 0.0148, equal_weights 0.0145, exhaustive_selection 0.0051, forward_selection 0.0054, learned_weights 0.0149, stacking 0.0161, threshold 0.0105, top_k 0.0056 | – | – |
| 9 | – | – | 0.0984 | 0.0120 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
