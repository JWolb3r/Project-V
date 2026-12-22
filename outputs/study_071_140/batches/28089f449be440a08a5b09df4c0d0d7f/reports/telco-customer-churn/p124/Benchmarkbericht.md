# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68495 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68495 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68495 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65573 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68495 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68495 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69662 | 0.79418 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70223 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68495 | 0.78424 |
| 4 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68210 | 0.76650 |
| 5 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67185 | 0.76934 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69068 | 0.77786 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70772 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70772 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67333 | 0.79418 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71148 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71899 | 0.80270 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71697 | 0.80128 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69389 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64471 | 0.78424 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69389 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70631 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70704 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69389 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.79134 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 9 | paired | -0.01759 | -0.00213 |
| 3 | best_party | 9 | paired | -0.01759 | -0.00213 |
| 3 | cost_aware | 9 | paired | -0.01759 | -0.00213 |
| 3 | diversity_selection | 9 | paired | -0.00589 | +0.00710 |
| 3 | dynamic_selection | 9 | paired | -0.04681 | +0.00426 |
| 3 | equal_weights | 9 | paired | -0.00589 | +0.00710 |
| 3 | exhaustive_selection | 9 | paired | -0.01759 | -0.00213 |
| 3 | forward_selection | 9 | paired | -0.01759 | -0.00213 |
| 3 | learned_weights | 9 | paired | -0.00592 | +0.00781 |
| 3 | stacking | 9 | paired | -0.00032 | +0.00852 |
| 3 | threshold | 9 | paired | -0.00589 | +0.00710 |
| 3 | top_k | 9 | paired | -0.01759 | -0.00213 |
| 4 | – | 1 | paired | -0.04030 | -0.02839 |
| 5 | – | 2 | paired | -0.07423 | -0.04471 |
| 6 | – | 9 | paired | -0.01186 | -0.00852 |
| 7 | backward_elimination | 1 | paired | -0.00543 | +0.00639 |
| 7 | best_party | 1 | paired | -0.01469 | -0.00568 |
| 7 | cost_aware | 1 | paired | -0.01469 | -0.00568 |
| 7 | diversity_selection | 1 | paired | -0.00543 | +0.00639 |
| 7 | dynamic_selection | 1 | paired | -0.04907 | -0.00071 |
| 7 | equal_weights | 1 | paired | -0.00543 | +0.00639 |
| 7 | exhaustive_selection | 1 | paired | -0.00543 | +0.00639 |
| 7 | forward_selection | 1 | paired | -0.00543 | +0.00639 |
| 7 | learned_weights | 1 | paired | -0.01092 | +0.00142 |
| 7 | stacking | 1 | paired | -0.00341 | +0.00781 |
| 7 | threshold | 1 | paired | -0.00543 | +0.00639 |
| 7 | top_k | 1 | paired | -0.00543 | +0.00639 |
| 8 | backward_elimination | 2 | paired | -0.03693 | -0.02271 |
| 8 | best_party | 2 | paired | -0.03693 | -0.02271 |
| 8 | cost_aware | 2 | paired | -0.03693 | -0.02271 |
| 8 | diversity_selection | 2 | paired | -0.05219 | -0.02271 |
| 8 | dynamic_selection | 2 | paired | -0.10137 | -0.02981 |
| 8 | equal_weights | 2 | paired | -0.05219 | -0.02271 |
| 8 | exhaustive_selection | 2 | paired | -0.03693 | -0.02271 |
| 8 | forward_selection | 2 | paired | -0.03693 | -0.02271 |
| 8 | learned_weights | 2 | paired | -0.03978 | -0.01774 |
| 8 | stacking | 2 | paired | -0.03904 | -0.01561 |
| 8 | threshold | 2 | paired | -0.05219 | -0.02271 |
| 8 | top_k | 2 | paired | -0.03693 | -0.02271 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01998 | -0.00615 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00308 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01887 | -0.00284 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06575 | -0.00875 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00308 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02307 | -0.01017 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04213 | -0.02721 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01998 | -0.00615 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01998 | -0.00615 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01426 | +0.00024 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01998 | -0.00615 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00308 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02307 | -0.01017 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0881 | 0.0129 | – | – | – |
| 2 | – | – | 0.0905 | 0.0136 | – | – | – |
| 3 | – | – | 0.0740 | – | backward_elimination 0.0076, best_party 0.0065, cost_aware 0.0064, diversity_selection 0.0126, dynamic_selection 0.0131, equal_weights 0.0130, exhaustive_selection 0.0060, forward_selection 0.0064, learned_weights 0.0130, stacking 0.0126, threshold 0.0123, top_k 0.0063 | – | – |
| 4 | – | – | 0.0041 | 0.0101 | – | – | – |
| 5 | – | – | 0.0036 | 0.0099 | – | – | – |
| 6 | – | – | 0.0037 | 0.0096 | – | – | – |
| 7 | – | – | 0.0854 | – | backward_elimination 0.0135, best_party 0.0059, cost_aware 0.0059, diversity_selection 0.0126, dynamic_selection 0.0126, equal_weights 0.0135, exhaustive_selection 0.0123, forward_selection 0.0126, learned_weights 0.0126, stacking 0.0130, threshold 0.0126, top_k 0.0127 | – | – |
| 8 | – | – | 0.0837 | – | backward_elimination 0.0064, best_party 0.0061, cost_aware 0.0065, diversity_selection 0.0125, dynamic_selection 0.0125, equal_weights 0.0124, exhaustive_selection 0.0063, forward_selection 0.0064, learned_weights 0.0163, stacking 0.0134, threshold 0.0136, top_k 0.0070 | – | – |
| 9 | – | – | 0.0972 | 0.0121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
