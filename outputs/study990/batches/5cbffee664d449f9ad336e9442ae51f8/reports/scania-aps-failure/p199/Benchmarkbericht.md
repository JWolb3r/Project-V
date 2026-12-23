# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83704 | 0.98813 |
| 4 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83531 | 0.98719 |
| 4 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83531 | 0.98719 |
| 4 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83531 | 0.98719 |
| 4 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.79866 | 0.98625 |
| 4 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83704 | 0.98813 |
| 4 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83704 | 0.98813 |
| 4 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83531 | 0.98719 |
| 4 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83478 | 0.98800 |
| 4 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85959 | 0.98931 |
| 4 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83704 | 0.98813 |
| 4 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83704 | 0.98813 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82083 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78869 | 0.98587 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82083 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83988 | 0.98831 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86483 | 0.98950 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81359 | 0.98700 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 7 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83531 | 0.98719 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83436 | 0.98731 |
| 9 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82733 | 0.98762 |
| 9 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83436 | 0.98731 |
| 9 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83436 | 0.98731 |
| 9 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83436 | 0.98731 |
| 9 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.79922 | 0.98631 |
| 9 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82733 | 0.98762 |
| 9 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82733 | 0.98762 |
| 9 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83436 | 0.98731 |
| 9 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84585 | 0.98856 |
| 9 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86372 | 0.98925 |
| 9 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82733 | 0.98762 |
| 9 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82733 | 0.98762 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 2 | paired | +0.00135 | +0.00038 |
| 4 | best_party | 2 | paired | -0.00038 | -0.00056 |
| 4 | cost_aware | 2 | paired | -0.00038 | -0.00056 |
| 4 | diversity_selection | 2 | paired | -0.00038 | -0.00056 |
| 4 | dynamic_selection | 2 | paired | -0.03703 | -0.00150 |
| 4 | equal_weights | 2 | paired | +0.00135 | +0.00038 |
| 4 | exhaustive_selection | 2 | paired | +0.00135 | +0.00038 |
| 4 | forward_selection | 2 | paired | -0.00038 | -0.00056 |
| 4 | learned_weights | 2 | paired | -0.00091 | +0.00025 |
| 4 | stacking | 2 | paired | +0.02390 | +0.00156 |
| 4 | threshold | 2 | paired | +0.00135 | +0.00038 |
| 4 | top_k | 2 | paired | +0.00135 | +0.00038 |
| 5 | backward_elimination | 3 | paired | -0.01199 | +0.00000 |
| 5 | best_party | 3 | paired | +0.00605 | +0.00044 |
| 5 | cost_aware | 3 | paired | +0.00605 | +0.00044 |
| 5 | diversity_selection | 3 | paired | +0.00605 | +0.00044 |
| 5 | dynamic_selection | 3 | paired | -0.04413 | -0.00150 |
| 5 | equal_weights | 3 | paired | -0.01199 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | +0.00605 | +0.00044 |
| 5 | forward_selection | 3 | paired | +0.00605 | +0.00044 |
| 5 | learned_weights | 3 | paired | +0.00706 | +0.00094 |
| 5 | stacking | 3 | paired | +0.03201 | +0.00213 |
| 5 | threshold | 3 | paired | -0.01923 | -0.00038 |
| 5 | top_k | 3 | paired | +0.00605 | +0.00044 |
| 6 | – | 3 | paired | +0.00605 | +0.00044 |
| 7 | – | 2 | paired | -0.00038 | -0.00056 |
| 8 | – | 1 | paired | +0.00224 | +0.00031 |
| 9 | backward_elimination | 1 | paired | -0.00480 | +0.00062 |
| 9 | best_party | 1 | paired | +0.00224 | +0.00031 |
| 9 | cost_aware | 1 | paired | +0.00224 | +0.00031 |
| 9 | diversity_selection | 1 | paired | +0.00224 | +0.00031 |
| 9 | dynamic_selection | 1 | paired | -0.03291 | -0.00069 |
| 9 | equal_weights | 1 | paired | -0.00480 | +0.00062 |
| 9 | exhaustive_selection | 1 | paired | -0.00480 | +0.00062 |
| 9 | forward_selection | 1 | paired | +0.00224 | +0.00031 |
| 9 | learned_weights | 1 | paired | +0.01372 | +0.00156 |
| 9 | stacking | 1 | paired | +0.03159 | +0.00225 |
| 9 | threshold | 1 | paired | -0.00480 | +0.00062 |
| 9 | top_k | 1 | paired | -0.00480 | +0.00062 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00087 | +0.00048 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02917 | +0.00198 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00515 | +0.00033 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00087 | +0.00048 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00515 | +0.00033 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00756 | +0.00021 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00662 | +0.00092 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03802 | -0.00123 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6217 | 15.2102 | – | – | – |
| 2 | – | – | 1.5137 | 13.3224 | – | – | – |
| 3 | – | – | 1.5839 | 11.4009 | – | – | – |
| 4 | – | – | 2.8168 | – | backward_elimination 16.6140, best_party 4.5448, cost_aware 4.6944, diversity_selection 5.2429, dynamic_selection 17.0319, equal_weights 16.4923, exhaustive_selection 17.1617, forward_selection 5.1470, learned_weights 16.2932, stacking 17.2542, threshold 18.1078, top_k 16.4999 | 23445504 | – |
| 5 | – | – | 2.9445 | – | backward_elimination 13.7609, best_party 6.5553, cost_aware 4.8920, diversity_selection 6.0247, dynamic_selection 17.1063, equal_weights 14.8399, exhaustive_selection 4.7220, forward_selection 5.3482, learned_weights 17.0871, stacking 13.1013, threshold 9.9500, top_k 5.1550 | 23089152 | – |
| 6 | – | – | 0.2538 | 4.8910 | – | 4399104 | – |
| 7 | – | – | 0.2594 | 5.2584 | – | 4345856 | – |
| 8 | – | – | 0.3198 | 5.8707 | – | 4747264 | – |
| 9 | – | – | 2.9577 | – | backward_elimination 15.9082, best_party 5.9079, cost_aware 6.8336, diversity_selection 4.8819, dynamic_selection 15.1843, equal_weights 15.5989, exhaustive_selection 18.2380, forward_selection 5.8911, learned_weights 18.7825, stacking 17.1355, threshold 15.6213, top_k 19.1232 | 24186880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
