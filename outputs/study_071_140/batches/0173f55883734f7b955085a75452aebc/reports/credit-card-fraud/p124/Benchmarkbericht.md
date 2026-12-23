# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.75414 | 0.99902 |
| 5 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82482 | 0.99926 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82482 | 0.99926 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85757 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65991 | 0.99844 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82461 | 0.99928 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85184 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86205 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87195 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.01330 | +0.00000 |
| 4 | – | 5 | paired | -0.11494 | -0.00039 |
| 6 | backward_elimination | 2 | paired | -0.01151 | -0.00002 |
| 6 | best_party | 2 | paired | -0.04427 | -0.00014 |
| 6 | cost_aware | 2 | paired | -0.04427 | -0.00014 |
| 6 | diversity_selection | 2 | paired | -0.01151 | -0.00002 |
| 6 | dynamic_selection | 2 | paired | -0.03591 | -0.00007 |
| 6 | equal_weights | 2 | paired | -0.01151 | -0.00002 |
| 6 | exhaustive_selection | 2 | paired | -0.01151 | -0.00002 |
| 6 | forward_selection | 2 | paired | -0.01151 | -0.00002 |
| 6 | learned_weights | 2 | paired | -0.03312 | -0.00009 |
| 6 | stacking | 2 | paired | -0.04783 | -0.00011 |
| 6 | threshold | 2 | paired | -0.01151 | -0.00002 |
| 6 | top_k | 2 | paired | -0.01151 | -0.00002 |
| 7 | – | 1 | paired | -0.20917 | -0.00097 |
| 8 | backward_elimination | 1 | paired | +0.00671 | +0.00002 |
| 8 | best_party | 1 | paired | +0.00671 | +0.00002 |
| 8 | cost_aware | 1 | paired | +0.00671 | +0.00002 |
| 8 | diversity_selection | 1 | paired | +0.00671 | +0.00002 |
| 8 | dynamic_selection | 1 | paired | -0.05108 | -0.00011 |
| 8 | equal_weights | 1 | paired | +0.02597 | +0.00014 |
| 8 | exhaustive_selection | 1 | paired | +0.00671 | +0.00002 |
| 8 | forward_selection | 1 | paired | +0.00671 | +0.00002 |
| 8 | learned_weights | 1 | paired | +0.00671 | +0.00002 |
| 8 | stacking | 1 | paired | +0.00482 | +0.00002 |
| 8 | threshold | 1 | paired | +0.00671 | +0.00002 |
| 8 | top_k | 1 | paired | +0.00671 | +0.00002 |
| 9 | backward_elimination | 5 | paired | +0.00287 | +0.00002 |
| 9 | best_party | 5 | paired | +0.00287 | +0.00002 |
| 9 | cost_aware | 5 | paired | +0.00287 | +0.00002 |
| 9 | diversity_selection | 5 | paired | +0.00287 | +0.00002 |
| 9 | dynamic_selection | 5 | paired | -0.04448 | -0.00012 |
| 9 | equal_weights | 5 | paired | -0.01724 | -0.00005 |
| 9 | exhaustive_selection | 5 | paired | +0.00287 | +0.00002 |
| 9 | forward_selection | 5 | paired | +0.00287 | +0.00002 |
| 9 | learned_weights | 5 | paired | +0.00287 | +0.00002 |
| 9 | stacking | 5 | paired | -0.00703 | -0.00002 |
| 9 | threshold | 5 | paired | +0.00287 | +0.00002 |
| 9 | top_k | 5 | paired | +0.00287 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11247 | -0.00045 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01668 | -0.00004 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00093 | +0.00002 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04382 | -0.00010 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01156 | -0.00004 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | -0.00002 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01156 | -0.00004 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9133 | 0.1418 | – | – | – |
| 2 | – | – | 2.1906 | 0.1519 | – | – | – |
| 3 | – | – | 0.0156 | 0.1604 | – | – | – |
| 4 | – | – | 0.0133 | 0.1358 | – | – | – |
| 5 | – | – | 1.8454 | 0.1388 | – | – | – |
| 6 | – | – | 2.1566 | – | backward_elimination 0.1674, best_party 0.0822, cost_aware 0.0810, diversity_selection 0.1599, dynamic_selection 0.1715, equal_weights 0.1637, exhaustive_selection 0.1656, forward_selection 0.1660, learned_weights 0.1599, stacking 0.1670, threshold 0.1670, top_k 0.1637 | – | – |
| 7 | – | – | 0.0138 | 0.1349 | – | – | – |
| 8 | – | – | 2.0707 | – | backward_elimination 0.0925, best_party 0.0863, cost_aware 0.0866, diversity_selection 0.0866, dynamic_selection 0.1768, equal_weights 0.1745, exhaustive_selection 0.0868, forward_selection 0.0829, learned_weights 0.1668, stacking 0.1704, threshold 0.0849, top_k 0.0814 | – | – |
| 9 | – | – | 2.0549 | – | backward_elimination 0.0829, best_party 0.0849, cost_aware 0.0843, diversity_selection 0.0817, dynamic_selection 0.1692, equal_weights 0.1589, exhaustive_selection 0.1009, forward_selection 0.0770, learned_weights 0.1629, stacking 0.1639, threshold 0.0834, top_k 0.0818 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
