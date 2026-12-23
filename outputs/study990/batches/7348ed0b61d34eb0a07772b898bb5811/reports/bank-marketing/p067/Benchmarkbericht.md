# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59156 | 0.89318 |
| 2 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60426 | 0.89417 |
| 2 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 2 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60370 | 0.89417 |
| 2 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61504 | 0.89285 |
| 2 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60426 | 0.89417 |
| 2 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62036 | 0.89340 |
| 3 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 4 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59925 | 0.89329 |
| 5 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52347 | 0.88743 |
| 5 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57477 | 0.89130 |
| 5 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59295 | 0.89285 |
| 5 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62041 | 0.89185 |
| 5 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57477 | 0.89130 |
| 5 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60923 | 0.89285 |
| 6 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60532 | 0.89229 |
| 7 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54930 | 0.88522 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 9 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |
| 9 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |
| 9 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |
| 9 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |
| 9 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57697 | 0.89218 |
| 9 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59308 | 0.89296 |
| 9 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |
| 9 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |
| 9 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59080 | 0.89251 |
| 9 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62153 | 0.89273 |
| 9 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59308 | 0.89296 |
| 9 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60921 | 0.89063 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00081 | -0.00144 |
| 2 | best_party | 1 | paired | -0.00081 | -0.00144 |
| 2 | cost_aware | 1 | paired | -0.00081 | -0.00144 |
| 2 | diversity_selection | 1 | paired | -0.00081 | -0.00144 |
| 2 | dynamic_selection | 1 | paired | -0.02961 | -0.00166 |
| 2 | equal_weights | 1 | paired | -0.01691 | -0.00066 |
| 2 | exhaustive_selection | 1 | paired | -0.00081 | -0.00144 |
| 2 | forward_selection | 1 | paired | -0.00081 | -0.00144 |
| 2 | learned_weights | 1 | paired | -0.01747 | -0.00066 |
| 2 | stacking | 1 | paired | -0.00613 | -0.00199 |
| 2 | threshold | 1 | paired | -0.01691 | -0.00066 |
| 2 | top_k | 1 | paired | -0.00081 | -0.00144 |
| 4 | – | 3 | paired | -0.00743 | +0.00122 |
| 5 | backward_elimination | 8 | paired | +0.00619 | +0.00155 |
| 5 | best_party | 8 | paired | +0.00619 | +0.00155 |
| 5 | cost_aware | 8 | paired | +0.00619 | +0.00155 |
| 5 | diversity_selection | 8 | paired | +0.00619 | +0.00155 |
| 5 | dynamic_selection | 8 | paired | -0.07957 | -0.00387 |
| 5 | equal_weights | 8 | paired | -0.02827 | +0.00000 |
| 5 | exhaustive_selection | 8 | paired | +0.00619 | +0.00155 |
| 5 | forward_selection | 8 | paired | +0.00619 | +0.00155 |
| 5 | learned_weights | 8 | paired | -0.01009 | +0.00155 |
| 5 | stacking | 8 | paired | +0.01737 | +0.00055 |
| 5 | threshold | 8 | paired | -0.02827 | +0.00000 |
| 5 | top_k | 8 | paired | +0.00619 | +0.00155 |
| 6 | – | 1 | paired | -0.01585 | -0.00254 |
| 7 | – | 8 | paired | -0.05375 | -0.00608 |
| 9 | backward_elimination | 3 | paired | +0.00253 | -0.00144 |
| 9 | best_party | 3 | paired | +0.00253 | -0.00144 |
| 9 | cost_aware | 3 | paired | +0.00253 | -0.00144 |
| 9 | diversity_selection | 3 | paired | +0.00253 | -0.00144 |
| 9 | dynamic_selection | 3 | paired | -0.02971 | +0.00011 |
| 9 | equal_weights | 3 | paired | -0.01360 | +0.00088 |
| 9 | exhaustive_selection | 3 | paired | +0.00253 | -0.00144 |
| 9 | forward_selection | 3 | paired | +0.00253 | -0.00144 |
| 9 | learned_weights | 3 | paired | -0.01588 | +0.00044 |
| 9 | stacking | 3 | paired | +0.01485 | +0.00066 |
| 9 | threshold | 3 | paired | -0.01360 | +0.00088 |
| 9 | top_k | 3 | paired | +0.00253 | -0.00144 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01960 | +0.00007 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04630 | -0.00181 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01448 | +0.00044 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02568 | -0.00247 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01960 | +0.00007 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00870 | -0.00026 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00264 | -0.00044 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3094 | 0.1632 | – | – | – |
| 2 | – | – | 3.5372 | – | backward_elimination 0.1448, best_party 0.1481, cost_aware 0.1420, diversity_selection 0.1527, dynamic_selection 0.2781, equal_weights 0.2864, exhaustive_selection 0.1416, forward_selection 0.1396, learned_weights 0.2955, stacking 0.3232, threshold 0.3325, top_k 0.1503 | 6373376 | – |
| 3 | – | – | 2.3716 | 0.1497 | – | – | – |
| 4 | – | – | 0.1419 | 0.1628 | – | 1110016 | – |
| 5 | – | – | 3.4005 | – | backward_elimination 0.1422, best_party 0.1526, cost_aware 0.1486, diversity_selection 0.1456, dynamic_selection 0.2952, equal_weights 0.2601, exhaustive_selection 0.1551, forward_selection 0.1249, learned_weights 0.2617, stacking 0.2488, threshold 0.2774, top_k 0.1452 | 6463488 | – |
| 6 | – | – | 0.1282 | 0.1513 | – | 237568 | – |
| 7 | – | – | 0.0944 | 0.1449 | – | 573440 | – |
| 8 | – | – | 2.4229 | 0.1713 | – | – | – |
| 9 | – | – | 3.7108 | – | backward_elimination 0.1154, best_party 0.1200, cost_aware 0.1121, diversity_selection 0.1047, dynamic_selection 0.2488, equal_weights 0.2451, exhaustive_selection 0.1086, forward_selection 0.1112, learned_weights 0.2475, stacking 0.2381, threshold 0.2556, top_k 0.1126 | 6811648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
