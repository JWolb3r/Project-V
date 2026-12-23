# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84008 | 0.98800 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81487 | 0.98700 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81613 | 0.98700 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83125 | 0.98750 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84416 | 0.98806 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81613 | 0.98700 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84704 | 0.98838 |
| 6 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 6 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 6 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 6 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 6 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82028 | 0.98725 |
| 6 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82207 | 0.98731 |
| 6 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 6 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 6 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83858 | 0.98806 |
| 6 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84858 | 0.98844 |
| 6 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82207 | 0.98731 |
| 6 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82509 | 0.98687 |
| 7 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79364 | 0.98494 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84026 | 0.98769 |
| 9 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81877 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82110 | 0.98681 |
| 9 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |
| 9 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83504 | 0.98756 |
| 9 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.85035 | 0.98838 |
| 9 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82110 | 0.98681 |
| 9 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82398 | 0.98675 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 2 | paired | +0.00438 | +0.00025 |
| 5 | backward_elimination | 3 | paired | +0.01422 | +0.00100 |
| 5 | best_party | 3 | paired | +0.01422 | +0.00100 |
| 5 | cost_aware | 3 | paired | +0.01422 | +0.00100 |
| 5 | diversity_selection | 3 | paired | +0.01422 | +0.00100 |
| 5 | dynamic_selection | 3 | paired | -0.01795 | -0.00038 |
| 5 | equal_weights | 3 | paired | -0.01669 | -0.00038 |
| 5 | exhaustive_selection | 3 | paired | +0.01422 | +0.00100 |
| 5 | forward_selection | 3 | paired | +0.01422 | +0.00100 |
| 5 | learned_weights | 3 | paired | -0.00157 | +0.00013 |
| 5 | stacking | 3 | paired | +0.01134 | +0.00069 |
| 5 | threshold | 3 | paired | -0.01669 | -0.00038 |
| 5 | top_k | 3 | paired | +0.01422 | +0.00100 |
| 6 | backward_elimination | 2 | paired | -0.01061 | -0.00088 |
| 6 | best_party | 2 | paired | -0.01061 | -0.00088 |
| 6 | cost_aware | 2 | paired | -0.01061 | -0.00088 |
| 6 | diversity_selection | 2 | paired | -0.01061 | -0.00088 |
| 6 | dynamic_selection | 2 | paired | -0.01541 | -0.00050 |
| 6 | equal_weights | 2 | paired | -0.01362 | -0.00044 |
| 6 | exhaustive_selection | 2 | paired | -0.01061 | -0.00088 |
| 6 | forward_selection | 2 | paired | -0.01061 | -0.00088 |
| 6 | learned_weights | 2 | paired | +0.00289 | +0.00031 |
| 6 | stacking | 2 | paired | +0.01288 | +0.00069 |
| 6 | threshold | 2 | paired | -0.01362 | -0.00044 |
| 6 | top_k | 2 | paired | -0.01061 | -0.00088 |
| 7 | – | 3 | paired | -0.03918 | -0.00244 |
| 8 | – | 1 | paired | +0.00813 | +0.00069 |
| 9 | backward_elimination | 1 | paired | -0.00814 | -0.00025 |
| 9 | best_party | 1 | paired | -0.00814 | -0.00025 |
| 9 | cost_aware | 1 | paired | -0.00814 | -0.00025 |
| 9 | diversity_selection | 1 | paired | -0.00814 | -0.00025 |
| 9 | dynamic_selection | 1 | paired | -0.01336 | -0.00025 |
| 9 | equal_weights | 1 | paired | -0.01103 | -0.00019 |
| 9 | exhaustive_selection | 1 | paired | -0.00814 | -0.00025 |
| 9 | forward_selection | 1 | paired | -0.00814 | -0.00025 |
| 9 | learned_weights | 1 | paired | +0.00291 | +0.00056 |
| 9 | stacking | 1 | paired | +0.01822 | +0.00138 |
| 9 | threshold | 1 | paired | -0.01103 | -0.00019 |
| 9 | top_k | 1 | paired | -0.00814 | -0.00025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00141 | +0.00033 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01415 | +0.00092 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01557 | -0.00038 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01378 | -0.00033 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00889 | -0.00050 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01378 | -0.00033 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9522 | 13.4236 | – | – | – |
| 2 | – | – | 0.9319 | 11.0037 | – | – | – |
| 3 | – | – | 1.1503 | 11.5451 | – | – | – |
| 4 | – | – | 0.3065 | 6.3220 | – | 3710976 | – |
| 5 | – | – | 2.3132 | – | backward_elimination 7.0243, best_party 6.1058, cost_aware 6.4739, diversity_selection 6.0359, dynamic_selection 12.1491, equal_weights 12.1727, exhaustive_selection 7.2404, forward_selection 9.7022, learned_weights 16.3329, stacking 14.5316, threshold 13.7137, top_k 7.2232 | 23822336 | – |
| 6 | – | – | 2.7099 | – | backward_elimination 6.0141, best_party 6.6590, cost_aware 7.4487, diversity_selection 7.4238, dynamic_selection 14.5868, equal_weights 13.7406, exhaustive_selection 4.9982, forward_selection 7.3305, learned_weights 14.8502, stacking 12.7282, threshold 14.0066, top_k 8.1039 | 23814144 | – |
| 7 | – | – | 0.3185 | 9.0234 | – | 2752512 | – |
| 8 | – | – | 0.2760 | 5.6151 | – | 5070848 | – |
| 9 | – | – | 2.1123 | – | backward_elimination 6.6908, best_party 9.5825, cost_aware 8.2859, diversity_selection 7.1834, dynamic_selection 14.5734, equal_weights 16.0596, exhaustive_selection 8.5701, forward_selection 6.9619, learned_weights 14.1637, stacking 12.2526, threshold 14.7981, top_k 8.3375 | 23826432 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
