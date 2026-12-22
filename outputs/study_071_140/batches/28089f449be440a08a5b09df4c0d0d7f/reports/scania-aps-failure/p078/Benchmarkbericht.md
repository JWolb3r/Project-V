# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87845 | 0.99050 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88030 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88030 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87845 | 0.99050 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87291 | 0.99025 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87709 | 0.99044 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87845 | 0.99050 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87845 | 0.99050 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87832 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90153 | 0.99194 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87709 | 0.99044 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87845 | 0.99050 |
| 4 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87471 | 0.99031 |
| 5 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86246 | 0.98925 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87248 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87426 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87426 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87426 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86658 | 0.98981 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87248 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87248 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87426 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86700 | 0.98981 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89542 | 0.99150 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87248 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87248 | 0.99013 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87798 | 0.99038 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87798 | 0.99038 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88253 | 0.99087 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88645 | 0.99113 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88652 | 0.99106 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89850 | 0.99175 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88645 | 0.99113 |
| 8 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 9 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87426 | 0.99019 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 7 | paired | -0.01095 | -0.00075 |
| 3 | best_party | 7 | paired | -0.00911 | -0.00056 |
| 3 | cost_aware | 7 | paired | -0.00911 | -0.00056 |
| 3 | diversity_selection | 7 | paired | -0.01095 | -0.00075 |
| 3 | dynamic_selection | 7 | paired | -0.01650 | -0.00100 |
| 3 | equal_weights | 7 | paired | -0.01232 | -0.00081 |
| 3 | exhaustive_selection | 7 | paired | -0.01095 | -0.00075 |
| 3 | forward_selection | 7 | paired | -0.01095 | -0.00075 |
| 3 | learned_weights | 7 | paired | -0.01109 | -0.00069 |
| 3 | stacking | 7 | paired | +0.01212 | +0.00069 |
| 3 | threshold | 7 | paired | -0.01232 | -0.00081 |
| 3 | top_k | 7 | paired | -0.01095 | -0.00075 |
| 4 | – | 1 | paired | -0.01154 | -0.00069 |
| 5 | – | 7 | paired | -0.02695 | -0.00200 |
| 6 | backward_elimination | 2 | paired | -0.01721 | -0.00119 |
| 6 | best_party | 2 | paired | -0.01543 | -0.00113 |
| 6 | cost_aware | 2 | paired | -0.01543 | -0.00113 |
| 6 | diversity_selection | 2 | paired | -0.01543 | -0.00113 |
| 6 | dynamic_selection | 2 | paired | -0.02311 | -0.00150 |
| 6 | equal_weights | 2 | paired | -0.01721 | -0.00119 |
| 6 | exhaustive_selection | 2 | paired | -0.01721 | -0.00119 |
| 6 | forward_selection | 2 | paired | -0.01543 | -0.00113 |
| 6 | learned_weights | 2 | paired | -0.02269 | -0.00150 |
| 6 | stacking | 2 | paired | +0.00572 | +0.00019 |
| 6 | threshold | 2 | paired | -0.01721 | -0.00119 |
| 6 | top_k | 2 | paired | -0.01721 | -0.00119 |
| 8 | backward_elimination | 1 | paired | -0.00069 | +0.00000 |
| 8 | best_party | 1 | paired | -0.00827 | -0.00062 |
| 8 | cost_aware | 1 | paired | -0.00827 | -0.00062 |
| 8 | diversity_selection | 1 | paired | -0.00069 | +0.00000 |
| 8 | dynamic_selection | 1 | paired | -0.00372 | -0.00013 |
| 8 | equal_weights | 1 | paired | +0.00020 | +0.00013 |
| 8 | exhaustive_selection | 1 | paired | -0.00069 | +0.00000 |
| 8 | forward_selection | 1 | paired | -0.00069 | +0.00000 |
| 8 | learned_weights | 1 | paired | +0.00027 | +0.00006 |
| 8 | stacking | 1 | paired | +0.01225 | +0.00075 |
| 8 | threshold | 1 | paired | +0.00020 | +0.00013 |
| 8 | top_k | 1 | paired | -0.00069 | +0.00000 |
| 9 | – | 2 | paired | -0.01543 | -0.00113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00978 | -0.00062 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01444 | -0.00088 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01094 | -0.00077 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00962 | -0.00065 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01117 | -0.00071 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01094 | -0.00077 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00903 | -0.00062 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00962 | -0.00065 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00962 | -0.00065 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00978 | -0.00062 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01797 | -0.00127 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00903 | -0.00062 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01003 | +0.00054 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.5347 | 0.0791 | – | – | – |
| 2 | – | – | 21.4893 | 0.1341 | – | – | – |
| 3 | – | – | 33.4720 | – | backward_elimination 0.1139, best_party 0.0561, cost_aware 0.0551, diversity_selection 0.1065, dynamic_selection 0.1600, equal_weights 0.1482, exhaustive_selection 0.1169, forward_selection 0.1125, learned_weights 0.1748, stacking 0.1811, threshold 0.1529, top_k 0.0964 | – | – |
| 4 | – | – | 0.0208 | 0.0605 | – | – | – |
| 5 | – | – | 0.0202 | 0.0619 | – | – | – |
| 6 | – | – | 37.1153 | – | backward_elimination 0.1411, best_party 0.0459, cost_aware 0.0460, diversity_selection 0.0454, dynamic_selection 0.1416, equal_weights 0.1420, exhaustive_selection 0.1807, forward_selection 0.0522, learned_weights 0.1459, stacking 0.1404, threshold 0.1406, top_k 0.1566 | – | – |
| 7 | – | – | 19.9476 | 0.0786 | – | – | – |
| 8 | – | – | 36.5345 | – | backward_elimination 0.0962, best_party 0.0622, cost_aware 0.0472, diversity_selection 0.0933, dynamic_selection 0.1416, equal_weights 0.1560, exhaustive_selection 0.1053, forward_selection 0.1047, learned_weights 0.1473, stacking 0.1404, threshold 0.1408, top_k 0.0928 | – | – |
| 9 | – | – | 0.0253 | 0.0735 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
