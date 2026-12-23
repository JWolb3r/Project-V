# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64511 | 0.99863 |
| 2 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68453 | 0.99898 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89382 | 0.99951 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89085 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73447 | 0.99909 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99953 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87385 | 0.99946 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89050 | 0.99951 |
| 4 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 5 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87106 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87288 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.22397 | -0.00077 |
| 2 | – | 6 | paired | +0.00198 | +0.00000 |
| 3 | backward_elimination | 5 | paired | +0.02177 | +0.00009 |
| 3 | best_party | 5 | paired | +0.02177 | +0.00009 |
| 3 | cost_aware | 5 | paired | +0.02177 | +0.00009 |
| 3 | diversity_selection | 5 | paired | +0.02177 | +0.00009 |
| 3 | dynamic_selection | 5 | paired | -0.18455 | -0.00042 |
| 3 | equal_weights | 5 | paired | -0.09744 | -0.00023 |
| 3 | exhaustive_selection | 5 | paired | +0.02177 | +0.00009 |
| 3 | forward_selection | 5 | paired | +0.02177 | +0.00009 |
| 3 | learned_weights | 5 | paired | +0.02473 | +0.00011 |
| 3 | stacking | 5 | paired | -0.00256 | +0.00004 |
| 3 | threshold | 5 | paired | +0.00982 | +0.00007 |
| 3 | top_k | 5 | paired | +0.02177 | +0.00009 |
| 4 | backward_elimination | 9 | paired | +0.01360 | +0.00007 |
| 4 | best_party | 9 | paired | +0.02142 | +0.00011 |
| 4 | cost_aware | 9 | paired | +0.02142 | +0.00011 |
| 4 | diversity_selection | 9 | paired | +0.01360 | +0.00007 |
| 4 | dynamic_selection | 9 | paired | -0.13462 | -0.00032 |
| 4 | equal_weights | 9 | paired | -0.07682 | -0.00018 |
| 4 | exhaustive_selection | 9 | paired | +0.01360 | +0.00007 |
| 4 | forward_selection | 9 | paired | +0.01360 | +0.00007 |
| 4 | learned_weights | 9 | paired | +0.02450 | +0.00012 |
| 4 | stacking | 9 | paired | +0.00477 | +0.00005 |
| 4 | threshold | 9 | paired | +0.02142 | +0.00011 |
| 4 | top_k | 9 | paired | +0.01360 | +0.00007 |
| 7 | backward_elimination | 6 | paired | +0.00287 | +0.00002 |
| 7 | best_party | 6 | paired | +0.00198 | +0.00000 |
| 7 | cost_aware | 6 | paired | +0.00198 | +0.00000 |
| 7 | diversity_selection | 6 | paired | +0.00287 | +0.00002 |
| 7 | dynamic_selection | 6 | paired | -0.12688 | -0.00030 |
| 7 | equal_weights | 6 | paired | -0.06017 | -0.00014 |
| 7 | exhaustive_selection | 6 | paired | +0.00287 | +0.00002 |
| 7 | forward_selection | 6 | paired | +0.00287 | +0.00002 |
| 7 | learned_weights | 6 | paired | +0.00379 | +0.00004 |
| 7 | stacking | 6 | paired | -0.00037 | +0.00004 |
| 7 | threshold | 6 | paired | +0.00287 | +0.00002 |
| 7 | top_k | 6 | paired | +0.00287 | +0.00002 |
| 8 | – | 5 | paired | -0.01965 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01768 | +0.00009 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01506 | +0.00006 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01274 | +0.00006 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08055 | -0.00028 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07815 | -0.00018 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14868 | -0.00035 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01506 | +0.00006 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01137 | +0.00006 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00061 | +0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0448 | 0.3633 | – | 5861376 | – |
| 2 | – | – | 0.0323 | 0.3103 | – | 6709248 | – |
| 3 | – | – | 7.2153 | – | backward_elimination 0.1638, best_party 0.2270, cost_aware 0.1632, diversity_selection 0.1715, dynamic_selection 0.8811, equal_weights 0.8493, exhaustive_selection 0.1390, forward_selection 0.1546, learned_weights 0.7174, stacking 0.7209, threshold 0.2873, top_k 0.1485 | 8425472 | – |
| 4 | – | – | 6.7212 | – | backward_elimination 0.2803, best_party 0.1293, cost_aware 0.1280, diversity_selection 0.2751, dynamic_selection 0.7861, equal_weights 0.7485, exhaustive_selection 0.3007, forward_selection 0.2810, learned_weights 0.6118, stacking 0.6810, threshold 0.1472, top_k 0.2889 | 11423744 | – |
| 5 | – | – | 4.0027 | 0.2796 | – | – | – |
| 6 | – | – | 3.4255 | 0.2108 | – | – | – |
| 7 | – | – | 7.3649 | – | backward_elimination 0.2505, best_party 0.1183, cost_aware 0.1178, diversity_selection 0.2291, dynamic_selection 0.6154, equal_weights 0.6332, exhaustive_selection 0.2245, forward_selection 0.2774, learned_weights 0.6781, stacking 0.7460, threshold 0.4108, top_k 0.2358 | 10858496 | – |
| 8 | – | – | 0.0410 | 0.2951 | – | 9482240 | – |
| 9 | – | – | 4.1483 | 0.2746 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
