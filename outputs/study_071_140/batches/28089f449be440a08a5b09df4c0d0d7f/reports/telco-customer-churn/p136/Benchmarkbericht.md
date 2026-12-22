# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69931 | 0.79844 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69675 | 0.78637 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69675 | 0.78637 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69931 | 0.79844 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67490 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70569 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69931 | 0.79844 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69931 | 0.79844 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69869 | 0.79631 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71342 | 0.79702 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70569 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69931 | 0.79844 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73021 | 0.80625 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68370 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71741 | 0.80625 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72452 | 0.80341 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73472 | 0.80908 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73021 | 0.80625 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71275 | 0.79134 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69675 | 0.78637 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68045 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72793 | 0.81476 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72522 | 0.80412 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72933 | 0.80767 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72172 | 0.80057 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72724 | 0.79986 |
| 8 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70554 | 0.78566 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00965 | -0.00355 |
| 3 | backward_elimination | 9 | paired | -0.00323 | +0.01207 |
| 3 | best_party | 9 | paired | -0.00580 | +0.00000 |
| 3 | cost_aware | 9 | paired | -0.00580 | +0.00000 |
| 3 | diversity_selection | 9 | paired | -0.00323 | +0.01207 |
| 3 | dynamic_selection | 9 | paired | -0.02764 | +0.00852 |
| 3 | equal_weights | 9 | paired | +0.00315 | +0.01348 |
| 3 | exhaustive_selection | 9 | paired | -0.00323 | +0.01207 |
| 3 | forward_selection | 9 | paired | -0.00323 | +0.01207 |
| 3 | learned_weights | 9 | paired | -0.00385 | +0.00994 |
| 3 | stacking | 9 | paired | +0.01088 | +0.01065 |
| 3 | threshold | 9 | paired | +0.00315 | +0.01348 |
| 3 | top_k | 9 | paired | -0.00323 | +0.01207 |
| 5 | backward_elimination | 1 | paired | -0.00965 | -0.00355 |
| 5 | best_party | 1 | paired | -0.00965 | -0.00355 |
| 5 | cost_aware | 1 | paired | -0.00965 | -0.00355 |
| 5 | diversity_selection | 1 | paired | +0.00781 | +0.01136 |
| 5 | dynamic_selection | 1 | paired | -0.03870 | +0.00284 |
| 5 | equal_weights | 1 | paired | -0.00499 | +0.01136 |
| 5 | exhaustive_selection | 1 | paired | -0.00965 | -0.00355 |
| 5 | forward_selection | 1 | paired | -0.00965 | -0.00355 |
| 5 | learned_weights | 1 | paired | +0.00211 | +0.00852 |
| 5 | stacking | 1 | paired | +0.01232 | +0.01419 |
| 5 | threshold | 1 | paired | +0.00781 | +0.01136 |
| 5 | top_k | 1 | paired | -0.00965 | -0.00355 |
| 6 | – | 9 | paired | -0.00580 | +0.00000 |
| 7 | backward_elimination | 4 | paired | -0.01884 | -0.01419 |
| 7 | best_party | 4 | paired | -0.01884 | -0.01419 |
| 7 | cost_aware | 4 | paired | -0.01884 | -0.01419 |
| 7 | diversity_selection | 4 | paired | -0.01884 | -0.01419 |
| 7 | dynamic_selection | 4 | paired | -0.06563 | -0.01703 |
| 7 | equal_weights | 4 | paired | -0.01815 | +0.00071 |
| 7 | exhaustive_selection | 4 | paired | -0.01884 | -0.01419 |
| 7 | forward_selection | 4 | paired | -0.01884 | -0.01419 |
| 7 | learned_weights | 4 | paired | -0.02086 | -0.00994 |
| 7 | stacking | 4 | paired | -0.01675 | -0.00639 |
| 7 | threshold | 4 | paired | -0.02436 | -0.01348 |
| 7 | top_k | 4 | paired | -0.01884 | -0.01419 |
| 8 | – | 4 | paired | -0.04055 | -0.02839 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00475 | +0.00308 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00447 | +0.00379 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00667 | +0.00852 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01143 | -0.00591 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00753 | +0.00284 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01143 | -0.00591 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01866 | -0.01065 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01057 | -0.00189 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01057 | -0.00189 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01057 | -0.00189 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04399 | -0.00189 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01057 | -0.00189 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00215 | +0.00615 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0886 | 0.0130 | – | – | – |
| 2 | – | – | 0.0032 | 0.0069 | – | – | – |
| 3 | – | – | 0.0906 | – | backward_elimination 0.0115, best_party 0.0055, cost_aware 0.0057, diversity_selection 0.0117, dynamic_selection 0.0162, equal_weights 0.0156, exhaustive_selection 0.0108, forward_selection 0.0107, learned_weights 0.0154, stacking 0.0154, threshold 0.0153, top_k 0.0103 | – | – |
| 4 | – | – | 0.0879 | 0.0132 | – | – | – |
| 5 | – | – | 0.0975 | – | backward_elimination 0.0058, best_party 0.0052, cost_aware 0.0056, diversity_selection 0.0096, dynamic_selection 0.0149, equal_weights 0.0146, exhaustive_selection 0.0053, forward_selection 0.0051, learned_weights 0.0152, stacking 0.0149, threshold 0.0097, top_k 0.0052 | – | – |
| 6 | – | – | 0.0035 | 0.0078 | – | – | – |
| 7 | – | – | 0.1016 | – | backward_elimination 0.0053, best_party 0.0047, cost_aware 0.0048, diversity_selection 0.0046, dynamic_selection 0.0151, equal_weights 0.0147, exhaustive_selection 0.0049, forward_selection 0.0047, learned_weights 0.0153, stacking 0.0149, threshold 0.0097, top_k 0.0049 | – | – |
| 8 | – | – | 0.0034 | 0.0073 | – | – | – |
| 9 | – | – | 0.0977 | 0.0123 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
