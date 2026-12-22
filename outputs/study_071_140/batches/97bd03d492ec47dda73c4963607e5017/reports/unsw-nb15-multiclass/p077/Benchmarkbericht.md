# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35083 | 0.71936 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35960 | 0.72977 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39266 | 0.73553 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42043 | 0.75262 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39549 | 0.73404 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33113 | 0.72851 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34131 | 0.73410 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40196 | 0.75367 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45098 | 0.75990 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35910 | 0.74060 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40188 | 0.75352 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32745 | 0.69577 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35654 | 0.72423 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36110 | 0.73285 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41727 | 0.75838 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37171 | 0.73772 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34035 | 0.71558 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00517 | -0.01155 |
| 2 | backward_elimination | 4 | paired | +0.00517 | -0.01155 |
| 2 | best_party | 4 | paired | +0.00517 | -0.01155 |
| 2 | cost_aware | 4 | paired | +0.00517 | -0.01155 |
| 2 | diversity_selection | 4 | paired | +0.00517 | -0.01155 |
| 2 | dynamic_selection | 4 | paired | -0.03949 | -0.02623 |
| 2 | equal_weights | 4 | paired | -0.03072 | -0.01583 |
| 2 | exhaustive_selection | 4 | paired | +0.00517 | -0.01155 |
| 2 | forward_selection | 4 | paired | +0.00517 | -0.01155 |
| 2 | learned_weights | 4 | paired | +0.00234 | -0.01007 |
| 2 | stacking | 4 | paired | +0.03011 | +0.00702 |
| 2 | threshold | 4 | paired | +0.00517 | -0.01155 |
| 2 | top_k | 4 | paired | +0.00517 | -0.01155 |
| 3 | backward_elimination | 6 | paired | +0.02645 | +0.00880 |
| 3 | best_party | 6 | paired | +0.02645 | +0.00880 |
| 3 | cost_aware | 6 | paired | +0.02645 | +0.00880 |
| 3 | diversity_selection | 6 | paired | +0.02645 | +0.00880 |
| 3 | dynamic_selection | 6 | paired | -0.04430 | -0.01621 |
| 3 | equal_weights | 6 | paired | -0.03412 | -0.01062 |
| 3 | exhaustive_selection | 6 | paired | +0.02645 | +0.00880 |
| 3 | forward_selection | 6 | paired | +0.02645 | +0.00880 |
| 3 | learned_weights | 6 | paired | +0.02653 | +0.00895 |
| 3 | stacking | 6 | paired | +0.07555 | +0.01518 |
| 3 | threshold | 6 | paired | -0.01633 | -0.00412 |
| 3 | top_k | 6 | paired | +0.02645 | +0.00880 |
| 5 | – | 7 | paired | -0.05860 | -0.04798 |
| 8 | backward_elimination | 7 | paired | -0.01434 | -0.00602 |
| 8 | best_party | 7 | paired | -0.01434 | -0.00602 |
| 8 | cost_aware | 7 | paired | -0.01434 | -0.00602 |
| 8 | diversity_selection | 7 | paired | -0.01434 | -0.00602 |
| 8 | dynamic_selection | 7 | paired | -0.02951 | -0.01951 |
| 8 | equal_weights | 7 | paired | -0.02496 | -0.01090 |
| 8 | exhaustive_selection | 7 | paired | -0.01434 | -0.00602 |
| 8 | forward_selection | 7 | paired | -0.01434 | -0.00602 |
| 8 | learned_weights | 7 | paired | -0.01434 | -0.00602 |
| 8 | stacking | 7 | paired | +0.03122 | +0.01463 |
| 8 | threshold | 7 | paired | -0.01434 | -0.00602 |
| 8 | top_k | 7 | paired | -0.01434 | -0.00602 |
| 9 | – | 6 | paired | -0.03508 | -0.02914 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02993 | -0.01245 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03777 | -0.02065 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.04563 | +0.01228 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00850 | -0.00723 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02951 | -0.02956 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00484 | -0.00238 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00576 | -0.00293 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0448 | 1.1346 | – | – | – |
| 2 | – | – | 10.3323 | – | backward_elimination 1.1149, best_party 1.0223, cost_aware 0.9964, diversity_selection 1.0338, dynamic_selection 3.0182, equal_weights 2.9358, exhaustive_selection 1.0224, forward_selection 1.0524, learned_weights 2.8988, stacking 3.0193, threshold 1.0138, top_k 1.0192 | – | – |
| 3 | – | – | 10.4413 | – | backward_elimination 0.9901, best_party 1.0439, cost_aware 1.0334, diversity_selection 1.0542, dynamic_selection 3.0983, equal_weights 2.9424, exhaustive_selection 1.0057, forward_selection 0.9407, learned_weights 2.9813, stacking 2.9577, threshold 1.8957, top_k 0.9374 | – | – |
| 4 | – | – | 5.2209 | 1.0795 | – | – | – |
| 5 | – | – | 0.0432 | 1.1929 | – | – | – |
| 6 | – | – | 5.3340 | 1.1440 | – | – | – |
| 7 | – | – | 5.5485 | 1.2266 | – | – | – |
| 8 | – | – | 10.6873 | – | backward_elimination 1.0282, best_party 0.9883, cost_aware 1.0484, diversity_selection 1.0277, dynamic_selection 3.3050, equal_weights 2.9699, exhaustive_selection 1.0077, forward_selection 1.0017, learned_weights 2.9386, stacking 2.8902, threshold 0.9873, top_k 0.9788 | – | – |
| 9 | – | – | 0.0405 | 1.0083 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
