# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87617 | 0.99050 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88227 | 0.99081 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88129 | 0.99075 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89262 | 0.99138 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88227 | 0.99081 |
| 1 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |
| 2 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 3 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87794 | 0.99056 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88817 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89099 | 0.99138 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89604 | 0.99162 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88817 | 0.99113 |
| 6 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87761 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87633 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88396 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90003 | 0.99187 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88555 | 0.99100 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88536 | 0.99087 |
| 8 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88583 | 0.99106 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00358 | -0.00019 |
| 1 | best_party | 2 | paired | -0.00358 | -0.00019 |
| 1 | cost_aware | 2 | paired | -0.00358 | -0.00019 |
| 1 | diversity_selection | 2 | paired | -0.00358 | -0.00019 |
| 1 | dynamic_selection | 2 | paired | -0.01324 | -0.00075 |
| 1 | equal_weights | 2 | paired | -0.00714 | -0.00044 |
| 1 | exhaustive_selection | 2 | paired | -0.00358 | -0.00019 |
| 1 | forward_selection | 2 | paired | -0.00358 | -0.00019 |
| 1 | learned_weights | 2 | paired | -0.00812 | -0.00050 |
| 1 | stacking | 2 | paired | +0.00321 | +0.00013 |
| 1 | threshold | 2 | paired | -0.00714 | -0.00044 |
| 1 | top_k | 2 | paired | -0.00358 | -0.00019 |
| 3 | – | 4 | paired | +0.00445 | +0.00031 |
| 5 | – | 8 | paired | -0.00337 | -0.00038 |
| 6 | backward_elimination | 4 | paired | -0.00864 | -0.00062 |
| 6 | best_party | 4 | paired | -0.00864 | -0.00062 |
| 6 | cost_aware | 4 | paired | -0.00864 | -0.00062 |
| 6 | diversity_selection | 4 | paired | -0.00864 | -0.00062 |
| 6 | dynamic_selection | 4 | paired | -0.00831 | -0.00044 |
| 6 | equal_weights | 4 | paired | +0.00192 | +0.00013 |
| 6 | exhaustive_selection | 4 | paired | -0.00864 | -0.00062 |
| 6 | forward_selection | 4 | paired | -0.00864 | -0.00062 |
| 6 | learned_weights | 4 | paired | +0.00474 | +0.00038 |
| 6 | stacking | 4 | paired | +0.00979 | +0.00062 |
| 6 | threshold | 4 | paired | +0.00192 | +0.00013 |
| 6 | top_k | 4 | paired | -0.00864 | -0.00062 |
| 7 | backward_elimination | 8 | paired | -0.00337 | -0.00038 |
| 7 | best_party | 8 | paired | -0.00337 | -0.00038 |
| 7 | cost_aware | 8 | paired | -0.00337 | -0.00038 |
| 7 | diversity_selection | 8 | paired | -0.00337 | -0.00038 |
| 7 | dynamic_selection | 8 | paired | -0.01241 | -0.00081 |
| 7 | equal_weights | 8 | paired | -0.00318 | -0.00025 |
| 7 | exhaustive_selection | 8 | paired | -0.00337 | -0.00038 |
| 7 | forward_selection | 8 | paired | -0.00337 | -0.00038 |
| 7 | learned_weights | 8 | paired | -0.00477 | -0.00038 |
| 7 | stacking | 8 | paired | +0.01130 | +0.00062 |
| 7 | threshold | 8 | paired | -0.00318 | -0.00025 |
| 7 | top_k | 8 | paired | -0.00337 | -0.00038 |
| 9 | – | 2 | paired | -0.00358 | -0.00019 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00083 | -0.00008 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00272 | -0.00017 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00280 | -0.00019 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00520 | -0.00040 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00810 | +0.00046 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01132 | -0.00067 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00280 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 52.2751 | – | backward_elimination 0.1434, best_party 0.1625, cost_aware 0.1627, diversity_selection 0.1753, dynamic_selection 0.3720, equal_weights 0.3355, exhaustive_selection 0.1640, forward_selection 0.1572, learned_weights 0.3424, stacking 0.4399, threshold 0.3571, top_k 0.2908 | 25808896 | – |
| 2 | – | – | 38.7606 | 0.2635 | – | – | – |
| 3 | – | – | 0.0678 | 0.1693 | – | 4997120 | – |
| 4 | – | – | 37.2442 | 0.2926 | – | – | – |
| 5 | – | – | 0.0896 | 0.1803 | – | 4263936 | – |
| 6 | – | – | 50.0866 | – | backward_elimination 0.1829, best_party 0.1732, cost_aware 0.1646, diversity_selection 0.1898, dynamic_selection 0.3213, equal_weights 0.3059, exhaustive_selection 0.1488, forward_selection 0.1984, learned_weights 0.2790, stacking 0.3024, threshold 0.3102, top_k 0.1468 | 23236608 | – |
| 7 | – | – | 50.4771 | – | backward_elimination 0.1476, best_party 0.1467, cost_aware 0.1483, diversity_selection 0.1921, dynamic_selection 0.2921, equal_weights 0.2939, exhaustive_selection 0.1683, forward_selection 0.1893, learned_weights 0.3504, stacking 0.2847, threshold 0.3031, top_k 0.1792 | 24248320 | – |
| 8 | – | – | 44.3271 | 0.2489 | – | – | – |
| 9 | – | – | 0.0711 | 0.1844 | – | 4640768 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
