# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 2 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89664 | 0.99150 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89664 | 0.99150 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89510 | 0.99169 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90736 | 0.99244 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89604 | 0.99162 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90674 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90990 | 0.99269 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91248 | 0.99269 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91158 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99275 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90136 | 0.99213 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91438 | 0.99300 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91260 | 0.99287 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90136 | 0.99213 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91438 | 0.99300 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90430 | 0.99219 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01353 | -0.00094 |
| 2 | – | 6 | paired | -0.00942 | -0.00075 |
| 4 | backward_elimination | 9 | paired | -0.00306 | -0.00025 |
| 4 | best_party | 9 | paired | -0.01315 | -0.00112 |
| 4 | cost_aware | 9 | paired | -0.01315 | -0.00112 |
| 4 | diversity_selection | 9 | paired | -0.00306 | -0.00025 |
| 4 | dynamic_selection | 9 | paired | -0.01470 | -0.00094 |
| 4 | equal_weights | 9 | paired | -0.00306 | -0.00025 |
| 4 | exhaustive_selection | 9 | paired | -0.00306 | -0.00025 |
| 4 | forward_selection | 9 | paired | -0.00306 | -0.00025 |
| 4 | learned_weights | 9 | paired | -0.00243 | -0.00019 |
| 4 | stacking | 9 | paired | -0.00306 | -0.00025 |
| 4 | threshold | 9 | paired | -0.00306 | -0.00025 |
| 4 | top_k | 9 | paired | -0.00306 | -0.00025 |
| 5 | – | 9 | paired | -0.01376 | -0.00100 |
| 7 | backward_elimination | 6 | paired | -0.00355 | -0.00038 |
| 7 | best_party | 6 | paired | -0.00942 | -0.00075 |
| 7 | cost_aware | 6 | paired | -0.00942 | -0.00075 |
| 7 | diversity_selection | 6 | paired | -0.00355 | -0.00038 |
| 7 | dynamic_selection | 6 | paired | -0.00626 | -0.00044 |
| 7 | equal_weights | 6 | paired | -0.00355 | -0.00038 |
| 7 | exhaustive_selection | 6 | paired | -0.00355 | -0.00038 |
| 7 | forward_selection | 6 | paired | -0.00355 | -0.00038 |
| 7 | learned_weights | 6 | paired | -0.00367 | -0.00044 |
| 7 | stacking | 6 | paired | -0.00457 | -0.00038 |
| 7 | threshold | 6 | paired | -0.00355 | -0.00038 |
| 7 | top_k | 6 | paired | -0.00355 | -0.00038 |
| 8 | backward_elimination | 3 | paired | -0.01353 | -0.00094 |
| 8 | best_party | 3 | paired | -0.01353 | -0.00094 |
| 8 | cost_aware | 3 | paired | -0.01353 | -0.00094 |
| 8 | diversity_selection | 3 | paired | -0.01353 | -0.00094 |
| 8 | dynamic_selection | 3 | paired | -0.01647 | -0.00100 |
| 8 | equal_weights | 3 | paired | -0.00345 | -0.00013 |
| 8 | exhaustive_selection | 3 | paired | -0.01353 | -0.00094 |
| 8 | forward_selection | 3 | paired | -0.01353 | -0.00094 |
| 8 | learned_weights | 3 | paired | -0.00524 | -0.00025 |
| 8 | stacking | 3 | paired | -0.01647 | -0.00100 |
| 8 | threshold | 3 | paired | -0.00345 | -0.00013 |
| 8 | top_k | 3 | paired | -0.01353 | -0.00094 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00803 | -0.00054 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00378 | -0.00029 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01247 | -0.00079 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00335 | -0.00025 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01204 | -0.00094 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00335 | -0.00025 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01224 | -0.00090 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01204 | -0.00094 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00671 | -0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0094 | 0.0462 | – | – | – |
| 2 | – | – | 0.0096 | 0.0467 | – | – | – |
| 3 | – | – | 3.2077 | 0.0812 | – | – | – |
| 4 | – | – | 2.6643 | – | backward_elimination 0.0971, best_party 0.0413, cost_aware 0.0416, diversity_selection 0.0852, dynamic_selection 0.0803, equal_weights 0.0801, exhaustive_selection 0.0820, forward_selection 0.0816, learned_weights 0.0806, stacking 0.0803, threshold 0.0805, top_k 0.0812 | – | – |
| 5 | – | – | 0.0093 | 0.0466 | – | – | – |
| 6 | – | – | 3.2729 | 0.0812 | – | – | – |
| 7 | – | – | 2.8178 | – | backward_elimination 0.0894, best_party 0.0424, cost_aware 0.0490, diversity_selection 0.1054, dynamic_selection 0.1076, equal_weights 0.0904, exhaustive_selection 0.1051, forward_selection 0.0874, learned_weights 0.0830, stacking 0.0816, threshold 0.0829, top_k 0.0875 | – | – |
| 8 | – | – | 2.6261 | – | backward_elimination 0.0428, best_party 0.0413, cost_aware 0.0644, diversity_selection 0.0454, dynamic_selection 0.0901, equal_weights 0.0870, exhaustive_selection 0.0440, forward_selection 0.0443, learned_weights 0.0825, stacking 0.0910, threshold 0.1011, top_k 0.0492 | – | – |
| 9 | – | – | 3.2381 | 0.0803 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
