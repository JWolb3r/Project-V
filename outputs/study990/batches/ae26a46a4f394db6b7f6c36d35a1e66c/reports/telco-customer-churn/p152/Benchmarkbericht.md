# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.45773 | 0.74024 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60250 | 0.76721 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67086 | 0.77644 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67047 | 0.77857 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70683 | 0.78211 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70462 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70462 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65370 | 0.78211 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70259 | 0.78708 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70146 | 0.78992 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 6 | telco-customer-churn | neural_network | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70462 | 0.77857 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02924 | +0.01845 |
| 1 | best_party | 9 | paired | +0.02924 | +0.01845 |
| 1 | cost_aware | 9 | paired | +0.02924 | +0.01845 |
| 1 | diversity_selection | 9 | paired | +0.02924 | +0.01845 |
| 1 | dynamic_selection | 9 | paired | -0.21986 | -0.02342 |
| 1 | equal_weights | 9 | paired | -0.07510 | +0.00355 |
| 1 | exhaustive_selection | 9 | paired | +0.02924 | +0.01845 |
| 1 | forward_selection | 9 | paired | +0.02924 | +0.01845 |
| 1 | learned_weights | 9 | paired | -0.00673 | +0.01278 |
| 1 | stacking | 9 | paired | -0.00713 | +0.01490 |
| 1 | threshold | 9 | paired | +0.02924 | +0.01845 |
| 1 | top_k | 9 | paired | +0.02924 | +0.01845 |
| 2 | backward_elimination | 8 | paired | -0.31781 | -0.07523 |
| 2 | best_party | 8 | paired | -0.31781 | -0.07523 |
| 2 | cost_aware | 8 | paired | -0.31781 | -0.07523 |
| 2 | diversity_selection | 8 | paired | -0.31781 | -0.07523 |
| 2 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 2 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 2 | exhaustive_selection | 8 | paired | -0.31781 | -0.07523 |
| 2 | forward_selection | 8 | paired | -0.31781 | -0.07523 |
| 2 | learned_weights | 8 | paired | -0.31781 | -0.07523 |
| 2 | stacking | 8 | paired | -0.31781 | -0.07523 |
| 2 | threshold | 8 | paired | -0.31781 | -0.07523 |
| 2 | top_k | 8 | paired | -0.31781 | -0.07523 |
| 3 | – | 8 | paired | -0.31781 | -0.07523 |
| 5 | backward_elimination | 4 | paired | +0.00575 | +0.04329 |
| 5 | best_party | 4 | paired | +0.01226 | +0.03336 |
| 5 | cost_aware | 4 | paired | +0.01226 | +0.03336 |
| 5 | diversity_selection | 4 | paired | +0.00575 | +0.04329 |
| 5 | dynamic_selection | 4 | paired | -0.03865 | +0.03691 |
| 5 | equal_weights | 4 | paired | +0.00575 | +0.04329 |
| 5 | exhaustive_selection | 4 | paired | +0.00575 | +0.04329 |
| 5 | forward_selection | 4 | paired | +0.00575 | +0.04329 |
| 5 | learned_weights | 4 | paired | +0.01023 | +0.04187 |
| 5 | stacking | 4 | paired | +0.00910 | +0.04471 |
| 5 | threshold | 4 | paired | +0.00575 | +0.04329 |
| 5 | top_k | 4 | paired | +0.00575 | +0.04329 |
| 6 | – | 9 | paired | -0.25411 | -0.02910 |
| 7 | – | 4 | paired | +0.01226 | +0.03336 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10477 | -0.00686 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09427 | -0.00449 |
| neural_network | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09427 | -0.00449 |
| neural_network | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10528 | -0.00520 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09211 | -0.00781 |
| neural_network | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09427 | -0.00449 |
| neural_network | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18656 | -0.02366 |
| neural_network | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09211 | -0.00781 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19211 | -0.02058 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09427 | -0.00449 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09427 | -0.00449 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12905 | -0.00946 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09427 | -0.00449 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1291 | – | backward_elimination 0.0336, best_party 0.0159, cost_aware 0.0229, diversity_selection 0.0177, dynamic_selection 0.0505, equal_weights 0.0467, exhaustive_selection 0.0190, forward_selection 0.0212, learned_weights 0.0514, stacking 0.0306, threshold 0.0153, top_k 0.0154 | 5668864 | – |
| 2 | – | – | 0.2670 | – | backward_elimination 0.0181, best_party 0.0143, cost_aware 0.0143, diversity_selection 0.0184, dynamic_selection 0.0310, equal_weights 0.0308, exhaustive_selection 0.0163, forward_selection 0.0650, learned_weights 0.1176, stacking 0.1205, threshold 0.1007, top_k 0.0600 | 5300224 | – |
| 3 | – | – | 0.0337 | 0.0250 | – | 16384 | – |
| 4 | – | – | 5.2767 | 0.0343 | – | – | – |
| 5 | – | – | 10.3993 | – | backward_elimination 0.0465, best_party 0.0294, cost_aware 0.0206, diversity_selection 0.0372, dynamic_selection 0.0453, equal_weights 0.0404, exhaustive_selection 0.0339, forward_selection 0.0310, learned_weights 0.0327, stacking 0.0314, threshold 0.0365, top_k 0.0370 | 6545408 | – |
| 6 | – | – | 0.0375 | 0.0235 | – | 20480 | – |
| 7 | – | – | 0.1123 | 0.0203 | – | 24576 | – |
| 8 | – | – | 6.4172 | 0.0570 | – | – | – |
| 9 | – | – | 7.2426 | 0.0693 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
