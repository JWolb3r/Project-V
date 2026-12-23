# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80763 | 0.98575 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82386 | 0.98731 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82386 | 0.98731 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84561 | 0.98806 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82386 | 0.98731 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 6 | scania-aps-failure | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83338 | 0.98744 |
| 7 | scania-aps-failure | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83391 | 0.98744 |
| 8 | scania-aps-failure | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 8 | scania-aps-failure | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 8 | scania-aps-failure | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 8 | scania-aps-failure | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 8 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82035 | 0.98713 |
| 8 | scania-aps-failure | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82152 | 0.98719 |
| 8 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 8 | scania-aps-failure | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 8 | scania-aps-failure | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83847 | 0.98794 |
| 8 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84963 | 0.98850 |
| 8 | scania-aps-failure | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82152 | 0.98719 |
| 8 | scania-aps-failure | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83066 | 0.98738 |
| 9 | scania-aps-failure | knn | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |
| 9 | scania-aps-failure | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |
| 9 | scania-aps-failure | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |
| 9 | scania-aps-failure | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |
| 9 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78765 | 0.98506 |
| 9 | scania-aps-failure | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81193 | 0.98625 |
| 9 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |
| 9 | scania-aps-failure | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |
| 9 | scania-aps-failure | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83747 | 0.98738 |
| 9 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84319 | 0.98769 |
| 9 | scania-aps-failure | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.81193 | 0.98625 |
| 9 | scania-aps-failure | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82511 | 0.98669 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02450 | -0.00125 |
| 5 | backward_elimination | 4 | paired | -0.00999 | -0.00056 |
| 5 | best_party | 4 | paired | -0.00999 | -0.00056 |
| 5 | cost_aware | 4 | paired | -0.00999 | -0.00056 |
| 5 | diversity_selection | 4 | paired | -0.00999 | -0.00056 |
| 5 | dynamic_selection | 4 | paired | -0.00897 | -0.00006 |
| 5 | equal_weights | 4 | paired | -0.00897 | -0.00006 |
| 5 | exhaustive_selection | 4 | paired | -0.00999 | -0.00056 |
| 5 | forward_selection | 4 | paired | -0.00999 | -0.00056 |
| 5 | learned_weights | 4 | paired | -0.00161 | +0.00000 |
| 5 | stacking | 4 | paired | +0.01279 | +0.00069 |
| 5 | threshold | 4 | paired | -0.00897 | -0.00006 |
| 5 | top_k | 4 | paired | -0.00999 | -0.00056 |
| 6 | – | 4 | paired | +0.00056 | +0.00006 |
| 7 | – | 3 | paired | -0.00178 | -0.00031 |
| 8 | backward_elimination | 3 | paired | -0.00503 | -0.00038 |
| 8 | best_party | 3 | paired | -0.00503 | -0.00038 |
| 8 | cost_aware | 3 | paired | -0.00503 | -0.00038 |
| 8 | diversity_selection | 3 | paired | -0.00503 | -0.00038 |
| 8 | dynamic_selection | 3 | paired | -0.01534 | -0.00062 |
| 8 | equal_weights | 3 | paired | -0.01417 | -0.00056 |
| 8 | exhaustive_selection | 3 | paired | -0.00503 | -0.00038 |
| 8 | forward_selection | 3 | paired | -0.00503 | -0.00038 |
| 8 | learned_weights | 3 | paired | +0.00278 | +0.00019 |
| 8 | stacking | 3 | paired | +0.01394 | +0.00075 |
| 8 | threshold | 3 | paired | -0.01417 | -0.00056 |
| 8 | top_k | 3 | paired | -0.00503 | -0.00038 |
| 9 | backward_elimination | 2 | paired | -0.00702 | -0.00031 |
| 9 | best_party | 2 | paired | -0.00702 | -0.00031 |
| 9 | cost_aware | 2 | paired | -0.00702 | -0.00031 |
| 9 | diversity_selection | 2 | paired | -0.00702 | -0.00031 |
| 9 | dynamic_selection | 2 | paired | -0.04448 | -0.00194 |
| 9 | equal_weights | 2 | paired | -0.02019 | -0.00075 |
| 9 | exhaustive_selection | 2 | paired | -0.00702 | -0.00031 |
| 9 | forward_selection | 2 | paired | -0.00702 | -0.00031 |
| 9 | learned_weights | 2 | paired | +0.00535 | +0.00038 |
| 9 | stacking | 2 | paired | +0.01107 | +0.00069 |
| 9 | threshold | 2 | paired | -0.02019 | -0.00075 |
| 9 | top_k | 2 | paired | -0.00702 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00857 | -0.00050 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00217 | +0.00019 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01444 | -0.00046 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01260 | +0.00071 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01444 | -0.00046 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02293 | -0.00087 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2345 | 5.1803 | – | 4235264 | – |
| 2 | – | – | 0.8569 | 8.7324 | – | – | – |
| 3 | – | – | 0.8285 | 14.4751 | – | – | – |
| 4 | – | – | 1.4164 | 13.5521 | – | – | – |
| 5 | – | – | 2.4386 | – | backward_elimination 8.9171, best_party 9.0361, cost_aware 8.9775, diversity_selection 5.9118, dynamic_selection 17.2648, equal_weights 15.4099, exhaustive_selection 8.5432, forward_selection 8.7168, learned_weights 13.9191, stacking 12.1327, threshold 14.9551, top_k 7.6545 | 23449600 | – |
| 6 | – | – | 0.3540 | 6.1201 | – | 3244032 | – |
| 7 | – | – | 0.2815 | 6.0928 | – | 3715072 | – |
| 8 | – | – | 2.4156 | – | backward_elimination 6.1588, best_party 6.5418, cost_aware 7.1886, diversity_selection 4.9059, dynamic_selection 14.4344, equal_weights 15.3902, exhaustive_selection 7.9802, forward_selection 6.9240, learned_weights 15.9690, stacking 15.3222, threshold 17.1877, top_k 7.2168 | 23732224 | – |
| 9 | – | – | 2.0370 | – | backward_elimination 7.4631, best_party 7.3710, cost_aware 7.5658, diversity_selection 6.5975, dynamic_selection 15.6451, equal_weights 12.5792, exhaustive_selection 8.5809, forward_selection 8.5608, learned_weights 14.3861, stacking 17.0644, threshold 12.9512, top_k 6.2467 | 24293376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
