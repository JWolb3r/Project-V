# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49535 | 0.91288 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 3 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 3 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 3 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 3 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47972 | 0.91909 |
| 3 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48029 | 0.91900 |
| 3 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 3 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 3 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48368 | 0.91848 |
| 3 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48029 | 0.91900 |
| 3 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 4 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50155 | 0.91392 |
| 5 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 6 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 7 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 7 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 7 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 7 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 7 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47975 | 0.91919 |
| 7 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48073 | 0.91914 |
| 7 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 7 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 7 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48637 | 0.91839 |
| 7 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48073 | 0.91914 |
| 7 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50486 | 0.91290 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |
| 9 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |
| 9 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |
| 9 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |
| 9 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47953 | 0.91913 |
| 9 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48030 | 0.91901 |
| 9 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |
| 9 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |
| 9 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48246 | 0.91831 |
| 9 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48030 | 0.91901 |
| 9 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49930 | 0.91256 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00554 | -0.00046 |
| 3 | backward_elimination | 8 | paired | +0.00213 | +0.00047 |
| 3 | best_party | 8 | paired | +0.00213 | +0.00047 |
| 3 | cost_aware | 8 | paired | +0.00213 | +0.00047 |
| 3 | diversity_selection | 8 | paired | +0.00213 | +0.00047 |
| 3 | dynamic_selection | 8 | paired | -0.01970 | +0.00564 |
| 3 | equal_weights | 8 | paired | -0.01913 | +0.00554 |
| 3 | exhaustive_selection | 8 | paired | +0.00213 | +0.00047 |
| 3 | forward_selection | 8 | paired | +0.00213 | +0.00047 |
| 3 | learned_weights | 8 | paired | -0.01574 | +0.00502 |
| 3 | stacking | 8 | paired | -0.02045 | +0.00582 |
| 3 | threshold | 8 | paired | -0.01913 | +0.00554 |
| 3 | top_k | 8 | paired | +0.00213 | +0.00047 |
| 4 | – | 8 | paired | +0.00213 | +0.00047 |
| 5 | – | 2 | paired | +0.00659 | -0.00031 |
| 7 | backward_elimination | 2 | paired | +0.00659 | -0.00031 |
| 7 | best_party | 2 | paired | +0.00659 | -0.00031 |
| 7 | cost_aware | 2 | paired | +0.00659 | -0.00031 |
| 7 | diversity_selection | 2 | paired | +0.00659 | -0.00031 |
| 7 | dynamic_selection | 2 | paired | -0.01852 | +0.00598 |
| 7 | equal_weights | 2 | paired | -0.01754 | +0.00593 |
| 7 | exhaustive_selection | 2 | paired | +0.00659 | -0.00031 |
| 7 | forward_selection | 2 | paired | +0.00659 | -0.00031 |
| 7 | learned_weights | 2 | paired | -0.01190 | +0.00519 |
| 7 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 7 | threshold | 2 | paired | -0.01754 | +0.00593 |
| 7 | top_k | 2 | paired | +0.00659 | -0.00031 |
| 9 | backward_elimination | 6 | paired | -0.00160 | -0.00078 |
| 9 | best_party | 6 | paired | -0.00160 | -0.00078 |
| 9 | cost_aware | 6 | paired | -0.00160 | -0.00078 |
| 9 | diversity_selection | 6 | paired | -0.00160 | -0.00078 |
| 9 | dynamic_selection | 6 | paired | -0.02137 | +0.00579 |
| 9 | equal_weights | 6 | paired | -0.02060 | +0.00567 |
| 9 | exhaustive_selection | 6 | paired | -0.00160 | -0.00078 |
| 9 | forward_selection | 6 | paired | -0.00160 | -0.00078 |
| 9 | learned_weights | 6 | paired | -0.01844 | +0.00498 |
| 9 | stacking | 6 | paired | -0.02193 | +0.00593 |
| 9 | threshold | 6 | paired | -0.02060 | +0.00567 |
| 9 | top_k | 6 | paired | -0.00160 | -0.00078 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01986 | +0.00580 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01909 | +0.00572 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01909 | +0.00572 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00237 | -0.00021 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00106 | -0.00010 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01536 | +0.00506 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7763 | 138.8374 | – | 7573504 | – |
| 2 | – | – | 5.1771 | 257.3030 | – | – | – |
| 3 | – | – | 4.1623 | – | backward_elimination 137.8216, best_party 149.4537, cost_aware 151.2560, diversity_selection 151.1667, dynamic_selection 270.0226, equal_weights 283.2160, exhaustive_selection 146.3300, forward_selection 136.3570, learned_weights 293.5564, stacking 279.1074, threshold 271.2758, top_k 131.1797 | 19283968 | – |
| 4 | – | – | 0.9599 | 139.0029 | – | 8699904 | – |
| 5 | – | – | 1.0867 | 137.6144 | – | 7794688 | – |
| 6 | – | – | 5.8543 | 249.0485 | – | – | – |
| 7 | – | – | 4.1706 | – | backward_elimination 131.7695, best_party 140.9452, cost_aware 132.3497, diversity_selection 143.7854, dynamic_selection 278.9123, equal_weights 288.2382, exhaustive_selection 144.8429, forward_selection 134.2780, learned_weights 283.1975, stacking 276.8624, threshold 273.6753, top_k 143.9880 | 34324480 | – |
| 8 | – | – | 4.0230 | 258.9300 | – | – | – |
| 9 | – | – | 4.0791 | – | backward_elimination 124.8365, best_party 134.1194, cost_aware 133.7738, diversity_selection 131.1483, dynamic_selection 273.3686, equal_weights 282.8425, exhaustive_selection 135.1286, forward_selection 146.4535, learned_weights 295.7537, stacking 278.8698, threshold 276.7278, top_k 143.7649 | 33394688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
