# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44308 | 0.73953 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65047 | 0.77147 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65086 | 0.77289 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68396 | 0.77786 |
| 3 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72088 | 0.79560 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70493 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72088 | 0.79560 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72088 | 0.79560 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70493 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67287 | 0.79276 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71334 | 0.80483 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70493 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70493 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71197 | 0.79489 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71825 | 0.79702 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71334 | 0.80483 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70493 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.31781 | -0.07523 |
| 1 | best_party | 7 | paired | -0.31781 | -0.07523 |
| 1 | cost_aware | 7 | paired | -0.31781 | -0.07523 |
| 1 | diversity_selection | 7 | paired | -0.31781 | -0.07523 |
| 1 | dynamic_selection | 7 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 7 | paired | -0.31781 | -0.07523 |
| 1 | exhaustive_selection | 7 | paired | -0.31781 | -0.07523 |
| 1 | forward_selection | 7 | paired | -0.31781 | -0.07523 |
| 1 | learned_weights | 7 | paired | -0.31781 | -0.07523 |
| 1 | stacking | 7 | paired | -0.31781 | -0.07523 |
| 1 | threshold | 7 | paired | -0.31781 | -0.07523 |
| 1 | top_k | 7 | paired | -0.31781 | -0.07523 |
| 2 | backward_elimination | 4 | paired | -0.00840 | +0.03265 |
| 2 | best_party | 4 | paired | -0.00840 | +0.03265 |
| 2 | cost_aware | 4 | paired | -0.00840 | +0.03265 |
| 2 | diversity_selection | 4 | paired | -0.00840 | +0.03265 |
| 2 | dynamic_selection | 4 | paired | -0.24928 | -0.00568 |
| 2 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 2 | exhaustive_selection | 4 | paired | -0.00840 | +0.03265 |
| 2 | forward_selection | 4 | paired | -0.00840 | +0.03265 |
| 2 | learned_weights | 4 | paired | -0.04188 | +0.02626 |
| 2 | stacking | 4 | paired | -0.04150 | +0.02768 |
| 2 | threshold | 4 | paired | -0.00840 | +0.03265 |
| 2 | top_k | 4 | paired | -0.00840 | +0.03265 |
| 3 | – | 4 | paired | -0.26887 | -0.01065 |
| 5 | – | 9 | paired | +0.04329 | +0.03194 |
| 6 | backward_elimination | 9 | paired | +0.02734 | +0.02200 |
| 6 | best_party | 9 | paired | +0.04329 | +0.03194 |
| 6 | cost_aware | 9 | paired | +0.04329 | +0.03194 |
| 6 | diversity_selection | 9 | paired | +0.02734 | +0.02200 |
| 6 | dynamic_selection | 9 | paired | -0.00473 | +0.02910 |
| 6 | equal_weights | 9 | paired | +0.03574 | +0.04116 |
| 6 | exhaustive_selection | 9 | paired | +0.02734 | +0.02200 |
| 6 | forward_selection | 9 | paired | +0.02734 | +0.02200 |
| 6 | learned_weights | 9 | paired | +0.03438 | +0.03123 |
| 6 | stacking | 9 | paired | +0.04066 | +0.03336 |
| 6 | threshold | 9 | paired | +0.03574 | +0.04116 |
| 6 | top_k | 9 | paired | +0.02734 | +0.02200 |
| 8 | – | 7 | paired | -0.31781 | -0.07523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09431 | -0.00355 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09431 | -0.00355 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09962 | -0.00686 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19061 | -0.01727 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09962 | -0.00686 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18365 | -0.01490 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09962 | -0.00686 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10622 | -0.00473 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09962 | -0.00686 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09682 | -0.00047 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18113 | -0.01798 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09962 | -0.00686 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10844 | -0.00591 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2738 | – | backward_elimination 0.0240, best_party 0.0141, cost_aware 0.0228, diversity_selection 0.0131, dynamic_selection 0.0339, equal_weights 0.0337, exhaustive_selection 0.0139, forward_selection 0.0125, learned_weights 0.0350, stacking 0.0356, threshold 0.0375, top_k 0.0134 | 4890624 | – |
| 2 | – | – | 6.7888 | – | backward_elimination 0.0492, best_party 0.0314, cost_aware 0.0490, diversity_selection 0.0317, dynamic_selection 0.0505, equal_weights 0.0265, exhaustive_selection 0.0104, forward_selection 0.0099, learned_weights 0.0308, stacking 0.0261, threshold 0.0098, top_k 0.0097 | 6668288 | – |
| 3 | – | – | 0.0247 | 0.0221 | – | 221184 | – |
| 4 | – | – | 5.8839 | 0.0770 | – | – | – |
| 5 | – | – | 0.0204 | 0.0178 | – | 24576 | – |
| 6 | – | – | 13.6009 | – | backward_elimination 0.0191, best_party 0.0147, cost_aware 0.0374, diversity_selection 0.0435, dynamic_selection 0.1065, equal_weights 0.0992, exhaustive_selection 0.0401, forward_selection 0.0697, learned_weights 0.1071, stacking 0.1097, threshold 0.1015, top_k 0.0889 | 4706304 | – |
| 7 | – | – | 7.8505 | 0.0581 | – | – | – |
| 8 | – | – | 0.0332 | 0.0182 | – | 32768 | – |
| 9 | – | – | 6.7343 | 0.0571 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
