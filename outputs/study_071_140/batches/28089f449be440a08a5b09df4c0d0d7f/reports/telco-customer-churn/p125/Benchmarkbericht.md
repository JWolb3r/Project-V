# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68019 | 0.79063 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71293 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70835 | 0.79773 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73260 | 0.80696 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73260 | 0.80696 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71660 | 0.80412 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74333 | 0.81547 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73373 | 0.81263 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74153 | 0.81476 |
| 5 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73708 | 0.80979 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 7 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.72486 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.72486 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.72486 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70690 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73143 | 0.80412 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71273 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73003 | 0.80270 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.01102 | +0.01207 |
| 2 | best_party | 9 | paired | +0.00950 | +0.00923 |
| 2 | cost_aware | 9 | paired | +0.00950 | +0.00923 |
| 2 | diversity_selection | 9 | paired | +0.01102 | +0.01207 |
| 2 | dynamic_selection | 9 | paired | -0.02235 | +0.00426 |
| 2 | equal_weights | 9 | paired | +0.01102 | +0.01207 |
| 2 | exhaustive_selection | 9 | paired | +0.01102 | +0.01207 |
| 2 | forward_selection | 9 | paired | +0.01102 | +0.01207 |
| 2 | learned_weights | 9 | paired | +0.01039 | +0.01207 |
| 2 | stacking | 9 | paired | +0.00581 | +0.01136 |
| 2 | threshold | 9 | paired | +0.01102 | +0.01207 |
| 2 | top_k | 9 | paired | +0.01102 | +0.01207 |
| 4 | backward_elimination | 3 | paired | -0.00455 | +0.00071 |
| 4 | best_party | 3 | paired | -0.01348 | -0.00710 |
| 4 | cost_aware | 3 | paired | -0.01348 | -0.00710 |
| 4 | diversity_selection | 3 | paired | -0.00455 | +0.00071 |
| 4 | dynamic_selection | 3 | paired | -0.02948 | -0.00994 |
| 4 | equal_weights | 3 | paired | -0.00455 | +0.00071 |
| 4 | exhaustive_selection | 3 | paired | -0.00455 | +0.00071 |
| 4 | forward_selection | 3 | paired | -0.00455 | +0.00071 |
| 4 | learned_weights | 3 | paired | -0.00275 | +0.00142 |
| 4 | stacking | 3 | paired | -0.01235 | -0.00142 |
| 4 | threshold | 3 | paired | -0.00455 | +0.00071 |
| 4 | top_k | 3 | paired | -0.00455 | +0.00071 |
| 5 | – | 3 | paired | -0.00901 | -0.00426 |
| 6 | – | 9 | paired | +0.00950 | +0.00923 |
| 7 | – | 1 | paired | +0.00246 | +0.00142 |
| 8 | backward_elimination | 1 | paired | +0.00763 | +0.00781 |
| 8 | best_party | 1 | paired | +0.00246 | +0.00142 |
| 8 | cost_aware | 1 | paired | +0.00246 | +0.00142 |
| 8 | diversity_selection | 1 | paired | +0.00763 | +0.00781 |
| 8 | dynamic_selection | 1 | paired | -0.01550 | +0.00000 |
| 8 | equal_weights | 1 | paired | +0.00763 | +0.00781 |
| 8 | exhaustive_selection | 1 | paired | +0.00763 | +0.00781 |
| 8 | forward_selection | 1 | paired | +0.00763 | +0.00781 |
| 8 | learned_weights | 1 | paired | +0.00903 | +0.00923 |
| 8 | stacking | 1 | paired | -0.00967 | +0.00142 |
| 8 | threshold | 1 | paired | +0.00763 | +0.00781 |
| 8 | top_k | 1 | paired | +0.00763 | +0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00540 | +0.00379 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00051 | +0.00118 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00051 | +0.00118 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02245 | -0.00189 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00098 | +0.00213 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00470 | +0.00686 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00555 | +0.00757 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0902 | 0.0131 | – | – | – |
| 2 | – | – | 0.0799 | – | backward_elimination 0.0213, best_party 0.0104, cost_aware 0.0102, diversity_selection 0.0190, dynamic_selection 0.0197, equal_weights 0.0193, exhaustive_selection 0.0200, forward_selection 0.0199, learned_weights 0.0191, stacking 0.0266, threshold 0.0199, top_k 0.0199 | – | – |
| 3 | – | – | 0.0903 | 0.0133 | – | – | – |
| 4 | – | – | 0.0886 | – | backward_elimination 0.0201, best_party 0.0103, cost_aware 0.0102, diversity_selection 0.0194, dynamic_selection 0.0194, equal_weights 0.0192, exhaustive_selection 0.0198, forward_selection 0.0197, learned_weights 0.0198, stacking 0.0197, threshold 0.0203, top_k 0.0196 | – | – |
| 5 | – | – | 0.0041 | 0.0124 | – | – | – |
| 6 | – | – | 0.0042 | 0.0119 | – | – | – |
| 7 | – | – | 0.0044 | 0.0131 | – | – | – |
| 8 | – | – | 0.0856 | – | backward_elimination 0.0203, best_party 0.0101, cost_aware 0.0101, diversity_selection 0.0203, dynamic_selection 0.0194, equal_weights 0.0197, exhaustive_selection 0.0219, forward_selection 0.0210, learned_weights 0.0206, stacking 0.0352, threshold 0.0207, top_k 0.0198 | – | – |
| 9 | – | – | 0.0973 | 0.0120 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
