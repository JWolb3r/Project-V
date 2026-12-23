# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70073 | 0.79915 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70966 | 0.79773 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71117 | 0.80128 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71117 | 0.80128 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66170 | 0.79276 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69992 | 0.80057 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71117 | 0.80128 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71117 | 0.80128 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71334 | 0.80483 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71804 | 0.79986 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70073 | 0.79915 |
| 1 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70569 | 0.79986 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71368 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70908 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70908 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71368 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66767 | 0.79205 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70639 | 0.80057 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71368 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71368 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71514 | 0.80199 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71751 | 0.80057 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71368 | 0.79986 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71368 | 0.79986 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70222 | 0.79702 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71905 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71905 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71697 | 0.79631 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66699 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70222 | 0.79702 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71697 | 0.79631 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71697 | 0.79631 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72464 | 0.80837 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72837 | 0.80554 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70222 | 0.79702 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71697 | 0.79631 |
| 6 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65116 | 0.76082 |
| 7 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66258 | 0.75515 |
| 8 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |
| 9 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67421 | 0.77431 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00181 | +0.01278 |
| 1 | best_party | 8 | paired | +0.00712 | +0.01136 |
| 1 | cost_aware | 8 | paired | +0.00863 | +0.01490 |
| 1 | diversity_selection | 8 | paired | +0.00863 | +0.01490 |
| 1 | dynamic_selection | 8 | paired | -0.04084 | +0.00639 |
| 1 | equal_weights | 8 | paired | -0.00262 | +0.01419 |
| 1 | exhaustive_selection | 8 | paired | +0.00863 | +0.01490 |
| 1 | forward_selection | 8 | paired | +0.00863 | +0.01490 |
| 1 | learned_weights | 8 | paired | +0.01079 | +0.01845 |
| 1 | stacking | 8 | paired | +0.01550 | +0.01348 |
| 1 | threshold | 8 | paired | -0.00181 | +0.01278 |
| 1 | top_k | 8 | paired | +0.00315 | +0.01348 |
| 3 | backward_elimination | 4 | paired | -0.03240 | -0.01419 |
| 3 | best_party | 4 | paired | -0.03700 | -0.02342 |
| 3 | cost_aware | 4 | paired | -0.03700 | -0.02342 |
| 3 | diversity_selection | 4 | paired | -0.03240 | -0.01419 |
| 3 | dynamic_selection | 4 | paired | -0.07841 | -0.02200 |
| 3 | equal_weights | 4 | paired | -0.03969 | -0.01348 |
| 3 | exhaustive_selection | 4 | paired | -0.03240 | -0.01419 |
| 3 | forward_selection | 4 | paired | -0.03240 | -0.01419 |
| 3 | learned_weights | 4 | paired | -0.03094 | -0.01207 |
| 3 | stacking | 4 | paired | -0.02857 | -0.01348 |
| 3 | threshold | 4 | paired | -0.03240 | -0.01419 |
| 3 | top_k | 4 | paired | -0.03240 | -0.01419 |
| 5 | backward_elimination | 2 | paired | -0.02018 | +0.00213 |
| 5 | best_party | 2 | paired | -0.00336 | +0.00355 |
| 5 | cost_aware | 2 | paired | -0.00336 | +0.00355 |
| 5 | diversity_selection | 2 | paired | -0.00543 | +0.00142 |
| 5 | dynamic_selection | 2 | paired | -0.05541 | -0.00355 |
| 5 | equal_weights | 2 | paired | -0.02018 | +0.00213 |
| 5 | exhaustive_selection | 2 | paired | -0.00543 | +0.00142 |
| 5 | forward_selection | 2 | paired | -0.00543 | +0.00142 |
| 5 | learned_weights | 2 | paired | +0.00223 | +0.01348 |
| 5 | stacking | 2 | paired | +0.00596 | +0.01065 |
| 5 | threshold | 2 | paired | -0.02018 | +0.00213 |
| 5 | top_k | 2 | paired | -0.00543 | +0.00142 |
| 6 | – | 4 | paired | -0.09492 | -0.05323 |
| 7 | – | 2 | paired | -0.05983 | -0.03974 |
| 9 | – | 8 | paired | -0.02833 | -0.01207 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00597 | +0.00662 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01813 | +0.00024 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00974 | +0.00071 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00237 | +0.00355 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01813 | +0.00024 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01156 | +0.00024 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05822 | -0.00639 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01108 | -0.00284 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00974 | +0.00071 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01058 | -0.00166 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00974 | +0.00071 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02083 | +0.00095 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06103 | -0.03501 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3872 | – | backward_elimination 0.2319, best_party 0.0578, cost_aware 0.0366, diversity_selection 0.0321, dynamic_selection 0.0887, equal_weights 0.0943, exhaustive_selection 0.0651, forward_selection 0.1326, learned_weights 0.1188, stacking 0.1893, threshold 0.1617, top_k 0.1239 | 4874240 | – |
| 2 | – | – | 0.3781 | 0.0353 | – | – | – |
| 3 | – | – | 1.1632 | – | backward_elimination 0.0864, best_party 0.0342, cost_aware 0.0289, diversity_selection 0.0811, dynamic_selection 0.2021, equal_weights 0.1538, exhaustive_selection 0.0965, forward_selection 0.0912, learned_weights 0.1714, stacking 0.1013, threshold 0.0753, top_k 0.1511 | 5255168 | – |
| 4 | – | – | 0.4482 | 0.0639 | – | – | – |
| 5 | – | – | 1.2614 | – | backward_elimination 0.1886, best_party 0.0406, cost_aware 0.0610, diversity_selection 0.1074, dynamic_selection 0.2697, equal_weights 0.2585, exhaustive_selection 0.0937, forward_selection 0.0890, learned_weights 0.2331, stacking 0.2053, threshold 0.1807, top_k 0.0622 | 5033984 | – |
| 6 | – | – | 0.0987 | 0.0406 | – | 57344 | – |
| 7 | – | – | 0.0705 | 0.0598 | – | 98304 | – |
| 8 | – | – | 1.3665 | 0.0386 | – | – | – |
| 9 | – | – | 0.0706 | 0.0631 | – | 61440 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
