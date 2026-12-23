# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82083 | 0.98738 |
| 3 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 3 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 3 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 3 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78869 | 0.98587 |
| 3 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82083 | 0.98738 |
| 3 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 3 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 3 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83988 | 0.98831 |
| 3 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86483 | 0.98950 |
| 3 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81359 | 0.98700 |
| 3 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 4 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83436 | 0.98731 |
| 5 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82733 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83436 | 0.98731 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83436 | 0.98731 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83436 | 0.98731 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79922 | 0.98631 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82733 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82733 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83436 | 0.98731 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84585 | 0.98856 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86372 | 0.98925 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82733 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82733 | 0.98762 |
| 7 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83704 | 0.98813 |
| 7 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83531 | 0.98719 |
| 7 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83531 | 0.98719 |
| 7 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83531 | 0.98719 |
| 7 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79866 | 0.98625 |
| 7 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83704 | 0.98813 |
| 7 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83704 | 0.98813 |
| 7 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83531 | 0.98719 |
| 7 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83478 | 0.98800 |
| 7 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85959 | 0.98931 |
| 7 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83704 | 0.98813 |
| 7 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83704 | 0.98813 |
| 8 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83531 | 0.98719 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 5 | paired | -0.01199 | +0.00000 |
| 3 | best_party | 5 | paired | +0.00605 | +0.00044 |
| 3 | cost_aware | 5 | paired | +0.00605 | +0.00044 |
| 3 | diversity_selection | 5 | paired | +0.00605 | +0.00044 |
| 3 | dynamic_selection | 5 | paired | -0.04413 | -0.00150 |
| 3 | equal_weights | 5 | paired | -0.01199 | +0.00000 |
| 3 | exhaustive_selection | 5 | paired | +0.00605 | +0.00044 |
| 3 | forward_selection | 5 | paired | +0.00605 | +0.00044 |
| 3 | learned_weights | 5 | paired | +0.00706 | +0.00094 |
| 3 | stacking | 5 | paired | +0.03201 | +0.00213 |
| 3 | threshold | 5 | paired | -0.01923 | -0.00038 |
| 3 | top_k | 5 | paired | +0.00605 | +0.00044 |
| 4 | – | 1 | paired | +0.00224 | +0.00031 |
| 6 | backward_elimination | 1 | paired | -0.00480 | +0.00062 |
| 6 | best_party | 1 | paired | +0.00224 | +0.00031 |
| 6 | cost_aware | 1 | paired | +0.00224 | +0.00031 |
| 6 | diversity_selection | 1 | paired | +0.00224 | +0.00031 |
| 6 | dynamic_selection | 1 | paired | -0.03291 | -0.00069 |
| 6 | equal_weights | 1 | paired | -0.00480 | +0.00062 |
| 6 | exhaustive_selection | 1 | paired | -0.00480 | +0.00062 |
| 6 | forward_selection | 1 | paired | +0.00224 | +0.00031 |
| 6 | learned_weights | 1 | paired | +0.01372 | +0.00156 |
| 6 | stacking | 1 | paired | +0.03159 | +0.00225 |
| 6 | threshold | 1 | paired | -0.00480 | +0.00062 |
| 6 | top_k | 1 | paired | -0.00480 | +0.00062 |
| 7 | backward_elimination | 2 | paired | +0.00135 | +0.00038 |
| 7 | best_party | 2 | paired | -0.00038 | -0.00056 |
| 7 | cost_aware | 2 | paired | -0.00038 | -0.00056 |
| 7 | diversity_selection | 2 | paired | -0.00038 | -0.00056 |
| 7 | dynamic_selection | 2 | paired | -0.03703 | -0.00150 |
| 7 | equal_weights | 2 | paired | +0.00135 | +0.00038 |
| 7 | exhaustive_selection | 2 | paired | +0.00135 | +0.00038 |
| 7 | forward_selection | 2 | paired | -0.00038 | -0.00056 |
| 7 | learned_weights | 2 | paired | -0.00091 | +0.00025 |
| 7 | stacking | 2 | paired | +0.02390 | +0.00156 |
| 7 | threshold | 2 | paired | +0.00135 | +0.00038 |
| 7 | top_k | 2 | paired | +0.00135 | +0.00038 |
| 8 | – | 5 | paired | +0.00605 | +0.00044 |
| 9 | – | 2 | paired | -0.00038 | -0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00756 | +0.00021 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03802 | -0.00123 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00662 | +0.00092 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00515 | +0.00033 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02917 | +0.00198 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00087 | +0.00048 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00264 | +0.00006 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00515 | +0.00033 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00087 | +0.00048 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1651 | 12.4602 | – | – | – |
| 2 | – | – | 1.5013 | 15.4913 | – | – | – |
| 3 | – | – | 2.2153 | – | backward_elimination 18.5267, best_party 5.2885, cost_aware 5.8296, diversity_selection 4.6610, dynamic_selection 16.2467, equal_weights 16.4642, exhaustive_selection 6.2085, forward_selection 5.3194, learned_weights 15.2360, stacking 16.4632, threshold 12.1974, top_k 5.9162 | 23216128 | – |
| 4 | – | – | 0.4873 | 7.1548 | – | 4337664 | – |
| 5 | – | – | 1.2512 | 12.1882 | – | – | – |
| 6 | – | – | 2.9070 | – | backward_elimination 17.0343, best_party 5.4931, cost_aware 6.8331, diversity_selection 6.1727, dynamic_selection 15.0777, equal_weights 17.6795, exhaustive_selection 15.8269, forward_selection 4.1444, learned_weights 17.5419, stacking 17.5360, threshold 14.6061, top_k 17.0285 | 24756224 | – |
| 7 | – | – | 3.0032 | – | backward_elimination 13.7064, best_party 6.0961, cost_aware 6.0452, diversity_selection 6.4101, dynamic_selection 17.7680, equal_weights 16.5634, exhaustive_selection 19.3040, forward_selection 4.7326, learned_weights 17.8884, stacking 18.9487, threshold 17.2803, top_k 19.7729 | 23625728 | – |
| 8 | – | – | 0.2492 | 5.2894 | – | 3756032 | – |
| 9 | – | – | 0.3566 | 6.6303 | – | 4841472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
