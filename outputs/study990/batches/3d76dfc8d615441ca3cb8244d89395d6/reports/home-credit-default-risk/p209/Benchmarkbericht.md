# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 3 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 3 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 3 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 3 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 3 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 3 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51143 | 0.91243 |
| 4 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 5 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47896 | 0.91924 |
| 5 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47896 | 0.91922 |
| 5 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50777 | 0.91280 |
| 6 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 7 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 7 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 7 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 7 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 7 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 7 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 7 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 8 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50725 | 0.91248 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.01201 | -0.00102 |
| 3 | backward_elimination | 9 | paired | +0.01201 | -0.00102 |
| 3 | best_party | 9 | paired | +0.01201 | -0.00102 |
| 3 | cost_aware | 9 | paired | +0.01201 | -0.00102 |
| 3 | diversity_selection | 9 | paired | +0.01201 | -0.00102 |
| 3 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 3 | equal_weights | 9 | paired | -0.02045 | +0.00582 |
| 3 | exhaustive_selection | 9 | paired | +0.01201 | -0.00102 |
| 3 | forward_selection | 9 | paired | +0.01201 | -0.00102 |
| 3 | learned_weights | 9 | paired | -0.02045 | +0.00582 |
| 3 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 3 | threshold | 9 | paired | -0.02045 | +0.00582 |
| 3 | top_k | 9 | paired | +0.01201 | -0.00102 |
| 4 | – | 6 | paired | +0.00687 | -0.00054 |
| 5 | backward_elimination | 6 | paired | +0.00687 | -0.00054 |
| 5 | best_party | 6 | paired | +0.00687 | -0.00054 |
| 5 | cost_aware | 6 | paired | +0.00687 | -0.00054 |
| 5 | diversity_selection | 6 | paired | +0.00687 | -0.00054 |
| 5 | dynamic_selection | 6 | paired | -0.02193 | +0.00593 |
| 5 | equal_weights | 6 | paired | -0.02193 | +0.00593 |
| 5 | exhaustive_selection | 6 | paired | +0.00687 | -0.00054 |
| 5 | forward_selection | 6 | paired | +0.00687 | -0.00054 |
| 5 | learned_weights | 6 | paired | -0.02194 | +0.00590 |
| 5 | stacking | 6 | paired | -0.02194 | +0.00589 |
| 5 | threshold | 6 | paired | -0.02193 | +0.00593 |
| 5 | top_k | 6 | paired | +0.00687 | -0.00054 |
| 7 | backward_elimination | 2 | paired | +0.00898 | -0.00073 |
| 7 | best_party | 2 | paired | +0.00898 | -0.00073 |
| 7 | cost_aware | 2 | paired | +0.00898 | -0.00073 |
| 7 | diversity_selection | 2 | paired | +0.00898 | -0.00073 |
| 7 | dynamic_selection | 2 | paired | -0.01930 | +0.00606 |
| 7 | equal_weights | 2 | paired | -0.01930 | +0.00606 |
| 7 | exhaustive_selection | 2 | paired | +0.00898 | -0.00073 |
| 7 | forward_selection | 2 | paired | +0.00898 | -0.00073 |
| 7 | learned_weights | 2 | paired | -0.01930 | +0.00606 |
| 7 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 7 | threshold | 2 | paired | -0.01930 | +0.00606 |
| 7 | top_k | 2 | paired | +0.00898 | -0.00073 |
| 8 | – | 2 | paired | +0.00898 | -0.00073 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02057 | +0.00592 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00929 | -0.00076 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0711 | 106.9598 | – | 6950912 | – |
| 2 | – | – | 7.5101 | 304.0184 | – | – | – |
| 3 | – | – | 6.1727 | – | backward_elimination 102.0479, best_party 97.8819, cost_aware 112.9173, diversity_selection 99.4576, dynamic_selection 495.3750, equal_weights 528.8372, exhaustive_selection 101.0103, forward_selection 103.6951, learned_weights 489.3258, stacking 529.3502, threshold 457.6206, top_k 81.9902 | 28573696 | – |
| 4 | – | – | 0.5065 | 106.5537 | – | 7274496 | – |
| 5 | – | – | 6.8875 | – | backward_elimination 92.0604, best_party 83.2970, cost_aware 83.7592, diversity_selection 100.7047, dynamic_selection 522.0772, equal_weights 340.3392, exhaustive_selection 63.2810, forward_selection 56.2022, learned_weights 498.6397, stacking 451.4084, threshold 493.7995, top_k 98.6546 | 35524608 | – |
| 6 | – | – | 6.8474 | 321.6548 | – | – | – |
| 7 | – | – | 6.9511 | – | backward_elimination 92.9631, best_party 102.9401, cost_aware 94.9099, diversity_selection 110.9767, dynamic_selection 492.3704, equal_weights 501.2394, exhaustive_selection 93.7613, forward_selection 97.0002, learned_weights 480.4917, stacking 486.9416, threshold 488.0460, top_k 95.6094 | 36569088 | – |
| 8 | – | – | 0.4092 | 100.1423 | – | 8667136 | – |
| 9 | – | – | 6.1450 | 315.9259 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
