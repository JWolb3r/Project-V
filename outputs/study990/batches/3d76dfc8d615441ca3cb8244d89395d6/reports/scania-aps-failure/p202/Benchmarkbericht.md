# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84634 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79555 | 0.98606 |
| 4 | scania-aps-failure | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83583 | 0.98794 |
| 4 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84634 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83811 | 0.98813 |
| 4 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87084 | 0.98975 |
| 4 | scania-aps-failure | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83195 | 0.98787 |
| 4 | scania-aps-failure | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85447 | 0.98862 |
| 5 | scania-aps-failure | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84138 | 0.98825 |
| 5 | scania-aps-failure | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81766 | 0.98662 |
| 5 | scania-aps-failure | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81766 | 0.98662 |
| 5 | scania-aps-failure | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83795 | 0.98794 |
| 5 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79952 | 0.98619 |
| 5 | scania-aps-failure | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83185 | 0.98762 |
| 5 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83795 | 0.98794 |
| 5 | scania-aps-failure | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83795 | 0.98794 |
| 5 | scania-aps-failure | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83917 | 0.98813 |
| 5 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87121 | 0.98962 |
| 5 | scania-aps-failure | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83185 | 0.98762 |
| 5 | scania-aps-failure | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84138 | 0.98825 |
| 6 | scania-aps-failure | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83248 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85362 | 0.98887 |
| 6 | scania-aps-failure | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83789 | 0.98787 |
| 6 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80992 | 0.98681 |
| 6 | scania-aps-failure | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83248 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83248 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85362 | 0.98887 |
| 6 | scania-aps-failure | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84525 | 0.98850 |
| 6 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88227 | 0.99038 |
| 6 | scania-aps-failure | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83248 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83248 | 0.98781 |
| 7 | scania-aps-failure | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79699 | 0.98494 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81509 | 0.98613 |
| 9 | scania-aps-failure | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81686 | 0.98687 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 2 | paired | +0.01065 | +0.00081 |
| 4 | best_party | 2 | paired | +0.01877 | +0.00087 |
| 4 | cost_aware | 2 | paired | +0.01877 | +0.00087 |
| 4 | diversity_selection | 2 | paired | +0.01877 | +0.00087 |
| 4 | dynamic_selection | 2 | paired | -0.04014 | -0.00169 |
| 4 | equal_weights | 2 | paired | +0.00013 | +0.00019 |
| 4 | exhaustive_selection | 2 | paired | +0.01065 | +0.00081 |
| 4 | forward_selection | 2 | paired | +0.01877 | +0.00087 |
| 4 | learned_weights | 2 | paired | +0.00242 | +0.00038 |
| 4 | stacking | 2 | paired | +0.03515 | +0.00200 |
| 4 | threshold | 2 | paired | -0.00375 | +0.00012 |
| 4 | top_k | 2 | paired | +0.01877 | +0.00087 |
| 5 | backward_elimination | 1 | paired | +0.00925 | +0.00125 |
| 5 | best_party | 1 | paired | -0.01446 | -0.00038 |
| 5 | cost_aware | 1 | paired | -0.01446 | -0.00038 |
| 5 | diversity_selection | 1 | paired | +0.00582 | +0.00094 |
| 5 | dynamic_selection | 1 | paired | -0.03261 | -0.00081 |
| 5 | equal_weights | 1 | paired | -0.00028 | +0.00062 |
| 5 | exhaustive_selection | 1 | paired | +0.00582 | +0.00094 |
| 5 | forward_selection | 1 | paired | +0.00582 | +0.00094 |
| 5 | learned_weights | 1 | paired | +0.00704 | +0.00113 |
| 5 | stacking | 1 | paired | +0.03908 | +0.00262 |
| 5 | threshold | 1 | paired | -0.00028 | +0.00062 |
| 5 | top_k | 1 | paired | +0.00925 | +0.00125 |
| 6 | backward_elimination | 3 | paired | -0.00034 | +0.00044 |
| 6 | best_party | 3 | paired | +0.00688 | +0.00025 |
| 6 | cost_aware | 3 | paired | +0.02079 | +0.00150 |
| 6 | diversity_selection | 3 | paired | +0.00507 | +0.00050 |
| 6 | dynamic_selection | 3 | paired | -0.02290 | -0.00056 |
| 6 | equal_weights | 3 | paired | -0.00034 | +0.00044 |
| 6 | exhaustive_selection | 3 | paired | -0.00034 | +0.00044 |
| 6 | forward_selection | 3 | paired | +0.02079 | +0.00150 |
| 6 | learned_weights | 3 | paired | +0.01243 | +0.00113 |
| 6 | stacking | 3 | paired | +0.04945 | +0.00300 |
| 6 | threshold | 3 | paired | -0.00034 | +0.00044 |
| 6 | top_k | 3 | paired | -0.00034 | +0.00044 |
| 7 | – | 2 | paired | -0.03871 | -0.00281 |
| 8 | – | 1 | paired | -0.01704 | -0.00087 |
| 9 | – | 3 | paired | -0.01596 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00146 | +0.00040 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01513 | +0.00110 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00730 | +0.00088 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00538 | +0.00073 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00989 | +0.00077 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03189 | -0.00102 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00016 | +0.00042 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00373 | +0.00025 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02390 | -0.00140 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00652 | +0.00083 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00923 | +0.00085 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00837 | +0.00067 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04123 | +0.00254 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8178 | 17.8328 | – | – | – |
| 2 | – | – | 2.2482 | 19.6822 | – | – | – |
| 3 | – | – | 1.5110 | 17.0860 | – | – | – |
| 4 | – | – | 3.0383 | – | backward_elimination 16.0722, best_party 5.8249, cost_aware 5.9306, diversity_selection 5.6773, dynamic_selection 34.7598, equal_weights 30.4401, exhaustive_selection 20.7208, forward_selection 5.0616, learned_weights 26.9527, stacking 29.1212, threshold 25.2259, top_k 4.9538 | 23146496 | – |
| 5 | – | – | 3.5176 | – | backward_elimination 15.4713, best_party 5.2547, cost_aware 6.8854, diversity_selection 17.5418, dynamic_selection 25.2331, equal_weights 26.9255, exhaustive_selection 17.4367, forward_selection 19.6790, learned_weights 26.1190, stacking 25.6778, threshold 28.1729, top_k 15.8483 | 23367680 | – |
| 6 | – | – | 3.8839 | – | backward_elimination 27.5577, best_party 5.6582, cost_aware 13.6611, diversity_selection 15.5172, dynamic_selection 22.0726, equal_weights 27.4695, exhaustive_selection 29.4209, forward_selection 18.8390, learned_weights 27.5605, stacking 30.2496, threshold 32.6262, top_k 26.6165 | 23105536 | – |
| 7 | – | – | 0.2278 | 4.6537 | – | 3575808 | – |
| 8 | – | – | 0.2203 | 4.1587 | – | 3244032 | – |
| 9 | – | – | 0.1585 | 5.7614 | – | 3604480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
