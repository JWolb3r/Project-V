# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90136 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91438 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90136 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91438 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90430 | 0.99219 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90990 | 0.99269 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91248 | 0.99269 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91158 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.91260 | 0.99275 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89604 | 0.99162 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89664 | 0.99150 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89664 | 0.99150 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89510 | 0.99169 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90736 | 0.99244 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90674 | 0.99238 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00942 | -0.00075 |
| 3 | backward_elimination | 2 | paired | -0.01353 | -0.00094 |
| 3 | best_party | 2 | paired | -0.01353 | -0.00094 |
| 3 | cost_aware | 2 | paired | -0.01353 | -0.00094 |
| 3 | diversity_selection | 2 | paired | -0.01353 | -0.00094 |
| 3 | dynamic_selection | 2 | paired | -0.01647 | -0.00100 |
| 3 | equal_weights | 2 | paired | -0.00345 | -0.00013 |
| 3 | exhaustive_selection | 2 | paired | -0.01353 | -0.00094 |
| 3 | forward_selection | 2 | paired | -0.01353 | -0.00094 |
| 3 | learned_weights | 2 | paired | -0.00524 | -0.00025 |
| 3 | stacking | 2 | paired | -0.01647 | -0.00100 |
| 3 | threshold | 2 | paired | -0.00345 | -0.00013 |
| 3 | top_k | 2 | paired | -0.01353 | -0.00094 |
| 4 | – | 2 | paired | -0.01353 | -0.00094 |
| 5 | backward_elimination | 6 | paired | -0.00355 | -0.00038 |
| 5 | best_party | 6 | paired | -0.00942 | -0.00075 |
| 5 | cost_aware | 6 | paired | -0.00942 | -0.00075 |
| 5 | diversity_selection | 6 | paired | -0.00355 | -0.00038 |
| 5 | dynamic_selection | 6 | paired | -0.00626 | -0.00044 |
| 5 | equal_weights | 6 | paired | -0.00355 | -0.00038 |
| 5 | exhaustive_selection | 6 | paired | -0.00355 | -0.00038 |
| 5 | forward_selection | 6 | paired | -0.00355 | -0.00038 |
| 5 | learned_weights | 6 | paired | -0.00367 | -0.00044 |
| 5 | stacking | 6 | paired | -0.00457 | -0.00038 |
| 5 | threshold | 6 | paired | -0.00355 | -0.00038 |
| 5 | top_k | 6 | paired | -0.00355 | -0.00038 |
| 7 | – | 8 | paired | -0.01376 | -0.00100 |
| 9 | backward_elimination | 8 | paired | -0.00306 | -0.00025 |
| 9 | best_party | 8 | paired | -0.01315 | -0.00112 |
| 9 | cost_aware | 8 | paired | -0.01315 | -0.00112 |
| 9 | diversity_selection | 8 | paired | -0.00306 | -0.00025 |
| 9 | dynamic_selection | 8 | paired | -0.01470 | -0.00094 |
| 9 | equal_weights | 8 | paired | -0.00306 | -0.00025 |
| 9 | exhaustive_selection | 8 | paired | -0.00306 | -0.00025 |
| 9 | forward_selection | 8 | paired | -0.00306 | -0.00025 |
| 9 | learned_weights | 8 | paired | -0.00243 | -0.00019 |
| 9 | stacking | 8 | paired | -0.00306 | -0.00025 |
| 9 | threshold | 8 | paired | -0.00306 | -0.00025 |
| 9 | top_k | 8 | paired | -0.00306 | -0.00025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01224 | -0.00090 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01247 | -0.00079 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01204 | -0.00094 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01204 | -0.00094 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00335 | -0.00025 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00378 | -0.00029 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00335 | -0.00025 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00803 | -0.00054 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00671 | -0.00052 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00671 | -0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0094 | 0.0504 | – | – | – |
| 2 | – | – | 3.2357 | 0.0815 | – | – | – |
| 3 | – | – | 2.6545 | – | backward_elimination 0.0426, best_party 0.0406, cost_aware 0.0419, diversity_selection 0.0415, dynamic_selection 0.0814, equal_weights 0.0795, exhaustive_selection 0.0403, forward_selection 0.0398, learned_weights 0.0801, stacking 0.0805, threshold 0.0800, top_k 0.0403 | – | – |
| 4 | – | – | 0.0114 | 0.0543 | – | – | – |
| 5 | – | – | 2.8855 | – | backward_elimination 0.0817, best_party 0.0473, cost_aware 0.0463, diversity_selection 0.0898, dynamic_selection 0.0835, equal_weights 0.1063, exhaustive_selection 0.1063, forward_selection 0.1035, learned_weights 0.0877, stacking 0.0884, threshold 0.0843, top_k 0.0817 | – | – |
| 6 | – | – | 3.2847 | 0.0815 | – | – | – |
| 7 | – | – | 0.0102 | 0.0495 | – | – | – |
| 8 | – | – | 3.2635 | 0.0832 | – | – | – |
| 9 | – | – | 2.6960 | – | backward_elimination 0.0852, best_party 0.0423, cost_aware 0.0573, diversity_selection 0.0951, dynamic_selection 0.1018, equal_weights 0.0873, exhaustive_selection 0.0875, forward_selection 0.0877, learned_weights 0.0824, stacking 0.0905, threshold 0.1027, top_k 0.1094 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
