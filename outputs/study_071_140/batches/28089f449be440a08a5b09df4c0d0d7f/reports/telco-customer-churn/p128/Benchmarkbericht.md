# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71689 | 0.79205 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72768 | 0.80199 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72768 | 0.80199 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70919 | 0.80483 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73290 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72313 | 0.80625 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73233 | 0.80837 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69655 | 0.77360 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69655 | 0.77360 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68291 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73245 | 0.80625 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71587 | 0.79702 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72239 | 0.79773 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67234 | 0.77147 |
| 7 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72709 | 0.79915 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67234 | 0.77147 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67234 | 0.77147 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62704 | 0.77786 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68332 | 0.78566 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68422 | 0.78424 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68542 | 0.78708 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02919 | -0.02200 |
| 2 | backward_elimination | 4 | paired | -0.01375 | -0.00568 |
| 2 | best_party | 4 | paired | -0.01840 | -0.01207 |
| 2 | cost_aware | 4 | paired | -0.01840 | -0.01207 |
| 2 | diversity_selection | 4 | paired | -0.01375 | -0.00568 |
| 2 | dynamic_selection | 4 | paired | -0.03689 | -0.00923 |
| 2 | equal_weights | 4 | paired | -0.01375 | -0.00568 |
| 2 | exhaustive_selection | 4 | paired | -0.01375 | -0.00568 |
| 2 | forward_selection | 4 | paired | -0.01375 | -0.00568 |
| 2 | learned_weights | 4 | paired | -0.01318 | -0.00568 |
| 2 | stacking | 4 | paired | -0.02295 | -0.00781 |
| 2 | threshold | 4 | paired | -0.01375 | -0.00568 |
| 2 | top_k | 4 | paired | -0.01375 | -0.00568 |
| 5 | backward_elimination | 3 | paired | -0.00001 | +0.00284 |
| 5 | best_party | 3 | paired | -0.02586 | -0.02129 |
| 5 | cost_aware | 3 | paired | -0.02586 | -0.02129 |
| 5 | diversity_selection | 3 | paired | -0.00001 | +0.00284 |
| 5 | dynamic_selection | 3 | paired | -0.03950 | -0.00142 |
| 5 | equal_weights | 3 | paired | -0.00001 | +0.00284 |
| 5 | exhaustive_selection | 3 | paired | -0.00001 | +0.00284 |
| 5 | forward_selection | 3 | paired | -0.00001 | +0.00284 |
| 5 | learned_weights | 3 | paired | +0.01004 | +0.01136 |
| 5 | stacking | 3 | paired | -0.00653 | +0.00213 |
| 5 | threshold | 3 | paired | -0.00001 | +0.00284 |
| 5 | top_k | 3 | paired | -0.00001 | +0.00284 |
| 6 | – | 9 | paired | -0.03020 | -0.01490 |
| 7 | – | 3 | paired | +0.00469 | +0.00426 |
| 8 | backward_elimination | 9 | paired | -0.01713 | +0.00071 |
| 8 | best_party | 9 | paired | -0.03020 | -0.01490 |
| 8 | cost_aware | 9 | paired | -0.03020 | -0.01490 |
| 8 | diversity_selection | 9 | paired | -0.01713 | +0.00071 |
| 8 | dynamic_selection | 9 | paired | -0.07551 | -0.00852 |
| 8 | equal_weights | 9 | paired | -0.01713 | +0.00071 |
| 8 | exhaustive_selection | 9 | paired | -0.01713 | +0.00071 |
| 8 | forward_selection | 9 | paired | -0.01713 | +0.00071 |
| 8 | learned_weights | 9 | paired | -0.01922 | -0.00071 |
| 8 | stacking | 9 | paired | -0.01832 | -0.00213 |
| 8 | threshold | 9 | paired | -0.01713 | +0.00071 |
| 8 | top_k | 9 | paired | -0.01713 | +0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02482 | -0.01609 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01824 | -0.01088 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00745 | +0.00166 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02482 | -0.01609 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05063 | -0.00639 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01029 | -0.00071 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01594 | -0.00260 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0035 | 0.0091 | – | – | – |
| 2 | – | – | 0.0850 | – | backward_elimination 0.0143, best_party 0.0071, cost_aware 0.0065, diversity_selection 0.0129, dynamic_selection 0.0127, equal_weights 0.0123, exhaustive_selection 0.0129, forward_selection 0.0131, learned_weights 0.0126, stacking 0.0129, threshold 0.0125, top_k 0.0126 | – | – |
| 3 | – | – | 0.0921 | 0.0136 | – | – | – |
| 4 | – | – | 0.1092 | 0.0134 | – | – | – |
| 5 | – | – | 0.0817 | – | backward_elimination 0.0126, best_party 0.0065, cost_aware 0.0063, diversity_selection 0.0127, dynamic_selection 0.0139, equal_weights 0.0130, exhaustive_selection 0.0134, forward_selection 0.0134, learned_weights 0.0132, stacking 0.0132, threshold 0.0130, top_k 0.0126 | – | – |
| 6 | – | – | 0.0034 | 0.0088 | – | – | – |
| 7 | – | – | 0.0034 | 0.0082 | – | – | – |
| 8 | – | – | 0.0766 | – | backward_elimination 0.0132, best_party 0.0065, cost_aware 0.0064, diversity_selection 0.0123, dynamic_selection 0.0131, equal_weights 0.0138, exhaustive_selection 0.0134, forward_selection 0.0132, learned_weights 0.0140, stacking 0.0142, threshold 0.0141, top_k 0.0131 | – | – |
| 9 | – | – | 0.0978 | 0.0121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
