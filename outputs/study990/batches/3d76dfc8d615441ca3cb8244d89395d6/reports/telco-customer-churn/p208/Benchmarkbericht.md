# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 3 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65905 | 0.74734 |
| 4 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57054 | 0.73314 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60941 | 0.75089 |
| 7 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68168 | 0.77999 |
| 7 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66799 | 0.75373 |
| 7 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66799 | 0.75373 |
| 7 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66799 | 0.75373 |
| 7 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57430 | 0.76579 |
| 7 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63812 | 0.77928 |
| 7 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66799 | 0.75373 |
| 7 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66799 | 0.75373 |
| 7 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68088 | 0.78070 |
| 7 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68986 | 0.78637 |
| 7 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68168 | 0.77999 |
| 7 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66799 | 0.75373 |
| 8 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65587 | 0.78141 |
| 8 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68859 | 0.77218 |
| 8 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68859 | 0.77218 |
| 8 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68859 | 0.77218 |
| 8 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58291 | 0.76579 |
| 8 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65587 | 0.78141 |
| 8 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68859 | 0.77218 |
| 8 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68859 | 0.77218 |
| 8 | telco-customer-churn | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67001 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70468 | 0.78992 |
| 8 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68390 | 0.78708 |
| 8 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64108 | 0.77573 |
| 9 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62126 | 0.73882 |
| 9 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62126 | 0.73882 |
| 9 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64108 | 0.77573 |
| 9 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53011 | 0.75373 |
| 9 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58966 | 0.76082 |
| 9 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64108 | 0.77573 |
| 9 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64108 | 0.77573 |
| 9 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62217 | 0.77360 |
| 9 | telco-customer-churn | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65069 | 0.77573 |
| 9 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60373 | 0.76721 |
| 9 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64108 | 0.77573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.04291 | -0.02839 |
| 4 | – | 1 | paired | -0.12526 | -0.03123 |
| 6 | – | 5 | paired | -0.09904 | -0.02768 |
| 7 | backward_elimination | 2 | paired | -0.02027 | +0.00426 |
| 7 | best_party | 2 | paired | -0.03396 | -0.02200 |
| 7 | cost_aware | 2 | paired | -0.03396 | -0.02200 |
| 7 | diversity_selection | 2 | paired | -0.03396 | -0.02200 |
| 7 | dynamic_selection | 2 | paired | -0.12765 | -0.00994 |
| 7 | equal_weights | 2 | paired | -0.06384 | +0.00355 |
| 7 | exhaustive_selection | 2 | paired | -0.03396 | -0.02200 |
| 7 | forward_selection | 2 | paired | -0.03396 | -0.02200 |
| 7 | learned_weights | 2 | paired | -0.02107 | +0.00497 |
| 7 | stacking | 2 | paired | -0.01209 | +0.01065 |
| 7 | threshold | 2 | paired | -0.02027 | +0.00426 |
| 7 | top_k | 2 | paired | -0.03396 | -0.02200 |
| 8 | backward_elimination | 5 | paired | -0.05257 | +0.00284 |
| 8 | best_party | 5 | paired | -0.01986 | -0.00639 |
| 8 | cost_aware | 5 | paired | -0.01986 | -0.00639 |
| 8 | diversity_selection | 5 | paired | -0.01986 | -0.00639 |
| 8 | dynamic_selection | 5 | paired | -0.12554 | -0.01278 |
| 8 | equal_weights | 5 | paired | -0.05257 | +0.00284 |
| 8 | exhaustive_selection | 5 | paired | -0.01986 | -0.00639 |
| 8 | forward_selection | 5 | paired | -0.01986 | -0.00639 |
| 8 | learned_weights | 5 | paired | -0.03843 | +0.00568 |
| 8 | stacking | 5 | paired | -0.00377 | +0.01136 |
| 8 | threshold | 5 | paired | -0.02454 | +0.00852 |
| 8 | top_k | 5 | paired | -0.01986 | -0.00639 |
| 9 | backward_elimination | 1 | paired | -0.05471 | +0.01136 |
| 9 | best_party | 1 | paired | -0.07453 | -0.02555 |
| 9 | cost_aware | 1 | paired | -0.07453 | -0.02555 |
| 9 | diversity_selection | 1 | paired | -0.05471 | +0.01136 |
| 9 | dynamic_selection | 1 | paired | -0.16568 | -0.01065 |
| 9 | equal_weights | 1 | paired | -0.10613 | -0.00355 |
| 9 | exhaustive_selection | 1 | paired | -0.05471 | +0.01136 |
| 9 | forward_selection | 1 | paired | -0.05471 | +0.01136 |
| 9 | learned_weights | 1 | paired | -0.07362 | +0.00923 |
| 9 | stacking | 1 | paired | -0.04510 | +0.01136 |
| 9 | threshold | 1 | paired | -0.09206 | +0.00284 |
| 9 | top_k | 1 | paired | -0.05471 | +0.01136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03618 | -0.00568 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04252 | +0.00615 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04562 | +0.00520 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04278 | -0.01798 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04437 | +0.00662 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03618 | -0.00568 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03618 | -0.00568 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07418 | +0.00095 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02032 | +0.01112 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08907 | -0.02910 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13962 | -0.01112 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03618 | -0.00568 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04278 | -0.01798 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0735 | 0.0616 | – | – | – |
| 2 | – | – | 0.0780 | 0.0568 | – | – | – |
| 3 | – | – | 0.0279 | 0.0196 | – | 28672 | – |
| 4 | – | – | 0.0138 | 0.0300 | – | 131072 | – |
| 5 | – | – | 0.0975 | 0.0567 | – | – | – |
| 6 | – | – | 0.0163 | 0.0495 | – | 16384 | – |
| 7 | – | – | 0.2414 | – | backward_elimination 0.1027, best_party 0.0411, cost_aware 0.0240, diversity_selection 0.0268, dynamic_selection 0.1797, equal_weights 0.1454, exhaustive_selection 0.0251, forward_selection 0.0247, learned_weights 0.1487, stacking 0.1351, threshold 0.0722, top_k 0.0231 | 5791744 | – |
| 8 | – | – | 0.3225 | – | backward_elimination 0.1497, best_party 0.0188, cost_aware 0.0224, diversity_selection 0.0218, dynamic_selection 0.1494, equal_weights 0.1490, exhaustive_selection 0.0227, forward_selection 0.0208, learned_weights 0.1935, stacking 0.2274, threshold 0.1019, top_k 0.0364 | 6328320 | – |
| 9 | – | – | 0.2150 | – | backward_elimination 0.1139, best_party 0.0452, cost_aware 0.0354, diversity_selection 0.1393, dynamic_selection 0.2755, equal_weights 0.2845, exhaustive_selection 0.1219, forward_selection 0.1541, learned_weights 0.1333, stacking 0.1350, threshold 0.1005, top_k 0.0769 | 6942720 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
