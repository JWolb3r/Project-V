# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73463 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73463 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68979 | 0.80057 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.81760 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73530 | 0.81476 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73255 | 0.81263 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71529 | 0.79276 |
| 5 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72282 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71490 | 0.79418 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71490 | 0.79418 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69793 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71845 | 0.79844 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71293 | 0.79844 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71465 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78141 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78566 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78566 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78566 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70700 | 0.79702 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68209 | 0.79347 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70700 | 0.79702 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78566 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78566 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70361 | 0.79702 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70700 | 0.79702 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78566 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.01353 | -0.00142 |
| 2 | best_party | 3 | paired | -0.01145 | -0.00994 |
| 2 | cost_aware | 3 | paired | -0.01145 | -0.00994 |
| 2 | diversity_selection | 3 | paired | -0.01353 | -0.00142 |
| 2 | dynamic_selection | 3 | paired | -0.05629 | -0.01348 |
| 2 | equal_weights | 3 | paired | -0.01353 | -0.00142 |
| 2 | exhaustive_selection | 3 | paired | -0.01353 | -0.00142 |
| 2 | forward_selection | 3 | paired | -0.01353 | -0.00142 |
| 2 | learned_weights | 3 | paired | -0.00388 | +0.00355 |
| 2 | stacking | 3 | paired | -0.01078 | +0.00071 |
| 2 | threshold | 3 | paired | -0.01353 | -0.00142 |
| 2 | top_k | 3 | paired | -0.01353 | -0.00142 |
| 4 | – | 9 | paired | +0.01274 | +0.00639 |
| 5 | – | 1 | paired | +0.00042 | +0.00213 |
| 6 | backward_elimination | 1 | paired | -0.00775 | +0.00213 |
| 6 | best_party | 1 | paired | -0.00750 | -0.00071 |
| 6 | cost_aware | 1 | paired | -0.00750 | -0.00071 |
| 6 | diversity_selection | 1 | paired | -0.00775 | +0.00213 |
| 6 | dynamic_selection | 1 | paired | -0.02448 | +0.00213 |
| 6 | equal_weights | 1 | paired | -0.00775 | +0.00213 |
| 6 | exhaustive_selection | 1 | paired | -0.00775 | +0.00213 |
| 6 | forward_selection | 1 | paired | -0.00775 | +0.00213 |
| 6 | learned_weights | 1 | paired | -0.00395 | +0.00355 |
| 6 | stacking | 1 | paired | -0.00948 | +0.00355 |
| 6 | threshold | 1 | paired | -0.00775 | +0.00213 |
| 6 | top_k | 1 | paired | -0.00775 | +0.00213 |
| 7 | – | 3 | paired | -0.05338 | -0.03265 |
| 8 | backward_elimination | 9 | paired | -0.00714 | -0.00071 |
| 8 | best_party | 9 | paired | -0.00714 | -0.00071 |
| 8 | cost_aware | 9 | paired | -0.00714 | -0.00071 |
| 8 | diversity_selection | 9 | paired | +0.00445 | +0.01065 |
| 8 | dynamic_selection | 9 | paired | -0.02045 | +0.00710 |
| 8 | equal_weights | 9 | paired | +0.00445 | +0.01065 |
| 8 | exhaustive_selection | 9 | paired | -0.00714 | -0.00071 |
| 8 | forward_selection | 9 | paired | -0.00714 | -0.00071 |
| 8 | learned_weights | 9 | paired | +0.00574 | +0.00994 |
| 8 | stacking | 9 | paired | +0.00107 | +0.01065 |
| 8 | threshold | 9 | paired | +0.00445 | +0.01065 |
| 8 | top_k | 9 | paired | -0.00714 | -0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00640 | +0.00497 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03374 | -0.00142 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00561 | +0.00379 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00947 | +0.00000 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00561 | +0.00379 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00947 | +0.00000 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00947 | +0.00000 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00870 | -0.00379 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00561 | +0.00379 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01340 | -0.00804 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00070 | +0.00568 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00870 | -0.00379 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00947 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0887 | 0.0139 | – | – | – |
| 2 | – | – | 0.0849 | – | backward_elimination 0.0148, best_party 0.0066, cost_aware 0.0070, diversity_selection 0.0134, dynamic_selection 0.0128, equal_weights 0.0127, exhaustive_selection 0.0129, forward_selection 0.0135, learned_weights 0.0138, stacking 0.0130, threshold 0.0124, top_k 0.0123 | – | – |
| 3 | – | – | 0.0906 | 0.0130 | – | – | – |
| 4 | – | – | 0.0034 | 0.0084 | – | – | – |
| 5 | – | – | 0.0038 | 0.0093 | – | – | – |
| 6 | – | – | 0.0821 | – | backward_elimination 0.0143, best_party 0.0068, cost_aware 0.0069, diversity_selection 0.0133, dynamic_selection 0.0130, equal_weights 0.0134, exhaustive_selection 0.0129, forward_selection 0.0132, learned_weights 0.0131, stacking 0.0130, threshold 0.0131, top_k 0.0131 | – | – |
| 7 | – | – | 0.0036 | 0.0089 | – | – | – |
| 8 | – | – | 0.0779 | – | backward_elimination 0.0069, best_party 0.0069, cost_aware 0.0066, diversity_selection 0.0130, dynamic_selection 0.0129, equal_weights 0.0134, exhaustive_selection 0.0067, forward_selection 0.0063, learned_weights 0.0125, stacking 0.0131, threshold 0.0126, top_k 0.0062 | – | – |
| 9 | – | – | 0.0974 | 0.0124 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
