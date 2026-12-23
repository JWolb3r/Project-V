# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86807 | 0.98962 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89944 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88659 | 0.99069 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88659 | 0.99069 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90646 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88862 | 0.99138 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89944 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90646 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90646 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90374 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90684 | 0.99225 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89944 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89944 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88659 | 0.99069 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90408 | 0.99225 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89481 | 0.99138 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89481 | 0.99138 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90800 | 0.99250 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89352 | 0.99156 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90408 | 0.99225 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90800 | 0.99250 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90979 | 0.99262 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91373 | 0.99281 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90800 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89728 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88817 | 0.99113 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89128 | 0.99144 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89728 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89028 | 0.99144 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90040 | 0.99200 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89728 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89728 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90013 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90619 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90040 | 0.99200 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89728 | 0.99175 |
| 8 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87791 | 0.99006 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.04809 | -0.00350 |
| 3 | backward_elimination | 9 | paired | -0.01035 | -0.00075 |
| 3 | best_party | 9 | paired | -0.02320 | -0.00194 |
| 3 | cost_aware | 9 | paired | -0.02320 | -0.00194 |
| 3 | diversity_selection | 9 | paired | -0.00333 | -0.00025 |
| 3 | dynamic_selection | 9 | paired | -0.02117 | -0.00125 |
| 3 | equal_weights | 9 | paired | -0.01035 | -0.00075 |
| 3 | exhaustive_selection | 9 | paired | -0.00333 | -0.00025 |
| 3 | forward_selection | 9 | paired | -0.00333 | -0.00025 |
| 3 | learned_weights | 9 | paired | -0.00606 | -0.00044 |
| 3 | stacking | 9 | paired | -0.00295 | -0.00038 |
| 3 | threshold | 9 | paired | -0.01035 | -0.00075 |
| 3 | top_k | 9 | paired | -0.01035 | -0.00075 |
| 4 | – | 9 | paired | -0.02320 | -0.00194 |
| 6 | backward_elimination | 5 | paired | -0.01207 | -0.00088 |
| 6 | best_party | 5 | paired | -0.02134 | -0.00175 |
| 6 | cost_aware | 5 | paired | -0.02134 | -0.00175 |
| 6 | diversity_selection | 5 | paired | -0.00816 | -0.00062 |
| 6 | dynamic_selection | 5 | paired | -0.02264 | -0.00156 |
| 6 | equal_weights | 5 | paired | -0.00843 | -0.00062 |
| 6 | exhaustive_selection | 5 | paired | -0.01207 | -0.00088 |
| 6 | forward_selection | 5 | paired | -0.00816 | -0.00062 |
| 6 | learned_weights | 5 | paired | -0.00636 | -0.00050 |
| 6 | stacking | 5 | paired | -0.00243 | -0.00031 |
| 6 | threshold | 5 | paired | -0.00843 | -0.00062 |
| 6 | top_k | 5 | paired | -0.00816 | -0.00062 |
| 7 | backward_elimination | 2 | paired | -0.02055 | -0.00138 |
| 7 | best_party | 2 | paired | -0.02967 | -0.00200 |
| 7 | cost_aware | 2 | paired | -0.02655 | -0.00169 |
| 7 | diversity_selection | 2 | paired | -0.02055 | -0.00138 |
| 7 | dynamic_selection | 2 | paired | -0.02755 | -0.00169 |
| 7 | equal_weights | 2 | paired | -0.01744 | -0.00113 |
| 7 | exhaustive_selection | 2 | paired | -0.02055 | -0.00138 |
| 7 | forward_selection | 2 | paired | -0.02055 | -0.00138 |
| 7 | learned_weights | 2 | paired | -0.01770 | -0.00106 |
| 7 | stacking | 2 | paired | -0.01165 | -0.00075 |
| 7 | threshold | 2 | paired | -0.01744 | -0.00113 |
| 7 | top_k | 2 | paired | -0.02055 | -0.00138 |
| 8 | – | 2 | paired | -0.03992 | -0.00306 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01198 | -0.00083 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02379 | -0.00150 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01432 | -0.00100 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02474 | -0.00190 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01207 | -0.00083 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01302 | -0.00092 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01068 | -0.00075 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00567 | -0.00048 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01207 | -0.00083 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02370 | -0.00179 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01004 | -0.00067 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03707 | -0.00283 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01068 | -0.00075 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0544 | 0.1648 | – | 4739072 | – |
| 2 | – | – | 10.2544 | 0.4674 | – | – | – |
| 3 | – | – | 11.1836 | – | backward_elimination 0.5640, best_party 0.0991, cost_aware 0.1181, diversity_selection 0.4179, dynamic_selection 0.6814, equal_weights 0.6785, exhaustive_selection 0.3160, forward_selection 0.2865, learned_weights 0.6870, stacking 0.6760, threshold 0.5024, top_k 0.9012 | 20459520 | – |
| 4 | – | – | 0.0655 | 0.1543 | – | 2289664 | – |
| 5 | – | – | 11.8486 | 0.3111 | – | – | – |
| 6 | – | – | 12.0466 | – | backward_elimination 0.2887, best_party 0.1109, cost_aware 0.0990, diversity_selection 0.3681, dynamic_selection 0.3203, equal_weights 0.3044, exhaustive_selection 0.2718, forward_selection 0.3548, learned_weights 0.5746, stacking 0.4788, threshold 0.4787, top_k 0.1867 | 24776704 | – |
| 7 | – | – | 11.1477 | – | backward_elimination 0.1873, best_party 0.0769, cost_aware 0.2653, diversity_selection 0.4690, dynamic_selection 0.5093, equal_weights 0.7024, exhaustive_selection 0.4620, forward_selection 0.4868, learned_weights 0.5398, stacking 0.4925, threshold 0.5267, top_k 0.2001 | 23076864 | – |
| 8 | – | – | 0.0624 | 0.1333 | – | 4247552 | – |
| 9 | – | – | 10.5696 | 0.2197 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
