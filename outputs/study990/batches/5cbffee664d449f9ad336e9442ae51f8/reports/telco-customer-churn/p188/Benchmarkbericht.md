# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67942 | 0.77147 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 4 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 4 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 4 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 4 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62516 | 0.77573 |
| 4 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65011 | 0.77715 |
| 4 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 4 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 4 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67789 | 0.78070 |
| 4 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65458 | 0.77502 |
| 4 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65011 | 0.77715 |
| 4 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69317 | 0.77644 |
| 6 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69317 | 0.77644 |
| 6 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65849 | 0.78424 |
| 6 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70525 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 6 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68893 | 0.78921 |
| 7 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66140 | 0.78637 |
| 7 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68856 | 0.79276 |
| 7 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70556 | 0.79418 |
| 7 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68788 | 0.79205 |
| 7 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68856 | 0.79276 |
| 7 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69383 | 0.77715 |
| 8 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69317 | 0.77644 |
| 9 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66690 | 0.76153 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02253 | -0.00426 |
| 4 | backward_elimination | 2 | paired | -0.02889 | -0.00284 |
| 4 | best_party | 2 | paired | -0.02889 | -0.00284 |
| 4 | cost_aware | 2 | paired | -0.02889 | -0.00284 |
| 4 | diversity_selection | 2 | paired | -0.02889 | -0.00284 |
| 4 | dynamic_selection | 2 | paired | -0.07063 | +0.01136 |
| 4 | equal_weights | 2 | paired | -0.04568 | +0.01278 |
| 4 | exhaustive_selection | 2 | paired | -0.02889 | -0.00284 |
| 4 | forward_selection | 2 | paired | -0.02889 | -0.00284 |
| 4 | learned_weights | 2 | paired | -0.01790 | +0.01632 |
| 4 | stacking | 2 | paired | -0.04122 | +0.01065 |
| 4 | threshold | 2 | paired | -0.04568 | +0.01278 |
| 4 | top_k | 2 | paired | -0.02889 | -0.00284 |
| 6 | backward_elimination | 5 | paired | -0.01951 | +0.01065 |
| 6 | best_party | 5 | paired | -0.01527 | -0.00213 |
| 6 | cost_aware | 5 | paired | -0.01527 | -0.00213 |
| 6 | diversity_selection | 5 | paired | -0.01951 | +0.01065 |
| 6 | dynamic_selection | 5 | paired | -0.04995 | +0.00568 |
| 6 | equal_weights | 5 | paired | -0.01951 | +0.01065 |
| 6 | exhaustive_selection | 5 | paired | -0.01951 | +0.01065 |
| 6 | forward_selection | 5 | paired | -0.01951 | +0.01065 |
| 6 | learned_weights | 5 | paired | -0.00319 | +0.01065 |
| 6 | stacking | 5 | paired | -0.01951 | +0.01065 |
| 6 | threshold | 5 | paired | -0.01951 | +0.01065 |
| 6 | top_k | 5 | paired | -0.01951 | +0.01065 |
| 7 | backward_elimination | 3 | paired | -0.00812 | +0.00142 |
| 7 | best_party | 3 | paired | -0.00812 | +0.00142 |
| 7 | cost_aware | 3 | paired | -0.00812 | +0.00142 |
| 7 | diversity_selection | 3 | paired | -0.00812 | +0.00142 |
| 7 | dynamic_selection | 3 | paired | -0.04055 | +0.01065 |
| 7 | equal_weights | 3 | paired | -0.01339 | +0.01703 |
| 7 | exhaustive_selection | 3 | paired | -0.00812 | +0.00142 |
| 7 | forward_selection | 3 | paired | -0.00812 | +0.00142 |
| 7 | learned_weights | 3 | paired | +0.00361 | +0.01845 |
| 7 | stacking | 3 | paired | -0.01408 | +0.01632 |
| 7 | threshold | 3 | paired | -0.01339 | +0.01703 |
| 7 | top_k | 3 | paired | -0.00812 | +0.00142 |
| 8 | – | 5 | paired | -0.01527 | -0.00213 |
| 9 | – | 2 | paired | -0.02889 | -0.00284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02223 | -0.00308 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01743 | -0.00118 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01884 | +0.00308 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01884 | +0.00308 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00583 | +0.01514 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02619 | +0.01348 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01884 | +0.00308 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01884 | +0.00308 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02619 | +0.01348 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01743 | -0.00118 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01884 | +0.00308 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05371 | +0.00923 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02493 | +0.01254 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0157 | 0.0446 | – | 16384 | – |
| 2 | – | – | 0.0757 | 0.0612 | – | – | – |
| 3 | – | – | 0.0759 | 0.0593 | – | – | – |
| 4 | – | – | 0.0744 | – | backward_elimination 0.2047, best_party 0.0578, cost_aware 0.0573, diversity_selection 0.0586, dynamic_selection 0.1388, equal_weights 0.0956, exhaustive_selection 0.0431, forward_selection 0.0519, learned_weights 0.1130, stacking 0.1091, threshold 0.1151, top_k 0.0553 | 6692864 | – |
| 5 | – | – | 0.0793 | 0.0584 | – | – | – |
| 6 | – | – | 0.0663 | – | backward_elimination 0.1115, best_party 0.0437, cost_aware 0.0374, diversity_selection 0.0779, dynamic_selection 0.0770, equal_weights 0.1015, exhaustive_selection 0.0772, forward_selection 0.0775, learned_weights 0.0915, stacking 0.1121, threshold 0.1137, top_k 0.1136 | 5312512 | – |
| 7 | – | – | 0.0770 | – | backward_elimination 0.0532, best_party 0.0517, cost_aware 0.0502, diversity_selection 0.0522, dynamic_selection 0.1090, equal_weights 0.1133, exhaustive_selection 0.0546, forward_selection 0.0549, learned_weights 0.0760, stacking 0.0761, threshold 0.0774, top_k 0.0359 | 6275072 | – |
| 8 | – | – | 0.0287 | 0.0488 | – | 16384 | – |
| 9 | – | – | 0.0210 | 0.0504 | – | 28672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
