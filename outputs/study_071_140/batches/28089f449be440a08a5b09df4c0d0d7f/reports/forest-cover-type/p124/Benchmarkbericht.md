# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73893 | 0.81166 |
| 3 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66953 | 0.79672 |
| 3 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76926 | 0.81464 |
| 3 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 3 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 4 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32774 | 0.57199 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71749 | 0.80204 |
| 6 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65987 | 0.78783 |
| 6 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.75026 | 0.80715 |
| 6 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 6 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79846 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73997 | 0.81150 |
| 9 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69489 | 0.78575 |
| 9 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65458 | 0.78297 |
| 9 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72378 | 0.79542 |
| 9 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |
| 9 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68811 | 0.78249 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.04023 | -0.00997 |
| 3 | backward_elimination | 2 | paired | -0.00789 | -0.00123 |
| 3 | best_party | 2 | paired | -0.00789 | -0.00123 |
| 3 | cost_aware | 2 | paired | -0.00789 | -0.00123 |
| 3 | diversity_selection | 2 | paired | -0.00789 | -0.00123 |
| 3 | dynamic_selection | 2 | paired | -0.00892 | -0.00108 |
| 3 | equal_weights | 2 | paired | -0.07833 | -0.01602 |
| 3 | exhaustive_selection | 2 | paired | -0.00789 | -0.00123 |
| 3 | forward_selection | 2 | paired | -0.00789 | -0.00123 |
| 3 | learned_weights | 2 | paired | -0.00789 | -0.00123 |
| 3 | stacking | 2 | paired | +0.02141 | +0.00191 |
| 3 | threshold | 2 | paired | -0.00789 | -0.00123 |
| 3 | top_k | 2 | paired | -0.00789 | -0.00123 |
| 4 | – | 7 | paired | -0.42310 | -0.23909 |
| 6 | backward_elimination | 5 | paired | -0.04023 | -0.00997 |
| 6 | best_party | 5 | paired | -0.04023 | -0.00997 |
| 6 | cost_aware | 5 | paired | -0.04023 | -0.00997 |
| 6 | diversity_selection | 5 | paired | -0.04023 | -0.00997 |
| 6 | dynamic_selection | 5 | paired | -0.03508 | -0.00639 |
| 6 | equal_weights | 5 | paired | -0.09270 | -0.02059 |
| 6 | exhaustive_selection | 5 | paired | -0.04023 | -0.00997 |
| 6 | forward_selection | 5 | paired | -0.04023 | -0.00997 |
| 6 | learned_weights | 5 | paired | -0.04023 | -0.00997 |
| 6 | stacking | 5 | paired | -0.00231 | -0.00127 |
| 6 | threshold | 5 | paired | -0.04023 | -0.00997 |
| 6 | top_k | 5 | paired | -0.04023 | -0.00997 |
| 8 | – | 2 | paired | -0.00789 | -0.00123 |
| 9 | backward_elimination | 7 | paired | -0.06273 | -0.02859 |
| 9 | best_party | 7 | paired | -0.06273 | -0.02859 |
| 9 | cost_aware | 7 | paired | -0.06273 | -0.02859 |
| 9 | diversity_selection | 7 | paired | -0.06273 | -0.02859 |
| 9 | dynamic_selection | 7 | paired | -0.05594 | -0.02533 |
| 9 | equal_weights | 7 | paired | -0.09626 | -0.02811 |
| 9 | exhaustive_selection | 7 | paired | -0.06273 | -0.02859 |
| 9 | forward_selection | 7 | paired | -0.06273 | -0.02859 |
| 9 | learned_weights | 7 | paired | -0.06273 | -0.02859 |
| 9 | stacking | 7 | paired | -0.02706 | -0.01566 |
| 9 | threshold | 7 | paired | -0.06273 | -0.02859 |
| 9 | top_k | 7 | paired | -0.06273 | -0.02859 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08910 | -0.02157 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03332 | -0.01093 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15707 | -0.08343 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00265 | -0.00501 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03695 | -0.01326 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0441 | 0.6882 | – | – | – |
| 2 | – | – | 14.5588 | 0.6726 | – | – | – |
| 3 | – | – | 16.5218 | – | backward_elimination 0.7750, best_party 0.7655, cost_aware 0.7640, diversity_selection 0.7636, dynamic_selection 1.4291, equal_weights 1.6557, exhaustive_selection 0.9904, forward_selection 0.9777, learned_weights 1.8209, stacking 1.8587, threshold 1.1271, top_k 1.0057 | – | – |
| 4 | – | – | 0.0452 | 0.8519 | – | – | – |
| 5 | – | – | 14.2439 | 0.6759 | – | – | – |
| 6 | – | – | 17.6500 | – | backward_elimination 1.1209, best_party 0.8718, cost_aware 0.7749, diversity_selection 0.7717, dynamic_selection 1.5204, equal_weights 1.5168, exhaustive_selection 0.9435, forward_selection 0.8995, learned_weights 1.6233, stacking 1.5280, threshold 0.7643, top_k 0.7718 | – | – |
| 7 | – | – | 18.3900 | 0.9051 | – | – | – |
| 8 | – | – | 0.0485 | 0.7155 | – | – | – |
| 9 | – | – | 21.7960 | – | backward_elimination 0.7782, best_party 0.7712, cost_aware 0.8006, diversity_selection 0.7862, dynamic_selection 1.5442, equal_weights 1.8094, exhaustive_selection 0.8429, forward_selection 0.8085, learned_weights 1.5224, stacking 1.5414, threshold 0.7719, top_k 0.7696 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
