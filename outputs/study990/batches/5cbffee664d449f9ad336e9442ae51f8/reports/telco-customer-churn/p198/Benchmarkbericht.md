# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67031 | 0.78637 |
| 3 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67011 | 0.77147 |
| 3 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67011 | 0.77147 |
| 3 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67011 | 0.77147 |
| 3 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62809 | 0.78424 |
| 3 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67031 | 0.78637 |
| 3 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67011 | 0.77147 |
| 3 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67011 | 0.77147 |
| 3 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65851 | 0.77644 |
| 3 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66416 | 0.78070 |
| 3 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64243 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67011 | 0.77147 |
| 4 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66719 | 0.77502 |
| 4 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 4 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 4 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 4 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63576 | 0.77431 |
| 4 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66719 | 0.77502 |
| 4 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 4 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 4 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68006 | 0.78141 |
| 4 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 4 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64213 | 0.76721 |
| 4 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76863 |
| 5 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63683 | 0.74166 |
| 6 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 7 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69563 | 0.77644 |
| 8 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63321 | 0.77857 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69265 | 0.78708 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68751 | 0.78850 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.02761 | -0.00994 |
| 3 | backward_elimination | 2 | paired | -0.02548 | +0.02200 |
| 3 | best_party | 2 | paired | -0.02568 | +0.00710 |
| 3 | cost_aware | 2 | paired | -0.02568 | +0.00710 |
| 3 | diversity_selection | 2 | paired | -0.02568 | +0.00710 |
| 3 | dynamic_selection | 2 | paired | -0.06770 | +0.01987 |
| 3 | equal_weights | 2 | paired | -0.02548 | +0.02200 |
| 3 | exhaustive_selection | 2 | paired | -0.02568 | +0.00710 |
| 3 | forward_selection | 2 | paired | -0.02568 | +0.00710 |
| 3 | learned_weights | 2 | paired | -0.03728 | +0.01207 |
| 3 | stacking | 2 | paired | -0.03163 | +0.01632 |
| 3 | threshold | 2 | paired | -0.05337 | +0.01065 |
| 3 | top_k | 2 | paired | -0.02568 | +0.00710 |
| 4 | backward_elimination | 8 | paired | -0.04125 | -0.00355 |
| 4 | best_party | 8 | paired | -0.02761 | -0.00994 |
| 4 | cost_aware | 8 | paired | -0.02761 | -0.00994 |
| 4 | diversity_selection | 8 | paired | -0.02761 | -0.00994 |
| 4 | dynamic_selection | 8 | paired | -0.07269 | -0.00426 |
| 4 | equal_weights | 8 | paired | -0.04125 | -0.00355 |
| 4 | exhaustive_selection | 8 | paired | -0.02761 | -0.00994 |
| 4 | forward_selection | 8 | paired | -0.02761 | -0.00994 |
| 4 | learned_weights | 8 | paired | -0.02838 | +0.00284 |
| 4 | stacking | 8 | paired | -0.04287 | +0.00000 |
| 4 | threshold | 8 | paired | -0.06632 | -0.01136 |
| 4 | top_k | 8 | paired | -0.02761 | -0.00994 |
| 5 | – | 2 | paired | -0.05896 | -0.02271 |
| 7 | – | 6 | paired | -0.00633 | +0.00071 |
| 9 | backward_elimination | 6 | paired | -0.01444 | +0.01278 |
| 9 | best_party | 6 | paired | -0.00633 | +0.00071 |
| 9 | cost_aware | 6 | paired | -0.00633 | +0.00071 |
| 9 | diversity_selection | 6 | paired | -0.01444 | +0.01278 |
| 9 | dynamic_selection | 6 | paired | -0.06875 | +0.00284 |
| 9 | equal_weights | 6 | paired | -0.01444 | +0.01278 |
| 9 | exhaustive_selection | 6 | paired | -0.01444 | +0.01278 |
| 9 | forward_selection | 6 | paired | -0.00633 | +0.00071 |
| 9 | learned_weights | 6 | paired | -0.00930 | +0.01136 |
| 9 | stacking | 6 | paired | -0.01444 | +0.01278 |
| 9 | threshold | 6 | paired | -0.01444 | +0.01278 |
| 9 | top_k | 6 | paired | -0.01444 | +0.01278 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02965 | +0.00970 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06971 | +0.00615 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02258 | +0.00331 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03097 | -0.01065 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01987 | -0.00071 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02706 | +0.01041 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02258 | +0.00331 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02499 | +0.00875 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02706 | +0.01041 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01987 | -0.00071 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04471 | +0.00402 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02258 | +0.00331 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01987 | -0.00071 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0173 | 0.0393 | – | 94208 | – |
| 2 | – | – | 0.0900 | 0.0678 | – | – | – |
| 3 | – | – | 0.1562 | – | backward_elimination 0.1798, best_party 0.0317, cost_aware 0.0337, diversity_selection 0.0320, dynamic_selection 0.0926, equal_weights 0.0976, exhaustive_selection 0.0329, forward_selection 0.0403, learned_weights 0.1115, stacking 0.0970, threshold 0.0584, top_k 0.0384 | 6733824 | – |
| 4 | – | – | 0.1263 | – | backward_elimination 0.1566, best_party 0.0576, cost_aware 0.0581, diversity_selection 0.0586, dynamic_selection 0.1750, equal_weights 0.1573, exhaustive_selection 0.0608, forward_selection 0.0660, learned_weights 0.1906, stacking 0.1222, threshold 0.0730, top_k 0.0486 | 5906432 | – |
| 5 | – | – | 0.0163 | 0.0519 | – | 196608 | – |
| 6 | – | – | 0.0908 | 0.1071 | – | – | – |
| 7 | – | – | 0.0186 | 0.0313 | – | 36864 | – |
| 8 | – | – | 0.1019 | 0.1617 | – | – | – |
| 9 | – | – | 0.1587 | – | backward_elimination 0.1090, best_party 0.0345, cost_aware 0.0309, diversity_selection 0.1070, dynamic_selection 0.0858, equal_weights 0.0893, exhaustive_selection 0.0974, forward_selection 0.0302, learned_weights 0.1008, stacking 0.0825, threshold 0.0933, top_k 0.0812 | 6578176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
