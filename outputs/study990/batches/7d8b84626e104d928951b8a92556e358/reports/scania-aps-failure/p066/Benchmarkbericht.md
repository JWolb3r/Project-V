# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88520 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88055 | 0.99075 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88520 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88590 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89665 | 0.99156 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88520 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88396 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88396 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88396 | 0.99087 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87818 | 0.99062 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88783 | 0.99113 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89665 | 0.99162 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88299 | 0.99081 |
| 6 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87426 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88749 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87454 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88749 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89003 | 0.99131 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88749 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89099 | 0.99138 |
| 8 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88335 | 0.99081 |
| 9 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.00248 | -0.00025 |
| 2 | best_party | 9 | paired | -0.00248 | -0.00025 |
| 2 | cost_aware | 9 | paired | -0.00248 | -0.00025 |
| 2 | diversity_selection | 9 | paired | -0.00353 | -0.00025 |
| 2 | dynamic_selection | 9 | paired | -0.00818 | -0.00050 |
| 2 | equal_weights | 9 | paired | -0.00353 | -0.00025 |
| 2 | exhaustive_selection | 9 | paired | -0.00248 | -0.00025 |
| 2 | forward_selection | 9 | paired | -0.00248 | -0.00025 |
| 2 | learned_weights | 9 | paired | -0.00283 | -0.00025 |
| 2 | stacking | 9 | paired | +0.00791 | +0.00031 |
| 2 | threshold | 9 | paired | -0.00353 | -0.00025 |
| 2 | top_k | 9 | paired | -0.00248 | -0.00025 |
| 3 | – | 4 | paired | -0.00228 | -0.00013 |
| 5 | backward_elimination | 4 | paired | -0.00326 | -0.00019 |
| 5 | best_party | 4 | paired | -0.00228 | -0.00013 |
| 5 | cost_aware | 4 | paired | -0.00228 | -0.00013 |
| 5 | diversity_selection | 4 | paired | -0.00326 | -0.00019 |
| 5 | dynamic_selection | 4 | paired | -0.00807 | -0.00038 |
| 5 | equal_weights | 4 | paired | -0.00326 | -0.00019 |
| 5 | exhaustive_selection | 4 | paired | -0.00326 | -0.00019 |
| 5 | forward_selection | 4 | paired | -0.00326 | -0.00019 |
| 5 | learned_weights | 4 | paired | +0.00158 | +0.00013 |
| 5 | stacking | 4 | paired | +0.01041 | +0.00062 |
| 5 | threshold | 4 | paired | -0.00326 | -0.00019 |
| 5 | top_k | 4 | paired | -0.00326 | -0.00019 |
| 6 | – | 1 | paired | -0.01515 | -0.00106 |
| 7 | backward_elimination | 1 | paired | +0.00158 | +0.00013 |
| 7 | best_party | 1 | paired | +0.00158 | +0.00013 |
| 7 | cost_aware | 1 | paired | +0.00158 | +0.00013 |
| 7 | diversity_selection | 1 | paired | -0.00192 | -0.00012 |
| 7 | dynamic_selection | 1 | paired | -0.01487 | -0.00087 |
| 7 | equal_weights | 1 | paired | -0.00192 | -0.00012 |
| 7 | exhaustive_selection | 1 | paired | +0.00158 | +0.00013 |
| 7 | forward_selection | 1 | paired | +0.00158 | +0.00013 |
| 7 | learned_weights | 1 | paired | +0.00062 | +0.00006 |
| 7 | stacking | 1 | paired | +0.00849 | +0.00050 |
| 7 | threshold | 1 | paired | -0.00192 | -0.00012 |
| 7 | top_k | 1 | paired | +0.00158 | +0.00013 |
| 8 | – | 9 | paired | -0.00539 | -0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00290 | -0.00019 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00290 | -0.00019 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00106 | -0.00008 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00893 | +0.00048 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00760 | -0.00054 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00021 | -0.00002 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00290 | -0.00019 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00106 | -0.00008 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01037 | -0.00058 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.7160 | 0.2729 | – | – | – |
| 2 | – | – | 50.7763 | – | backward_elimination 0.1571, best_party 0.1621, cost_aware 0.1525, diversity_selection 0.4028, dynamic_selection 0.3464, equal_weights 0.3394, exhaustive_selection 0.1782, forward_selection 0.1655, learned_weights 0.3487, stacking 0.4081, threshold 0.3550, top_k 0.2277 | 25247744 | – |
| 3 | – | – | 0.0906 | 0.2160 | – | 4853760 | – |
| 4 | – | – | 37.0767 | 0.2530 | – | – | – |
| 5 | – | – | 50.3130 | – | backward_elimination 0.3293, best_party 0.1703, cost_aware 0.1648, diversity_selection 0.3737, dynamic_selection 0.3283, equal_weights 0.3166, exhaustive_selection 0.2942, forward_selection 0.2820, learned_weights 0.2892, stacking 0.2908, threshold 0.2729, top_k 0.3058 | 24010752 | – |
| 6 | – | – | 0.1003 | 0.1811 | – | 4739072 | – |
| 7 | – | – | 53.0953 | – | backward_elimination 0.1450, best_party 0.1401, cost_aware 0.1413, diversity_selection 0.3186, dynamic_selection 0.3316, equal_weights 0.3285, exhaustive_selection 0.1616, forward_selection 0.1499, learned_weights 0.2830, stacking 0.3293, threshold 0.3344, top_k 0.1730 | 23629824 | – |
| 8 | – | – | 0.1380 | 0.2780 | – | 4636672 | – |
| 9 | – | – | 43.7551 | 0.3095 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
