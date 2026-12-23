# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68764 | 0.78708 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66068 | 0.75302 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70500 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68764 | 0.78708 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68764 | 0.78708 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70215 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60646 | 0.77644 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64835 | 0.78708 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70500 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70500 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70358 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71690 | 0.80057 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67511 | 0.79418 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70500 | 0.79915 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70998 | 0.79347 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70998 | 0.79347 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70998 | 0.79347 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69517 | 0.79418 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59302 | 0.77147 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65309 | 0.78779 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70998 | 0.79347 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70998 | 0.79347 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70083 | 0.79631 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71656 | 0.79773 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69784 | 0.79844 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70998 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.55047 | 0.74379 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68140 | 0.78282 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68140 | 0.78282 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68140 | 0.78282 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69045 | 0.78850 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56623 | 0.76508 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62078 | 0.78141 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68140 | 0.78282 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68140 | 0.78282 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68141 | 0.79276 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71565 | 0.80057 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69172 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68140 | 0.78282 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.05844 | -0.02697 |
| 4 | – | 9 | paired | -0.04186 | -0.03336 |
| 5 | backward_elimination | 3 | paired | -0.04109 | -0.01490 |
| 5 | best_party | 3 | paired | -0.05844 | -0.02697 |
| 5 | cost_aware | 3 | paired | -0.05844 | -0.02697 |
| 5 | diversity_selection | 3 | paired | -0.04393 | -0.01419 |
| 5 | dynamic_selection | 3 | paired | -0.13962 | -0.03762 |
| 5 | equal_weights | 3 | paired | -0.09773 | -0.02697 |
| 5 | exhaustive_selection | 3 | paired | -0.04109 | -0.01490 |
| 5 | forward_selection | 3 | paired | -0.04109 | -0.01490 |
| 5 | learned_weights | 3 | paired | -0.04250 | -0.01419 |
| 5 | stacking | 3 | paired | -0.02919 | -0.01348 |
| 5 | threshold | 3 | paired | -0.07097 | -0.01987 |
| 5 | top_k | 3 | paired | -0.04109 | -0.01490 |
| 6 | backward_elimination | 1 | paired | -0.01243 | -0.00142 |
| 6 | best_party | 1 | paired | -0.01243 | -0.00142 |
| 6 | cost_aware | 1 | paired | -0.01243 | -0.00142 |
| 6 | diversity_selection | 1 | paired | -0.02723 | -0.00071 |
| 6 | dynamic_selection | 1 | paired | -0.12938 | -0.02342 |
| 6 | equal_weights | 1 | paired | -0.06932 | -0.00710 |
| 6 | exhaustive_selection | 1 | paired | -0.01243 | -0.00142 |
| 6 | forward_selection | 1 | paired | -0.01243 | -0.00142 |
| 6 | learned_weights | 1 | paired | -0.02158 | +0.00142 |
| 6 | stacking | 1 | paired | -0.00584 | +0.00284 |
| 6 | threshold | 1 | paired | -0.02456 | +0.00355 |
| 6 | top_k | 1 | paired | -0.01243 | -0.00142 |
| 7 | – | 1 | paired | -0.17194 | -0.05110 |
| 8 | backward_elimination | 9 | paired | -0.02115 | -0.00355 |
| 8 | best_party | 9 | paired | -0.02115 | -0.00355 |
| 8 | cost_aware | 9 | paired | -0.02115 | -0.00355 |
| 8 | diversity_selection | 9 | paired | -0.01209 | +0.00213 |
| 8 | dynamic_selection | 9 | paired | -0.13632 | -0.02129 |
| 8 | equal_weights | 9 | paired | -0.08176 | -0.00497 |
| 8 | exhaustive_selection | 9 | paired | -0.02115 | -0.00355 |
| 8 | forward_selection | 9 | paired | -0.02115 | -0.00355 |
| 8 | learned_weights | 9 | paired | -0.02113 | +0.00639 |
| 8 | stacking | 9 | paired | +0.01310 | +0.01419 |
| 8 | threshold | 9 | paired | -0.01082 | +0.01207 |
| 8 | top_k | 9 | paired | -0.02115 | -0.00355 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.00213 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00731 | +0.00118 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08293 | -0.01301 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13511 | -0.02744 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02775 | -0.00426 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02489 | -0.00662 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02489 | -0.00662 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03545 | -0.00142 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09074 | -0.03714 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02489 | -0.00662 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03067 | -0.01065 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02489 | -0.00662 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03067 | -0.01065 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3718 | 0.0518 | – | – | – |
| 2 | – | – | 0.0793 | 0.0336 | – | 69632 | – |
| 3 | – | – | 0.4254 | 0.0635 | – | – | – |
| 4 | – | – | 0.0568 | 0.0321 | – | 40960 | – |
| 5 | – | – | 1.1970 | – | backward_elimination 0.0479, best_party 0.0275, cost_aware 0.0247, diversity_selection 0.0635, dynamic_selection 0.1026, equal_weights 0.0941, exhaustive_selection 0.0436, forward_selection 0.0533, learned_weights 0.1185, stacking 0.1124, threshold 0.0608, top_k 0.0472 | 4554752 | – |
| 6 | – | – | 1.2553 | – | backward_elimination 0.0268, best_party 0.0262, cost_aware 0.0211, diversity_selection 0.0394, dynamic_selection 0.1202, equal_weights 0.1095, exhaustive_selection 0.0308, forward_selection 0.0286, learned_weights 0.1662, stacking 0.1052, threshold 0.0595, top_k 0.0224 | 4825088 | – |
| 7 | – | – | 0.1192 | 0.0352 | – | 49152 | – |
| 8 | – | – | 1.3022 | – | backward_elimination 0.0342, best_party 0.0239, cost_aware 0.0240, diversity_selection 0.0497, dynamic_selection 0.1282, equal_weights 0.1488, exhaustive_selection 0.0352, forward_selection 0.0296, learned_weights 0.1023, stacking 0.1002, threshold 0.0634, top_k 0.0339 | 5664768 | – |
| 9 | – | – | 0.6173 | 0.0948 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
