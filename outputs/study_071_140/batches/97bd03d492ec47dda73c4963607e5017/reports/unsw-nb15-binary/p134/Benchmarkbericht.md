# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88825 | 0.89719 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89292 | 0.90110 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87778 | 0.88641 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87778 | 0.88641 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89292 | 0.90110 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89685 | 0.90499 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89753 | 0.90566 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89292 | 0.90110 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89292 | 0.90110 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87950 | 0.88809 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89799 | 0.90628 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89753 | 0.90566 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89194 | 0.90021 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89112 | 0.89928 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88825 | 0.89719 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89112 | 0.89928 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89112 | 0.89928 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89729 | 0.90603 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89713 | 0.90550 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89112 | 0.89928 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89112 | 0.89928 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88900 | 0.89737 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90048 | 0.90870 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89713 | 0.90550 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89112 | 0.89928 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89097 | 0.89922 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88151 | 0.89009 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88151 | 0.89009 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89097 | 0.89922 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89479 | 0.90302 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89158 | 0.89985 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89097 | 0.89922 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89097 | 0.89922 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88434 | 0.89287 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89475 | 0.90303 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89158 | 0.89985 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89097 | 0.89922 |
| 7 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87778 | 0.88641 |
| 8 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88819 | 0.89763 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00257 | -0.00177 |
| 3 | backward_elimination | 5 | paired | +0.00264 | +0.00261 |
| 3 | best_party | 5 | paired | -0.01250 | -0.01209 |
| 3 | cost_aware | 5 | paired | -0.01250 | -0.01209 |
| 3 | diversity_selection | 5 | paired | +0.00264 | +0.00261 |
| 3 | dynamic_selection | 5 | paired | +0.00656 | +0.00649 |
| 3 | equal_weights | 5 | paired | +0.00724 | +0.00717 |
| 3 | exhaustive_selection | 5 | paired | +0.00264 | +0.00261 |
| 3 | forward_selection | 5 | paired | +0.00264 | +0.00261 |
| 3 | learned_weights | 5 | paired | -0.01079 | -0.01041 |
| 3 | stacking | 5 | paired | +0.00771 | +0.00778 |
| 3 | threshold | 5 | paired | +0.00724 | +0.00717 |
| 3 | top_k | 5 | paired | +0.00166 | +0.00171 |
| 4 | backward_elimination | 1 | paired | +0.00031 | +0.00032 |
| 4 | best_party | 1 | paired | -0.00257 | -0.00177 |
| 4 | cost_aware | 1 | paired | +0.00031 | +0.00032 |
| 4 | diversity_selection | 1 | paired | +0.00031 | +0.00032 |
| 4 | dynamic_selection | 1 | paired | +0.00647 | +0.00707 |
| 4 | equal_weights | 1 | paired | +0.00631 | +0.00654 |
| 4 | exhaustive_selection | 1 | paired | +0.00031 | +0.00032 |
| 4 | forward_selection | 1 | paired | +0.00031 | +0.00032 |
| 4 | learned_weights | 1 | paired | -0.00182 | -0.00159 |
| 4 | stacking | 1 | paired | +0.00966 | +0.00974 |
| 4 | threshold | 1 | paired | +0.00631 | +0.00654 |
| 4 | top_k | 1 | paired | +0.00031 | +0.00032 |
| 6 | backward_elimination | 8 | paired | +0.00103 | +0.00106 |
| 6 | best_party | 8 | paired | -0.00843 | -0.00807 |
| 6 | cost_aware | 8 | paired | -0.00843 | -0.00807 |
| 6 | diversity_selection | 8 | paired | +0.00103 | +0.00106 |
| 6 | dynamic_selection | 8 | paired | +0.00485 | +0.00485 |
| 6 | equal_weights | 8 | paired | +0.00164 | +0.00169 |
| 6 | exhaustive_selection | 8 | paired | +0.00103 | +0.00106 |
| 6 | forward_selection | 8 | paired | +0.00103 | +0.00106 |
| 6 | learned_weights | 8 | paired | -0.00561 | -0.00529 |
| 6 | stacking | 8 | paired | +0.00481 | +0.00487 |
| 6 | threshold | 8 | paired | +0.00164 | +0.00169 |
| 6 | top_k | 8 | paired | +0.00103 | +0.00106 |
| 7 | – | 5 | paired | -0.01250 | -0.01209 |
| 9 | – | 8 | paired | -0.00175 | -0.00054 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00607 | -0.00576 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00132 | +0.00133 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00561 | -0.00480 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00739 | +0.00747 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00506 | +0.00513 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00132 | +0.00133 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00784 | -0.00731 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00596 | +0.00614 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00688 | -0.00661 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00132 | +0.00133 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00100 | +0.00103 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00132 | +0.00133 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00506 | +0.00513 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3371 | 0.5556 | – | – | – |
| 2 | – | – | 0.0091 | 0.2664 | – | – | – |
| 3 | – | – | 2.2743 | – | backward_elimination 0.7136, best_party 0.2422, cost_aware 0.2532, diversity_selection 0.6560, dynamic_selection 0.8975, equal_weights 0.8742, exhaustive_selection 0.6507, forward_selection 0.6467, learned_weights 0.9491, stacking 0.8843, threshold 0.9014, top_k 0.5390 | – | – |
| 4 | – | – | 2.2488 | – | backward_elimination 0.6712, best_party 0.2289, cost_aware 0.6785, diversity_selection 0.6562, dynamic_selection 0.9535, equal_weights 0.9143, exhaustive_selection 0.6791, forward_selection 0.6546, learned_weights 0.9010, stacking 0.8822, threshold 0.8836, top_k 0.6668 | – | – |
| 5 | – | – | 2.3276 | 0.5555 | – | – | – |
| 6 | – | – | 2.2768 | – | backward_elimination 0.5039, best_party 0.2365, cost_aware 0.2303, diversity_selection 0.4475, dynamic_selection 0.9085, equal_weights 0.8824, exhaustive_selection 0.4948, forward_selection 0.4932, learned_weights 0.8860, stacking 0.9089, threshold 0.9662, top_k 0.5052 | – | – |
| 7 | – | – | 0.0086 | 0.2761 | – | – | – |
| 8 | – | – | 2.3776 | 0.5441 | – | – | – |
| 9 | – | – | 0.0083 | 0.2664 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
