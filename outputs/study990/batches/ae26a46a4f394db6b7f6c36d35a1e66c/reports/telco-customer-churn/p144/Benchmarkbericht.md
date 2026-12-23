# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.44855 | 0.74095 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47219 | 0.74663 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69467 | 0.79986 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70774 | 0.79915 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70828 | 0.79631 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60373 | 0.75586 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68856 | 0.79276 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55931 | 0.77076 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59126 | 0.77786 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71183 | 0.80128 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72839 | 0.80908 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68856 | 0.79276 |
| 5 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.79915 |
| 6 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50489 | 0.71966 |
| 7 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70136 | 0.78779 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70136 | 0.78779 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70136 | 0.78779 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69586 | 0.79489 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52203 | 0.75515 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56765 | 0.76295 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70136 | 0.78779 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70136 | 0.78779 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70360 | 0.79915 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72461 | 0.80057 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69586 | 0.79489 |
| 9 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70136 | 0.78779 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.00574 | +0.00994 |
| 2 | best_party | 8 | paired | +0.00574 | +0.00994 |
| 2 | cost_aware | 8 | paired | +0.00574 | +0.00994 |
| 2 | diversity_selection | 8 | paired | +0.00574 | +0.00994 |
| 2 | dynamic_selection | 8 | paired | -0.25399 | -0.04542 |
| 2 | equal_weights | 8 | paired | -0.23035 | -0.03974 |
| 2 | exhaustive_selection | 8 | paired | +0.00574 | +0.00994 |
| 2 | forward_selection | 8 | paired | +0.00574 | +0.00994 |
| 2 | learned_weights | 8 | paired | -0.00787 | +0.01348 |
| 2 | stacking | 8 | paired | +0.00519 | +0.01278 |
| 2 | threshold | 8 | paired | -0.00926 | +0.01207 |
| 2 | top_k | 8 | paired | +0.00574 | +0.00994 |
| 4 | – | 3 | paired | -0.14235 | -0.05820 |
| 5 | backward_elimination | 3 | paired | -0.02753 | -0.01490 |
| 5 | best_party | 3 | paired | -0.02753 | -0.01490 |
| 5 | cost_aware | 3 | paired | -0.02753 | -0.01490 |
| 5 | diversity_selection | 3 | paired | -0.05752 | -0.02129 |
| 5 | dynamic_selection | 3 | paired | -0.18677 | -0.04329 |
| 5 | equal_weights | 3 | paired | -0.15482 | -0.03620 |
| 5 | exhaustive_selection | 3 | paired | -0.02753 | -0.01490 |
| 5 | forward_selection | 3 | paired | -0.02753 | -0.01490 |
| 5 | learned_weights | 3 | paired | -0.03425 | -0.01278 |
| 5 | stacking | 3 | paired | -0.01769 | -0.00497 |
| 5 | threshold | 3 | paired | -0.05752 | -0.02129 |
| 5 | top_k | 3 | paired | -0.02753 | -0.01490 |
| 6 | – | 1 | paired | -0.21752 | -0.07523 |
| 7 | – | 8 | paired | -0.27906 | -0.05181 |
| 9 | backward_elimination | 1 | paired | -0.02104 | -0.00710 |
| 9 | best_party | 1 | paired | -0.02104 | -0.00710 |
| 9 | cost_aware | 1 | paired | -0.02104 | -0.00710 |
| 9 | diversity_selection | 1 | paired | -0.02654 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | -0.20037 | -0.03974 |
| 9 | equal_weights | 1 | paired | -0.15476 | -0.03194 |
| 9 | exhaustive_selection | 1 | paired | -0.02104 | -0.00710 |
| 9 | forward_selection | 1 | paired | -0.02104 | -0.00710 |
| 9 | learned_weights | 1 | paired | -0.01881 | +0.00426 |
| 9 | stacking | 1 | paired | +0.00220 | +0.00568 |
| 9 | threshold | 1 | paired | -0.02654 | +0.00000 |
| 9 | top_k | 1 | paired | -0.02104 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00343 | +0.00449 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02611 | -0.00379 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03111 | -0.00308 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01428 | -0.00402 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01428 | -0.00402 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21297 | -0.06175 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01428 | -0.00402 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01428 | -0.00402 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02031 | +0.00166 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21371 | -0.04282 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01428 | -0.00402 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17997 | -0.03596 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01428 | -0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5141 | 0.0536 | – | – | – |
| 2 | – | – | 1.6486 | – | backward_elimination 0.0275, best_party 0.0388, cost_aware 0.0114, diversity_selection 0.0102, dynamic_selection 0.0461, equal_weights 0.0474, exhaustive_selection 0.0116, forward_selection 0.0114, learned_weights 0.0461, stacking 0.0467, threshold 0.0817, top_k 0.0260 | 6045696 | – |
| 3 | – | – | 0.2181 | 0.0456 | – | – | – |
| 4 | – | – | 0.0660 | 0.0182 | – | 81920 | – |
| 5 | – | – | 1.0541 | – | backward_elimination 0.0300, best_party 0.0462, cost_aware 0.0310, diversity_selection 0.0424, dynamic_selection 0.0595, equal_weights 0.0711, exhaustive_selection 0.0304, forward_selection 0.0255, learned_weights 0.0517, stacking 0.0542, threshold 0.0197, top_k 0.0118 | 4808704 | – |
| 6 | – | – | 0.0668 | 0.0298 | – | 61440 | – |
| 7 | – | – | 0.0557 | 0.0216 | – | 57344 | – |
| 8 | – | – | 1.1414 | 0.0982 | – | – | – |
| 9 | – | – | 1.5084 | – | backward_elimination 0.0144, best_party 0.0124, cost_aware 0.0270, diversity_selection 0.0281, dynamic_selection 0.0750, equal_weights 0.1422, exhaustive_selection 0.0334, forward_selection 0.0336, learned_weights 0.1722, stacking 0.1556, threshold 0.0768, top_k 0.0260 | 4730880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
