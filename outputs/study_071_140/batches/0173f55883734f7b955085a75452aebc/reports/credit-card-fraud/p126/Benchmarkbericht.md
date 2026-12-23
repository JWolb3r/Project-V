# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86275 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86786 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86275 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76902 | 0.99916 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80415 | 0.99921 |
| 6 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99953 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99953 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00198 | +0.00000 |
| 1 | best_party | 4 | paired | +0.00198 | +0.00000 |
| 1 | cost_aware | 4 | paired | +0.00198 | +0.00000 |
| 1 | diversity_selection | 4 | paired | +0.00198 | +0.00000 |
| 1 | dynamic_selection | 4 | paired | -0.04182 | -0.00009 |
| 1 | equal_weights | 4 | paired | -0.00633 | +0.00000 |
| 1 | exhaustive_selection | 4 | paired | +0.00198 | +0.00000 |
| 1 | forward_selection | 4 | paired | +0.00198 | +0.00000 |
| 1 | learned_weights | 4 | paired | +0.01540 | +0.00007 |
| 1 | stacking | 4 | paired | -0.00123 | +0.00002 |
| 1 | threshold | 4 | paired | -0.00633 | +0.00000 |
| 1 | top_k | 4 | paired | +0.00198 | +0.00000 |
| 2 | backward_elimination | 7 | paired | -0.06017 | -0.00014 |
| 2 | best_party | 7 | paired | -0.06017 | -0.00014 |
| 2 | cost_aware | 7 | paired | -0.06017 | -0.00014 |
| 2 | diversity_selection | 7 | paired | -0.06017 | -0.00014 |
| 2 | dynamic_selection | 7 | paired | -0.03011 | -0.00005 |
| 2 | equal_weights | 7 | paired | -0.00788 | +0.00002 |
| 2 | exhaustive_selection | 7 | paired | -0.06017 | -0.00014 |
| 2 | forward_selection | 7 | paired | -0.06017 | -0.00014 |
| 2 | learned_weights | 7 | paired | -0.01330 | +0.00000 |
| 2 | stacking | 7 | paired | -0.10006 | -0.00025 |
| 2 | threshold | 7 | paired | -0.00788 | +0.00002 |
| 2 | top_k | 7 | paired | -0.06017 | -0.00014 |
| 5 | – | 3 | paired | -0.06493 | -0.00019 |
| 6 | – | 4 | paired | +0.00198 | +0.00000 |
| 8 | – | 7 | paired | -0.01330 | +0.00000 |
| 9 | backward_elimination | 3 | paired | +0.01479 | +0.00009 |
| 9 | best_party | 3 | paired | +0.02450 | +0.00012 |
| 9 | cost_aware | 3 | paired | +0.02450 | +0.00012 |
| 9 | diversity_selection | 3 | paired | +0.01479 | +0.00009 |
| 9 | dynamic_selection | 3 | paired | -0.02141 | -0.00002 |
| 9 | equal_weights | 3 | paired | +0.01479 | +0.00009 |
| 9 | exhaustive_selection | 3 | paired | +0.01479 | +0.00009 |
| 9 | forward_selection | 3 | paired | +0.01479 | +0.00009 |
| 9 | learned_weights | 3 | paired | +0.02280 | +0.00012 |
| 9 | stacking | 3 | paired | +0.01789 | +0.00011 |
| 9 | threshold | 3 | paired | +0.01479 | +0.00009 |
| 9 | top_k | 3 | paired | +0.01479 | +0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02542 | -0.00006 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00019 | +0.00004 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01123 | -0.00001 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00830 | +0.00006 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02780 | -0.00004 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00019 | +0.00004 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01123 | -0.00001 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03111 | -0.00005 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9513 | – | backward_elimination 0.0904, best_party 0.0935, cost_aware 0.0832, diversity_selection 0.0819, dynamic_selection 0.1728, equal_weights 0.1687, exhaustive_selection 0.0822, forward_selection 0.0823, learned_weights 0.1619, stacking 0.1699, threshold 0.1617, top_k 0.0811 | – | – |
| 2 | – | – | 2.2789 | – | backward_elimination 0.0861, best_party 0.0884, cost_aware 0.0851, diversity_selection 0.0863, dynamic_selection 0.1747, equal_weights 0.1744, exhaustive_selection 0.1071, forward_selection 0.1007, learned_weights 0.2248, stacking 0.1958, threshold 0.1848, top_k 0.0870 | – | – |
| 3 | – | – | 1.8986 | 0.1391 | – | – | – |
| 4 | – | – | 1.8659 | 0.1478 | – | – | – |
| 5 | – | – | 0.0180 | 0.1609 | – | – | – |
| 6 | – | – | 0.0133 | 0.1359 | – | – | – |
| 7 | – | – | 2.1436 | 0.1707 | – | – | – |
| 8 | – | – | 0.0143 | 0.1602 | – | – | – |
| 9 | – | – | 2.1049 | – | backward_elimination 0.2158, best_party 0.0880, cost_aware 0.0814, diversity_selection 0.1608, dynamic_selection 0.1666, equal_weights 0.1882, exhaustive_selection 0.2036, forward_selection 0.2362, learned_weights 0.2365, stacking 0.2429, threshold 0.2096, top_k 0.1861 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
