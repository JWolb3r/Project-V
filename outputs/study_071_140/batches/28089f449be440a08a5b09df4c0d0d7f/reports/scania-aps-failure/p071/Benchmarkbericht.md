# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88721 | 0.99106 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87732 | 0.99050 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88325 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88907 | 0.99125 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90095 | 0.99194 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88325 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89041 | 0.99125 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89041 | 0.99125 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87251 | 0.99025 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88227 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87808 | 0.99050 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90003 | 0.99187 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88227 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88104 | 0.99069 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86584 | 0.98956 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86584 | 0.98956 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87331 | 0.99025 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88191 | 0.99081 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89759 | 0.99175 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88165 | 0.99075 |
| 7 | scania-aps-failure | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86584 | 0.98956 |
| 8 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89041 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.00249 | -0.00025 |
| 4 | backward_elimination | 2 | paired | -0.01098 | -0.00094 |
| 4 | best_party | 2 | paired | -0.01098 | -0.00094 |
| 4 | cost_aware | 2 | paired | -0.01098 | -0.00094 |
| 4 | diversity_selection | 2 | paired | -0.01098 | -0.00094 |
| 4 | dynamic_selection | 2 | paired | -0.01237 | -0.00081 |
| 4 | equal_weights | 2 | paired | -0.00644 | -0.00044 |
| 4 | exhaustive_selection | 2 | paired | -0.01098 | -0.00094 |
| 4 | forward_selection | 2 | paired | -0.01098 | -0.00094 |
| 4 | learned_weights | 2 | paired | -0.00062 | -0.00006 |
| 4 | stacking | 2 | paired | +0.01125 | +0.00062 |
| 4 | threshold | 2 | paired | -0.00644 | -0.00044 |
| 4 | top_k | 2 | paired | -0.01098 | -0.00094 |
| 5 | backward_elimination | 1 | paired | -0.00521 | -0.00031 |
| 5 | best_party | 1 | paired | +0.00416 | +0.00025 |
| 5 | cost_aware | 1 | paired | +0.00416 | +0.00025 |
| 5 | diversity_selection | 1 | paired | -0.00521 | -0.00031 |
| 5 | dynamic_selection | 1 | paired | -0.01373 | -0.00075 |
| 5 | equal_weights | 1 | paired | -0.00398 | -0.00019 |
| 5 | exhaustive_selection | 1 | paired | -0.00521 | -0.00031 |
| 5 | forward_selection | 1 | paired | -0.00521 | -0.00031 |
| 5 | learned_weights | 1 | paired | -0.00817 | -0.00050 |
| 5 | stacking | 1 | paired | +0.01379 | +0.00087 |
| 5 | threshold | 1 | paired | -0.00398 | -0.00019 |
| 5 | top_k | 1 | paired | -0.00521 | -0.00031 |
| 6 | backward_elimination | 8 | paired | -0.00776 | -0.00050 |
| 6 | best_party | 8 | paired | -0.02357 | -0.00169 |
| 6 | cost_aware | 8 | paired | -0.02357 | -0.00169 |
| 6 | diversity_selection | 8 | paired | -0.00776 | -0.00050 |
| 6 | dynamic_selection | 8 | paired | -0.01610 | -0.00100 |
| 6 | equal_weights | 8 | paired | -0.00776 | -0.00050 |
| 6 | exhaustive_selection | 8 | paired | -0.00776 | -0.00050 |
| 6 | forward_selection | 8 | paired | -0.00776 | -0.00050 |
| 6 | learned_weights | 8 | paired | -0.00750 | -0.00044 |
| 6 | stacking | 8 | paired | +0.00818 | +0.00050 |
| 6 | threshold | 8 | paired | -0.00776 | -0.00050 |
| 6 | top_k | 8 | paired | -0.00776 | -0.00050 |
| 7 | – | 8 | paired | -0.02357 | -0.00169 |
| 9 | – | 1 | paired | +0.00416 | +0.00025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01013 | -0.00079 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00730 | -0.00056 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01013 | -0.00079 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01107 | +0.00067 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00606 | -0.00038 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00606 | -0.00038 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01407 | -0.00085 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00543 | -0.00033 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.1699 | 0.0796 | – | – | – |
| 2 | – | – | 20.3566 | 0.0810 | – | – | – |
| 3 | – | – | 0.0177 | 0.0536 | – | – | – |
| 4 | – | – | 35.0476 | – | backward_elimination 0.0476, best_party 0.0484, cost_aware 0.0463, diversity_selection 0.0485, dynamic_selection 0.1407, equal_weights 0.1375, exhaustive_selection 0.0467, forward_selection 0.0460, learned_weights 0.1360, stacking 0.1355, threshold 0.1359, top_k 0.0455 | – | – |
| 5 | – | – | 32.3299 | – | backward_elimination 0.0893, best_party 0.0458, cost_aware 0.0439, diversity_selection 0.0901, dynamic_selection 0.1393, equal_weights 0.1355, exhaustive_selection 0.0895, forward_selection 0.0888, learned_weights 0.1312, stacking 0.1320, threshold 0.1335, top_k 0.0890 | – | – |
| 6 | – | – | 31.2838 | – | backward_elimination 0.1333, best_party 0.0464, cost_aware 0.0446, diversity_selection 0.1320, dynamic_selection 0.1370, equal_weights 0.1353, exhaustive_selection 0.1329, forward_selection 0.1336, learned_weights 0.1341, stacking 0.1326, threshold 0.1342, top_k 0.1337 | – | – |
| 7 | – | – | 0.0180 | 0.0561 | – | – | – |
| 8 | – | – | 19.9064 | 0.0791 | – | – | – |
| 9 | – | – | 0.0181 | 0.0539 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
