# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68516 | 0.78921 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72447 | 0.79986 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72447 | 0.79986 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71027 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58819 | 0.76721 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64173 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68516 | 0.78921 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72447 | 0.79986 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70084 | 0.79560 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72988 | 0.80199 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70568 | 0.79844 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72447 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69302 | 0.79347 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69302 | 0.79347 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.79489 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69980 | 0.78282 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78495 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70854 | 0.79134 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |
| 9 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.55047 | 0.74379 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.05614 | -0.02058 |
| 1 | best_party | 7 | paired | -0.01683 | -0.00994 |
| 1 | cost_aware | 7 | paired | -0.01683 | -0.00994 |
| 1 | diversity_selection | 7 | paired | -0.03103 | -0.01278 |
| 1 | dynamic_selection | 7 | paired | -0.15311 | -0.04258 |
| 1 | equal_weights | 7 | paired | -0.09957 | -0.02768 |
| 1 | exhaustive_selection | 7 | paired | -0.05614 | -0.02058 |
| 1 | forward_selection | 7 | paired | -0.01683 | -0.00994 |
| 1 | learned_weights | 7 | paired | -0.04046 | -0.01419 |
| 1 | stacking | 7 | paired | -0.01142 | -0.00781 |
| 1 | threshold | 7 | paired | -0.03562 | -0.01136 |
| 1 | top_k | 7 | paired | -0.01683 | -0.00994 |
| 2 | backward_elimination | 3 | paired | -0.26887 | -0.01065 |
| 2 | best_party | 3 | paired | +0.00495 | +0.04968 |
| 2 | cost_aware | 3 | paired | +0.00495 | +0.04968 |
| 2 | diversity_selection | 3 | paired | +0.00495 | +0.04968 |
| 2 | dynamic_selection | 3 | paired | -0.26887 | -0.01065 |
| 2 | equal_weights | 3 | paired | -0.26887 | -0.01065 |
| 2 | exhaustive_selection | 3 | paired | +0.00495 | +0.04968 |
| 2 | forward_selection | 3 | paired | +0.00495 | +0.04968 |
| 2 | learned_weights | 3 | paired | +0.00066 | +0.04826 |
| 2 | stacking | 3 | paired | +0.00066 | +0.04826 |
| 2 | threshold | 3 | paired | +0.00495 | +0.04968 |
| 2 | top_k | 3 | paired | +0.00495 | +0.04968 |
| 4 | – | 8 | paired | -0.25411 | -0.02910 |
| 5 | – | 3 | paired | -0.26887 | -0.01065 |
| 6 | backward_elimination | 8 | paired | +0.02452 | +0.02626 |
| 6 | best_party | 8 | paired | +0.02220 | +0.01916 |
| 6 | cost_aware | 8 | paired | +0.02220 | +0.01916 |
| 6 | diversity_selection | 8 | paired | +0.02452 | +0.02626 |
| 6 | dynamic_selection | 8 | paired | -0.25411 | -0.02910 |
| 6 | equal_weights | 8 | paired | -0.25411 | -0.02910 |
| 6 | exhaustive_selection | 8 | paired | +0.02452 | +0.02626 |
| 6 | forward_selection | 8 | paired | +0.02452 | +0.02626 |
| 6 | learned_weights | 8 | paired | +0.01780 | +0.02129 |
| 6 | stacking | 8 | paired | +0.03095 | +0.02768 |
| 6 | threshold | 8 | paired | +0.02452 | +0.02626 |
| 6 | top_k | 8 | paired | +0.02452 | +0.02626 |
| 9 | – | 7 | paired | -0.19083 | -0.06600 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00889 | +0.01845 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00052 | +0.02106 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10016 | -0.00166 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00673 | +0.02271 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00205 | +0.02153 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00344 | +0.01964 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20752 | -0.02247 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23794 | -0.03525 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.02200 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.02200 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00344 | +0.01964 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00733 | +0.01845 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22536 | -0.02744 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.1677 | – | backward_elimination 0.0379, best_party 0.0166, cost_aware 0.0175, diversity_selection 0.0319, dynamic_selection 0.0733, equal_weights 0.0437, exhaustive_selection 0.0161, forward_selection 0.0099, learned_weights 0.0415, stacking 0.0434, threshold 0.0247, top_k 0.0088 | 6373376 | – |
| 2 | – | – | 6.2648 | – | backward_elimination 0.0118, best_party 0.0087, cost_aware 0.0097, diversity_selection 0.0090, dynamic_selection 0.0480, equal_weights 0.0475, exhaustive_selection 0.0092, forward_selection 0.0097, learned_weights 0.0428, stacking 0.0408, threshold 0.0194, top_k 0.0134 | 6766592 | – |
| 3 | – | – | 4.6773 | 0.0321 | – | – | – |
| 4 | – | – | 0.0363 | 0.0315 | – | 20480 | – |
| 5 | – | – | 0.0252 | 0.0401 | – | 28672 | – |
| 6 | – | – | 14.9714 | – | backward_elimination 0.0283, best_party 0.0159, cost_aware 0.0154, diversity_selection 0.0278, dynamic_selection 0.0575, equal_weights 0.1437, exhaustive_selection 0.0633, forward_selection 0.0528, learned_weights 0.1173, stacking 0.1117, threshold 0.0730, top_k 0.0616 | 4825088 | – |
| 7 | – | – | 7.5750 | 0.0673 | – | – | – |
| 8 | – | – | 4.9752 | 0.0305 | – | – | – |
| 9 | – | – | 0.0318 | 0.0200 | – | 94208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
