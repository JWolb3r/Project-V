# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86807 | 0.98962 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89728 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88817 | 0.99113 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89128 | 0.99144 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89728 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89028 | 0.99144 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90040 | 0.99200 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89728 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89728 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90013 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90619 | 0.99238 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90040 | 0.99200 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89728 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89944 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88659 | 0.99069 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88659 | 0.99069 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90646 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88862 | 0.99138 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89944 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90646 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90646 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90374 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90684 | 0.99225 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89944 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89944 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88659 | 0.99069 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90408 | 0.99225 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89481 | 0.99138 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89481 | 0.99138 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90800 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89352 | 0.99156 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90408 | 0.99225 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90800 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90979 | 0.99262 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91373 | 0.99281 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90800 | 0.99250 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87791 | 0.99006 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.04809 | -0.00350 |
| 2 | backward_elimination | 3 | paired | -0.02055 | -0.00138 |
| 2 | best_party | 3 | paired | -0.02967 | -0.00200 |
| 2 | cost_aware | 3 | paired | -0.02655 | -0.00169 |
| 2 | diversity_selection | 3 | paired | -0.02055 | -0.00138 |
| 2 | dynamic_selection | 3 | paired | -0.02755 | -0.00169 |
| 2 | equal_weights | 3 | paired | -0.01744 | -0.00113 |
| 2 | exhaustive_selection | 3 | paired | -0.02055 | -0.00138 |
| 2 | forward_selection | 3 | paired | -0.02055 | -0.00138 |
| 2 | learned_weights | 3 | paired | -0.01770 | -0.00106 |
| 2 | stacking | 3 | paired | -0.01165 | -0.00075 |
| 2 | threshold | 3 | paired | -0.01744 | -0.00113 |
| 2 | top_k | 3 | paired | -0.02055 | -0.00138 |
| 4 | backward_elimination | 8 | paired | -0.01035 | -0.00075 |
| 4 | best_party | 8 | paired | -0.02320 | -0.00194 |
| 4 | cost_aware | 8 | paired | -0.02320 | -0.00194 |
| 4 | diversity_selection | 8 | paired | -0.00333 | -0.00025 |
| 4 | dynamic_selection | 8 | paired | -0.02117 | -0.00125 |
| 4 | equal_weights | 8 | paired | -0.01035 | -0.00075 |
| 4 | exhaustive_selection | 8 | paired | -0.00333 | -0.00025 |
| 4 | forward_selection | 8 | paired | -0.00333 | -0.00025 |
| 4 | learned_weights | 8 | paired | -0.00606 | -0.00044 |
| 4 | stacking | 8 | paired | -0.00295 | -0.00038 |
| 4 | threshold | 8 | paired | -0.01035 | -0.00075 |
| 4 | top_k | 8 | paired | -0.01035 | -0.00075 |
| 5 | – | 8 | paired | -0.02320 | -0.00194 |
| 7 | backward_elimination | 6 | paired | -0.01207 | -0.00088 |
| 7 | best_party | 6 | paired | -0.02134 | -0.00175 |
| 7 | cost_aware | 6 | paired | -0.02134 | -0.00175 |
| 7 | diversity_selection | 6 | paired | -0.00816 | -0.00062 |
| 7 | dynamic_selection | 6 | paired | -0.02264 | -0.00156 |
| 7 | equal_weights | 6 | paired | -0.00843 | -0.00062 |
| 7 | exhaustive_selection | 6 | paired | -0.01207 | -0.00088 |
| 7 | forward_selection | 6 | paired | -0.00816 | -0.00062 |
| 7 | learned_weights | 6 | paired | -0.00636 | -0.00050 |
| 7 | stacking | 6 | paired | -0.00243 | -0.00031 |
| 7 | threshold | 6 | paired | -0.00843 | -0.00062 |
| 7 | top_k | 6 | paired | -0.00816 | -0.00062 |
| 9 | – | 3 | paired | -0.03992 | -0.00306 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01004 | -0.00067 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01432 | -0.00100 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01207 | -0.00083 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01068 | -0.00075 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02474 | -0.00190 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01068 | -0.00075 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03707 | -0.00283 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00567 | -0.00048 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01198 | -0.00083 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01302 | -0.00092 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02379 | -0.00150 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01207 | -0.00083 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02370 | -0.00179 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0374 | 0.1101 | – | 4808704 | – |
| 2 | – | – | 6.7009 | – | backward_elimination 0.1939, best_party 0.0619, cost_aware 0.1188, diversity_selection 0.4945, dynamic_selection 0.5583, equal_weights 0.5064, exhaustive_selection 0.4003, forward_selection 0.2795, learned_weights 0.3933, stacking 0.3727, threshold 0.3535, top_k 0.1803 | 22724608 | – |
| 3 | – | – | 10.3165 | 0.5732 | – | – | – |
| 4 | – | – | 10.3066 | – | backward_elimination 0.4708, best_party 0.1017, cost_aware 0.0997, diversity_selection 0.2674, dynamic_selection 0.4743, equal_weights 0.4480, exhaustive_selection 0.2266, forward_selection 0.3015, learned_weights 0.4909, stacking 0.4183, threshold 0.3123, top_k 0.3015 | 20910080 | – |
| 5 | – | – | 0.0469 | 0.1014 | – | 2289664 | – |
| 6 | – | – | 9.6134 | 0.2026 | – | – | – |
| 7 | – | – | 8.7774 | – | backward_elimination 0.1757, best_party 0.0601, cost_aware 0.0642, diversity_selection 0.2362, dynamic_selection 0.5005, equal_weights 0.6708, exhaustive_selection 0.2680, forward_selection 0.1799, learned_weights 0.4153, stacking 0.9650, threshold 0.6239, top_k 0.2698 | 23920640 | – |
| 8 | – | – | 9.1290 | 0.2397 | – | – | – |
| 9 | – | – | 0.0389 | 0.1965 | – | 2764800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
