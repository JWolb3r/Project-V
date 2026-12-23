# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70696 | 0.78779 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70696 | 0.78779 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70696 | 0.78779 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68880 | 0.79063 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63259 | 0.78282 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66418 | 0.78353 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70696 | 0.78779 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70696 | 0.78779 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70218 | 0.79205 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71275 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67415 | 0.78424 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70696 | 0.78779 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62758 | 0.74734 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65577 | 0.76153 |
| 6 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63960 | 0.77076 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70636 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70636 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70636 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71356 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67784 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70989 | 0.80412 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70636 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70636 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71704 | 0.80199 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72862 | 0.80696 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71993 | 0.80554 |
| 7 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70636 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70867 | 0.79276 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70867 | 0.79276 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70867 | 0.79276 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68189 | 0.78495 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63756 | 0.78708 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66794 | 0.78850 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70867 | 0.79276 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70867 | 0.79276 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68669 | 0.78921 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70763 | 0.79631 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67451 | 0.78992 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70867 | 0.79276 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01544 | -0.00710 |
| 1 | best_party | 2 | paired | -0.01544 | -0.00710 |
| 1 | cost_aware | 2 | paired | -0.01544 | -0.00710 |
| 1 | diversity_selection | 2 | paired | -0.03361 | -0.00426 |
| 1 | dynamic_selection | 2 | paired | -0.08982 | -0.01207 |
| 1 | equal_weights | 2 | paired | -0.05823 | -0.01136 |
| 1 | exhaustive_selection | 2 | paired | -0.01544 | -0.00710 |
| 1 | forward_selection | 2 | paired | -0.01544 | -0.00710 |
| 1 | learned_weights | 2 | paired | -0.02022 | -0.00284 |
| 1 | stacking | 2 | paired | -0.00965 | -0.00355 |
| 1 | threshold | 2 | paired | -0.04825 | -0.01065 |
| 1 | top_k | 2 | paired | -0.01544 | -0.00710 |
| 3 | – | 2 | paired | -0.09482 | -0.04755 |
| 5 | – | 8 | paired | -0.04677 | -0.02484 |
| 6 | – | 4 | paired | -0.10648 | -0.04329 |
| 7 | backward_elimination | 4 | paired | -0.03972 | -0.02626 |
| 7 | best_party | 4 | paired | -0.03972 | -0.02626 |
| 7 | cost_aware | 4 | paired | -0.03972 | -0.02626 |
| 7 | diversity_selection | 4 | paired | -0.03252 | -0.01561 |
| 7 | dynamic_selection | 4 | paired | -0.06825 | -0.01703 |
| 7 | equal_weights | 4 | paired | -0.03619 | -0.00994 |
| 7 | exhaustive_selection | 4 | paired | -0.03972 | -0.02626 |
| 7 | forward_selection | 4 | paired | -0.03972 | -0.02626 |
| 7 | learned_weights | 4 | paired | -0.02904 | -0.01207 |
| 7 | stacking | 4 | paired | -0.01746 | -0.00710 |
| 7 | threshold | 4 | paired | -0.02616 | -0.00852 |
| 7 | top_k | 4 | paired | -0.03972 | -0.02626 |
| 9 | backward_elimination | 8 | paired | +0.00613 | +0.00639 |
| 9 | best_party | 8 | paired | +0.00613 | +0.00639 |
| 9 | cost_aware | 8 | paired | +0.00613 | +0.00639 |
| 9 | diversity_selection | 8 | paired | -0.02065 | -0.00142 |
| 9 | dynamic_selection | 8 | paired | -0.06498 | +0.00071 |
| 9 | equal_weights | 8 | paired | -0.03460 | +0.00213 |
| 9 | exhaustive_selection | 8 | paired | +0.00613 | +0.00639 |
| 9 | forward_selection | 8 | paired | +0.00613 | +0.00639 |
| 9 | learned_weights | 8 | paired | -0.01585 | +0.00284 |
| 9 | stacking | 8 | paired | +0.00508 | +0.00994 |
| 9 | threshold | 8 | paired | -0.02803 | +0.00355 |
| 9 | top_k | 8 | paired | +0.00613 | +0.00639 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01634 | -0.00899 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01634 | -0.00899 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07435 | -0.00946 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01634 | -0.00899 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01634 | -0.00899 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08269 | -0.03856 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00734 | -0.00024 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02893 | -0.00710 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02170 | -0.00402 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01634 | -0.00899 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03415 | -0.00520 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01634 | -0.00899 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04301 | -0.00639 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3467 | – | backward_elimination 0.0565, best_party 0.0481, cost_aware 0.0530, diversity_selection 0.0686, dynamic_selection 0.2156, equal_weights 0.1989, exhaustive_selection 0.0269, forward_selection 0.0235, learned_weights 0.1257, stacking 0.1507, threshold 0.1808, top_k 0.0304 | 4583424 | – |
| 2 | – | – | 0.3986 | 0.0689 | – | – | – |
| 3 | – | – | 0.1274 | 0.0497 | – | 81920 | – |
| 4 | – | – | 0.2222 | 0.1035 | – | – | – |
| 5 | – | – | 0.0550 | 0.0397 | – | 45056 | – |
| 6 | – | – | 0.0651 | 0.0592 | – | 53248 | – |
| 7 | – | – | 1.1720 | – | backward_elimination 0.0372, best_party 0.0349, cost_aware 0.0349, diversity_selection 0.0624, dynamic_selection 0.1466, equal_weights 0.1540, exhaustive_selection 0.0373, forward_selection 0.0311, learned_weights 0.1482, stacking 0.1493, threshold 0.1243, top_k 0.0352 | 5668864 | – |
| 8 | – | – | 1.4933 | 0.1007 | – | – | – |
| 9 | – | – | 2.0946 | – | backward_elimination 0.0351, best_party 0.0364, cost_aware 0.0347, diversity_selection 0.0833, dynamic_selection 0.2921, equal_weights 0.1898, exhaustive_selection 0.0322, forward_selection 0.0312, learned_weights 0.2252, stacking 0.1764, threshold 0.0885, top_k 0.0250 | 6406144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
