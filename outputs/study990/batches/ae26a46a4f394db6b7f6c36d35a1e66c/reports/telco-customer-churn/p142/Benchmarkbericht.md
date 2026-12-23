# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70730 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70730 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70730 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71654 | 0.80341 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55240 | 0.76366 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58172 | 0.77147 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70730 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70730 | 0.79134 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71319 | 0.80199 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73392 | 0.80554 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68111 | 0.79418 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70730 | 0.79134 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57257 | 0.76934 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62556 | 0.78141 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69874 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71031 | 0.79773 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66816 | 0.78779 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70298 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51560 | 0.73953 |
| 5 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62632 | 0.74379 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55888 | 0.76579 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59614 | 0.77360 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69571 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71454 | 0.80270 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65800 | 0.78779 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70786 | 0.79063 |
| 8 | telco-customer-churn | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68463 | 0.76721 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01510 | -0.00355 |
| 1 | best_party | 3 | paired | -0.01510 | -0.00355 |
| 1 | cost_aware | 3 | paired | -0.01510 | -0.00355 |
| 1 | diversity_selection | 3 | paired | -0.00587 | +0.00852 |
| 1 | dynamic_selection | 3 | paired | -0.17000 | -0.03123 |
| 1 | equal_weights | 3 | paired | -0.14068 | -0.02342 |
| 1 | exhaustive_selection | 3 | paired | -0.01510 | -0.00355 |
| 1 | forward_selection | 3 | paired | -0.01510 | -0.00355 |
| 1 | learned_weights | 3 | paired | -0.00922 | +0.00710 |
| 1 | stacking | 3 | paired | +0.01151 | +0.01065 |
| 1 | threshold | 3 | paired | -0.04129 | -0.00071 |
| 1 | top_k | 3 | paired | -0.01510 | -0.00355 |
| 2 | backward_elimination | 5 | paired | -0.04310 | -0.02981 |
| 2 | best_party | 5 | paired | -0.04310 | -0.02981 |
| 2 | cost_aware | 5 | paired | -0.04310 | -0.02981 |
| 2 | diversity_selection | 5 | paired | -0.04310 | -0.02981 |
| 2 | dynamic_selection | 5 | paired | -0.17351 | -0.04471 |
| 2 | equal_weights | 5 | paired | -0.12052 | -0.03265 |
| 2 | exhaustive_selection | 5 | paired | -0.04310 | -0.02981 |
| 2 | forward_selection | 5 | paired | -0.04310 | -0.02981 |
| 2 | learned_weights | 5 | paired | -0.04734 | -0.01916 |
| 2 | stacking | 5 | paired | -0.03577 | -0.01632 |
| 2 | threshold | 5 | paired | -0.07792 | -0.02626 |
| 2 | top_k | 5 | paired | -0.04310 | -0.02981 |
| 4 | – | 5 | paired | -0.23048 | -0.07452 |
| 6 | – | 9 | paired | -0.07622 | -0.04258 |
| 7 | backward_elimination | 9 | paired | +0.00532 | +0.00426 |
| 7 | best_party | 9 | paired | +0.00532 | +0.00426 |
| 7 | cost_aware | 9 | paired | +0.00532 | +0.00426 |
| 7 | diversity_selection | 9 | paired | +0.00532 | +0.00426 |
| 7 | dynamic_selection | 9 | paired | -0.14367 | -0.02058 |
| 7 | equal_weights | 9 | paired | -0.10641 | -0.01278 |
| 7 | exhaustive_selection | 9 | paired | +0.00532 | +0.00426 |
| 7 | forward_selection | 9 | paired | +0.00532 | +0.00426 |
| 7 | learned_weights | 9 | paired | -0.00683 | +0.01065 |
| 7 | stacking | 9 | paired | +0.01200 | +0.01632 |
| 7 | threshold | 9 | paired | -0.04454 | +0.00142 |
| 7 | top_k | 9 | paired | +0.00532 | +0.00426 |
| 8 | – | 3 | paired | -0.03777 | -0.02768 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12254 | -0.02295 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01763 | -0.00970 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00408 | +0.00355 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02113 | -0.00047 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01763 | -0.00970 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05458 | -0.00852 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16239 | -0.03217 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01763 | -0.00970 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01763 | -0.00970 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01455 | -0.00568 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01763 | -0.00970 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01763 | -0.00970 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11482 | -0.04826 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4540 | – | backward_elimination 0.0146, best_party 0.0173, cost_aware 0.0134, diversity_selection 0.0628, dynamic_selection 0.1823, equal_weights 0.1705, exhaustive_selection 0.0360, forward_selection 0.0394, learned_weights 0.1680, stacking 0.0745, threshold 0.0316, top_k 0.0112 | 5238784 | – |
| 2 | – | – | 0.8681 | – | backward_elimination 0.0157, best_party 0.0125, cost_aware 0.0134, diversity_selection 0.0123, dynamic_selection 0.0526, equal_weights 0.0575, exhaustive_selection 0.0150, forward_selection 0.0142, learned_weights 0.0619, stacking 0.0623, threshold 0.0410, top_k 0.0153 | 4739072 | – |
| 3 | – | – | 0.1889 | 0.1072 | – | – | – |
| 4 | – | – | 0.1054 | 0.0241 | – | 94208 | – |
| 5 | – | – | 0.2217 | 0.0799 | – | – | – |
| 6 | – | – | 0.0423 | 0.0202 | – | 28672 | – |
| 7 | – | – | 0.8413 | – | backward_elimination 0.0254, best_party 0.0225, cost_aware 0.0248, diversity_selection 0.0262, dynamic_selection 0.1814, equal_weights 0.1575, exhaustive_selection 0.0390, forward_selection 0.0232, learned_weights 0.1109, stacking 0.0612, threshold 0.0357, top_k 0.0284 | 6053888 | – |
| 8 | – | – | 0.1524 | 0.0439 | – | 77824 | – |
| 9 | – | – | 0.7167 | 0.1068 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
