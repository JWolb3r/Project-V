# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31604 | 0.53890 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33445 | 0.53548 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34580 | 0.53641 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32230 | 0.55040 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36278 | 0.53675 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34934 | 0.53655 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33123 | 0.54094 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34600 | 0.53536 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35721 | 0.54025 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32282 | 0.55392 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35249 | 0.53729 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37120 | 0.54163 |
| 6 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |
| 7 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34551 | 0.53875 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31908 | 0.53934 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33368 | 0.53564 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34339 | 0.53579 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31602 | 0.55141 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33368 | 0.53564 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36127 | 0.53441 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00008 | +0.00217 |
| 3 | – | 2 | paired | -0.00506 | -0.00431 |
| 4 | backward_elimination | 2 | paired | -0.00506 | -0.00431 |
| 4 | best_party | 2 | paired | -0.00506 | -0.00431 |
| 4 | cost_aware | 2 | paired | -0.00506 | -0.00431 |
| 4 | diversity_selection | 2 | paired | -0.00506 | -0.00431 |
| 4 | dynamic_selection | 2 | paired | -0.05180 | -0.00215 |
| 4 | equal_weights | 2 | paired | -0.03339 | -0.00558 |
| 4 | exhaustive_selection | 2 | paired | -0.00506 | -0.00431 |
| 4 | forward_selection | 2 | paired | -0.00506 | -0.00431 |
| 4 | learned_weights | 2 | paired | -0.02204 | -0.00465 |
| 4 | stacking | 2 | paired | -0.04555 | +0.00935 |
| 4 | threshold | 2 | paired | -0.00506 | -0.00431 |
| 4 | top_k | 2 | paired | -0.00506 | -0.00431 |
| 5 | backward_elimination | 8 | paired | +0.00008 | +0.00217 |
| 5 | best_party | 8 | paired | +0.00008 | +0.00217 |
| 5 | cost_aware | 8 | paired | +0.00008 | +0.00217 |
| 5 | diversity_selection | 8 | paired | -0.02178 | -0.00291 |
| 5 | dynamic_selection | 8 | paired | -0.03989 | +0.00148 |
| 5 | equal_weights | 8 | paired | -0.02512 | -0.00410 |
| 5 | exhaustive_selection | 8 | paired | +0.00008 | +0.00217 |
| 5 | forward_selection | 8 | paired | +0.00008 | +0.00217 |
| 5 | learned_weights | 8 | paired | -0.01390 | +0.00079 |
| 5 | stacking | 8 | paired | -0.04830 | +0.01446 |
| 5 | threshold | 8 | paired | -0.01863 | -0.00217 |
| 5 | top_k | 8 | paired | +0.00008 | +0.00217 |
| 6 | – | 7 | paired | -0.00617 | -0.00049 |
| 9 | backward_elimination | 7 | paired | -0.00617 | -0.00049 |
| 9 | best_party | 7 | paired | -0.00617 | -0.00049 |
| 9 | cost_aware | 7 | paired | -0.00617 | -0.00049 |
| 9 | diversity_selection | 7 | paired | -0.02194 | +0.00384 |
| 9 | dynamic_selection | 7 | paired | -0.04836 | +0.00443 |
| 9 | equal_weights | 7 | paired | -0.03376 | +0.00074 |
| 9 | exhaustive_selection | 7 | paired | -0.00617 | -0.00049 |
| 9 | forward_selection | 7 | paired | -0.00617 | -0.00049 |
| 9 | learned_weights | 7 | paired | -0.02405 | +0.00089 |
| 9 | stacking | 7 | paired | -0.05143 | +0.01650 |
| 9 | threshold | 7 | paired | -0.03376 | +0.00074 |
| 9 | top_k | 7 | paired | -0.00617 | -0.00049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04842 | +0.01344 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04668 | +0.00125 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01626 | -0.00113 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01915 | -0.00191 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02000 | -0.00099 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03076 | -0.00298 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00372 | -0.00088 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2807 | 21.7834 | – | 25903104 | – |
| 2 | – | – | 3.3018 | 59.9183 | – | – | – |
| 3 | – | – | 0.2617 | 21.5739 | – | 25726976 | – |
| 4 | – | – | 1.9351 | – | backward_elimination 26.8581, best_party 29.4070, cost_aware 28.1095, diversity_selection 24.4192, dynamic_selection 74.3824, equal_weights 76.1294, exhaustive_selection 19.2589, forward_selection 19.3510, learned_weights 76.7117, stacking 81.3108, threshold 26.5654, top_k 29.3975 | 101658624 | – |
| 5 | – | – | 1.9667 | – | backward_elimination 30.4496, best_party 24.5816, cost_aware 29.5117, diversity_selection 46.2693, dynamic_selection 80.8853, equal_weights 77.3555, exhaustive_selection 26.9205, forward_selection 27.2446, learned_weights 79.7840, stacking 78.8981, threshold 49.9809, top_k 24.7197 | 96325632 | – |
| 6 | – | – | 0.2798 | 21.3864 | – | 27013120 | – |
| 7 | – | – | 3.1668 | 58.2474 | – | – | – |
| 8 | – | – | 2.7230 | 56.0696 | – | – | – |
| 9 | – | – | 1.8625 | – | backward_elimination 27.0573, best_party 26.4345, cost_aware 23.5544, diversity_selection 46.7366, dynamic_selection 78.7413, equal_weights 71.6023, exhaustive_selection 27.6417, forward_selection 27.4438, learned_weights 78.7903, stacking 82.0708, threshold 75.2864, top_k 24.7319 | 99176448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
