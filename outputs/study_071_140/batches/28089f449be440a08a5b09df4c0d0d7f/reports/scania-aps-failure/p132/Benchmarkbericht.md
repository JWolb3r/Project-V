# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99131 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99131 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89728 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90452 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90215 | 0.99200 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 3 | scania-aps-failure | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91027 | 0.99275 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91336 | 0.99287 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91336 | 0.99287 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91463 | 0.99300 |
| 5 | scania-aps-failure | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88242 | 0.99050 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89481 | 0.99144 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89481 | 0.99144 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89980 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90507 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90772 | 0.99250 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90010 | 0.99200 |
| 7 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90569 | 0.99219 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01659 | -0.00119 |
| 2 | best_party | 1 | paired | -0.02425 | -0.00181 |
| 2 | cost_aware | 1 | paired | -0.02425 | -0.00181 |
| 2 | diversity_selection | 1 | paired | -0.01659 | -0.00119 |
| 2 | dynamic_selection | 1 | paired | -0.02055 | -0.00138 |
| 2 | equal_weights | 1 | paired | -0.01659 | -0.00119 |
| 2 | exhaustive_selection | 1 | paired | -0.01659 | -0.00119 |
| 2 | forward_selection | 1 | paired | -0.01659 | -0.00119 |
| 2 | learned_weights | 1 | paired | -0.01332 | -0.00100 |
| 2 | stacking | 1 | paired | -0.01569 | -0.00113 |
| 2 | threshold | 1 | paired | -0.01659 | -0.00119 |
| 2 | top_k | 1 | paired | -0.01659 | -0.00119 |
| 3 | – | 1 | paired | -0.02425 | -0.00181 |
| 4 | backward_elimination | 7 | paired | -0.00152 | -0.00013 |
| 4 | best_party | 7 | paired | -0.02546 | -0.00181 |
| 4 | cost_aware | 7 | paired | -0.02546 | -0.00181 |
| 4 | diversity_selection | 7 | paired | -0.00152 | -0.00013 |
| 4 | dynamic_selection | 7 | paired | -0.00588 | -0.00038 |
| 4 | equal_weights | 7 | paired | -0.00152 | -0.00013 |
| 4 | exhaustive_selection | 7 | paired | -0.00152 | -0.00013 |
| 4 | forward_selection | 7 | paired | -0.00152 | -0.00013 |
| 4 | learned_weights | 7 | paired | -0.00280 | -0.00025 |
| 4 | stacking | 7 | paired | -0.00280 | -0.00025 |
| 4 | threshold | 7 | paired | -0.00152 | -0.00013 |
| 4 | top_k | 7 | paired | -0.00152 | -0.00013 |
| 5 | – | 8 | paired | -0.02737 | -0.00212 |
| 6 | backward_elimination | 8 | paired | -0.00969 | -0.00062 |
| 6 | best_party | 8 | paired | -0.01499 | -0.00119 |
| 6 | cost_aware | 8 | paired | -0.01499 | -0.00119 |
| 6 | diversity_selection | 8 | paired | -0.00969 | -0.00062 |
| 6 | dynamic_selection | 8 | paired | -0.00999 | -0.00062 |
| 6 | equal_weights | 8 | paired | -0.00969 | -0.00062 |
| 6 | exhaustive_selection | 8 | paired | -0.00969 | -0.00062 |
| 6 | forward_selection | 8 | paired | -0.00969 | -0.00062 |
| 6 | learned_weights | 8 | paired | -0.00473 | -0.00025 |
| 6 | stacking | 8 | paired | -0.00207 | -0.00012 |
| 6 | threshold | 8 | paired | -0.00969 | -0.00062 |
| 6 | top_k | 8 | paired | -0.00969 | -0.00062 |
| 9 | – | 7 | paired | -0.01047 | -0.00094 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02157 | -0.00160 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00685 | -0.00050 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00695 | -0.00050 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02157 | -0.00160 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01214 | -0.00079 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02070 | -0.00162 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3930 | 0.0829 | – | – | – |
| 2 | – | – | 2.5497 | – | backward_elimination 0.1132, best_party 0.0593, cost_aware 0.0468, diversity_selection 0.1347, dynamic_selection 0.1319, equal_weights 0.1194, exhaustive_selection 0.1055, forward_selection 0.1106, learned_weights 0.1061, stacking 0.1033, threshold 0.1214, top_k 0.1244 | – | – |
| 3 | – | – | 0.0106 | 0.0530 | – | – | – |
| 4 | – | – | 3.0077 | – | backward_elimination 0.1194, best_party 0.0412, cost_aware 0.0405, diversity_selection 0.1162, dynamic_selection 0.1093, equal_weights 0.1036, exhaustive_selection 0.1036, forward_selection 0.1001, learned_weights 0.0958, stacking 0.0960, threshold 0.0964, top_k 0.1048 | – | – |
| 5 | – | – | 0.0157 | 0.0618 | – | – | – |
| 6 | – | – | 3.3277 | – | backward_elimination 0.1001, best_party 0.0336, cost_aware 0.0332, diversity_selection 0.0984, dynamic_selection 0.1336, equal_weights 0.1264, exhaustive_selection 0.1644, forward_selection 0.1289, learned_weights 0.1308, stacking 0.1176, threshold 0.1200, top_k 0.1054 | – | – |
| 7 | – | – | 4.3961 | 0.1037 | – | – | – |
| 8 | – | – | 4.2370 | 0.0960 | – | – | – |
| 9 | – | – | 0.0088 | 0.0429 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
