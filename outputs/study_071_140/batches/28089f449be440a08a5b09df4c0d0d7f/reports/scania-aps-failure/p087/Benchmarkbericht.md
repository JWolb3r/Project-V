# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84131 | 0.98819 |
| 4 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87594 | 0.99044 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88467 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88467 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86173 | 0.98962 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87088 | 0.99013 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87709 | 0.99044 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88289 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89875 | 0.99162 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87088 | 0.99013 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87594 | 0.99044 |
| 6 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85719 | 0.98925 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86190 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87617 | 0.99050 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87633 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90576 | 0.99225 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87617 | 0.99050 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87127 | 0.99000 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86965 | 0.99000 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87586 | 0.99031 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87586 | 0.99031 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87870 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86173 | 0.98962 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86883 | 0.99000 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87870 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87870 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87709 | 0.99044 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90534 | 0.99213 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86883 | 0.99000 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87656 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87586 | 0.99031 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.04839 | -0.00313 |
| 5 | backward_elimination | 4 | paired | -0.01347 | -0.00081 |
| 5 | best_party | 4 | paired | -0.00474 | -0.00038 |
| 5 | cost_aware | 4 | paired | -0.00474 | -0.00038 |
| 5 | diversity_selection | 4 | paired | -0.00837 | -0.00056 |
| 5 | dynamic_selection | 4 | paired | -0.02767 | -0.00162 |
| 5 | equal_weights | 4 | paired | -0.01853 | -0.00112 |
| 5 | exhaustive_selection | 4 | paired | -0.01232 | -0.00081 |
| 5 | forward_selection | 4 | paired | -0.00837 | -0.00056 |
| 5 | learned_weights | 4 | paired | -0.00652 | -0.00038 |
| 5 | stacking | 4 | paired | +0.00934 | +0.00038 |
| 5 | threshold | 4 | paired | -0.01853 | -0.00112 |
| 5 | top_k | 4 | paired | -0.01347 | -0.00081 |
| 6 | – | 1 | paired | -0.02905 | -0.00175 |
| 7 | backward_elimination | 1 | paired | -0.01498 | -0.00100 |
| 7 | best_party | 1 | paired | -0.01498 | -0.00100 |
| 7 | cost_aware | 1 | paired | -0.01498 | -0.00100 |
| 7 | diversity_selection | 1 | paired | -0.01498 | -0.00100 |
| 7 | dynamic_selection | 1 | paired | -0.02434 | -0.00131 |
| 7 | equal_weights | 1 | paired | -0.01008 | -0.00050 |
| 7 | exhaustive_selection | 1 | paired | -0.01498 | -0.00100 |
| 7 | forward_selection | 1 | paired | -0.01498 | -0.00100 |
| 7 | learned_weights | 1 | paired | -0.00992 | -0.00056 |
| 7 | stacking | 1 | paired | +0.01951 | +0.00125 |
| 7 | threshold | 1 | paired | -0.01008 | -0.00050 |
| 7 | top_k | 1 | paired | -0.01498 | -0.00100 |
| 8 | backward_elimination | 2 | paired | -0.02004 | -0.00131 |
| 8 | best_party | 2 | paired | -0.01383 | -0.00100 |
| 8 | cost_aware | 2 | paired | -0.01383 | -0.00100 |
| 8 | diversity_selection | 2 | paired | -0.01100 | -0.00075 |
| 8 | dynamic_selection | 2 | paired | -0.02796 | -0.00169 |
| 8 | equal_weights | 2 | paired | -0.02086 | -0.00131 |
| 8 | exhaustive_selection | 2 | paired | -0.01100 | -0.00075 |
| 8 | forward_selection | 2 | paired | -0.01100 | -0.00075 |
| 8 | learned_weights | 2 | paired | -0.01261 | -0.00088 |
| 8 | stacking | 2 | paired | +0.01564 | +0.00081 |
| 8 | threshold | 2 | paired | -0.02086 | -0.00131 |
| 8 | top_k | 2 | paired | -0.01314 | -0.00081 |
| 9 | – | 4 | paired | -0.01354 | -0.00094 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01118 | -0.00079 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01145 | -0.00077 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01483 | +0.00081 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01145 | -0.00077 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01118 | -0.00079 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01616 | -0.00104 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03033 | -0.00194 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01386 | -0.00087 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02666 | -0.00154 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01277 | -0.00085 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01649 | -0.00098 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00968 | -0.00060 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01649 | -0.00098 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 24.4558 | 0.0870 | – | – | – |
| 2 | – | – | 23.8569 | 0.0828 | – | – | – |
| 3 | – | – | 0.0232 | 0.0680 | – | – | – |
| 4 | – | – | 20.2859 | 0.0894 | – | – | – |
| 5 | – | – | 42.2695 | – | backward_elimination 0.1935, best_party 0.0422, cost_aware 0.0444, diversity_selection 0.0910, dynamic_selection 0.2367, equal_weights 0.2576, exhaustive_selection 0.0918, forward_selection 0.0875, learned_weights 0.2210, stacking 0.2230, threshold 0.2123, top_k 0.1756 | – | – |
| 6 | – | – | 0.0207 | 0.0560 | – | – | – |
| 7 | – | – | 40.9511 | – | backward_elimination 0.0465, best_party 0.0436, cost_aware 0.0435, diversity_selection 0.0417, dynamic_selection 0.2067, equal_weights 0.2087, exhaustive_selection 0.0565, forward_selection 0.0426, learned_weights 0.2190, stacking 0.2142, threshold 0.2050, top_k 0.0416 | – | – |
| 8 | – | – | 40.3473 | – | backward_elimination 0.1725, best_party 0.0425, cost_aware 0.0433, diversity_selection 0.0832, dynamic_selection 0.2225, equal_weights 0.2244, exhaustive_selection 0.1020, forward_selection 0.0893, learned_weights 0.2211, stacking 0.2174, threshold 0.2118, top_k 0.1338 | – | – |
| 9 | – | – | 0.0191 | 0.0584 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
