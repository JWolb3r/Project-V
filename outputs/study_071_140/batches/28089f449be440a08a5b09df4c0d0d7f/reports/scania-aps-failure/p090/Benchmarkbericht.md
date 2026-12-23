# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84234 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83145 | 0.98806 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84287 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84644 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84723 | 0.98881 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89229 | 0.99138 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84287 | 0.98862 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84644 | 0.98862 |
| 4 | scania-aps-failure | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83237 | 0.98756 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85930 | 0.98938 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85676 | 0.98906 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85676 | 0.98906 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86279 | 0.98969 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84520 | 0.98881 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85610 | 0.98938 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86279 | 0.98969 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86279 | 0.98969 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85642 | 0.98931 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89727 | 0.99169 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85610 | 0.98938 |
| 5 | scania-aps-failure | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86279 | 0.98969 |
| 6 | scania-aps-failure | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85676 | 0.98906 |
| 7 | scania-aps-failure | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83177 | 0.98744 |
| 8 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85917 | 0.98950 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85991 | 0.98944 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85991 | 0.98944 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85917 | 0.98950 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83785 | 0.98844 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85187 | 0.98919 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85917 | 0.98950 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85917 | 0.98950 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85917 | 0.98950 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89355 | 0.99144 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85187 | 0.98919 |
| 9 | scania-aps-failure | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85917 | 0.98950 |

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
| 4 | – | 2 | paired | -0.05733 | -0.00375 |
| 5 | backward_elimination | 8 | paired | -0.03010 | -0.00187 |
| 5 | best_party | 8 | paired | -0.03265 | -0.00219 |
| 5 | cost_aware | 8 | paired | -0.03265 | -0.00219 |
| 5 | diversity_selection | 8 | paired | -0.02662 | -0.00156 |
| 5 | dynamic_selection | 8 | paired | -0.04421 | -0.00244 |
| 5 | equal_weights | 8 | paired | -0.03331 | -0.00187 |
| 5 | exhaustive_selection | 8 | paired | -0.02662 | -0.00156 |
| 5 | forward_selection | 8 | paired | -0.02662 | -0.00156 |
| 5 | learned_weights | 8 | paired | -0.03299 | -0.00194 |
| 5 | stacking | 8 | paired | +0.00786 | +0.00044 |
| 5 | threshold | 8 | paired | -0.03331 | -0.00187 |
| 5 | top_k | 8 | paired | -0.02662 | -0.00156 |
| 6 | – | 8 | paired | -0.03265 | -0.00219 |
| 7 | – | 1 | paired | -0.05447 | -0.00356 |
| 9 | backward_elimination | 2 | paired | -0.03053 | -0.00181 |
| 9 | best_party | 2 | paired | -0.02979 | -0.00188 |
| 9 | cost_aware | 2 | paired | -0.02979 | -0.00188 |
| 9 | diversity_selection | 2 | paired | -0.03053 | -0.00181 |
| 9 | dynamic_selection | 2 | paired | -0.05185 | -0.00288 |
| 9 | equal_weights | 2 | paired | -0.03783 | -0.00213 |
| 9 | exhaustive_selection | 2 | paired | -0.03053 | -0.00181 |
| 9 | forward_selection | 2 | paired | -0.03053 | -0.00181 |
| 9 | learned_weights | 2 | paired | -0.03053 | -0.00181 |
| 9 | stacking | 2 | paired | +0.00386 | +0.00012 |
| 9 | threshold | 2 | paired | -0.03783 | -0.00213 |
| 9 | top_k | 2 | paired | -0.03053 | -0.00181 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00592 | +0.00031 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03418 | -0.00198 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03408 | -0.00215 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03232 | -0.00192 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03817 | -0.00213 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03817 | -0.00213 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04815 | -0.00317 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03408 | -0.00215 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05029 | -0.00275 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03485 | -0.00202 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.7439 | 0.1016 | – | – | – |
| 2 | – | – | 20.3563 | 0.0810 | – | – | – |
| 3 | – | – | 39.9406 | – | backward_elimination 0.1181, best_party 0.0463, cost_aware 0.0481, diversity_selection 0.0471, dynamic_selection 0.2242, equal_weights 0.2158, exhaustive_selection 0.0404, forward_selection 0.0410, learned_weights 0.2037, stacking 0.2105, threshold 0.2051, top_k 0.0414 | – | – |
| 4 | – | – | 0.0236 | 0.0741 | – | – | – |
| 5 | – | – | 40.9162 | – | backward_elimination 0.0904, best_party 0.0510, cost_aware 0.0500, diversity_selection 0.1286, dynamic_selection 0.2087, equal_weights 0.2175, exhaustive_selection 0.1284, forward_selection 0.1291, learned_weights 0.2084, stacking 0.2074, threshold 0.2093, top_k 0.1314 | – | – |
| 6 | – | – | 0.0203 | 0.0670 | – | – | – |
| 7 | – | – | 0.0207 | 0.0648 | – | – | – |
| 8 | – | – | 21.5624 | 0.0877 | – | – | – |
| 9 | – | – | 40.4491 | – | backward_elimination 0.1284, best_party 0.0407, cost_aware 0.0409, diversity_selection 0.1297, dynamic_selection 0.2427, equal_weights 0.2144, exhaustive_selection 0.1434, forward_selection 0.1345, learned_weights 0.2149, stacking 0.2089, threshold 0.2090, top_k 0.1296 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
