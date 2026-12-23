# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83395 | 0.98750 |
| 5 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84268 | 0.98806 |
| 5 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84268 | 0.98806 |
| 5 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84268 | 0.98806 |
| 5 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81331 | 0.98669 |
| 5 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83395 | 0.98750 |
| 5 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83395 | 0.98750 |
| 5 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84268 | 0.98806 |
| 5 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83504 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84777 | 0.98794 |
| 5 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83395 | 0.98750 |
| 5 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83395 | 0.98750 |
| 6 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83520 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80258 | 0.98638 |
| 6 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83520 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83467 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85824 | 0.98875 |
| 6 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83520 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83121 | 0.98738 |
| 7 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84232 | 0.98819 |
| 7 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82950 | 0.98706 |
| 7 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82950 | 0.98706 |
| 7 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82950 | 0.98706 |
| 7 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82325 | 0.98738 |
| 7 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84232 | 0.98819 |
| 7 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84232 | 0.98819 |
| 7 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82950 | 0.98706 |
| 7 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84665 | 0.98844 |
| 7 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85138 | 0.98869 |
| 7 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84232 | 0.98819 |
| 7 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84232 | 0.98819 |
| 8 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81193 | 0.98625 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84268 | 0.98806 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00161 | +0.00000 |
| 5 | backward_elimination | 1 | paired | +0.00182 | +0.00050 |
| 5 | best_party | 1 | paired | +0.01055 | +0.00106 |
| 5 | cost_aware | 1 | paired | +0.01055 | +0.00106 |
| 5 | diversity_selection | 1 | paired | +0.01055 | +0.00106 |
| 5 | dynamic_selection | 1 | paired | -0.01882 | -0.00031 |
| 5 | equal_weights | 1 | paired | +0.00182 | +0.00050 |
| 5 | exhaustive_selection | 1 | paired | +0.00182 | +0.00050 |
| 5 | forward_selection | 1 | paired | +0.01055 | +0.00106 |
| 5 | learned_weights | 1 | paired | +0.00291 | +0.00056 |
| 5 | stacking | 1 | paired | +0.01564 | +0.00094 |
| 5 | threshold | 1 | paired | +0.00182 | +0.00050 |
| 5 | top_k | 1 | paired | +0.00182 | +0.00050 |
| 6 | backward_elimination | 4 | paired | +0.00238 | +0.00044 |
| 6 | best_party | 4 | paired | -0.00161 | +0.00000 |
| 6 | cost_aware | 4 | paired | -0.00161 | +0.00000 |
| 6 | diversity_selection | 4 | paired | -0.00161 | +0.00000 |
| 6 | dynamic_selection | 4 | paired | -0.03024 | -0.00100 |
| 6 | equal_weights | 4 | paired | +0.00238 | +0.00044 |
| 6 | exhaustive_selection | 4 | paired | -0.00161 | +0.00000 |
| 6 | forward_selection | 4 | paired | -0.00161 | +0.00000 |
| 6 | learned_weights | 4 | paired | +0.00184 | +0.00044 |
| 6 | stacking | 4 | paired | +0.02542 | +0.00138 |
| 6 | threshold | 4 | paired | +0.00238 | +0.00044 |
| 6 | top_k | 4 | paired | -0.00161 | +0.00000 |
| 7 | backward_elimination | 3 | paired | +0.00663 | +0.00044 |
| 7 | best_party | 3 | paired | -0.00620 | -0.00069 |
| 7 | cost_aware | 3 | paired | -0.00620 | -0.00069 |
| 7 | diversity_selection | 3 | paired | -0.00620 | -0.00069 |
| 7 | dynamic_selection | 3 | paired | -0.01245 | -0.00038 |
| 7 | equal_weights | 3 | paired | +0.00663 | +0.00044 |
| 7 | exhaustive_selection | 3 | paired | +0.00663 | +0.00044 |
| 7 | forward_selection | 3 | paired | -0.00620 | -0.00069 |
| 7 | learned_weights | 3 | paired | +0.01095 | +0.00069 |
| 7 | stacking | 3 | paired | +0.01569 | +0.00094 |
| 7 | threshold | 3 | paired | +0.00663 | +0.00044 |
| 7 | top_k | 3 | paired | +0.00663 | +0.00044 |
| 8 | – | 3 | paired | -0.02376 | -0.00150 |
| 9 | – | 1 | paired | +0.01055 | +0.00106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01892 | +0.00108 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00228 | +0.00031 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00494 | -0.00015 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00361 | +0.00046 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02050 | -0.00056 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00361 | +0.00046 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00361 | +0.00046 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00524 | +0.00056 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00228 | +0.00031 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8231 | 8.2782 | – | – | – |
| 2 | – | – | 0.2500 | 6.3052 | – | 4231168 | – |
| 3 | – | – | 1.1287 | 12.7304 | – | – | – |
| 4 | – | – | 1.4208 | 13.4291 | – | – | – |
| 5 | – | – | 1.9233 | – | backward_elimination 20.8726, best_party 5.1921, cost_aware 4.7303, diversity_selection 4.9133, dynamic_selection 16.5247, equal_weights 18.6277, exhaustive_selection 15.6456, forward_selection 4.5901, learned_weights 16.8995, stacking 18.3325, threshold 16.7828, top_k 17.4230 | 23470080 | – |
| 6 | – | – | 2.4380 | – | backward_elimination 16.3513, best_party 5.6600, cost_aware 5.3963, diversity_selection 4.8790, dynamic_selection 15.5277, equal_weights 17.9777, exhaustive_selection 6.0621, forward_selection 5.9938, learned_weights 16.0412, stacking 17.4666, threshold 16.2289, top_k 4.8378 | 23756800 | – |
| 7 | – | – | 2.4541 | – | backward_elimination 15.1499, best_party 5.5168, cost_aware 5.1139, diversity_selection 4.9478, dynamic_selection 16.3631, equal_weights 15.7224, exhaustive_selection 16.4565, forward_selection 5.9367, learned_weights 16.1003, stacking 15.4707, threshold 15.9456, top_k 13.8532 | 23056384 | – |
| 8 | – | – | 0.2586 | 5.2161 | – | 3497984 | – |
| 9 | – | – | 0.2762 | 5.7864 | – | 4968448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
