# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64731 | 0.78708 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69923 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71680 | 0.80696 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71741 | 0.80625 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69923 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72323 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71494 | 0.78211 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71494 | 0.78211 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71494 | 0.78211 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67384 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71349 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71673 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71021 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69879 | 0.79276 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65015 | 0.78353 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69879 | 0.79276 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71964 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71229 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.79489 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02589 | -0.01916 |
| 4 | – | 9 | paired | +0.02069 | +0.01632 |
| 5 | backward_elimination | 9 | paired | +0.02069 | +0.01632 |
| 5 | best_party | 9 | paired | +0.02069 | +0.01632 |
| 5 | cost_aware | 9 | paired | +0.02069 | +0.01632 |
| 5 | diversity_selection | 9 | paired | +0.02069 | +0.01632 |
| 5 | dynamic_selection | 9 | paired | -0.05523 | +0.00071 |
| 5 | equal_weights | 9 | paired | -0.00331 | +0.01348 |
| 5 | exhaustive_selection | 9 | paired | +0.02069 | +0.01632 |
| 5 | forward_selection | 9 | paired | +0.02069 | +0.01632 |
| 5 | learned_weights | 9 | paired | +0.01425 | +0.02058 |
| 5 | stacking | 9 | paired | +0.01487 | +0.01987 |
| 5 | threshold | 9 | paired | -0.00331 | +0.01348 |
| 5 | top_k | 9 | paired | +0.02069 | +0.01632 |
| 6 | – | 2 | paired | -0.00747 | -0.01278 |
| 7 | backward_elimination | 2 | paired | -0.01219 | +0.00142 |
| 7 | best_party | 2 | paired | -0.00747 | -0.01278 |
| 7 | cost_aware | 2 | paired | -0.00747 | -0.01278 |
| 7 | diversity_selection | 2 | paired | -0.01219 | +0.00142 |
| 7 | dynamic_selection | 2 | paired | -0.04856 | -0.00568 |
| 7 | equal_weights | 2 | paired | -0.01219 | +0.00142 |
| 7 | exhaustive_selection | 2 | paired | -0.01219 | +0.00142 |
| 7 | forward_selection | 2 | paired | -0.01219 | +0.00142 |
| 7 | learned_weights | 2 | paired | -0.00891 | +0.00284 |
| 7 | stacking | 2 | paired | -0.00567 | +0.00426 |
| 7 | threshold | 2 | paired | -0.01219 | +0.00142 |
| 7 | top_k | 2 | paired | -0.01219 | +0.00142 |
| 8 | backward_elimination | 3 | paired | -0.02589 | -0.01916 |
| 8 | best_party | 3 | paired | -0.02589 | -0.01916 |
| 8 | cost_aware | 3 | paired | -0.02589 | -0.01916 |
| 8 | diversity_selection | 3 | paired | -0.04729 | -0.02129 |
| 8 | dynamic_selection | 3 | paired | -0.09593 | -0.03052 |
| 8 | equal_weights | 3 | paired | -0.04729 | -0.02129 |
| 8 | exhaustive_selection | 3 | paired | -0.02589 | -0.01916 |
| 8 | forward_selection | 3 | paired | -0.02589 | -0.01916 |
| 8 | learned_weights | 3 | paired | -0.02644 | -0.01561 |
| 8 | stacking | 3 | paired | -0.03379 | -0.01561 |
| 8 | threshold | 3 | paired | -0.02589 | -0.01916 |
| 8 | top_k | 3 | paired | -0.02589 | -0.01916 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00820 | +0.00284 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00580 | -0.00047 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00422 | -0.00520 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00580 | -0.00047 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01293 | -0.00118 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00580 | -0.00047 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01380 | -0.00142 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00703 | +0.00260 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00580 | -0.00047 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06657 | -0.01183 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00422 | -0.00520 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00422 | -0.00520 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02093 | -0.00213 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0035 | 0.0082 | – | – | – |
| 2 | – | – | 0.0885 | 0.0119 | – | – | – |
| 3 | – | – | 0.0893 | 0.0132 | – | – | – |
| 4 | – | – | 0.0033 | 0.0077 | – | – | – |
| 5 | – | – | 0.1001 | – | backward_elimination 0.0083, best_party 0.0066, cost_aware 0.0068, diversity_selection 0.0063, dynamic_selection 0.0130, equal_weights 0.0130, exhaustive_selection 0.0062, forward_selection 0.0067, learned_weights 0.0132, stacking 0.0131, threshold 0.0129, top_k 0.0068 | – | – |
| 6 | – | – | 0.0035 | 0.0089 | – | – | – |
| 7 | – | – | 0.0820 | – | backward_elimination 0.0124, best_party 0.0073, cost_aware 0.0070, diversity_selection 0.0122, dynamic_selection 0.0123, equal_weights 0.0128, exhaustive_selection 0.0121, forward_selection 0.0122, learned_weights 0.0120, stacking 0.0122, threshold 0.0120, top_k 0.0130 | – | – |
| 8 | – | – | 0.0815 | – | backward_elimination 0.0070, best_party 0.0067, cost_aware 0.0064, diversity_selection 0.0125, dynamic_selection 0.0126, equal_weights 0.0123, exhaustive_selection 0.0069, forward_selection 0.0064, learned_weights 0.0129, stacking 0.0127, threshold 0.0065, top_k 0.0071 | – | – |
| 9 | – | – | 0.0984 | 0.0121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
