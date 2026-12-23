# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88363 | 0.99062 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89818 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88180 | 0.99087 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90191 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91172 | 0.99269 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90225 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86297 | 0.98913 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86297 | 0.98913 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89322 | 0.99150 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88080 | 0.99081 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89322 | 0.99150 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89257 | 0.99150 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89944 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88970 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90317 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86786 | 0.98969 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88783 | 0.99113 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88839 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89947 | 0.99194 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90282 | 0.99213 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90995 | 0.99256 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89947 | 0.99194 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86548 | 0.98944 |
| 7 | scania-aps-failure | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86786 | 0.98969 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86297 | 0.98913 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.01391 | -0.00100 |
| 2 | best_party | 5 | paired | -0.03253 | -0.00250 |
| 2 | cost_aware | 5 | paired | -0.01798 | -0.00144 |
| 2 | diversity_selection | 5 | paired | -0.01391 | -0.00100 |
| 2 | dynamic_selection | 5 | paired | -0.03436 | -0.00225 |
| 2 | equal_weights | 5 | paired | -0.01391 | -0.00100 |
| 2 | exhaustive_selection | 5 | paired | -0.01391 | -0.00100 |
| 2 | forward_selection | 5 | paired | -0.01391 | -0.00100 |
| 2 | learned_weights | 5 | paired | -0.01425 | -0.00106 |
| 2 | stacking | 5 | paired | -0.00443 | -0.00044 |
| 2 | threshold | 5 | paired | -0.01391 | -0.00100 |
| 2 | top_k | 5 | paired | -0.01391 | -0.00100 |
| 3 | backward_elimination | 1 | paired | -0.02814 | -0.00181 |
| 3 | best_party | 1 | paired | -0.05487 | -0.00400 |
| 3 | cost_aware | 1 | paired | -0.05487 | -0.00400 |
| 3 | diversity_selection | 1 | paired | -0.02462 | -0.00162 |
| 3 | dynamic_selection | 1 | paired | -0.03703 | -0.00231 |
| 3 | equal_weights | 1 | paired | -0.02814 | -0.00181 |
| 3 | exhaustive_selection | 1 | paired | -0.02814 | -0.00181 |
| 3 | forward_selection | 1 | paired | -0.02462 | -0.00162 |
| 3 | learned_weights | 1 | paired | -0.02527 | -0.00162 |
| 3 | stacking | 1 | paired | -0.01839 | -0.00125 |
| 3 | threshold | 1 | paired | -0.02814 | -0.00181 |
| 3 | top_k | 1 | paired | -0.02814 | -0.00181 |
| 4 | backward_elimination | 8 | paired | -0.00663 | -0.00044 |
| 4 | best_party | 8 | paired | -0.04194 | -0.00294 |
| 4 | cost_aware | 8 | paired | -0.02197 | -0.00150 |
| 4 | diversity_selection | 8 | paired | -0.00784 | -0.00050 |
| 4 | dynamic_selection | 8 | paired | -0.02140 | -0.00138 |
| 4 | equal_weights | 8 | paired | -0.01032 | -0.00069 |
| 4 | exhaustive_selection | 8 | paired | -0.00784 | -0.00050 |
| 4 | forward_selection | 8 | paired | -0.00784 | -0.00050 |
| 4 | learned_weights | 8 | paired | -0.00697 | -0.00050 |
| 4 | stacking | 8 | paired | +0.00016 | -0.00006 |
| 4 | threshold | 8 | paired | -0.01032 | -0.00069 |
| 4 | top_k | 8 | paired | -0.00784 | -0.00050 |
| 6 | – | 5 | paired | -0.05067 | -0.00369 |
| 7 | – | 8 | paired | -0.04194 | -0.00294 |
| 9 | – | 1 | paired | -0.05487 | -0.00400 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01546 | -0.00104 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01746 | -0.00117 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04311 | -0.00315 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04916 | -0.00354 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01663 | -0.00110 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00756 | -0.00058 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01546 | -0.00104 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01663 | -0.00110 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03160 | -0.00231 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01549 | -0.00106 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01746 | -0.00117 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03093 | -0.00198 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01623 | -0.00108 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.1536 | 0.4104 | – | – | – |
| 2 | – | – | 6.9414 | – | backward_elimination 0.4662, best_party 0.0571, cost_aware 0.1468, diversity_selection 0.2963, dynamic_selection 0.3393, equal_weights 0.2929, exhaustive_selection 0.2573, forward_selection 0.2630, learned_weights 0.2649, stacking 0.2611, threshold 0.3680, top_k 0.3600 | 24104960 | – |
| 3 | – | – | 6.6212 | – | backward_elimination 0.3701, best_party 0.0756, cost_aware 0.0793, diversity_selection 0.1468, dynamic_selection 0.3671, equal_weights 0.3669, exhaustive_selection 0.3511, forward_selection 0.1391, learned_weights 0.2481, stacking 0.2474, threshold 0.3594, top_k 0.3462 | 23490560 | – |
| 4 | – | – | 7.2982 | – | backward_elimination 0.2774, best_party 0.0554, cost_aware 0.1002, diversity_selection 0.1697, dynamic_selection 0.3321, equal_weights 0.2585, exhaustive_selection 0.1403, forward_selection 0.3368, learned_weights 0.3510, stacking 0.2315, threshold 0.3193, top_k 0.1411 | 21319680 | – |
| 5 | – | – | 10.2880 | 0.2651 | – | – | – |
| 6 | – | – | 0.0442 | 0.1307 | – | 4177920 | – |
| 7 | – | – | 0.0429 | 0.1088 | – | 2453504 | – |
| 8 | – | – | 7.9035 | 0.2598 | – | – | – |
| 9 | – | – | 0.0348 | 0.1172 | – | 4206592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
