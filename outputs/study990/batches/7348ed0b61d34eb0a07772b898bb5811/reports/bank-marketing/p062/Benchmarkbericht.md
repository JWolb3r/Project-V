# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 2 | bank-marketing | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 2 | bank-marketing | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 2 | bank-marketing | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 2 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52370 | 0.88665 |
| 2 | bank-marketing | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57540 | 0.89130 |
| 2 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 2 | bank-marketing | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 2 | bank-marketing | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56083 | 0.88975 |
| 2 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61998 | 0.88953 |
| 2 | bank-marketing | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57540 | 0.89130 |
| 2 | bank-marketing | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 4 | bank-marketing | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 5 | bank-marketing | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49310 | 0.88477 |
| 5 | bank-marketing | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52230 | 0.88687 |
| 5 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53398 | 0.88820 |
| 5 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61335 | 0.89063 |
| 5 | bank-marketing | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 5 | bank-marketing | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 6 | bank-marketing | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 6 | bank-marketing | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 6 | bank-marketing | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 6 | bank-marketing | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 6 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51627 | 0.88732 |
| 6 | bank-marketing | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57419 | 0.89196 |
| 6 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 6 | bank-marketing | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 6 | bank-marketing | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55856 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62467 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57419 | 0.89196 |
| 6 | bank-marketing | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59453 | 0.89119 |
| 7 | bank-marketing | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60439 | 0.89152 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 9 | bank-marketing | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60402 | 0.89074 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.00098 | -0.00055 |
| 2 | best_party | 8 | paired | +0.00098 | -0.00055 |
| 2 | cost_aware | 8 | paired | +0.00098 | -0.00055 |
| 2 | diversity_selection | 8 | paired | +0.00098 | -0.00055 |
| 2 | dynamic_selection | 8 | paired | -0.07934 | -0.00464 |
| 2 | equal_weights | 8 | paired | -0.02764 | +0.00000 |
| 2 | exhaustive_selection | 8 | paired | +0.00098 | -0.00055 |
| 2 | forward_selection | 8 | paired | +0.00098 | -0.00055 |
| 2 | learned_weights | 8 | paired | -0.04221 | -0.00155 |
| 2 | stacking | 8 | paired | +0.01694 | -0.00177 |
| 2 | threshold | 8 | paired | -0.02764 | +0.00000 |
| 2 | top_k | 8 | paired | +0.00098 | -0.00055 |
| 4 | – | 3 | paired | -0.01215 | -0.00088 |
| 5 | backward_elimination | 1 | paired | -0.01678 | -0.00332 |
| 5 | best_party | 1 | paired | -0.01678 | -0.00332 |
| 5 | cost_aware | 1 | paired | -0.01678 | -0.00332 |
| 5 | diversity_selection | 1 | paired | -0.01678 | -0.00332 |
| 5 | dynamic_selection | 1 | paired | -0.12807 | -0.01006 |
| 5 | equal_weights | 1 | paired | -0.09887 | -0.00796 |
| 5 | exhaustive_selection | 1 | paired | -0.01678 | -0.00332 |
| 5 | forward_selection | 1 | paired | -0.01678 | -0.00332 |
| 5 | learned_weights | 1 | paired | -0.08719 | -0.00663 |
| 5 | stacking | 1 | paired | -0.00782 | -0.00420 |
| 5 | threshold | 1 | paired | -0.01678 | -0.00332 |
| 5 | top_k | 1 | paired | -0.01678 | -0.00332 |
| 6 | backward_elimination | 3 | paired | -0.01215 | -0.00088 |
| 6 | best_party | 3 | paired | -0.01215 | -0.00088 |
| 6 | cost_aware | 3 | paired | -0.01215 | -0.00088 |
| 6 | diversity_selection | 3 | paired | -0.01215 | -0.00088 |
| 6 | dynamic_selection | 3 | paired | -0.09041 | -0.00476 |
| 6 | equal_weights | 3 | paired | -0.03249 | -0.00011 |
| 6 | exhaustive_selection | 3 | paired | -0.01215 | -0.00088 |
| 6 | forward_selection | 3 | paired | -0.01215 | -0.00088 |
| 6 | learned_weights | 3 | paired | -0.04812 | -0.00188 |
| 6 | stacking | 3 | paired | +0.01799 | -0.00188 |
| 6 | threshold | 3 | paired | -0.03249 | -0.00011 |
| 6 | top_k | 3 | paired | -0.01215 | -0.00088 |
| 7 | – | 1 | paired | -0.01678 | -0.00332 |
| 9 | – | 8 | paired | +0.00098 | -0.00055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00904 | -0.00262 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05917 | -0.00335 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05300 | -0.00269 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02564 | -0.00114 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09927 | -0.00649 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00932 | -0.00159 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3194 | 0.1513 | – | – | – |
| 2 | – | – | 3.2637 | – | backward_elimination 0.1363, best_party 0.1342, cost_aware 0.1281, diversity_selection 0.1297, dynamic_selection 0.2633, equal_weights 0.2610, exhaustive_selection 0.1301, forward_selection 0.1334, learned_weights 0.2622, stacking 0.2821, threshold 0.2740, top_k 0.1302 | 6582272 | – |
| 3 | – | – | 2.5323 | 0.1710 | – | – | – |
| 4 | – | – | 0.1589 | 0.1164 | – | 86016 | – |
| 5 | – | – | 3.6225 | – | backward_elimination 0.1619, best_party 0.1395, cost_aware 0.1405, diversity_selection 0.1436, dynamic_selection 0.2921, equal_weights 0.2521, exhaustive_selection 0.1418, forward_selection 0.1427, learned_weights 0.2597, stacking 0.2556, threshold 0.1458, top_k 0.1408 | 6348800 | – |
| 6 | – | – | 3.7377 | – | backward_elimination 0.1310, best_party 0.1264, cost_aware 0.1228, diversity_selection 0.1202, dynamic_selection 0.2507, equal_weights 0.2651, exhaustive_selection 0.1998, forward_selection 0.1457, learned_weights 0.2511, stacking 0.2507, threshold 0.2781, top_k 0.1277 | 6455296 | – |
| 7 | – | – | 0.1255 | 0.1563 | – | 188416 | – |
| 8 | – | – | 2.3726 | 0.1418 | – | – | – |
| 9 | – | – | 0.1359 | 0.1369 | – | 1822720 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
