# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87586 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87865 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83312 | 0.99914 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85468 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 4 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83312 | 0.99914 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87865 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87865 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87083 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73052 | 0.99902 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.00482 | +0.00002 |
| 1 | best_party | 6 | paired | +0.00482 | +0.00002 |
| 1 | cost_aware | 6 | paired | +0.00482 | +0.00002 |
| 1 | diversity_selection | 6 | paired | +0.00482 | +0.00002 |
| 1 | dynamic_selection | 6 | paired | -0.06371 | -0.00014 |
| 1 | equal_weights | 6 | paired | -0.01025 | +0.00002 |
| 1 | exhaustive_selection | 6 | paired | +0.00482 | +0.00002 |
| 1 | forward_selection | 6 | paired | +0.00482 | +0.00002 |
| 1 | learned_weights | 6 | paired | +0.00482 | +0.00002 |
| 1 | stacking | 6 | paired | +0.00678 | +0.00005 |
| 1 | threshold | 6 | paired | +0.00482 | +0.00002 |
| 1 | top_k | 6 | paired | +0.00482 | +0.00002 |
| 2 | – | 4 | paired | +0.00957 | +0.00004 |
| 3 | backward_elimination | 5 | paired | +0.00982 | +0.00007 |
| 3 | best_party | 5 | paired | -0.03596 | -0.00026 |
| 3 | cost_aware | 5 | paired | +0.00982 | +0.00007 |
| 3 | diversity_selection | 5 | paired | +0.00982 | +0.00007 |
| 3 | dynamic_selection | 5 | paired | -0.04182 | -0.00009 |
| 3 | equal_weights | 5 | paired | +0.00982 | +0.00007 |
| 3 | exhaustive_selection | 5 | paired | +0.00982 | +0.00007 |
| 3 | forward_selection | 5 | paired | +0.00982 | +0.00007 |
| 3 | learned_weights | 5 | paired | -0.01440 | -0.00004 |
| 3 | stacking | 5 | paired | -0.02247 | -0.00007 |
| 3 | threshold | 5 | paired | +0.00982 | +0.00007 |
| 3 | top_k | 5 | paired | +0.00982 | +0.00007 |
| 7 | – | 5 | paired | -0.03596 | -0.00026 |
| 8 | backward_elimination | 4 | paired | +0.01063 | +0.00005 |
| 8 | best_party | 4 | paired | +0.00957 | +0.00004 |
| 8 | cost_aware | 4 | paired | +0.00957 | +0.00004 |
| 8 | diversity_selection | 4 | paired | +0.01063 | +0.00005 |
| 8 | dynamic_selection | 4 | paired | +0.00982 | +0.00007 |
| 8 | equal_weights | 4 | paired | +0.01063 | +0.00005 |
| 8 | exhaustive_selection | 4 | paired | +0.01063 | +0.00005 |
| 8 | forward_selection | 4 | paired | +0.01063 | +0.00005 |
| 8 | learned_weights | 4 | paired | +0.02010 | +0.00009 |
| 8 | stacking | 4 | paired | +0.00175 | +0.00004 |
| 8 | threshold | 4 | paired | +0.01063 | +0.00005 |
| 8 | top_k | 4 | paired | +0.01063 | +0.00005 |
| 9 | – | 6 | paired | -0.13856 | -0.00039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00340 | +0.00005 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03190 | -0.00005 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00719 | -0.00007 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | +0.00001 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00807 | +0.00004 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00351 | +0.00002 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05499 | -0.00020 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9199 | – | backward_elimination 0.0894, best_party 0.0815, cost_aware 0.0868, diversity_selection 0.0806, dynamic_selection 0.1669, equal_weights 0.1645, exhaustive_selection 0.0827, forward_selection 0.0813, learned_weights 0.1602, stacking 0.1599, threshold 0.0831, top_k 0.0780 | – | – |
| 2 | – | – | 0.0135 | 0.1316 | – | – | – |
| 3 | – | – | 2.0379 | – | backward_elimination 0.1699, best_party 0.0863, cost_aware 0.1691, diversity_selection 0.1656, dynamic_selection 0.1719, equal_weights 0.1652, exhaustive_selection 0.1699, forward_selection 0.1577, learned_weights 0.1592, stacking 0.1648, threshold 0.1865, top_k 0.1650 | – | – |
| 4 | – | – | 2.0471 | 0.1573 | – | – | – |
| 5 | – | – | 1.9865 | 0.1457 | – | – | – |
| 6 | – | – | 1.9017 | 0.1436 | – | – | – |
| 7 | – | – | 0.0157 | 0.1560 | – | – | – |
| 8 | – | – | 2.0039 | – | backward_elimination 0.1733, best_party 0.0850, cost_aware 0.0820, diversity_selection 0.1624, dynamic_selection 0.1697, equal_weights 0.1643, exhaustive_selection 0.1601, forward_selection 0.1609, learned_weights 0.1697, stacking 0.1639, threshold 0.1667, top_k 0.1670 | – | – |
| 9 | – | – | 0.0149 | 0.1286 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
