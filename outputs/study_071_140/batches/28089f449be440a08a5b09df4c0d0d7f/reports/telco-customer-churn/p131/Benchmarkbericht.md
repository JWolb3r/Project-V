# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71285 | 0.79205 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74135 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72183 | 0.79773 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72183 | 0.79773 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74135 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70557 | 0.80554 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71942 | 0.80696 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74135 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74135 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73171 | 0.81121 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74135 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74135 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66192 | 0.76579 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70133 | 0.78708 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70133 | 0.78708 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66594 | 0.78637 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69742 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67989 | 0.78282 |
| 6 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72587 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72587 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72587 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70361 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72626 | 0.80341 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72587 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72587 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71943 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71425 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72626 | 0.80341 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72587 | 0.80128 |
| 8 | telco-customer-churn | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72183 | 0.79773 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00956 | -0.00284 |
| 3 | backward_elimination | 6 | paired | -0.00473 | +0.00000 |
| 3 | best_party | 6 | paired | -0.02425 | -0.01632 |
| 3 | cost_aware | 6 | paired | -0.02425 | -0.01632 |
| 3 | diversity_selection | 6 | paired | -0.00473 | +0.00000 |
| 3 | dynamic_selection | 6 | paired | -0.04051 | -0.00852 |
| 3 | equal_weights | 6 | paired | -0.02666 | -0.00710 |
| 3 | exhaustive_selection | 6 | paired | -0.00473 | +0.00000 |
| 3 | forward_selection | 6 | paired | -0.00473 | +0.00000 |
| 3 | learned_weights | 6 | paired | -0.00203 | +0.00213 |
| 3 | stacking | 6 | paired | -0.01437 | -0.00284 |
| 3 | threshold | 6 | paired | -0.00473 | +0.00000 |
| 3 | top_k | 6 | paired | -0.00473 | +0.00000 |
| 4 | – | 9 | paired | -0.04062 | -0.02058 |
| 5 | backward_elimination | 9 | paired | -0.02265 | -0.00355 |
| 5 | best_party | 9 | paired | -0.00122 | +0.00071 |
| 5 | cost_aware | 9 | paired | -0.00122 | +0.00071 |
| 5 | diversity_selection | 9 | paired | -0.02265 | -0.00355 |
| 5 | dynamic_selection | 9 | paired | -0.03660 | +0.00000 |
| 5 | equal_weights | 9 | paired | -0.02265 | -0.00355 |
| 5 | exhaustive_selection | 9 | paired | -0.02265 | -0.00355 |
| 5 | forward_selection | 9 | paired | -0.02265 | -0.00355 |
| 5 | learned_weights | 9 | paired | -0.00376 | +0.00710 |
| 5 | stacking | 9 | paired | -0.00512 | +0.00497 |
| 5 | threshold | 9 | paired | -0.02265 | -0.00355 |
| 5 | top_k | 9 | paired | -0.02265 | -0.00355 |
| 7 | backward_elimination | 2 | paired | +0.00346 | +0.00639 |
| 7 | best_party | 2 | paired | +0.00346 | +0.00639 |
| 7 | cost_aware | 2 | paired | +0.00346 | +0.00639 |
| 7 | diversity_selection | 2 | paired | -0.00385 | +0.00426 |
| 7 | dynamic_selection | 2 | paired | -0.01880 | +0.00213 |
| 7 | equal_weights | 2 | paired | +0.00386 | +0.00852 |
| 7 | exhaustive_selection | 2 | paired | +0.00346 | +0.00639 |
| 7 | forward_selection | 2 | paired | +0.00346 | +0.00639 |
| 7 | learned_weights | 2 | paired | -0.00297 | +0.00639 |
| 7 | stacking | 2 | paired | -0.00815 | +0.00426 |
| 7 | threshold | 2 | paired | +0.00386 | +0.00852 |
| 7 | top_k | 2 | paired | +0.00346 | +0.00639 |
| 8 | – | 6 | paired | -0.02425 | -0.01632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00784 | +0.00166 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02481 | -0.01325 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00797 | +0.00095 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01515 | -0.00071 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00797 | +0.00095 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00797 | +0.00095 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03197 | -0.00213 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00292 | +0.00520 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00733 | -0.00308 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00797 | +0.00095 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00733 | -0.00308 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00921 | +0.00213 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01041 | +0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0037 | 0.0103 | – | – | – |
| 2 | – | – | 0.0922 | 0.0135 | – | – | – |
| 3 | – | – | 0.1074 | – | backward_elimination 0.0159, best_party 0.0081, cost_aware 0.0082, diversity_selection 0.0150, dynamic_selection 0.0230, equal_weights 0.0218, exhaustive_selection 0.0153, forward_selection 0.0149, learned_weights 0.0242, stacking 0.0224, threshold 0.0157, top_k 0.0153 | – | – |
| 4 | – | – | 0.0039 | 0.0100 | – | – | – |
| 5 | – | – | 0.0957 | – | backward_elimination 0.0237, best_party 0.0081, cost_aware 0.0077, diversity_selection 0.0230, dynamic_selection 0.0223, equal_weights 0.0233, exhaustive_selection 0.0223, forward_selection 0.0221, learned_weights 0.0232, stacking 0.0226, threshold 0.0231, top_k 0.0219 | – | – |
| 6 | – | – | 0.0894 | 0.0130 | – | – | – |
| 7 | – | – | 0.1070 | – | backward_elimination 0.0084, best_party 0.0079, cost_aware 0.0076, diversity_selection 0.0290, dynamic_selection 0.0236, equal_weights 0.0248, exhaustive_selection 0.0086, forward_selection 0.0098, learned_weights 0.0254, stacking 0.0246, threshold 0.0240, top_k 0.0082 | – | – |
| 8 | – | – | 0.0040 | 0.0315 | – | – | – |
| 9 | – | – | 0.0910 | 0.0111 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
