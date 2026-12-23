# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86584 | 0.98956 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88104 | 0.99069 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.99125 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.99125 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88104 | 0.99069 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87251 | 0.99025 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88227 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88104 | 0.99069 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88104 | 0.99069 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87808 | 0.99050 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90003 | 0.99187 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88227 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88104 | 0.99069 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87732 | 0.99050 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88325 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88907 | 0.99125 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90095 | 0.99194 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88325 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87872 | 0.99038 |
| 6 | scania-aps-failure | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88721 | 0.99106 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86584 | 0.98956 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86584 | 0.98956 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87331 | 0.99025 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88191 | 0.99081 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89759 | 0.99175 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88165 | 0.99075 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 7 | paired | -0.02357 | -0.00169 |
| 4 | backward_elimination | 1 | paired | -0.00521 | -0.00031 |
| 4 | best_party | 1 | paired | +0.00416 | +0.00025 |
| 4 | cost_aware | 1 | paired | +0.00416 | +0.00025 |
| 4 | diversity_selection | 1 | paired | -0.00521 | -0.00031 |
| 4 | dynamic_selection | 1 | paired | -0.01373 | -0.00075 |
| 4 | equal_weights | 1 | paired | -0.00398 | -0.00019 |
| 4 | exhaustive_selection | 1 | paired | -0.00521 | -0.00031 |
| 4 | forward_selection | 1 | paired | -0.00521 | -0.00031 |
| 4 | learned_weights | 1 | paired | -0.00817 | -0.00050 |
| 4 | stacking | 1 | paired | +0.01379 | +0.00087 |
| 4 | threshold | 1 | paired | -0.00398 | -0.00019 |
| 4 | top_k | 1 | paired | -0.00521 | -0.00031 |
| 5 | backward_elimination | 2 | paired | -0.01098 | -0.00094 |
| 5 | best_party | 2 | paired | -0.01098 | -0.00094 |
| 5 | cost_aware | 2 | paired | -0.01098 | -0.00094 |
| 5 | diversity_selection | 2 | paired | -0.01098 | -0.00094 |
| 5 | dynamic_selection | 2 | paired | -0.01237 | -0.00081 |
| 5 | equal_weights | 2 | paired | -0.00644 | -0.00044 |
| 5 | exhaustive_selection | 2 | paired | -0.01098 | -0.00094 |
| 5 | forward_selection | 2 | paired | -0.01098 | -0.00094 |
| 5 | learned_weights | 2 | paired | -0.00062 | -0.00006 |
| 5 | stacking | 2 | paired | +0.01125 | +0.00062 |
| 5 | threshold | 2 | paired | -0.00644 | -0.00044 |
| 5 | top_k | 2 | paired | -0.01098 | -0.00094 |
| 6 | – | 2 | paired | -0.00249 | -0.00025 |
| 8 | – | 1 | paired | +0.00416 | +0.00025 |
| 9 | backward_elimination | 7 | paired | -0.00776 | -0.00050 |
| 9 | best_party | 7 | paired | -0.02357 | -0.00169 |
| 9 | cost_aware | 7 | paired | -0.02357 | -0.00169 |
| 9 | diversity_selection | 7 | paired | -0.00776 | -0.00050 |
| 9 | dynamic_selection | 7 | paired | -0.01610 | -0.00100 |
| 9 | equal_weights | 7 | paired | -0.00776 | -0.00050 |
| 9 | exhaustive_selection | 7 | paired | -0.00776 | -0.00050 |
| 9 | forward_selection | 7 | paired | -0.00776 | -0.00050 |
| 9 | learned_weights | 7 | paired | -0.00750 | -0.00044 |
| 9 | stacking | 7 | paired | +0.00818 | +0.00050 |
| 9 | threshold | 7 | paired | -0.00776 | -0.00050 |
| 9 | top_k | 7 | paired | -0.00776 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01107 | +0.00067 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00543 | -0.00033 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00798 | -0.00058 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00606 | -0.00038 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01407 | -0.00085 |
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00730 | -0.00056 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01013 | -0.00079 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01013 | -0.00079 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00606 | -0.00038 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.1779 | 0.0793 | – | – | – |
| 2 | – | – | 20.3523 | 0.0813 | – | – | – |
| 3 | – | – | 0.0184 | 0.0556 | – | – | – |
| 4 | – | – | 32.2938 | – | backward_elimination 0.0909, best_party 0.0446, cost_aware 0.0468, diversity_selection 0.0908, dynamic_selection 0.1351, equal_weights 0.1392, exhaustive_selection 0.0895, forward_selection 0.0886, learned_weights 0.1311, stacking 0.1328, threshold 0.1329, top_k 0.0891 | – | – |
| 5 | – | – | 35.0177 | – | backward_elimination 0.0458, best_party 0.0454, cost_aware 0.0452, diversity_selection 0.0461, dynamic_selection 0.1357, equal_weights 0.1343, exhaustive_selection 0.0459, forward_selection 0.0462, learned_weights 0.1352, stacking 0.1334, threshold 0.1339, top_k 0.0452 | – | – |
| 6 | – | – | 0.0181 | 0.0537 | – | – | – |
| 7 | – | – | 19.9288 | 0.0803 | – | – | – |
| 8 | – | – | 0.0186 | 0.0544 | – | – | – |
| 9 | – | – | 31.3113 | – | backward_elimination 0.1499, best_party 0.0471, cost_aware 0.0455, diversity_selection 0.1334, dynamic_selection 0.1340, equal_weights 0.1348, exhaustive_selection 0.1358, forward_selection 0.1508, learned_weights 0.1346, stacking 0.1327, threshold 0.1332, top_k 0.1335 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
