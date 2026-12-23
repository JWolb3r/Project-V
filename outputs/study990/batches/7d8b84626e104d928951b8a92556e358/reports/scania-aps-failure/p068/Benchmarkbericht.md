# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87633 | 0.99044 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88396 | 0.99087 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90003 | 0.99187 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88555 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 3 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87617 | 0.99050 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88227 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88129 | 0.99075 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89262 | 0.99138 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88227 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 5 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88536 | 0.99087 |
| 6 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89070 | 0.99131 |
| 7 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88583 | 0.99106 |
| 8 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87794 | 0.99056 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88817 | 0.99113 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89099 | 0.99138 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89604 | 0.99162 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88817 | 0.99113 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87761 | 0.99038 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00337 | -0.00038 |
| 2 | best_party | 8 | paired | -0.00337 | -0.00038 |
| 2 | cost_aware | 8 | paired | -0.00337 | -0.00038 |
| 2 | diversity_selection | 8 | paired | -0.00337 | -0.00038 |
| 2 | dynamic_selection | 8 | paired | -0.01241 | -0.00081 |
| 2 | equal_weights | 8 | paired | -0.00318 | -0.00025 |
| 2 | exhaustive_selection | 8 | paired | -0.00337 | -0.00038 |
| 2 | forward_selection | 8 | paired | -0.00337 | -0.00038 |
| 2 | learned_weights | 8 | paired | -0.00477 | -0.00038 |
| 2 | stacking | 8 | paired | +0.01130 | +0.00062 |
| 2 | threshold | 8 | paired | -0.00318 | -0.00025 |
| 2 | top_k | 8 | paired | -0.00337 | -0.00038 |
| 4 | backward_elimination | 1 | paired | -0.00358 | -0.00019 |
| 4 | best_party | 1 | paired | -0.00358 | -0.00019 |
| 4 | cost_aware | 1 | paired | -0.00358 | -0.00019 |
| 4 | diversity_selection | 1 | paired | -0.00358 | -0.00019 |
| 4 | dynamic_selection | 1 | paired | -0.01324 | -0.00075 |
| 4 | equal_weights | 1 | paired | -0.00714 | -0.00044 |
| 4 | exhaustive_selection | 1 | paired | -0.00358 | -0.00019 |
| 4 | forward_selection | 1 | paired | -0.00358 | -0.00019 |
| 4 | learned_weights | 1 | paired | -0.00812 | -0.00050 |
| 4 | stacking | 1 | paired | +0.00321 | +0.00013 |
| 4 | threshold | 1 | paired | -0.00714 | -0.00044 |
| 4 | top_k | 1 | paired | -0.00358 | -0.00019 |
| 5 | – | 8 | paired | -0.00337 | -0.00038 |
| 6 | – | 3 | paired | +0.00445 | +0.00031 |
| 7 | – | 1 | paired | -0.00358 | -0.00019 |
| 9 | backward_elimination | 3 | paired | -0.00864 | -0.00062 |
| 9 | best_party | 3 | paired | -0.00864 | -0.00062 |
| 9 | cost_aware | 3 | paired | -0.00864 | -0.00062 |
| 9 | diversity_selection | 3 | paired | -0.00864 | -0.00062 |
| 9 | dynamic_selection | 3 | paired | -0.00831 | -0.00044 |
| 9 | equal_weights | 3 | paired | +0.00192 | +0.00013 |
| 9 | exhaustive_selection | 3 | paired | -0.00864 | -0.00062 |
| 9 | forward_selection | 3 | paired | -0.00864 | -0.00062 |
| 9 | learned_weights | 3 | paired | +0.00474 | +0.00038 |
| 9 | stacking | 3 | paired | +0.00979 | +0.00062 |
| 9 | threshold | 3 | paired | +0.00192 | +0.00013 |
| 9 | top_k | 3 | paired | -0.00864 | -0.00062 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00272 | -0.00017 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00083 | -0.00008 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00280 | -0.00019 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01132 | -0.00067 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00280 | -0.00019 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00810 | +0.00046 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.6369 | 0.2293 | – | – | – |
| 2 | – | – | 51.1940 | – | backward_elimination 0.1368, best_party 0.1892, cost_aware 0.1836, diversity_selection 0.1678, dynamic_selection 0.3160, equal_weights 0.2961, exhaustive_selection 0.1588, forward_selection 0.1782, learned_weights 0.3883, stacking 0.2972, threshold 0.2963, top_k 0.1432 | 23851008 | – |
| 3 | – | – | 36.7945 | 0.3697 | – | – | – |
| 4 | – | – | 52.3966 | – | backward_elimination 0.1505, best_party 0.1257, cost_aware 0.1207, diversity_selection 0.1158, dynamic_selection 0.2384, equal_weights 0.2432, exhaustive_selection 0.1269, forward_selection 0.1259, learned_weights 0.2541, stacking 0.3378, threshold 0.3254, top_k 0.1333 | 24735744 | – |
| 5 | – | – | 0.0827 | 0.2046 | – | 5160960 | – |
| 6 | – | – | 0.1038 | 0.3042 | – | 5488640 | – |
| 7 | – | – | 0.0948 | 0.1842 | – | 2838528 | – |
| 8 | – | – | 41.7653 | 0.3557 | – | – | – |
| 9 | – | – | 52.3040 | – | backward_elimination 0.1212, best_party 0.1126, cost_aware 0.1593, diversity_selection 0.1264, dynamic_selection 0.2468, equal_weights 0.2337, exhaustive_selection 0.1118, forward_selection 0.1164, learned_weights 0.2365, stacking 0.2632, threshold 0.2506, top_k 0.1287 | 23592960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
