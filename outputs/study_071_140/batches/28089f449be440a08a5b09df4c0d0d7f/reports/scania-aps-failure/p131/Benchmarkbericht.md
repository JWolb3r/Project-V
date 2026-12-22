# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89358 | 0.99131 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89358 | 0.99131 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89728 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90452 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90215 | 0.99200 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89481 | 0.99144 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89481 | 0.99144 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89980 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90507 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90010 | 0.99200 |
| 4 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 5 | scania-aps-failure | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89358 | 0.99131 |
| 6 | scania-aps-failure | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88242 | 0.99050 |
| 7 | scania-aps-failure | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90569 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89070 | 0.99131 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89070 | 0.99131 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91027 | 0.99275 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91336 | 0.99287 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91336 | 0.99287 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91463 | 0.99300 |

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
| 3 | backward_elimination | 8 | paired | -0.00969 | -0.00062 |
| 3 | best_party | 8 | paired | -0.01499 | -0.00119 |
| 3 | cost_aware | 8 | paired | -0.01499 | -0.00119 |
| 3 | diversity_selection | 8 | paired | -0.00969 | -0.00062 |
| 3 | dynamic_selection | 8 | paired | -0.00999 | -0.00062 |
| 3 | equal_weights | 8 | paired | -0.00969 | -0.00062 |
| 3 | exhaustive_selection | 8 | paired | -0.00969 | -0.00062 |
| 3 | forward_selection | 8 | paired | -0.00969 | -0.00062 |
| 3 | learned_weights | 8 | paired | -0.00473 | -0.00025 |
| 3 | stacking | 8 | paired | -0.00207 | -0.00012 |
| 3 | threshold | 8 | paired | -0.00969 | -0.00062 |
| 3 | top_k | 8 | paired | -0.00969 | -0.00062 |
| 5 | – | 1 | paired | -0.02425 | -0.00181 |
| 6 | – | 8 | paired | -0.02737 | -0.00212 |
| 7 | – | 4 | paired | -0.01047 | -0.00094 |
| 9 | backward_elimination | 4 | paired | -0.00152 | -0.00013 |
| 9 | best_party | 4 | paired | -0.02546 | -0.00181 |
| 9 | cost_aware | 4 | paired | -0.02546 | -0.00181 |
| 9 | diversity_selection | 4 | paired | -0.00152 | -0.00013 |
| 9 | dynamic_selection | 4 | paired | -0.00588 | -0.00038 |
| 9 | equal_weights | 4 | paired | -0.00152 | -0.00013 |
| 9 | exhaustive_selection | 4 | paired | -0.00152 | -0.00013 |
| 9 | forward_selection | 4 | paired | -0.00152 | -0.00013 |
| 9 | learned_weights | 4 | paired | -0.00280 | -0.00025 |
| 9 | stacking | 4 | paired | -0.00280 | -0.00025 |
| 9 | threshold | 4 | paired | -0.00152 | -0.00013 |
| 9 | top_k | 4 | paired | -0.00152 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02157 | -0.00160 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01214 | -0.00079 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00685 | -0.00050 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02070 | -0.00162 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02157 | -0.00160 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00927 | -0.00065 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00695 | -0.00050 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3820 | 0.0911 | – | – | – |
| 2 | – | – | 2.5607 | – | backward_elimination 0.1124, best_party 0.0587, cost_aware 0.0473, diversity_selection 0.1276, dynamic_selection 0.1307, equal_weights 0.1192, exhaustive_selection 0.1038, forward_selection 0.1087, learned_weights 0.1054, stacking 0.1016, threshold 0.1208, top_k 0.1239 | – | – |
| 3 | – | – | 3.3789 | – | backward_elimination 0.1104, best_party 0.0545, cost_aware 0.0411, diversity_selection 0.1176, dynamic_selection 0.1101, equal_weights 0.1028, exhaustive_selection 0.1040, forward_selection 0.1012, learned_weights 0.1113, stacking 0.0985, threshold 0.0981, top_k 0.1030 | – | – |
| 4 | – | – | 4.3954 | 0.1111 | – | – | – |
| 5 | – | – | 0.0113 | 0.0541 | – | – | – |
| 6 | – | – | 0.0122 | 0.0594 | – | – | – |
| 7 | – | – | 0.0087 | 0.0428 | – | – | – |
| 8 | – | – | 4.2083 | 0.1056 | – | – | – |
| 9 | – | – | 3.0377 | – | backward_elimination 0.0991, best_party 0.0386, cost_aware 0.0433, diversity_selection 0.1253, dynamic_selection 0.1433, equal_weights 0.1291, exhaustive_selection 0.1328, forward_selection 0.1183, learned_weights 0.1214, stacking 0.1062, threshold 0.1067, top_k 0.1092 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
