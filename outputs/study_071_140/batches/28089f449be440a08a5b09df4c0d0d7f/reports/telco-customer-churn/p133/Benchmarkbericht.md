# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68671 | 0.77786 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68671 | 0.77786 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68671 | 0.77786 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68856 | 0.79276 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64277 | 0.78211 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67183 | 0.78708 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68671 | 0.77786 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68671 | 0.77786 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68770 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70292 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67183 | 0.78708 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68671 | 0.77786 |
| 2 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63681 | 0.75302 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65386 | 0.75089 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72101 | 0.79631 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72101 | 0.79631 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66837 | 0.78708 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70566 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72626 | 0.80696 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.73016 | 0.80908 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63536 | 0.77857 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67585 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71774 | 0.80270 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71985 | 0.80483 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69594 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79347 |
| 8 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63938 | 0.75018 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01584 | -0.00852 |
| 1 | best_party | 9 | paired | -0.01584 | -0.00852 |
| 1 | cost_aware | 9 | paired | -0.01584 | -0.00852 |
| 1 | diversity_selection | 9 | paired | -0.01398 | +0.00639 |
| 1 | dynamic_selection | 9 | paired | -0.05977 | -0.00426 |
| 1 | equal_weights | 9 | paired | -0.03071 | +0.00071 |
| 1 | exhaustive_selection | 9 | paired | -0.01584 | -0.00852 |
| 1 | forward_selection | 9 | paired | -0.01584 | -0.00852 |
| 1 | learned_weights | 9 | paired | -0.01485 | +0.00710 |
| 1 | stacking | 9 | paired | +0.00038 | +0.00994 |
| 1 | threshold | 9 | paired | -0.03071 | +0.00071 |
| 1 | top_k | 9 | paired | -0.01584 | -0.00852 |
| 2 | – | 9 | paired | -0.06573 | -0.03336 |
| 5 | – | 3 | paired | -0.06855 | -0.04400 |
| 6 | backward_elimination | 4 | paired | -0.01615 | -0.00284 |
| 6 | best_party | 4 | paired | -0.02507 | -0.01774 |
| 6 | cost_aware | 4 | paired | -0.02507 | -0.01774 |
| 6 | diversity_selection | 4 | paired | -0.01615 | -0.00284 |
| 6 | dynamic_selection | 4 | paired | -0.07771 | -0.02697 |
| 6 | equal_weights | 4 | paired | -0.04043 | -0.01703 |
| 6 | exhaustive_selection | 4 | paired | -0.01615 | -0.00284 |
| 6 | forward_selection | 4 | paired | -0.01615 | -0.00284 |
| 6 | learned_weights | 4 | paired | -0.01982 | -0.00710 |
| 6 | stacking | 4 | paired | -0.01592 | -0.00497 |
| 6 | threshold | 4 | paired | -0.01615 | -0.00284 |
| 6 | top_k | 4 | paired | -0.01615 | -0.00284 |
| 7 | backward_elimination | 3 | paired | -0.00878 | -0.00142 |
| 7 | best_party | 3 | paired | -0.00878 | -0.00142 |
| 7 | cost_aware | 3 | paired | -0.00878 | -0.00142 |
| 7 | diversity_selection | 3 | paired | -0.00878 | -0.00142 |
| 7 | dynamic_selection | 3 | paired | -0.08704 | -0.01632 |
| 7 | equal_weights | 3 | paired | -0.04655 | -0.00710 |
| 7 | exhaustive_selection | 3 | paired | -0.00878 | -0.00142 |
| 7 | forward_selection | 3 | paired | -0.00878 | -0.00142 |
| 7 | learned_weights | 3 | paired | -0.00466 | +0.00781 |
| 7 | stacking | 3 | paired | -0.00255 | +0.00994 |
| 7 | threshold | 3 | paired | -0.02646 | -0.00142 |
| 7 | top_k | 3 | paired | -0.00878 | -0.00142 |
| 8 | – | 4 | paired | -0.10670 | -0.06388 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03923 | -0.00781 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.00426 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01297 | +0.00071 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00603 | +0.00497 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.00426 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02444 | -0.00118 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.00426 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01656 | -0.00923 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08033 | -0.04708 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.00426 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01656 | -0.00923 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01311 | +0.00260 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07484 | -0.01585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0945 | – | backward_elimination 0.0073, best_party 0.0063, cost_aware 0.0061, diversity_selection 0.0124, dynamic_selection 0.0174, equal_weights 0.0183, exhaustive_selection 0.0065, forward_selection 0.0065, learned_weights 0.0171, stacking 0.0176, threshold 0.0175, top_k 0.0061 | – | – |
| 2 | – | – | 0.0038 | 0.0092 | – | – | – |
| 3 | – | – | 0.0896 | 0.0125 | – | – | – |
| 4 | – | – | 0.0956 | 0.0134 | – | – | – |
| 5 | – | – | 0.0035 | 0.0083 | – | – | – |
| 6 | – | – | 0.1054 | – | backward_elimination 0.0131, best_party 0.0070, cost_aware 0.0067, diversity_selection 0.0130, dynamic_selection 0.0200, equal_weights 0.0196, exhaustive_selection 0.0131, forward_selection 0.0130, learned_weights 0.0188, stacking 0.0193, threshold 0.0127, top_k 0.0132 | – | – |
| 7 | – | – | 0.1017 | – | backward_elimination 0.0059, best_party 0.0058, cost_aware 0.0054, diversity_selection 0.0058, dynamic_selection 0.0182, equal_weights 0.0180, exhaustive_selection 0.0060, forward_selection 0.0060, learned_weights 0.0177, stacking 0.0171, threshold 0.0116, top_k 0.0059 | – | – |
| 8 | – | – | 0.0036 | 0.0096 | – | – | – |
| 9 | – | – | 0.0974 | 0.0123 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
