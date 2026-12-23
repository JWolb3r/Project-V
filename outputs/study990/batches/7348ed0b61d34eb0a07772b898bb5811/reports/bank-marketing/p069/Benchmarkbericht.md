# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48400 | 0.88411 |
| 2 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51321 | 0.88632 |
| 2 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60937 | 0.89428 |
| 2 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63554 | 0.89351 |
| 2 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 3 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 4 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 5 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 5 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 5 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 5 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 5 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52339 | 0.88732 |
| 5 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56179 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 5 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 5 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57708 | 0.89229 |
| 5 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61931 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56179 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59567 | 0.89119 |
| 6 | bank-marketing | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55492 | 0.88997 |
| 6 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58826 | 0.89130 |
| 6 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59027 | 0.89152 |
| 6 | bank-marketing | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62085 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58826 | 0.89130 |
| 6 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 7 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61832 | 0.89340 |
| 8 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 9 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00285 | -0.00144 |
| 2 | best_party | 1 | paired | -0.00285 | -0.00144 |
| 2 | cost_aware | 1 | paired | -0.00285 | -0.00144 |
| 2 | diversity_selection | 1 | paired | -0.00285 | -0.00144 |
| 2 | dynamic_selection | 1 | paired | -0.13717 | -0.01073 |
| 2 | equal_weights | 1 | paired | -0.10796 | -0.00851 |
| 2 | exhaustive_selection | 1 | paired | -0.00285 | -0.00144 |
| 2 | forward_selection | 1 | paired | -0.00285 | -0.00144 |
| 2 | learned_weights | 1 | paired | -0.01180 | -0.00055 |
| 2 | stacking | 1 | paired | +0.01437 | -0.00133 |
| 2 | threshold | 1 | paired | -0.00285 | -0.00144 |
| 2 | top_k | 1 | paired | -0.00285 | -0.00144 |
| 3 | – | 4 | paired | -0.01101 | -0.00088 |
| 5 | backward_elimination | 4 | paired | -0.01101 | -0.00088 |
| 5 | best_party | 4 | paired | -0.01101 | -0.00088 |
| 5 | cost_aware | 4 | paired | -0.01101 | -0.00088 |
| 5 | diversity_selection | 4 | paired | -0.01101 | -0.00088 |
| 5 | dynamic_selection | 4 | paired | -0.08329 | -0.00476 |
| 5 | equal_weights | 4 | paired | -0.04489 | -0.00133 |
| 5 | exhaustive_selection | 4 | paired | -0.01101 | -0.00088 |
| 5 | forward_selection | 4 | paired | -0.01101 | -0.00088 |
| 5 | learned_weights | 4 | paired | -0.02959 | +0.00022 |
| 5 | stacking | 4 | paired | +0.01263 | -0.00111 |
| 5 | threshold | 4 | paired | -0.04489 | -0.00133 |
| 5 | top_k | 4 | paired | -0.01101 | -0.00088 |
| 6 | backward_elimination | 9 | paired | +0.01028 | +0.00100 |
| 6 | best_party | 9 | paired | +0.01028 | +0.00100 |
| 6 | cost_aware | 9 | paired | +0.01028 | +0.00100 |
| 6 | diversity_selection | 9 | paired | +0.01028 | +0.00100 |
| 6 | dynamic_selection | 9 | paired | -0.04812 | -0.00133 |
| 6 | equal_weights | 9 | paired | -0.01479 | +0.00000 |
| 6 | exhaustive_selection | 9 | paired | +0.01028 | +0.00100 |
| 6 | forward_selection | 9 | paired | +0.01028 | +0.00100 |
| 6 | learned_weights | 9 | paired | -0.01277 | +0.00022 |
| 6 | stacking | 9 | paired | +0.01781 | +0.00011 |
| 6 | threshold | 9 | paired | -0.01479 | +0.00000 |
| 6 | top_k | 9 | paired | +0.01028 | +0.00100 |
| 7 | – | 1 | paired | -0.00285 | -0.00144 |
| 8 | – | 9 | paired | +0.01028 | +0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02084 | -0.00092 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00120 | -0.00044 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08952 | -0.00560 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01806 | -0.00004 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05588 | -0.00328 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01494 | -0.00077 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3152 | 0.1651 | – | – | – |
| 2 | – | – | 3.3866 | – | backward_elimination 0.1399, best_party 0.1253, cost_aware 0.1396, diversity_selection 0.1261, dynamic_selection 0.2691, equal_weights 0.2505, exhaustive_selection 0.1101, forward_selection 0.1258, learned_weights 0.2537, stacking 0.2890, threshold 0.1121, top_k 0.1211 | 6844416 | – |
| 3 | – | – | 0.1112 | 0.1710 | – | 73728 | – |
| 4 | – | – | 2.5428 | 0.1787 | – | – | – |
| 5 | – | – | 3.6324 | – | backward_elimination 0.1517, best_party 0.1695, cost_aware 0.1362, diversity_selection 0.1368, dynamic_selection 0.2230, equal_weights 0.2198, exhaustive_selection 0.1297, forward_selection 0.1329, learned_weights 0.2407, stacking 0.1932, threshold 0.2139, top_k 0.1190 | 5464064 | – |
| 6 | – | – | 3.3966 | – | backward_elimination 0.1104, best_party 0.0979, cost_aware 0.1031, diversity_selection 0.1022, dynamic_selection 0.2423, equal_weights 0.2043, exhaustive_selection 0.1038, forward_selection 0.1089, learned_weights 0.2200, stacking 0.2009, threshold 0.1876, top_k 0.0895 | 6905856 | – |
| 7 | – | – | 0.1014 | 0.1432 | – | 1368064 | – |
| 8 | – | – | 0.1242 | 0.1564 | – | 122880 | – |
| 9 | – | – | 2.2461 | 0.1598 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
