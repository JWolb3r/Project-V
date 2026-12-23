# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38495 | 0.70005 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39668 | 0.71405 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39668 | 0.71405 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39668 | 0.71405 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38525 | 0.71421 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31399 | 0.69352 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35200 | 0.71916 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39668 | 0.71405 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39668 | 0.71405 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39040 | 0.72322 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40133 | 0.73877 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38525 | 0.71421 |
| 3 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39668 | 0.71405 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33581 | 0.67144 |
| 6 | unsw-nb15-multiclass | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32653 | 0.68540 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34946 | 0.70574 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38415 | 0.73317 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49706 | 0.76584 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44719 | 0.76384 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50914 | 0.76037 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34184 | 0.69537 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38865 | 0.72817 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50111 | 0.76257 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45125 | 0.76430 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50786 | 0.76093 |
| 9 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00634 | -0.01875 |
| 3 | backward_elimination | 4 | paired | +0.01001 | -0.00478 |
| 3 | best_party | 4 | paired | +0.01001 | -0.00478 |
| 3 | cost_aware | 4 | paired | +0.01001 | -0.00478 |
| 3 | diversity_selection | 4 | paired | -0.00143 | -0.00463 |
| 3 | dynamic_selection | 4 | paired | -0.07268 | -0.02532 |
| 3 | equal_weights | 4 | paired | -0.03467 | +0.00033 |
| 3 | exhaustive_selection | 4 | paired | +0.01001 | -0.00478 |
| 3 | forward_selection | 4 | paired | +0.01001 | -0.00478 |
| 3 | learned_weights | 4 | paired | +0.00373 | +0.00439 |
| 3 | stacking | 4 | paired | +0.01466 | +0.01993 |
| 3 | threshold | 4 | paired | -0.00143 | -0.00463 |
| 3 | top_k | 4 | paired | +0.01001 | -0.00478 |
| 5 | – | 4 | paired | -0.05086 | -0.04739 |
| 6 | – | 9 | paired | -0.05803 | -0.03286 |
| 7 | backward_elimination | 9 | paired | +0.12459 | +0.04211 |
| 7 | best_party | 9 | paired | +0.12459 | +0.04211 |
| 7 | cost_aware | 9 | paired | +0.12459 | +0.04211 |
| 7 | diversity_selection | 9 | paired | +0.12459 | +0.04211 |
| 7 | dynamic_selection | 9 | paired | -0.03509 | -0.01252 |
| 7 | equal_weights | 9 | paired | -0.00040 | +0.01490 |
| 7 | exhaustive_selection | 9 | paired | +0.12459 | +0.04211 |
| 7 | forward_selection | 9 | paired | +0.12459 | +0.04211 |
| 7 | learned_weights | 9 | paired | +0.11251 | +0.04758 |
| 7 | stacking | 9 | paired | +0.06264 | +0.04558 |
| 7 | threshold | 9 | paired | +0.12459 | +0.04211 |
| 7 | top_k | 9 | paired | +0.12459 | +0.04211 |
| 8 | backward_elimination | 1 | paired | +0.11657 | +0.04213 |
| 8 | best_party | 1 | paired | +0.11657 | +0.04213 |
| 8 | cost_aware | 1 | paired | +0.11657 | +0.04213 |
| 8 | diversity_selection | 1 | paired | +0.11657 | +0.04213 |
| 8 | dynamic_selection | 1 | paired | -0.04945 | -0.02343 |
| 8 | equal_weights | 1 | paired | -0.00264 | +0.00937 |
| 8 | exhaustive_selection | 1 | paired | +0.11657 | +0.04213 |
| 8 | forward_selection | 1 | paired | +0.11657 | +0.04213 |
| 8 | learned_weights | 1 | paired | +0.10982 | +0.04377 |
| 8 | stacking | 1 | paired | +0.05996 | +0.04551 |
| 8 | threshold | 1 | paired | +0.11657 | +0.04213 |
| 8 | top_k | 1 | paired | +0.11657 | +0.04213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04575 | +0.03701 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01257 | +0.00820 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08372 | +0.02649 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07535 | +0.03191 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03841 | -0.03300 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07991 | +0.02654 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08372 | +0.02649 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08372 | +0.02649 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07991 | +0.02654 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08372 | +0.02649 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08372 | +0.02649 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08372 | +0.02649 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05241 | -0.02042 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6620 | 276.8021 | – | – | – |
| 2 | – | – | 0.2405 | 96.4141 | – | 3375104 | – |
| 3 | – | – | 1.8687 | – | backward_elimination 110.3169, best_party 105.2881, cost_aware 102.3164, diversity_selection 216.4754, dynamic_selection 603.3583, equal_weights 469.0023, exhaustive_selection 97.9424, forward_selection 99.7207, learned_weights 500.6815, stacking 466.5969, threshold 192.3893, top_k 94.1949 | 26341376 | – |
| 4 | – | – | 0.6908 | 289.9385 | – | – | – |
| 5 | – | – | 0.1556 | 90.2821 | – | 3944448 | – |
| 6 | – | – | 0.1485 | 93.3578 | – | 3010560 | – |
| 7 | – | – | 1.9378 | – | backward_elimination 90.9034, best_party 93.5416, cost_aware 95.4793, diversity_selection 88.9574, dynamic_selection 454.5549, equal_weights 455.2347, exhaustive_selection 102.2451, forward_selection 91.6289, learned_weights 467.8118, stacking 450.4242, threshold 91.9828, top_k 90.4783 | 23785472 | – |
| 8 | – | – | 2.0103 | – | backward_elimination 92.1895, best_party 93.0991, cost_aware 92.9398, diversity_selection 92.0647, dynamic_selection 457.4784, equal_weights 457.2011, exhaustive_selection 92.2843, forward_selection 92.3322, learned_weights 465.6687, stacking 449.3399, threshold 90.4090, top_k 91.6958 | 24813568 | – |
| 9 | – | – | 0.9726 | 265.7323 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
