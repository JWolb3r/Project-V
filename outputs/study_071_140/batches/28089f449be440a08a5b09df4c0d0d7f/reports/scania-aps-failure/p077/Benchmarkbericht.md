# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87248 | 0.99013 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86658 | 0.98981 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87248 | 0.99013 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87248 | 0.99013 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86700 | 0.98981 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89542 | 0.99150 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87248 | 0.99013 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87248 | 0.99013 |
| 4 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87426 | 0.99019 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87798 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87798 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88253 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88645 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88652 | 0.99106 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89850 | 0.99175 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88645 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 6 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 7 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86246 | 0.98925 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87471 | 0.99031 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87845 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88030 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88030 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87845 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87291 | 0.99025 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87709 | 0.99044 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87845 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87845 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87832 | 0.99056 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90153 | 0.99194 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87709 | 0.99044 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87845 | 0.99050 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.01721 | -0.00119 |
| 3 | best_party | 2 | paired | -0.01543 | -0.00113 |
| 3 | cost_aware | 2 | paired | -0.01543 | -0.00113 |
| 3 | diversity_selection | 2 | paired | -0.01543 | -0.00113 |
| 3 | dynamic_selection | 2 | paired | -0.02311 | -0.00150 |
| 3 | equal_weights | 2 | paired | -0.01721 | -0.00119 |
| 3 | exhaustive_selection | 2 | paired | -0.01721 | -0.00119 |
| 3 | forward_selection | 2 | paired | -0.01543 | -0.00113 |
| 3 | learned_weights | 2 | paired | -0.02269 | -0.00150 |
| 3 | stacking | 2 | paired | +0.00572 | +0.00019 |
| 3 | threshold | 2 | paired | -0.01721 | -0.00119 |
| 3 | top_k | 2 | paired | -0.01721 | -0.00119 |
| 4 | – | 2 | paired | -0.01543 | -0.00113 |
| 5 | backward_elimination | 1 | paired | -0.00069 | +0.00000 |
| 5 | best_party | 1 | paired | -0.00827 | -0.00062 |
| 5 | cost_aware | 1 | paired | -0.00827 | -0.00062 |
| 5 | diversity_selection | 1 | paired | -0.00069 | +0.00000 |
| 5 | dynamic_selection | 1 | paired | -0.00372 | -0.00013 |
| 5 | equal_weights | 1 | paired | +0.00020 | +0.00013 |
| 5 | exhaustive_selection | 1 | paired | -0.00069 | +0.00000 |
| 5 | forward_selection | 1 | paired | -0.00069 | +0.00000 |
| 5 | learned_weights | 1 | paired | +0.00027 | +0.00006 |
| 5 | stacking | 1 | paired | +0.01225 | +0.00075 |
| 5 | threshold | 1 | paired | +0.00020 | +0.00013 |
| 5 | top_k | 1 | paired | -0.00069 | +0.00000 |
| 7 | – | 6 | paired | -0.02695 | -0.00200 |
| 8 | – | 1 | paired | -0.01154 | -0.00069 |
| 9 | backward_elimination | 6 | paired | -0.01095 | -0.00075 |
| 9 | best_party | 6 | paired | -0.00911 | -0.00056 |
| 9 | cost_aware | 6 | paired | -0.00911 | -0.00056 |
| 9 | diversity_selection | 6 | paired | -0.01095 | -0.00075 |
| 9 | dynamic_selection | 6 | paired | -0.01650 | -0.00100 |
| 9 | equal_weights | 6 | paired | -0.01232 | -0.00081 |
| 9 | exhaustive_selection | 6 | paired | -0.01095 | -0.00075 |
| 9 | forward_selection | 6 | paired | -0.01095 | -0.00075 |
| 9 | learned_weights | 6 | paired | -0.01109 | -0.00069 |
| 9 | stacking | 6 | paired | +0.01212 | +0.00069 |
| 9 | threshold | 6 | paired | -0.01232 | -0.00081 |
| 9 | top_k | 6 | paired | -0.01095 | -0.00075 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00978 | -0.00062 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01094 | -0.00077 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01797 | -0.00127 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00962 | -0.00065 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00903 | -0.00062 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01003 | +0.00054 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00903 | -0.00062 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01117 | -0.00071 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00978 | -0.00062 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00962 | -0.00065 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01444 | -0.00088 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01094 | -0.00077 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00962 | -0.00065 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.5659 | 0.0796 | – | – | – |
| 2 | – | – | 21.4938 | 0.1331 | – | – | – |
| 3 | – | – | 37.0834 | – | backward_elimination 0.1754, best_party 0.0568, cost_aware 0.0550, diversity_selection 0.0533, dynamic_selection 0.1664, equal_weights 0.1523, exhaustive_selection 0.1773, forward_selection 0.0570, learned_weights 0.1739, stacking 0.1845, threshold 0.1537, top_k 0.1432 | – | – |
| 4 | – | – | 0.0237 | 0.0749 | – | – | – |
| 5 | – | – | 36.4876 | – | backward_elimination 0.0965, best_party 0.0478, cost_aware 0.0474, diversity_selection 0.0931, dynamic_selection 0.1457, equal_weights 0.1623, exhaustive_selection 0.1088, forward_selection 0.1115, learned_weights 0.1560, stacking 0.1440, threshold 0.1418, top_k 0.1069 | – | – |
| 6 | – | – | 19.9732 | 0.0802 | – | – | – |
| 7 | – | – | 0.0200 | 0.0599 | – | – | – |
| 8 | – | – | 0.0208 | 0.0594 | – | – | – |
| 9 | – | – | 33.4514 | – | backward_elimination 0.1006, best_party 0.0499, cost_aware 0.0495, diversity_selection 0.0983, dynamic_selection 0.1494, equal_weights 0.1763, exhaustive_selection 0.1141, forward_selection 0.1070, learned_weights 0.1608, stacking 0.1456, threshold 0.1448, top_k 0.1025 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
