# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 2 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 2 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 2 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 2 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53890 | 0.88787 |
| 2 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57804 | 0.89141 |
| 2 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 2 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 2 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59995 | 0.89196 |
| 2 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62543 | 0.89384 |
| 2 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57804 | 0.89141 |
| 2 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 3 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50204 | 0.88555 |
| 5 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56744 | 0.89174 |
| 5 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62316 | 0.89362 |
| 5 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63121 | 0.89307 |
| 5 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 5 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62486 | 0.89340 |
| 6 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 7 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61111 | 0.89307 |
| 8 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48031 | 0.88389 |
| 9 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51321 | 0.88632 |
| 9 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61126 | 0.89406 |
| 9 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63861 | 0.89340 |
| 9 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |
| 9 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62143 | 0.89384 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00807 | +0.00177 |
| 2 | best_party | 6 | paired | +0.00807 | +0.00177 |
| 2 | cost_aware | 6 | paired | +0.00807 | +0.00177 |
| 2 | diversity_selection | 6 | paired | +0.00807 | +0.00177 |
| 2 | dynamic_selection | 6 | paired | -0.06415 | -0.00343 |
| 2 | equal_weights | 6 | paired | -0.02500 | +0.00011 |
| 2 | exhaustive_selection | 6 | paired | +0.00807 | +0.00177 |
| 2 | forward_selection | 6 | paired | +0.00807 | +0.00177 |
| 2 | learned_weights | 6 | paired | -0.00309 | +0.00066 |
| 2 | stacking | 6 | paired | +0.02239 | +0.00254 |
| 2 | threshold | 6 | paired | -0.02500 | +0.00011 |
| 2 | top_k | 6 | paired | +0.00807 | +0.00177 |
| 4 | – | 1 | paired | +0.00369 | -0.00144 |
| 5 | backward_elimination | 1 | paired | +0.00369 | -0.00144 |
| 5 | best_party | 1 | paired | +0.00369 | -0.00144 |
| 5 | cost_aware | 1 | paired | +0.00369 | -0.00144 |
| 5 | diversity_selection | 1 | paired | +0.00369 | -0.00144 |
| 5 | dynamic_selection | 1 | paired | -0.11913 | -0.00929 |
| 5 | equal_weights | 1 | paired | -0.05373 | -0.00310 |
| 5 | exhaustive_selection | 1 | paired | +0.00369 | -0.00144 |
| 5 | forward_selection | 1 | paired | +0.00369 | -0.00144 |
| 5 | learned_weights | 1 | paired | +0.00199 | -0.00122 |
| 5 | stacking | 1 | paired | +0.01004 | -0.00177 |
| 5 | threshold | 1 | paired | +0.00369 | -0.00144 |
| 5 | top_k | 1 | paired | +0.00369 | -0.00144 |
| 7 | – | 6 | paired | +0.00807 | +0.00177 |
| 8 | – | 3 | paired | +0.01475 | +0.00177 |
| 9 | backward_elimination | 3 | paired | +0.01475 | +0.00177 |
| 9 | best_party | 3 | paired | +0.01475 | +0.00177 |
| 9 | cost_aware | 3 | paired | +0.01475 | +0.00177 |
| 9 | diversity_selection | 3 | paired | +0.01475 | +0.00177 |
| 9 | dynamic_selection | 3 | paired | -0.12637 | -0.00818 |
| 9 | equal_weights | 3 | paired | -0.09347 | -0.00575 |
| 9 | exhaustive_selection | 3 | paired | +0.01475 | +0.00177 |
| 9 | forward_selection | 3 | paired | +0.01475 | +0.00177 |
| 9 | learned_weights | 3 | paired | +0.00458 | +0.00199 |
| 9 | stacking | 3 | paired | +0.03193 | +0.00133 |
| 9 | threshold | 3 | paired | +0.01475 | +0.00177 |
| 9 | top_k | 3 | paired | +0.01475 | +0.00177 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.10321 | -0.00697 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00116 | +0.00048 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05740 | -0.00291 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02145 | +0.00070 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | +0.00015 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00884 | +0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3354 | 0.1712 | – | – | – |
| 2 | – | – | 3.0489 | – | backward_elimination 0.1167, best_party 0.1290, cost_aware 0.0986, diversity_selection 0.1333, dynamic_selection 0.2523, equal_weights 0.2368, exhaustive_selection 0.1050, forward_selection 0.1121, learned_weights 0.2397, stacking 0.2554, threshold 0.2414, top_k 0.1059 | 5824512 | – |
| 3 | – | – | 2.5077 | 0.1632 | – | – | – |
| 4 | – | – | 0.0946 | 0.1331 | – | 1052672 | – |
| 5 | – | – | 3.2057 | – | backward_elimination 0.1261, best_party 0.1210, cost_aware 0.1248, diversity_selection 0.1124, dynamic_selection 0.2270, equal_weights 0.2108, exhaustive_selection 0.0971, forward_selection 0.1071, learned_weights 0.2201, stacking 0.2278, threshold 0.1026, top_k 0.0976 | 6373376 | – |
| 6 | – | – | 2.2484 | 0.1878 | – | – | – |
| 7 | – | – | 0.0823 | 0.1156 | – | 1716224 | – |
| 8 | – | – | 0.0940 | 0.1302 | – | 1155072 | – |
| 9 | – | – | 3.4351 | – | backward_elimination 0.0866, best_party 0.0929, cost_aware 0.0809, diversity_selection 0.0727, dynamic_selection 0.1900, equal_weights 0.2275, exhaustive_selection 0.0839, forward_selection 0.0736, learned_weights 0.1938, stacking 0.1933, threshold 0.0817, top_k 0.0874 | 5500928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
