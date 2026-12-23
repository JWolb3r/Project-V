# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67260 | 0.74663 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69590 | 0.79418 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67732 | 0.77928 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67732 | 0.77928 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67732 | 0.77928 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56047 | 0.76792 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61709 | 0.77999 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67732 | 0.77928 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67732 | 0.77928 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68397 | 0.79205 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71396 | 0.79631 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68872 | 0.79134 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67732 | 0.77928 |
| 5 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64853 | 0.75160 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54894 | 0.74166 |
| 7 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67838 | 0.77644 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67838 | 0.77644 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67838 | 0.77644 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66901 | 0.77786 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57337 | 0.76650 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61707 | 0.77715 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67838 | 0.77644 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67838 | 0.77644 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65327 | 0.77857 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.73019 | 0.80341 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63384 | 0.77928 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67838 | 0.77644 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64406 | 0.77360 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64755 | 0.76721 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64755 | 0.76721 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64406 | 0.77360 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54788 | 0.76437 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59457 | 0.77502 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64406 | 0.77360 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64406 | 0.77360 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63039 | 0.77786 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69466 | 0.78992 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63465 | 0.78141 |
| 9 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64406 | 0.77360 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.04980 | -0.04826 |
| 4 | backward_elimination | 3 | paired | -0.05018 | -0.01987 |
| 4 | best_party | 3 | paired | -0.06876 | -0.03478 |
| 4 | cost_aware | 3 | paired | -0.06876 | -0.03478 |
| 4 | diversity_selection | 3 | paired | -0.06876 | -0.03478 |
| 4 | dynamic_selection | 3 | paired | -0.18561 | -0.04613 |
| 4 | equal_weights | 3 | paired | -0.12899 | -0.03407 |
| 4 | exhaustive_selection | 3 | paired | -0.06876 | -0.03478 |
| 4 | forward_selection | 3 | paired | -0.06876 | -0.03478 |
| 4 | learned_weights | 3 | paired | -0.06211 | -0.02200 |
| 4 | stacking | 3 | paired | -0.03212 | -0.01774 |
| 4 | threshold | 3 | paired | -0.05736 | -0.02271 |
| 4 | top_k | 3 | paired | -0.06876 | -0.03478 |
| 5 | – | 3 | paired | -0.09755 | -0.06246 |
| 6 | – | 7 | paired | -0.15360 | -0.04471 |
| 8 | backward_elimination | 1 | paired | -0.04402 | -0.01845 |
| 8 | best_party | 1 | paired | -0.04402 | -0.01845 |
| 8 | cost_aware | 1 | paired | -0.04402 | -0.01845 |
| 8 | diversity_selection | 1 | paired | -0.05339 | -0.01703 |
| 8 | dynamic_selection | 1 | paired | -0.14903 | -0.02839 |
| 8 | equal_weights | 1 | paired | -0.10534 | -0.01774 |
| 8 | exhaustive_selection | 1 | paired | -0.04402 | -0.01845 |
| 8 | forward_selection | 1 | paired | -0.04402 | -0.01845 |
| 8 | learned_weights | 1 | paired | -0.06913 | -0.01632 |
| 8 | stacking | 1 | paired | +0.00778 | +0.00852 |
| 8 | threshold | 1 | paired | -0.08857 | -0.01561 |
| 8 | top_k | 1 | paired | -0.04402 | -0.01845 |
| 9 | backward_elimination | 7 | paired | -0.05848 | -0.01278 |
| 9 | best_party | 7 | paired | -0.05500 | -0.01916 |
| 9 | cost_aware | 7 | paired | -0.05500 | -0.01916 |
| 9 | diversity_selection | 7 | paired | -0.05848 | -0.01278 |
| 9 | dynamic_selection | 7 | paired | -0.15466 | -0.02200 |
| 9 | equal_weights | 7 | paired | -0.10797 | -0.01136 |
| 9 | exhaustive_selection | 7 | paired | -0.05848 | -0.01278 |
| 9 | forward_selection | 7 | paired | -0.05848 | -0.01278 |
| 9 | learned_weights | 7 | paired | -0.07216 | -0.00852 |
| 9 | stacking | 7 | paired | -0.00788 | +0.00355 |
| 9 | threshold | 7 | paired | -0.06789 | -0.00497 |
| 9 | top_k | 7 | paired | -0.05848 | -0.01278 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05593 | -0.02413 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06021 | -0.02153 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07127 | -0.01443 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06780 | -0.01561 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16310 | -0.03217 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10032 | -0.05181 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05709 | -0.02200 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11410 | -0.02106 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01074 | -0.00189 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05089 | -0.01703 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05709 | -0.02200 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05593 | -0.02413 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05709 | -0.02200 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2633 | 0.0577 | – | – | – |
| 2 | – | – | 0.0395 | 0.0219 | – | 40960 | – |
| 3 | – | – | 0.4010 | 0.0577 | – | – | – |
| 4 | – | – | 1.0530 | – | backward_elimination 0.0630, best_party 0.0446, cost_aware 0.0412, diversity_selection 0.0338, dynamic_selection 0.1254, equal_weights 0.0972, exhaustive_selection 0.0223, forward_selection 0.0219, learned_weights 0.1050, stacking 0.0803, threshold 0.0326, top_k 0.0171 | 5332992 | – |
| 5 | – | – | 0.0447 | 0.0240 | – | 45056 | – |
| 6 | – | – | 0.0904 | 0.0216 | – | 40960 | – |
| 7 | – | – | 0.5173 | 0.0381 | – | – | – |
| 8 | – | – | 1.0338 | – | backward_elimination 0.0149, best_party 0.0197, cost_aware 0.0144, diversity_selection 0.0332, dynamic_selection 0.0888, equal_weights 0.0950, exhaustive_selection 0.0137, forward_selection 0.0126, learned_weights 0.0686, stacking 0.0696, threshold 0.0580, top_k 0.0159 | 4784128 | – |
| 9 | – | – | 1.1053 | – | backward_elimination 0.0307, best_party 0.0134, cost_aware 0.0135, diversity_selection 0.0290, dynamic_selection 0.0664, equal_weights 0.0668, exhaustive_selection 0.0282, forward_selection 0.0273, learned_weights 0.0713, stacking 0.0733, threshold 0.0579, top_k 0.0334 | 5021696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
