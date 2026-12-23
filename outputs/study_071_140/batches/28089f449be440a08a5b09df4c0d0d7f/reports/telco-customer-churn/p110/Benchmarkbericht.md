# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 3 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70843 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70221 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70221 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70843 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69023 | 0.80270 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71201 | 0.80625 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70843 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70843 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70774 | 0.79915 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71501 | 0.80057 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71201 | 0.80625 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70843 | 0.79986 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63702 | 0.78282 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66995 | 0.79063 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70832 | 0.79702 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71160 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71444 | 0.80128 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72522 | 0.80412 |
| 6 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70897 | 0.79702 |
| 7 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 8 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63766 | 0.77644 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66831 | 0.78424 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70810 | 0.79347 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71016 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66831 | 0.78424 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70736 | 0.79205 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00303 | +0.00426 |
| 3 | – | 8 | paired | -0.03182 | -0.01561 |
| 4 | backward_elimination | 7 | paired | -0.03328 | -0.01348 |
| 4 | best_party | 7 | paired | -0.03950 | -0.01987 |
| 4 | cost_aware | 7 | paired | -0.03950 | -0.01987 |
| 4 | diversity_selection | 7 | paired | -0.03328 | -0.01348 |
| 4 | dynamic_selection | 7 | paired | -0.05149 | -0.01065 |
| 4 | equal_weights | 7 | paired | -0.02971 | -0.00710 |
| 4 | exhaustive_selection | 7 | paired | -0.03328 | -0.01348 |
| 4 | forward_selection | 7 | paired | -0.03328 | -0.01348 |
| 4 | learned_weights | 7 | paired | -0.03398 | -0.01419 |
| 4 | stacking | 7 | paired | -0.02670 | -0.01278 |
| 4 | threshold | 7 | paired | -0.02971 | -0.00710 |
| 4 | top_k | 7 | paired | -0.03328 | -0.01348 |
| 5 | backward_elimination | 1 | paired | +0.00303 | +0.00426 |
| 5 | best_party | 1 | paired | +0.00303 | +0.00426 |
| 5 | cost_aware | 1 | paired | +0.00303 | +0.00426 |
| 5 | diversity_selection | 1 | paired | +0.00303 | +0.00426 |
| 5 | dynamic_selection | 1 | paired | -0.08517 | -0.01703 |
| 5 | equal_weights | 1 | paired | -0.05224 | -0.00923 |
| 5 | exhaustive_selection | 1 | paired | +0.00303 | +0.00426 |
| 5 | forward_selection | 1 | paired | +0.00303 | +0.00426 |
| 5 | learned_weights | 1 | paired | -0.01387 | -0.00284 |
| 5 | stacking | 1 | paired | -0.01059 | -0.00213 |
| 5 | threshold | 1 | paired | -0.00775 | +0.00142 |
| 5 | top_k | 1 | paired | +0.00303 | +0.00426 |
| 6 | – | 7 | paired | -0.03274 | -0.01632 |
| 9 | backward_elimination | 8 | paired | -0.03182 | -0.01561 |
| 9 | best_party | 8 | paired | -0.03182 | -0.01561 |
| 9 | cost_aware | 8 | paired | -0.03182 | -0.01561 |
| 9 | diversity_selection | 8 | paired | -0.03182 | -0.01561 |
| 9 | dynamic_selection | 8 | paired | -0.10153 | -0.03123 |
| 9 | equal_weights | 8 | paired | -0.07087 | -0.02342 |
| 9 | exhaustive_selection | 8 | paired | -0.03182 | -0.01561 |
| 9 | forward_selection | 8 | paired | -0.03182 | -0.01561 |
| 9 | learned_weights | 8 | paired | -0.03108 | -0.01419 |
| 9 | stacking | 8 | paired | -0.02902 | -0.01207 |
| 9 | threshold | 8 | paired | -0.07087 | -0.02342 |
| 9 | top_k | 8 | paired | -0.03182 | -0.01561 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02631 | -0.01041 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02210 | -0.00899 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02069 | -0.00828 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07939 | -0.01964 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02069 | -0.00828 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02277 | -0.01041 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02069 | -0.00828 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05094 | -0.01325 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02277 | -0.01041 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03611 | -0.00970 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02069 | -0.00828 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02051 | -0.00923 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02069 | -0.00828 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0575 | 0.0110 | – | – | – |
| 2 | – | – | 0.0025 | 0.0070 | – | – | – |
| 3 | – | – | 0.0022 | 0.0066 | – | – | – |
| 4 | – | – | 0.0674 | – | backward_elimination 0.0103, best_party 0.0042, cost_aware 0.0047, diversity_selection 0.0096, dynamic_selection 0.0137, equal_weights 0.0142, exhaustive_selection 0.0096, forward_selection 0.0092, learned_weights 0.0128, stacking 0.0138, threshold 0.0141, top_k 0.0093 | – | – |
| 5 | – | – | 0.0654 | – | backward_elimination 0.0052, best_party 0.0055, cost_aware 0.0059, diversity_selection 0.0053, dynamic_selection 0.0144, equal_weights 0.0139, exhaustive_selection 0.0053, forward_selection 0.0053, learned_weights 0.0137, stacking 0.0130, threshold 0.0092, top_k 0.0051 | – | – |
| 6 | – | – | 0.0025 | 0.0070 | – | – | – |
| 7 | – | – | 0.0549 | 0.0108 | – | – | – |
| 8 | – | – | 0.0583 | 0.0108 | – | – | – |
| 9 | – | – | 0.0670 | – | backward_elimination 0.0051, best_party 0.0053, cost_aware 0.0052, diversity_selection 0.0048, dynamic_selection 0.0136, equal_weights 0.0129, exhaustive_selection 0.0051, forward_selection 0.0049, learned_weights 0.0129, stacking 0.0132, threshold 0.0154, top_k 0.0052 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
