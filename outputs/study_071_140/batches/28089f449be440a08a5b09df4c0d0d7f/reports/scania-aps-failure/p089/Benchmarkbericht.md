# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84234 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83145 | 0.98806 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84287 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84723 | 0.98881 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89229 | 0.99138 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84287 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84644 | 0.98862 |
| 4 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85676 | 0.98906 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85917 | 0.98950 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85991 | 0.98944 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85991 | 0.98944 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85917 | 0.98950 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83785 | 0.98844 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85187 | 0.98919 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85917 | 0.98950 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85917 | 0.98950 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85917 | 0.98950 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89355 | 0.99144 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85187 | 0.98919 |
| 5 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85917 | 0.98950 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85930 | 0.98938 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85676 | 0.98906 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85676 | 0.98906 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86279 | 0.98969 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84520 | 0.98881 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85610 | 0.98938 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86279 | 0.98969 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86279 | 0.98969 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85642 | 0.98931 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89727 | 0.99169 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85610 | 0.98938 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86279 | 0.98969 |
| 7 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83177 | 0.98744 |
| 8 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83237 | 0.98756 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.04391 | -0.00238 |
| 3 | best_party | 1 | paired | -0.03981 | -0.00238 |
| 3 | cost_aware | 1 | paired | -0.03981 | -0.00238 |
| 3 | diversity_selection | 1 | paired | -0.03981 | -0.00238 |
| 3 | dynamic_selection | 1 | paired | -0.05480 | -0.00294 |
| 3 | equal_weights | 1 | paired | -0.04338 | -0.00238 |
| 3 | exhaustive_selection | 1 | paired | -0.03981 | -0.00238 |
| 3 | forward_selection | 1 | paired | -0.03981 | -0.00238 |
| 3 | learned_weights | 1 | paired | -0.03901 | -0.00219 |
| 3 | stacking | 1 | paired | +0.00605 | +0.00038 |
| 3 | threshold | 1 | paired | -0.04338 | -0.00238 |
| 3 | top_k | 1 | paired | -0.03981 | -0.00238 |
| 4 | – | 8 | paired | -0.03265 | -0.00219 |
| 5 | backward_elimination | 2 | paired | -0.03053 | -0.00181 |
| 5 | best_party | 2 | paired | -0.02979 | -0.00188 |
| 5 | cost_aware | 2 | paired | -0.02979 | -0.00188 |
| 5 | diversity_selection | 2 | paired | -0.03053 | -0.00181 |
| 5 | dynamic_selection | 2 | paired | -0.05185 | -0.00288 |
| 5 | equal_weights | 2 | paired | -0.03783 | -0.00213 |
| 5 | exhaustive_selection | 2 | paired | -0.03053 | -0.00181 |
| 5 | forward_selection | 2 | paired | -0.03053 | -0.00181 |
| 5 | learned_weights | 2 | paired | -0.03053 | -0.00181 |
| 5 | stacking | 2 | paired | +0.00386 | +0.00012 |
| 5 | threshold | 2 | paired | -0.03783 | -0.00213 |
| 5 | top_k | 2 | paired | -0.03053 | -0.00181 |
| 6 | backward_elimination | 8 | paired | -0.03010 | -0.00187 |
| 6 | best_party | 8 | paired | -0.03265 | -0.00219 |
| 6 | cost_aware | 8 | paired | -0.03265 | -0.00219 |
| 6 | diversity_selection | 8 | paired | -0.02662 | -0.00156 |
| 6 | dynamic_selection | 8 | paired | -0.04421 | -0.00244 |
| 6 | equal_weights | 8 | paired | -0.03331 | -0.00187 |
| 6 | exhaustive_selection | 8 | paired | -0.02662 | -0.00156 |
| 6 | forward_selection | 8 | paired | -0.02662 | -0.00156 |
| 6 | learned_weights | 8 | paired | -0.03299 | -0.00194 |
| 6 | stacking | 8 | paired | +0.00786 | +0.00044 |
| 6 | threshold | 8 | paired | -0.03331 | -0.00187 |
| 6 | top_k | 8 | paired | -0.02662 | -0.00156 |
| 7 | – | 1 | paired | -0.05447 | -0.00356 |
| 9 | – | 2 | paired | -0.05733 | -0.00375 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03408 | -0.00215 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03418 | -0.00198 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03817 | -0.00213 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04815 | -0.00317 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03408 | -0.00215 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05029 | -0.00275 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03485 | -0.00202 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03817 | -0.00213 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00592 | +0.00031 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.6507 | 0.1213 | – | – | – |
| 2 | – | – | 20.3542 | 0.0787 | – | – | – |
| 3 | – | – | 39.8705 | – | backward_elimination 0.1127, best_party 0.0499, cost_aware 0.0511, diversity_selection 0.0476, dynamic_selection 0.2343, equal_weights 0.2158, exhaustive_selection 0.0433, forward_selection 0.0416, learned_weights 0.2072, stacking 0.2049, threshold 0.2027, top_k 0.0399 | – | – |
| 4 | – | – | 0.0216 | 0.0705 | – | – | – |
| 5 | – | – | 40.4157 | – | backward_elimination 0.1286, best_party 0.0390, cost_aware 0.0406, diversity_selection 0.1270, dynamic_selection 0.2121, equal_weights 0.2147, exhaustive_selection 0.1286, forward_selection 0.1437, learned_weights 0.2096, stacking 0.2091, threshold 0.2107, top_k 0.1285 | – | – |
| 6 | – | – | 40.8794 | – | backward_elimination 0.0968, best_party 0.0523, cost_aware 0.0521, diversity_selection 0.1308, dynamic_selection 0.2105, equal_weights 0.2363, exhaustive_selection 0.1381, forward_selection 0.1349, learned_weights 0.2172, stacking 0.2162, threshold 0.2079, top_k 0.1284 | – | – |
| 7 | – | – | 0.0206 | 0.0645 | – | – | – |
| 8 | – | – | 21.5308 | 0.0870 | – | – | – |
| 9 | – | – | 0.0253 | 0.0717 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
