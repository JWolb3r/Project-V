# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70085 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70085 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70085 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69376 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57479 | 0.77218 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61833 | 0.78282 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70085 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70085 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68291 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70495 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.67875 | 0.79347 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70085 | 0.79347 |
| 2 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69365 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69365 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55666 | 0.76721 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61212 | 0.77857 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69365 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69365 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69793 | 0.79702 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72224 | 0.80412 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66928 | 0.78992 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69365 | 0.79489 |
| 6 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70176 | 0.78424 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69948 | 0.79205 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56939 | 0.76721 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62736 | 0.78211 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69858 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72580 | 0.80412 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68916 | 0.79418 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00169 | +0.00710 |
| 1 | best_party | 9 | paired | -0.00169 | +0.00710 |
| 1 | cost_aware | 9 | paired | -0.00169 | +0.00710 |
| 1 | diversity_selection | 9 | paired | -0.00879 | +0.00710 |
| 1 | dynamic_selection | 9 | paired | -0.12775 | -0.01419 |
| 1 | equal_weights | 9 | paired | -0.08421 | -0.00355 |
| 1 | exhaustive_selection | 9 | paired | -0.00169 | +0.00710 |
| 1 | forward_selection | 9 | paired | -0.00169 | +0.00710 |
| 1 | learned_weights | 9 | paired | -0.01963 | +0.00710 |
| 1 | stacking | 9 | paired | +0.00241 | +0.00923 |
| 1 | threshold | 9 | paired | -0.02379 | +0.00710 |
| 1 | top_k | 9 | paired | -0.00169 | +0.00710 |
| 2 | – | 4 | paired | -0.04004 | -0.02271 |
| 5 | backward_elimination | 4 | paired | -0.05244 | -0.01916 |
| 5 | best_party | 4 | paired | -0.04004 | -0.02271 |
| 5 | cost_aware | 4 | paired | -0.04004 | -0.02271 |
| 5 | diversity_selection | 4 | paired | -0.05244 | -0.01916 |
| 5 | dynamic_selection | 4 | paired | -0.18942 | -0.04684 |
| 5 | equal_weights | 4 | paired | -0.13396 | -0.03549 |
| 5 | exhaustive_selection | 4 | paired | -0.05244 | -0.01916 |
| 5 | forward_selection | 4 | paired | -0.05244 | -0.01916 |
| 5 | learned_weights | 4 | paired | -0.04815 | -0.01703 |
| 5 | stacking | 4 | paired | -0.02384 | -0.00994 |
| 5 | threshold | 4 | paired | -0.07680 | -0.02413 |
| 5 | top_k | 4 | paired | -0.05244 | -0.01916 |
| 6 | – | 3 | paired | -0.01017 | -0.00710 |
| 7 | – | 9 | paired | -0.00078 | -0.00213 |
| 8 | backward_elimination | 3 | paired | -0.01017 | -0.00710 |
| 8 | best_party | 3 | paired | -0.01017 | -0.00710 |
| 8 | cost_aware | 3 | paired | -0.01017 | -0.00710 |
| 8 | diversity_selection | 3 | paired | -0.02292 | -0.00284 |
| 8 | dynamic_selection | 3 | paired | -0.15301 | -0.02768 |
| 8 | equal_weights | 3 | paired | -0.09504 | -0.01278 |
| 8 | exhaustive_selection | 3 | paired | -0.01017 | -0.00710 |
| 8 | forward_selection | 3 | paired | -0.01017 | -0.00710 |
| 8 | learned_weights | 3 | paired | -0.02383 | +0.00355 |
| 8 | stacking | 3 | paired | +0.00340 | +0.00923 |
| 8 | threshold | 3 | paired | -0.03325 | -0.00071 |
| 8 | top_k | 3 | paired | -0.01017 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04461 | -0.00591 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00601 | +0.00284 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02143 | -0.00639 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03054 | -0.00213 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01700 | -0.01065 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02805 | -0.00497 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01730 | -0.00757 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10440 | -0.01727 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02143 | -0.00639 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02143 | -0.00639 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02143 | -0.00639 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15673 | -0.02957 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01730 | -0.00757 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9231 | – | backward_elimination 0.0154, best_party 0.0275, cost_aware 0.0143, diversity_selection 0.0300, dynamic_selection 0.0637, equal_weights 0.0665, exhaustive_selection 0.0127, forward_selection 0.0170, learned_weights 0.0869, stacking 0.1546, threshold 0.0787, top_k 0.0322 | 4997120 | – |
| 2 | – | – | 0.1309 | 0.0189 | – | 73728 | – |
| 3 | – | – | 0.2459 | 0.0365 | – | – | – |
| 4 | – | – | 0.2308 | 0.0486 | – | – | – |
| 5 | – | – | 0.9515 | – | backward_elimination 0.0445, best_party 0.0140, cost_aware 0.0200, diversity_selection 0.0261, dynamic_selection 0.0643, equal_weights 0.0567, exhaustive_selection 0.0319, forward_selection 0.0707, learned_weights 0.1370, stacking 0.0983, threshold 0.0378, top_k 0.0252 | 6111232 | – |
| 6 | – | – | 0.0336 | 0.0193 | – | 24576 | – |
| 7 | – | – | 0.2385 | 0.0312 | – | 28672 | – |
| 8 | – | – | 0.8998 | – | backward_elimination 0.0160, best_party 0.0149, cost_aware 0.0189, diversity_selection 0.0261, dynamic_selection 0.0636, equal_weights 0.1088, exhaustive_selection 0.0246, forward_selection 0.0260, learned_weights 0.1019, stacking 0.1152, threshold 0.0442, top_k 0.0150 | 5570560 | – |
| 9 | – | – | 0.4564 | 0.0543 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
