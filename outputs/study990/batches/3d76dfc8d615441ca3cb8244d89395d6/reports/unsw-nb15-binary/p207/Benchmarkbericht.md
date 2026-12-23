# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83430 | 0.84630 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87321 | 0.88229 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85416 | 0.86470 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87321 | 0.88229 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87321 | 0.88229 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88970 | 0.89966 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88762 | 0.89744 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87321 | 0.88229 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87321 | 0.88229 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88517 | 0.89450 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88824 | 0.89772 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88762 | 0.89744 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87321 | 0.88229 |
| 4 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85568 | 0.86548 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88464 | 0.89382 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84884 | 0.86111 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85326 | 0.86220 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88563 | 0.89477 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89619 | 0.90589 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89319 | 0.90246 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88464 | 0.89382 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88464 | 0.89382 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87022 | 0.88072 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89042 | 0.89963 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89319 | 0.90246 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89319 | 0.90246 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88520 | 0.89404 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85568 | 0.86548 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85864 | 0.86729 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88520 | 0.89404 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89086 | 0.90039 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88570 | 0.89483 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88520 | 0.89404 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88520 | 0.89404 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87453 | 0.88386 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89195 | 0.90086 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88570 | 0.89483 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88067 | 0.88936 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86558 | 0.87601 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.03159 | -0.02869 |
| 3 | backward_elimination | 2 | paired | +0.00811 | +0.00808 |
| 3 | best_party | 2 | paired | -0.01094 | -0.00951 |
| 3 | cost_aware | 2 | paired | +0.00811 | +0.00808 |
| 3 | diversity_selection | 2 | paired | +0.00811 | +0.00808 |
| 3 | dynamic_selection | 2 | paired | +0.02460 | +0.02545 |
| 3 | equal_weights | 2 | paired | +0.02252 | +0.02323 |
| 3 | exhaustive_selection | 2 | paired | +0.00811 | +0.00808 |
| 3 | forward_selection | 2 | paired | +0.00811 | +0.00808 |
| 3 | learned_weights | 2 | paired | +0.02007 | +0.02029 |
| 3 | stacking | 2 | paired | +0.02314 | +0.02351 |
| 3 | threshold | 2 | paired | +0.02252 | +0.02323 |
| 3 | top_k | 2 | paired | +0.00811 | +0.00808 |
| 4 | – | 6 | paired | -0.00998 | -0.00930 |
| 5 | backward_elimination | 8 | paired | +0.01875 | +0.01884 |
| 5 | best_party | 8 | paired | -0.01705 | -0.01388 |
| 5 | cost_aware | 8 | paired | -0.01263 | -0.01279 |
| 5 | diversity_selection | 8 | paired | +0.01974 | +0.01978 |
| 5 | dynamic_selection | 8 | paired | +0.03030 | +0.03090 |
| 5 | equal_weights | 8 | paired | +0.02730 | +0.02748 |
| 5 | exhaustive_selection | 8 | paired | +0.01875 | +0.01884 |
| 5 | forward_selection | 8 | paired | +0.01875 | +0.01884 |
| 5 | learned_weights | 8 | paired | +0.00433 | +0.00573 |
| 5 | stacking | 8 | paired | +0.02453 | +0.02464 |
| 5 | threshold | 8 | paired | +0.02730 | +0.02748 |
| 5 | top_k | 8 | paired | +0.02730 | +0.02748 |
| 7 | backward_elimination | 6 | paired | +0.01954 | +0.01926 |
| 7 | best_party | 6 | paired | -0.00998 | -0.00930 |
| 7 | cost_aware | 6 | paired | -0.00702 | -0.00749 |
| 7 | diversity_selection | 6 | paired | +0.01954 | +0.01926 |
| 7 | dynamic_selection | 6 | paired | +0.02520 | +0.02562 |
| 7 | equal_weights | 6 | paired | +0.02004 | +0.02006 |
| 7 | exhaustive_selection | 6 | paired | +0.01954 | +0.01926 |
| 7 | forward_selection | 6 | paired | +0.01954 | +0.01926 |
| 7 | learned_weights | 6 | paired | +0.00887 | +0.00909 |
| 7 | stacking | 6 | paired | +0.02629 | +0.02609 |
| 7 | threshold | 6 | paired | +0.02004 | +0.02006 |
| 7 | top_k | 6 | paired | +0.01501 | +0.01459 |
| 9 | – | 2 | paired | +0.00048 | +0.00180 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01547 | +0.01539 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02329 | +0.02359 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02475 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02670 | +0.02732 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02329 | +0.02359 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01547 | +0.01539 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01547 | +0.01539 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00385 | -0.00406 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01370 | -0.01206 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01681 | +0.01672 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01580 | +0.01571 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01266 | -0.01089 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01109 | +0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0938 | 79.2758 | – | 3964928 | – |
| 2 | – | – | 0.9657 | 272.8160 | – | – | – |
| 3 | – | – | 12.0610 | – | backward_elimination 186.6129, best_party 86.6995, cost_aware 177.5409, diversity_selection 174.9969, dynamic_selection 431.7473, equal_weights 442.4223, exhaustive_selection 192.8289, forward_selection 190.0186, learned_weights 440.1947, stacking 450.5636, threshold 462.9642, top_k 179.9115 | 23785472 | – |
| 4 | – | – | 0.2117 | 92.0748 | – | 3182592 | – |
| 5 | – | – | 1.8583 | – | backward_elimination 276.5464, best_party 74.5166, cost_aware 170.0276, diversity_selection 314.3531, dynamic_selection 419.5588, equal_weights 407.1405, exhaustive_selection 273.8362, forward_selection 263.0993, learned_weights 430.6950, stacking 407.7124, threshold 369.4997, top_k 405.7007 | 23470080 | – |
| 6 | – | – | 0.8007 | 278.9798 | – | – | – |
| 7 | – | – | 6.0896 | – | backward_elimination 281.2210, best_party 98.9580, cost_aware 175.8717, diversity_selection 289.7785, dynamic_selection 440.5429, equal_weights 433.3457, exhaustive_selection 270.8843, forward_selection 273.1016, learned_weights 422.4818, stacking 425.0934, threshold 450.1611, top_k 358.3500 | 25206784 | – |
| 8 | – | – | 1.3462 | 270.0196 | – | – | – |
| 9 | – | – | 0.1224 | 93.1640 | – | 4186112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
