# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69980 | 0.78282 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69980 | 0.78282 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69980 | 0.78282 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71734 | 0.79915 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63960 | 0.78566 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68633 | 0.79702 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69980 | 0.78282 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69980 | 0.78282 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72022 | 0.80270 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73315 | 0.80696 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69571 | 0.79702 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69980 | 0.78282 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68691 | 0.79347 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63043 | 0.78424 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66528 | 0.78566 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67218 | 0.78566 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70357 | 0.79418 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67031 | 0.78637 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72274 | 0.80341 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71638 | 0.79631 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71638 | 0.79631 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72274 | 0.80341 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61889 | 0.77786 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66548 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72274 | 0.80341 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72274 | 0.80341 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72040 | 0.80412 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72956 | 0.80057 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70085 | 0.79489 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71638 | 0.79631 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59838 | 0.76224 |
| 7 | telco-customer-churn | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63611 | 0.74734 |
| 8 | telco-customer-churn | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58155 | 0.73527 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.04629 | -0.03123 |
| 2 | best_party | 3 | paired | -0.04629 | -0.03123 |
| 2 | cost_aware | 3 | paired | -0.04629 | -0.03123 |
| 2 | diversity_selection | 3 | paired | -0.02874 | -0.01490 |
| 2 | dynamic_selection | 3 | paired | -0.10648 | -0.02839 |
| 2 | equal_weights | 3 | paired | -0.05975 | -0.01703 |
| 2 | exhaustive_selection | 3 | paired | -0.04629 | -0.03123 |
| 2 | forward_selection | 3 | paired | -0.04629 | -0.03123 |
| 2 | learned_weights | 3 | paired | -0.02586 | -0.01136 |
| 2 | stacking | 3 | paired | -0.01293 | -0.00710 |
| 2 | threshold | 3 | paired | -0.05037 | -0.01703 |
| 2 | top_k | 3 | paired | -0.04629 | -0.03123 |
| 4 | backward_elimination | 9 | paired | -0.01563 | +0.00710 |
| 4 | best_party | 9 | paired | -0.01183 | -0.00497 |
| 4 | cost_aware | 9 | paired | -0.01183 | -0.00497 |
| 4 | diversity_selection | 9 | paired | -0.01183 | -0.00497 |
| 4 | dynamic_selection | 9 | paired | -0.07212 | -0.00213 |
| 4 | equal_weights | 9 | paired | -0.03726 | -0.00071 |
| 4 | exhaustive_selection | 9 | paired | -0.01183 | -0.00497 |
| 4 | forward_selection | 9 | paired | -0.01183 | -0.00497 |
| 4 | learned_weights | 9 | paired | -0.03036 | -0.00071 |
| 4 | stacking | 9 | paired | +0.00103 | +0.00781 |
| 4 | threshold | 9 | paired | -0.03223 | +0.00000 |
| 4 | top_k | 9 | paired | -0.01183 | -0.00497 |
| 5 | backward_elimination | 1 | paired | +0.00034 | +0.00852 |
| 5 | best_party | 1 | paired | -0.00603 | +0.00142 |
| 5 | cost_aware | 1 | paired | -0.00603 | +0.00142 |
| 5 | diversity_selection | 1 | paired | +0.00034 | +0.00852 |
| 5 | dynamic_selection | 1 | paired | -0.10352 | -0.01703 |
| 5 | equal_weights | 1 | paired | -0.05693 | -0.00710 |
| 5 | exhaustive_selection | 1 | paired | +0.00034 | +0.00852 |
| 5 | forward_selection | 1 | paired | +0.00034 | +0.00852 |
| 5 | learned_weights | 1 | paired | -0.00201 | +0.00923 |
| 5 | stacking | 1 | paired | +0.00715 | +0.00568 |
| 5 | threshold | 1 | paired | -0.02156 | +0.00000 |
| 5 | top_k | 1 | paired | -0.00603 | +0.00142 |
| 6 | – | 9 | paired | -0.10416 | -0.02413 |
| 7 | – | 3 | paired | -0.10997 | -0.06671 |
| 8 | – | 1 | paired | -0.14085 | -0.05962 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03472 | -0.00568 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01926 | -0.00923 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02138 | -0.01159 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09404 | -0.01585 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11833 | -0.05015 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01941 | -0.00095 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01926 | -0.00923 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02053 | -0.00520 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02138 | -0.01159 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05131 | -0.00828 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02138 | -0.01159 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00158 | +0.00213 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01341 | -0.00379 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2696 | 0.0502 | – | – | – |
| 2 | – | – | 0.8311 | – | backward_elimination 0.0214, best_party 0.0199, cost_aware 0.0185, diversity_selection 0.0891, dynamic_selection 0.3392, equal_weights 0.2977, exhaustive_selection 0.0472, forward_selection 0.0475, learned_weights 0.2935, stacking 0.1016, threshold 0.0685, top_k 0.0197 | 4612096 | – |
| 3 | – | – | 0.2431 | 0.0382 | – | – | – |
| 4 | – | – | 1.2657 | – | backward_elimination 0.0478, best_party 0.0198, cost_aware 0.0190, diversity_selection 0.0181, dynamic_selection 0.1082, equal_weights 0.0796, exhaustive_selection 0.0196, forward_selection 0.0585, learned_weights 0.2198, stacking 0.2867, threshold 0.2263, top_k 0.0496 | 5046272 | – |
| 5 | – | – | 1.3990 | – | backward_elimination 0.1026, best_party 0.0337, cost_aware 0.0404, diversity_selection 0.0920, dynamic_selection 0.2667, equal_weights 0.2117, exhaustive_selection 0.0595, forward_selection 0.0596, learned_weights 0.2679, stacking 0.1015, threshold 0.0531, top_k 0.0170 | 4886528 | – |
| 6 | – | – | 0.0695 | 0.0253 | – | 24576 | – |
| 7 | – | – | 0.0470 | 0.0268 | – | 20480 | – |
| 8 | – | – | 0.1085 | 0.0216 | – | 98304 | – |
| 9 | – | – | 1.7077 | 0.0398 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
