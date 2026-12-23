# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63958 | 0.75231 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70520 | 0.78850 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70221 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70520 | 0.78850 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70520 | 0.78850 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70221 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66372 | 0.78495 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70015 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70221 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70221 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71829 | 0.80199 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72867 | 0.80412 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70015 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70520 | 0.78850 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68136 | 0.77431 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68136 | 0.77431 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68136 | 0.77431 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66920 | 0.78070 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63837 | 0.78921 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66699 | 0.79134 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68136 | 0.77431 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68136 | 0.77431 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66547 | 0.78211 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68549 | 0.78637 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66699 | 0.79134 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68136 | 0.77431 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69985 | 0.78353 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71575 | 0.79205 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71575 | 0.79205 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69985 | 0.78353 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66282 | 0.78495 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70291 | 0.79560 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69985 | 0.78353 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69985 | 0.78353 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70594 | 0.78992 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70991 | 0.79276 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70291 | 0.79560 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69985 | 0.78353 |
| 8 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71575 | 0.79205 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.06297 | -0.03407 |
| 4 | – | 1 | paired | -0.01721 | -0.00639 |
| 5 | backward_elimination | 1 | paired | -0.02019 | -0.00142 |
| 5 | best_party | 1 | paired | -0.01721 | -0.00639 |
| 5 | cost_aware | 1 | paired | -0.01721 | -0.00639 |
| 5 | diversity_selection | 1 | paired | -0.02019 | -0.00142 |
| 5 | dynamic_selection | 1 | paired | -0.05868 | -0.00994 |
| 5 | equal_weights | 1 | paired | -0.02225 | +0.00000 |
| 5 | exhaustive_selection | 1 | paired | -0.02019 | -0.00142 |
| 5 | forward_selection | 1 | paired | -0.02019 | -0.00142 |
| 5 | learned_weights | 1 | paired | -0.00411 | +0.00710 |
| 5 | stacking | 1 | paired | +0.00626 | +0.00923 |
| 5 | threshold | 1 | paired | -0.02225 | +0.00000 |
| 5 | top_k | 1 | paired | -0.01721 | -0.00639 |
| 6 | backward_elimination | 9 | paired | -0.02118 | -0.01207 |
| 6 | best_party | 9 | paired | -0.02118 | -0.01207 |
| 6 | cost_aware | 9 | paired | -0.02118 | -0.01207 |
| 6 | diversity_selection | 9 | paired | -0.03334 | -0.00568 |
| 6 | dynamic_selection | 9 | paired | -0.06417 | +0.00284 |
| 6 | equal_weights | 9 | paired | -0.03555 | +0.00497 |
| 6 | exhaustive_selection | 9 | paired | -0.02118 | -0.01207 |
| 6 | forward_selection | 9 | paired | -0.02118 | -0.01207 |
| 6 | learned_weights | 9 | paired | -0.03707 | -0.00426 |
| 6 | stacking | 9 | paired | -0.01705 | +0.00000 |
| 6 | threshold | 9 | paired | -0.03555 | +0.00497 |
| 6 | top_k | 9 | paired | -0.02118 | -0.01207 |
| 7 | backward_elimination | 3 | paired | -0.04624 | -0.03052 |
| 7 | best_party | 3 | paired | -0.03033 | -0.02200 |
| 7 | cost_aware | 3 | paired | -0.03033 | -0.02200 |
| 7 | diversity_selection | 3 | paired | -0.04624 | -0.03052 |
| 7 | dynamic_selection | 3 | paired | -0.08326 | -0.02910 |
| 7 | equal_weights | 3 | paired | -0.04317 | -0.01845 |
| 7 | exhaustive_selection | 3 | paired | -0.04624 | -0.03052 |
| 7 | forward_selection | 3 | paired | -0.04624 | -0.03052 |
| 7 | learned_weights | 3 | paired | -0.04015 | -0.02413 |
| 7 | stacking | 3 | paired | -0.03617 | -0.02129 |
| 7 | threshold | 3 | paired | -0.04317 | -0.01845 |
| 7 | top_k | 3 | paired | -0.04624 | -0.03052 |
| 8 | – | 3 | paired | -0.03033 | -0.02200 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02291 | -0.01348 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03366 | -0.00449 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03683 | -0.02082 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02711 | -0.00710 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02920 | -0.01467 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02920 | -0.01467 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06870 | -0.01207 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03366 | -0.00449 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01565 | -0.00402 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02291 | -0.01348 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03326 | -0.01254 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02920 | -0.01467 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02821 | -0.01632 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0896 | 0.0132 | – | – | – |
| 2 | – | – | 0.0033 | 0.0070 | – | – | – |
| 3 | – | – | 0.0907 | 0.0134 | – | – | – |
| 4 | – | – | 0.0030 | 0.0066 | – | – | – |
| 5 | – | – | 0.0995 | – | backward_elimination 0.0124, best_party 0.0055, cost_aware 0.0056, diversity_selection 0.0100, dynamic_selection 0.0157, equal_weights 0.0156, exhaustive_selection 0.0096, forward_selection 0.0097, learned_weights 0.0145, stacking 0.0146, threshold 0.0174, top_k 0.0058 | – | – |
| 6 | – | – | 0.0939 | – | backward_elimination 0.0058, best_party 0.0052, cost_aware 0.0055, diversity_selection 0.0102, dynamic_selection 0.0156, equal_weights 0.0155, exhaustive_selection 0.0051, forward_selection 0.0052, learned_weights 0.0147, stacking 0.0152, threshold 0.0151, top_k 0.0049 | – | – |
| 7 | – | – | 0.1003 | – | backward_elimination 0.0098, best_party 0.0057, cost_aware 0.0051, diversity_selection 0.0099, dynamic_selection 0.0156, equal_weights 0.0144, exhaustive_selection 0.0100, forward_selection 0.0100, learned_weights 0.0150, stacking 0.0158, threshold 0.0157, top_k 0.0100 | – | – |
| 8 | – | – | 0.0035 | 0.0068 | – | – | – |
| 9 | – | – | 0.0975 | 0.0121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
