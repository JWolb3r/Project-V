# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82741 | 0.99930 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83589 | 0.99930 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84438 | 0.99935 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84661 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86704 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87678 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87288 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85985 | 0.99939 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01210 | -0.00004 |
| 1 | best_party | 2 | paired | -0.00489 | -0.00002 |
| 1 | cost_aware | 2 | paired | -0.00489 | -0.00002 |
| 1 | diversity_selection | 2 | paired | -0.01210 | -0.00004 |
| 1 | dynamic_selection | 2 | paired | -0.04167 | -0.00011 |
| 1 | equal_weights | 2 | paired | -0.01210 | -0.00004 |
| 1 | exhaustive_selection | 2 | paired | -0.01210 | -0.00004 |
| 1 | forward_selection | 2 | paired | -0.01210 | -0.00004 |
| 1 | learned_weights | 2 | paired | -0.00489 | -0.00002 |
| 1 | stacking | 2 | paired | -0.03319 | -0.00011 |
| 1 | threshold | 2 | paired | -0.01210 | -0.00004 |
| 1 | top_k | 2 | paired | -0.01210 | -0.00004 |
| 4 | – | 2 | paired | -0.00489 | -0.00002 |
| 5 | – | 3 | paired | +0.00287 | +0.00002 |
| 6 | backward_elimination | 3 | paired | -0.00204 | +0.00000 |
| 6 | best_party | 3 | paired | +0.00287 | +0.00002 |
| 6 | cost_aware | 3 | paired | +0.00287 | +0.00002 |
| 6 | diversity_selection | 3 | paired | -0.00204 | +0.00000 |
| 6 | dynamic_selection | 3 | paired | -0.02471 | -0.00005 |
| 6 | equal_weights | 3 | paired | -0.00204 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | -0.00204 | +0.00000 |
| 6 | forward_selection | 3 | paired | -0.00204 | +0.00000 |
| 6 | learned_weights | 3 | paired | -0.00204 | +0.00000 |
| 6 | stacking | 3 | paired | -0.02247 | -0.00007 |
| 6 | threshold | 3 | paired | -0.00204 | +0.00000 |
| 6 | top_k | 3 | paired | -0.00204 | +0.00000 |
| 8 | – | 7 | paired | +0.01246 | +0.00005 |
| 9 | backward_elimination | 7 | paired | -0.00924 | -0.00002 |
| 9 | best_party | 7 | paired | +0.01246 | +0.00005 |
| 9 | cost_aware | 7 | paired | +0.01246 | +0.00005 |
| 9 | diversity_selection | 7 | paired | -0.00924 | -0.00002 |
| 9 | dynamic_selection | 7 | paired | -0.03304 | -0.00007 |
| 9 | equal_weights | 7 | paired | -0.00924 | -0.00002 |
| 9 | exhaustive_selection | 7 | paired | -0.00924 | -0.00002 |
| 9 | forward_selection | 7 | paired | -0.00924 | -0.00002 |
| 9 | learned_weights | 7 | paired | +0.00770 | +0.00004 |
| 9 | stacking | 7 | paired | +0.00379 | +0.00004 |
| 9 | threshold | 7 | paired | -0.00924 | -0.00002 |
| 9 | top_k | 7 | paired | -0.00924 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00348 | +0.00002 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00348 | +0.00002 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00025 | +0.00001 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03314 | -0.00008 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00348 | +0.00002 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00005 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00779 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2613 | – | backward_elimination 0.1817, best_party 0.0855, cost_aware 0.0846, diversity_selection 0.1780, dynamic_selection 0.1697, equal_weights 0.1629, exhaustive_selection 0.1628, forward_selection 0.1623, learned_weights 0.1691, stacking 0.2024, threshold 0.1928, top_k 0.2174 | – | – |
| 2 | – | – | 2.2929 | 0.1495 | – | – | – |
| 3 | – | – | 1.9466 | 0.1423 | – | – | – |
| 4 | – | – | 0.0126 | 0.1268 | – | – | – |
| 5 | – | – | 0.0126 | 0.1321 | – | – | – |
| 6 | – | – | 2.0698 | – | backward_elimination 0.1862, best_party 0.0955, cost_aware 0.0882, diversity_selection 0.1695, dynamic_selection 0.1793, equal_weights 0.1736, exhaustive_selection 0.1753, forward_selection 0.1839, learned_weights 0.1796, stacking 0.1720, threshold 0.2000, top_k 0.1714 | – | – |
| 7 | – | – | 1.9699 | 0.1495 | – | – | – |
| 8 | – | – | 0.0145 | 0.1528 | – | – | – |
| 9 | – | – | 2.0242 | – | backward_elimination 0.1669, best_party 0.0869, cost_aware 0.0870, diversity_selection 0.1714, dynamic_selection 0.1741, equal_weights 0.1727, exhaustive_selection 0.1713, forward_selection 0.1675, learned_weights 0.1728, stacking 0.1805, threshold 0.1675, top_k 0.1759 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
