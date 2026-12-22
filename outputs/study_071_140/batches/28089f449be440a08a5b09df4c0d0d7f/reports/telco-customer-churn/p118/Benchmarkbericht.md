# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57153 | 0.74095 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60941 | 0.75089 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68934 | 0.77573 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68934 | 0.77573 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68934 | 0.77573 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66575 | 0.77786 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52976 | 0.75586 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58969 | 0.77076 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68934 | 0.77573 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68934 | 0.77573 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61093 | 0.77573 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.73427 | 0.80270 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66575 | 0.77786 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68934 | 0.77573 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52480 | 0.75656 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59713 | 0.77644 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64640 | 0.78495 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72391 | 0.79986 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63322 | 0.78353 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68641 | 0.78424 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64976 | 0.76295 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50776 | 0.75373 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57504 | 0.76863 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65015 | 0.77928 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71280 | 0.79702 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67019 | 0.78353 |
| 9 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63605 | 0.75515 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.15066 | -0.05891 |
| 3 | – | 6 | paired | -0.12977 | -0.05678 |
| 4 | backward_elimination | 6 | paired | -0.04984 | -0.03194 |
| 4 | best_party | 6 | paired | -0.04984 | -0.03194 |
| 4 | cost_aware | 6 | paired | -0.04984 | -0.03194 |
| 4 | diversity_selection | 6 | paired | -0.07343 | -0.02981 |
| 4 | dynamic_selection | 6 | paired | -0.20942 | -0.05181 |
| 4 | equal_weights | 6 | paired | -0.14949 | -0.03691 |
| 4 | exhaustive_selection | 6 | paired | -0.04984 | -0.03194 |
| 4 | forward_selection | 6 | paired | -0.04984 | -0.03194 |
| 4 | learned_weights | 6 | paired | -0.12825 | -0.03194 |
| 4 | stacking | 6 | paired | -0.00491 | -0.00497 |
| 4 | threshold | 6 | paired | -0.07343 | -0.02981 |
| 4 | top_k | 6 | paired | -0.04984 | -0.03194 |
| 7 | backward_elimination | 5 | paired | -0.05530 | -0.02910 |
| 7 | best_party | 5 | paired | -0.05530 | -0.02910 |
| 7 | cost_aware | 5 | paired | -0.05530 | -0.02910 |
| 7 | diversity_selection | 5 | paired | -0.05530 | -0.02910 |
| 7 | dynamic_selection | 5 | paired | -0.21691 | -0.05678 |
| 7 | equal_weights | 5 | paired | -0.14458 | -0.03691 |
| 7 | exhaustive_selection | 5 | paired | -0.05530 | -0.02910 |
| 7 | forward_selection | 5 | paired | -0.05530 | -0.02910 |
| 7 | learned_weights | 5 | paired | -0.09532 | -0.02839 |
| 7 | stacking | 5 | paired | -0.01780 | -0.01348 |
| 7 | threshold | 5 | paired | -0.10849 | -0.02981 |
| 7 | top_k | 5 | paired | -0.05530 | -0.02910 |
| 8 | backward_elimination | 2 | paired | -0.05200 | -0.01632 |
| 8 | best_party | 2 | paired | -0.07243 | -0.03691 |
| 8 | cost_aware | 2 | paired | -0.05200 | -0.01632 |
| 8 | diversity_selection | 2 | paired | -0.05200 | -0.01632 |
| 8 | dynamic_selection | 2 | paired | -0.21443 | -0.04613 |
| 8 | equal_weights | 2 | paired | -0.14715 | -0.03123 |
| 8 | exhaustive_selection | 2 | paired | -0.05200 | -0.01632 |
| 8 | forward_selection | 2 | paired | -0.05200 | -0.01632 |
| 8 | learned_weights | 2 | paired | -0.07204 | -0.02058 |
| 8 | stacking | 2 | paired | -0.00939 | -0.00284 |
| 8 | threshold | 2 | paired | -0.05200 | -0.01632 |
| 8 | top_k | 2 | paired | -0.05200 | -0.01632 |
| 9 | – | 5 | paired | -0.10566 | -0.05820 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09853 | -0.02697 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05238 | -0.02579 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06025 | -0.02508 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05919 | -0.03265 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05238 | -0.02579 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05238 | -0.02579 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12870 | -0.05796 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01070 | -0.00710 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07797 | -0.02531 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05238 | -0.02579 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14708 | -0.03501 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05238 | -0.02579 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.21359 | -0.05157 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0022 | 0.0053 | – | – | – |
| 2 | – | – | 0.0581 | 0.0110 | – | – | – |
| 3 | – | – | 0.0020 | 0.0052 | – | – | – |
| 4 | – | – | 0.1010 | – | backward_elimination 0.0046, best_party 0.0035, cost_aware 0.0041, diversity_selection 0.0071, dynamic_selection 0.0169, equal_weights 0.0173, exhaustive_selection 0.0033, forward_selection 0.0033, learned_weights 0.0171, stacking 0.0167, threshold 0.0067, top_k 0.0030 | – | – |
| 5 | – | – | 0.0570 | 0.0116 | – | – | – |
| 6 | – | – | 0.0579 | 0.0112 | – | – | – |
| 7 | – | – | 0.1042 | – | backward_elimination 0.0044, best_party 0.0035, cost_aware 0.0037, diversity_selection 0.0036, dynamic_selection 0.0180, equal_weights 0.0164, exhaustive_selection 0.0038, forward_selection 0.0035, learned_weights 0.0159, stacking 0.0165, threshold 0.0103, top_k 0.0038 | – | – |
| 8 | – | – | 0.0989 | – | backward_elimination 0.0070, best_party 0.0035, cost_aware 0.0063, diversity_selection 0.0067, dynamic_selection 0.0168, equal_weights 0.0167, exhaustive_selection 0.0063, forward_selection 0.0066, learned_weights 0.0177, stacking 0.0166, threshold 0.0073, top_k 0.0068 | – | – |
| 9 | – | – | 0.0020 | 0.0049 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
