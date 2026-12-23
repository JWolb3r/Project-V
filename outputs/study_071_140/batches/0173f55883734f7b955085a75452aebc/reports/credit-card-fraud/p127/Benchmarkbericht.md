# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86419 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86419 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82741 | 0.99930 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86419 | 0.99939 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83589 | 0.99930 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84438 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84661 | 0.99933 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86419 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87678 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87288 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87195 | 0.99942 |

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
| 4 | – | 6 | paired | +0.01246 | +0.00005 |
| 5 | backward_elimination | 3 | paired | -0.00204 | +0.00000 |
| 5 | best_party | 3 | paired | +0.00287 | +0.00002 |
| 5 | cost_aware | 3 | paired | +0.00287 | +0.00002 |
| 5 | diversity_selection | 3 | paired | -0.00204 | +0.00000 |
| 5 | dynamic_selection | 3 | paired | -0.02471 | -0.00005 |
| 5 | equal_weights | 3 | paired | -0.00204 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | -0.00204 | +0.00000 |
| 5 | forward_selection | 3 | paired | -0.00204 | +0.00000 |
| 5 | learned_weights | 3 | paired | -0.00204 | +0.00000 |
| 5 | stacking | 3 | paired | -0.02247 | -0.00007 |
| 5 | threshold | 3 | paired | -0.00204 | +0.00000 |
| 5 | top_k | 3 | paired | -0.00204 | +0.00000 |
| 7 | – | 2 | paired | -0.00489 | -0.00002 |
| 8 | backward_elimination | 6 | paired | -0.00924 | -0.00002 |
| 8 | best_party | 6 | paired | +0.01246 | +0.00005 |
| 8 | cost_aware | 6 | paired | +0.01246 | +0.00005 |
| 8 | diversity_selection | 6 | paired | -0.00924 | -0.00002 |
| 8 | dynamic_selection | 6 | paired | -0.03304 | -0.00007 |
| 8 | equal_weights | 6 | paired | -0.00924 | -0.00002 |
| 8 | exhaustive_selection | 6 | paired | -0.00924 | -0.00002 |
| 8 | forward_selection | 6 | paired | -0.00924 | -0.00002 |
| 8 | learned_weights | 6 | paired | +0.00770 | +0.00004 |
| 8 | stacking | 6 | paired | +0.00379 | +0.00004 |
| 8 | threshold | 6 | paired | -0.00924 | -0.00002 |
| 8 | top_k | 6 | paired | -0.00924 | -0.00002 |
| 9 | – | 3 | paired | +0.00287 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00348 | +0.00002 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03314 | -0.00008 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01729 | -0.00005 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00348 | +0.00002 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00025 | +0.00001 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00348 | +0.00002 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00779 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2642 | – | backward_elimination 0.1711, best_party 0.0884, cost_aware 0.1018, diversity_selection 0.1723, dynamic_selection 0.1738, equal_weights 0.1701, exhaustive_selection 0.1669, forward_selection 0.1613, learned_weights 0.1605, stacking 0.1667, threshold 0.1851, top_k 0.2020 | – | – |
| 2 | – | – | 2.0329 | 0.1586 | – | – | – |
| 3 | – | – | 1.8737 | 0.1528 | – | – | – |
| 4 | – | – | 0.0139 | 0.1350 | – | – | – |
| 5 | – | – | 2.0242 | – | backward_elimination 0.1836, best_party 0.0863, cost_aware 0.1019, diversity_selection 0.1724, dynamic_selection 0.1981, equal_weights 0.1733, exhaustive_selection 0.1782, forward_selection 0.1741, learned_weights 0.1721, stacking 0.1736, threshold 0.1831, top_k 0.1741 | – | – |
| 6 | – | – | 1.8234 | 0.1423 | – | – | – |
| 7 | – | – | 0.0143 | 0.1325 | – | – | – |
| 8 | – | – | 2.1847 | – | backward_elimination 0.1761, best_party 0.0867, cost_aware 0.0803, diversity_selection 0.1715, dynamic_selection 0.1755, equal_weights 0.1691, exhaustive_selection 0.1684, forward_selection 0.1676, learned_weights 0.1822, stacking 0.1699, threshold 0.1718, top_k 0.1714 | – | – |
| 9 | – | – | 0.0137 | 0.1317 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
