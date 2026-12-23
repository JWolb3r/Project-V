# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88520 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88055 | 0.99075 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88520 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88625 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88590 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89665 | 0.99156 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88520 | 0.99100 |
| 3 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88625 | 0.99100 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88396 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88396 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87818 | 0.99062 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88783 | 0.99113 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89665 | 0.99162 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88299 | 0.99081 |
| 5 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88335 | 0.99081 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88749 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87454 | 0.99038 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88749 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89099 | 0.99138 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89003 | 0.99131 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88749 | 0.99113 |
| 7 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89099 | 0.99138 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88396 | 0.99087 |
| 9 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88873 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 9 | paired | -0.00248 | -0.00025 |
| 3 | best_party | 9 | paired | -0.00248 | -0.00025 |
| 3 | cost_aware | 9 | paired | -0.00248 | -0.00025 |
| 3 | diversity_selection | 9 | paired | -0.00353 | -0.00025 |
| 3 | dynamic_selection | 9 | paired | -0.00818 | -0.00050 |
| 3 | equal_weights | 9 | paired | -0.00353 | -0.00025 |
| 3 | exhaustive_selection | 9 | paired | -0.00248 | -0.00025 |
| 3 | forward_selection | 9 | paired | -0.00248 | -0.00025 |
| 3 | learned_weights | 9 | paired | -0.00283 | -0.00025 |
| 3 | stacking | 9 | paired | +0.00791 | +0.00031 |
| 3 | threshold | 9 | paired | -0.00353 | -0.00025 |
| 3 | top_k | 9 | paired | -0.00248 | -0.00025 |
| 4 | backward_elimination | 2 | paired | -0.00326 | -0.00019 |
| 4 | best_party | 2 | paired | -0.00228 | -0.00013 |
| 4 | cost_aware | 2 | paired | -0.00228 | -0.00013 |
| 4 | diversity_selection | 2 | paired | -0.00326 | -0.00019 |
| 4 | dynamic_selection | 2 | paired | -0.00807 | -0.00038 |
| 4 | equal_weights | 2 | paired | -0.00326 | -0.00019 |
| 4 | exhaustive_selection | 2 | paired | -0.00326 | -0.00019 |
| 4 | forward_selection | 2 | paired | -0.00326 | -0.00019 |
| 4 | learned_weights | 2 | paired | +0.00158 | +0.00013 |
| 4 | stacking | 2 | paired | +0.01041 | +0.00062 |
| 4 | threshold | 2 | paired | -0.00326 | -0.00019 |
| 4 | top_k | 2 | paired | -0.00326 | -0.00019 |
| 5 | – | 1 | paired | -0.01515 | -0.00106 |
| 6 | – | 9 | paired | -0.00539 | -0.00044 |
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
| 8 | – | 2 | paired | -0.00228 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00893 | +0.00048 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00106 | -0.00008 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00106 | -0.00008 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00760 | -0.00054 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00290 | -0.00019 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01037 | -0.00058 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00021 | -0.00002 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00139 | -0.00010 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00290 | -0.00019 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00290 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.5048 | 0.2728 | – | – | – |
| 2 | – | – | 37.4718 | 0.2806 | – | – | – |
| 3 | – | – | 50.3843 | – | backward_elimination 0.2578, best_party 0.1729, cost_aware 0.2412, diversity_selection 0.3641, dynamic_selection 0.3325, equal_weights 0.3380, exhaustive_selection 0.1712, forward_selection 0.1980, learned_weights 0.3852, stacking 0.3378, threshold 0.3294, top_k 0.2337 | 24690688 | – |
| 4 | – | – | 49.8839 | – | backward_elimination 0.3031, best_party 0.1679, cost_aware 0.1696, diversity_selection 0.4209, dynamic_selection 0.3199, equal_weights 0.4012, exhaustive_selection 0.2959, forward_selection 0.3242, learned_weights 0.3703, stacking 0.3586, threshold 0.3745, top_k 0.4092 | 23236608 | – |
| 5 | – | – | 0.0727 | 0.1893 | – | 3465216 | – |
| 6 | – | – | 0.0715 | 0.1825 | – | 4870144 | – |
| 7 | – | – | 51.8352 | – | backward_elimination 0.1944, best_party 0.1897, cost_aware 0.1895, diversity_selection 0.3822, dynamic_selection 0.3651, equal_weights 0.3288, exhaustive_selection 0.1582, forward_selection 0.1603, learned_weights 0.3604, stacking 0.3431, threshold 0.3342, top_k 0.1599 | 24100864 | – |
| 8 | – | – | 0.0706 | 0.1648 | – | 3858432 | – |
| 9 | – | – | 43.4486 | 0.5002 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
