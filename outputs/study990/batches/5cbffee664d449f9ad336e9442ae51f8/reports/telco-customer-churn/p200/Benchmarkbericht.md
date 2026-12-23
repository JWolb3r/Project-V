# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70915 | 0.80128 |
| 2 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68474 | 0.77076 |
| 2 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68474 | 0.77076 |
| 2 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70915 | 0.80128 |
| 2 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67921 | 0.79844 |
| 2 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70915 | 0.80128 |
| 2 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70915 | 0.80128 |
| 2 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70915 | 0.80128 |
| 2 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70639 | 0.80057 |
| 2 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70778 | 0.80128 |
| 2 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70638 | 0.80199 |
| 2 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70915 | 0.80128 |
| 3 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62103 | 0.77360 |
| 3 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66858 | 0.78637 |
| 3 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 3 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69084 | 0.79276 |
| 3 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69084 | 0.79276 |
| 3 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68205 | 0.78921 |
| 3 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69059 | 0.77502 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58766 | 0.73456 |
| 6 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68538 | 0.77644 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68235 | 0.78070 |
| 8 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68538 | 0.77644 |
| 8 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68538 | 0.77644 |
| 8 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68538 | 0.77644 |
| 8 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64885 | 0.78211 |
| 8 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68235 | 0.78070 |
| 8 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68235 | 0.78070 |
| 8 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68538 | 0.77644 |
| 8 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68867 | 0.78141 |
| 8 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67383 | 0.77715 |
| 8 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68235 | 0.78070 |
| 8 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68235 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66894 | 0.76224 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00719 | +0.02555 |
| 2 | best_party | 4 | paired | -0.01722 | -0.00497 |
| 2 | cost_aware | 4 | paired | -0.01722 | -0.00497 |
| 2 | diversity_selection | 4 | paired | +0.00719 | +0.02555 |
| 2 | dynamic_selection | 4 | paired | -0.02275 | +0.02271 |
| 2 | equal_weights | 4 | paired | +0.00719 | +0.02555 |
| 2 | exhaustive_selection | 4 | paired | +0.00719 | +0.02555 |
| 2 | forward_selection | 4 | paired | +0.00719 | +0.02555 |
| 2 | learned_weights | 4 | paired | +0.00443 | +0.02484 |
| 2 | stacking | 4 | paired | +0.00582 | +0.02555 |
| 2 | threshold | 4 | paired | +0.00443 | +0.02626 |
| 2 | top_k | 4 | paired | +0.00719 | +0.02555 |
| 3 | backward_elimination | 1 | paired | -0.00520 | +0.01065 |
| 3 | best_party | 1 | paired | -0.00520 | +0.01065 |
| 3 | cost_aware | 1 | paired | -0.00520 | +0.01065 |
| 3 | diversity_selection | 1 | paired | -0.00520 | +0.01065 |
| 3 | dynamic_selection | 1 | paired | -0.07476 | +0.00923 |
| 3 | equal_weights | 1 | paired | -0.02721 | +0.02200 |
| 3 | exhaustive_selection | 1 | paired | -0.00520 | +0.01065 |
| 3 | forward_selection | 1 | paired | -0.00520 | +0.01065 |
| 3 | learned_weights | 1 | paired | -0.00495 | +0.02839 |
| 3 | stacking | 1 | paired | -0.00495 | +0.02839 |
| 3 | threshold | 1 | paired | -0.01374 | +0.02484 |
| 3 | top_k | 1 | paired | -0.00520 | +0.01065 |
| 5 | – | 4 | paired | -0.11429 | -0.04116 |
| 6 | – | 7 | paired | -0.02306 | -0.00213 |
| 8 | backward_elimination | 7 | paired | -0.02610 | +0.00213 |
| 8 | best_party | 7 | paired | -0.02306 | -0.00213 |
| 8 | cost_aware | 7 | paired | -0.02306 | -0.00213 |
| 8 | diversity_selection | 7 | paired | -0.02306 | -0.00213 |
| 8 | dynamic_selection | 7 | paired | -0.05959 | +0.00355 |
| 8 | equal_weights | 7 | paired | -0.02610 | +0.00213 |
| 8 | exhaustive_selection | 7 | paired | -0.02610 | +0.00213 |
| 8 | forward_selection | 7 | paired | -0.02306 | -0.00213 |
| 8 | learned_weights | 7 | paired | -0.01978 | +0.00284 |
| 8 | stacking | 7 | paired | -0.03461 | -0.00142 |
| 8 | threshold | 7 | paired | -0.02610 | +0.00213 |
| 8 | top_k | 7 | paired | -0.02610 | +0.00213 |
| 9 | – | 1 | paired | -0.02685 | -0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01516 | +0.00118 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00803 | +0.01278 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00803 | +0.01278 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00702 | +0.01136 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01180 | +0.01774 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05473 | -0.01514 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01125 | +0.01751 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00676 | +0.01869 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01516 | +0.00118 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00702 | +0.01136 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01537 | +0.01656 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05237 | +0.01183 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00803 | +0.01278 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1090 | 0.0660 | – | – | – |
| 2 | – | – | 0.1699 | – | backward_elimination 0.2995, best_party 0.0342, cost_aware 0.0323, diversity_selection 0.1357, dynamic_selection 0.1370, equal_weights 0.1080, exhaustive_selection 0.1321, forward_selection 0.0934, learned_weights 0.0925, stacking 0.0961, threshold 0.0592, top_k 0.0959 | 6287360 | – |
| 3 | – | – | 0.1923 | – | backward_elimination 0.0253, best_party 0.0248, cost_aware 0.0225, diversity_selection 0.0231, dynamic_selection 0.1017, equal_weights 0.0963, exhaustive_selection 0.0242, forward_selection 0.0243, learned_weights 0.0967, stacking 0.0965, threshold 0.0639, top_k 0.0250 | 6877184 | – |
| 4 | – | – | 0.1027 | 0.0558 | – | – | – |
| 5 | – | – | 0.0161 | 0.0549 | – | 20480 | – |
| 6 | – | – | 0.0292 | 0.0651 | – | 36864 | – |
| 7 | – | – | 0.1376 | 0.0881 | – | – | – |
| 8 | – | – | 0.1426 | – | backward_elimination 0.0914, best_party 0.0488, cost_aware 0.0406, diversity_selection 0.0409, dynamic_selection 0.0901, equal_weights 0.0910, exhaustive_selection 0.1435, forward_selection 0.0485, learned_weights 0.0892, stacking 0.0997, threshold 0.0827, top_k 0.0831 | 4935680 | – |
| 9 | – | – | 0.0267 | 0.0629 | – | 237568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
