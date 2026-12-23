# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68463 | 0.76721 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.43476 | 0.73740 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70769 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73229 | 0.80554 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70835 | 0.79773 |
| 5 | telco-customer-churn | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71894 | 0.79773 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70128 | 0.78637 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70208 | 0.78921 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65252 | 0.77573 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65343 | 0.77573 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66259 | 0.77715 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.26887 | -0.01065 |
| 2 | – | 9 | paired | -0.25411 | -0.02910 |
| 3 | – | 7 | paired | -0.05667 | -0.04258 |
| 5 | backward_elimination | 7 | paired | -0.02236 | -0.01207 |
| 5 | best_party | 7 | paired | -0.02236 | -0.01207 |
| 5 | cost_aware | 7 | paired | -0.02236 | -0.01207 |
| 5 | diversity_selection | 7 | paired | -0.02236 | -0.01207 |
| 5 | dynamic_selection | 7 | paired | -0.31781 | -0.07523 |
| 5 | equal_weights | 7 | paired | -0.30654 | -0.07239 |
| 5 | exhaustive_selection | 7 | paired | -0.02236 | -0.01207 |
| 5 | forward_selection | 7 | paired | -0.02236 | -0.01207 |
| 5 | learned_weights | 7 | paired | -0.03361 | -0.01207 |
| 5 | stacking | 7 | paired | -0.00901 | -0.00426 |
| 5 | threshold | 7 | paired | -0.03295 | -0.01207 |
| 5 | top_k | 7 | paired | -0.02236 | -0.01207 |
| 6 | backward_elimination | 9 | paired | +0.02220 | +0.01916 |
| 6 | best_party | 9 | paired | +0.02220 | +0.01916 |
| 6 | cost_aware | 9 | paired | +0.02220 | +0.01916 |
| 6 | diversity_selection | 9 | paired | +0.02220 | +0.01916 |
| 6 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 6 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 6 | exhaustive_selection | 9 | paired | +0.02220 | +0.01916 |
| 6 | forward_selection | 9 | paired | +0.02220 | +0.01916 |
| 6 | learned_weights | 9 | paired | +0.02369 | +0.02271 |
| 6 | stacking | 9 | paired | +0.02448 | +0.02555 |
| 6 | threshold | 9 | paired | +0.02220 | +0.01916 |
| 6 | top_k | 9 | paired | +0.02220 | +0.01916 |
| 8 | backward_elimination | 4 | paired | -0.02977 | +0.03194 |
| 8 | best_party | 4 | paired | -0.02977 | +0.03194 |
| 8 | cost_aware | 4 | paired | -0.02977 | +0.03194 |
| 8 | diversity_selection | 4 | paired | -0.02977 | +0.03194 |
| 8 | dynamic_selection | 4 | paired | -0.26887 | -0.01065 |
| 8 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 8 | exhaustive_selection | 4 | paired | -0.02977 | +0.03194 |
| 8 | forward_selection | 4 | paired | -0.02977 | +0.03194 |
| 8 | learned_weights | 4 | paired | -0.03984 | +0.03052 |
| 8 | stacking | 4 | paired | -0.03893 | +0.03052 |
| 8 | threshold | 4 | paired | -0.02977 | +0.03194 |
| 8 | top_k | 4 | paired | -0.02977 | +0.03194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.27651 | -0.03738 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01351 | +0.01301 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19322 | -0.02744 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01659 | +0.01372 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28027 | -0.03833 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00998 | +0.01301 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00782 | +0.01727 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0140 | 0.0148 | – | 28672 | – |
| 2 | – | – | 0.0239 | 0.0142 | – | 16384 | – |
| 3 | – | – | 0.0215 | 0.0143 | – | 16384 | – |
| 4 | – | – | 5.7471 | 0.0296 | – | – | – |
| 5 | – | – | 9.6518 | – | backward_elimination 0.0118, best_party 0.0119, cost_aware 0.0119, diversity_selection 0.0084, dynamic_selection 0.0477, equal_weights 0.0612, exhaustive_selection 0.0096, forward_selection 0.0091, learned_weights 0.0444, stacking 0.0414, threshold 0.0213, top_k 0.0136 | 5066752 | – |
| 6 | – | – | 4.7479 | – | backward_elimination 0.0110, best_party 0.0187, cost_aware 0.0146, diversity_selection 0.0106, dynamic_selection 0.0550, equal_weights 0.0527, exhaustive_selection 0.0239, forward_selection 0.0156, learned_weights 0.0376, stacking 0.0374, threshold 0.0116, top_k 0.0159 | 4571136 | – |
| 7 | – | – | 5.2158 | 0.0295 | – | – | – |
| 8 | – | – | 4.6432 | – | backward_elimination 0.0316, best_party 0.0356, cost_aware 0.0273, diversity_selection 0.0290, dynamic_selection 0.1222, equal_weights 0.1108, exhaustive_selection 0.0275, forward_selection 0.0251, learned_weights 0.1418, stacking 0.1571, threshold 0.0320, top_k 0.0287 | 6623232 | – |
| 9 | – | – | 6.7192 | 0.0414 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
