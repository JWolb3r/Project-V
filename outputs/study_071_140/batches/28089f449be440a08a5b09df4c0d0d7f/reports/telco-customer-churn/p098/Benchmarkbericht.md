# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73441 | 0.80767 |
| 3 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70873 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70873 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70287 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72828 | 0.80837 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72697 | 0.80767 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72214 | 0.80341 |
| 5 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 6 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70873 | 0.79347 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68924 | 0.79347 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62064 | 0.77715 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68924 | 0.79347 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68972 | 0.78850 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70736 | 0.79205 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68924 | 0.79347 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73441 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73441 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68584 | 0.78992 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72670 | 0.80270 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73159 | 0.80483 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72740 | 0.80341 |
| 9 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68541 | 0.77502 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.00477 | +0.00000 |
| 4 | backward_elimination | 3 | paired | -0.01957 | -0.00994 |
| 4 | best_party | 3 | paired | -0.03299 | -0.01987 |
| 4 | cost_aware | 3 | paired | -0.03299 | -0.01987 |
| 4 | diversity_selection | 3 | paired | -0.01957 | -0.00994 |
| 4 | dynamic_selection | 3 | paired | -0.03884 | -0.01348 |
| 4 | equal_weights | 3 | paired | -0.01957 | -0.00994 |
| 4 | exhaustive_selection | 3 | paired | -0.01957 | -0.00994 |
| 4 | forward_selection | 3 | paired | -0.01957 | -0.00994 |
| 4 | learned_weights | 3 | paired | -0.01344 | -0.00497 |
| 4 | stacking | 3 | paired | -0.01474 | -0.00568 |
| 4 | threshold | 3 | paired | -0.01957 | -0.00994 |
| 4 | top_k | 3 | paired | -0.01957 | -0.00994 |
| 6 | – | 3 | paired | -0.03299 | -0.01987 |
| 7 | backward_elimination | 1 | paired | -0.03678 | -0.02484 |
| 7 | best_party | 1 | paired | -0.03678 | -0.02484 |
| 7 | cost_aware | 1 | paired | -0.03678 | -0.02484 |
| 7 | diversity_selection | 1 | paired | -0.03295 | -0.00639 |
| 7 | dynamic_selection | 1 | paired | -0.10155 | -0.02271 |
| 7 | equal_weights | 1 | paired | -0.03295 | -0.00639 |
| 7 | exhaustive_selection | 1 | paired | -0.03678 | -0.02484 |
| 7 | forward_selection | 1 | paired | -0.03678 | -0.02484 |
| 7 | learned_weights | 1 | paired | -0.03247 | -0.01136 |
| 7 | stacking | 1 | paired | -0.01483 | -0.00781 |
| 7 | threshold | 1 | paired | -0.03295 | -0.00639 |
| 7 | top_k | 1 | paired | -0.03678 | -0.02484 |
| 8 | backward_elimination | 5 | paired | -0.01178 | -0.00426 |
| 8 | best_party | 5 | paired | -0.00477 | +0.00000 |
| 8 | cost_aware | 5 | paired | -0.00477 | +0.00000 |
| 8 | diversity_selection | 5 | paired | -0.01178 | -0.00426 |
| 8 | dynamic_selection | 5 | paired | -0.05334 | -0.01774 |
| 8 | equal_weights | 5 | paired | -0.01178 | -0.00426 |
| 8 | exhaustive_selection | 5 | paired | -0.01178 | -0.00426 |
| 8 | forward_selection | 5 | paired | -0.01178 | -0.00426 |
| 8 | learned_weights | 5 | paired | -0.01248 | -0.00497 |
| 8 | stacking | 5 | paired | -0.00759 | -0.00284 |
| 8 | threshold | 5 | paired | -0.01178 | -0.00426 |
| 8 | top_k | 5 | paired | -0.01178 | -0.00426 |
| 9 | – | 1 | paired | -0.03678 | -0.02484 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02485 | -0.01490 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06458 | -0.01798 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02271 | -0.01301 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02271 | -0.01301 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02271 | -0.01301 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02143 | -0.00686 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02485 | -0.01490 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02485 | -0.01490 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02143 | -0.00686 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02143 | -0.00686 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01239 | -0.00544 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02271 | -0.01301 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01946 | -0.00710 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0760 | 0.0136 | – | – | – |
| 2 | – | – | 0.0028 | 0.0084 | – | – | – |
| 3 | – | – | 0.0582 | 0.0123 | – | – | – |
| 4 | – | – | 0.0500 | – | backward_elimination 0.0133, best_party 0.0070, cost_aware 0.0075, diversity_selection 0.0127, dynamic_selection 0.0126, equal_weights 0.0126, exhaustive_selection 0.0118, forward_selection 0.0129, learned_weights 0.0125, stacking 0.0120, threshold 0.0124, top_k 0.0120 | – | – |
| 5 | – | – | 0.0789 | 0.0127 | – | – | – |
| 6 | – | – | 0.0027 | 0.0087 | – | – | – |
| 7 | – | – | 0.0530 | – | backward_elimination 0.0067, best_party 0.0063, cost_aware 0.0061, diversity_selection 0.0129, dynamic_selection 0.0128, equal_weights 0.0131, exhaustive_selection 0.0077, forward_selection 0.0066, learned_weights 0.0127, stacking 0.0127, threshold 0.0138, top_k 0.0065 | – | – |
| 8 | – | – | 0.0509 | – | backward_elimination 0.0128, best_party 0.0067, cost_aware 0.0068, diversity_selection 0.0124, dynamic_selection 0.0123, equal_weights 0.0125, exhaustive_selection 0.0122, forward_selection 0.0120, learned_weights 0.0126, stacking 0.0123, threshold 0.0124, top_k 0.0117 | – | – |
| 9 | – | – | 0.0032 | 0.0093 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
