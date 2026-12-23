# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65596 | 0.78353 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71335 | 0.79631 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70468 | 0.78992 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71335 | 0.79631 |
| 3 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71265 | 0.79063 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71253 | 0.80199 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67558 | 0.79560 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71253 | 0.80199 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71253 | 0.80199 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70849 | 0.80341 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71253 | 0.80199 |
| 4 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 5 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70078 | 0.78921 |
| 6 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67757 | 0.76153 |
| 7 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66797 | 0.76508 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67943 | 0.79418 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72472 | 0.80908 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.74132 | 0.81618 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73543 | 0.81547 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72472 | 0.80908 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.00975 | -0.00426 |
| 3 | best_party | 1 | paired | -0.00975 | -0.00426 |
| 3 | cost_aware | 1 | paired | -0.00975 | -0.00426 |
| 3 | diversity_selection | 1 | paired | -0.00975 | -0.00426 |
| 3 | dynamic_selection | 1 | paired | -0.06644 | -0.01136 |
| 3 | equal_weights | 1 | paired | -0.00905 | +0.00142 |
| 3 | exhaustive_selection | 1 | paired | -0.00975 | -0.00426 |
| 3 | forward_selection | 1 | paired | -0.00975 | -0.00426 |
| 3 | learned_weights | 1 | paired | -0.01015 | -0.00284 |
| 3 | stacking | 1 | paired | -0.01773 | -0.00497 |
| 3 | threshold | 1 | paired | -0.00905 | +0.00142 |
| 3 | top_k | 1 | paired | -0.00975 | -0.00426 |
| 4 | backward_elimination | 9 | paired | -0.00177 | +0.00284 |
| 4 | best_party | 9 | paired | -0.00177 | +0.00284 |
| 4 | cost_aware | 9 | paired | -0.00177 | +0.00284 |
| 4 | diversity_selection | 9 | paired | +0.00999 | +0.01561 |
| 4 | dynamic_selection | 9 | paired | -0.02696 | +0.00923 |
| 4 | equal_weights | 9 | paired | +0.00999 | +0.01561 |
| 4 | exhaustive_selection | 9 | paired | -0.00177 | +0.00284 |
| 4 | forward_selection | 9 | paired | -0.00177 | +0.00284 |
| 4 | learned_weights | 9 | paired | +0.00999 | +0.01561 |
| 4 | stacking | 9 | paired | +0.00595 | +0.01703 |
| 4 | threshold | 9 | paired | +0.00999 | +0.01561 |
| 4 | top_k | 9 | paired | -0.00177 | +0.00284 |
| 5 | – | 9 | paired | -0.00177 | +0.00284 |
| 6 | – | 1 | paired | -0.04483 | -0.03336 |
| 7 | – | 2 | paired | -0.07811 | -0.04897 |
| 8 | backward_elimination | 2 | paired | -0.01022 | -0.00710 |
| 8 | best_party | 2 | paired | -0.01022 | -0.00710 |
| 8 | cost_aware | 2 | paired | -0.01022 | -0.00710 |
| 8 | diversity_selection | 2 | paired | -0.01022 | -0.00710 |
| 8 | dynamic_selection | 2 | paired | -0.06665 | -0.01987 |
| 8 | equal_weights | 2 | paired | -0.02136 | -0.00497 |
| 8 | exhaustive_selection | 2 | paired | -0.01022 | -0.00710 |
| 8 | forward_selection | 2 | paired | -0.01022 | -0.00710 |
| 8 | learned_weights | 2 | paired | -0.00477 | +0.00213 |
| 8 | stacking | 2 | paired | -0.01065 | +0.00142 |
| 8 | threshold | 2 | paired | -0.02136 | -0.00497 |
| 8 | top_k | 2 | paired | -0.01022 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00681 | +0.00402 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00681 | +0.00402 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00725 | -0.00284 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00164 | +0.00497 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00725 | -0.00284 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00333 | +0.00142 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | +0.00449 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05335 | -0.00733 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00725 | -0.00284 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00725 | -0.00284 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04157 | -0.02650 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00725 | -0.00284 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00725 | -0.00284 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0885 | 0.0123 | – | – | – |
| 2 | – | – | 0.0944 | 0.0132 | – | – | – |
| 3 | – | – | 0.0797 | – | backward_elimination 0.0091, best_party 0.0073, cost_aware 0.0071, diversity_selection 0.0072, dynamic_selection 0.0138, equal_weights 0.0131, exhaustive_selection 0.0070, forward_selection 0.0075, learned_weights 0.0127, stacking 0.0132, threshold 0.0137, top_k 0.0073 | – | – |
| 4 | – | – | 0.0787 | – | backward_elimination 0.0070, best_party 0.0068, cost_aware 0.0075, diversity_selection 0.0151, dynamic_selection 0.0148, equal_weights 0.0152, exhaustive_selection 0.0070, forward_selection 0.0068, learned_weights 0.0148, stacking 0.0147, threshold 0.0144, top_k 0.0067 | – | – |
| 5 | – | – | 0.0039 | 0.0098 | – | – | – |
| 6 | – | – | 0.0034 | 0.0086 | – | – | – |
| 7 | – | – | 0.0035 | 0.0092 | – | – | – |
| 8 | – | – | 0.0818 | – | backward_elimination 0.0082, best_party 0.0083, cost_aware 0.0076, diversity_selection 0.0081, dynamic_selection 0.0158, equal_weights 0.0148, exhaustive_selection 0.0080, forward_selection 0.0081, learned_weights 0.0150, stacking 0.0155, threshold 0.0164, top_k 0.0082 | – | – |
| 9 | – | – | 0.0988 | 0.0126 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
