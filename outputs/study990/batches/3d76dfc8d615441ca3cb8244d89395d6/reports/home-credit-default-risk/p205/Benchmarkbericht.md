# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 1 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 1 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 1 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 1 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 1 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 1 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49463 | 0.91282 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49056 | 0.91311 |
| 3 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 4 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49227 | 0.91339 |
| 5 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 5 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 5 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 5 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 5 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 5 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 5 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49710 | 0.91223 |
| 6 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 6 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 6 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 6 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 6 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 6 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 6 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49560 | 0.91231 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48670 | 0.91376 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00364 | -0.00039 |
| 1 | best_party | 3 | paired | -0.00364 | -0.00039 |
| 1 | cost_aware | 3 | paired | -0.00364 | -0.00039 |
| 1 | diversity_selection | 3 | paired | -0.00364 | -0.00039 |
| 1 | dynamic_selection | 3 | paired | -0.01930 | +0.00606 |
| 1 | equal_weights | 3 | paired | -0.01930 | +0.00606 |
| 1 | exhaustive_selection | 3 | paired | -0.00364 | -0.00039 |
| 1 | forward_selection | 3 | paired | -0.00364 | -0.00039 |
| 1 | learned_weights | 3 | paired | -0.01930 | +0.00606 |
| 1 | stacking | 3 | paired | -0.01930 | +0.00606 |
| 1 | threshold | 3 | paired | -0.01930 | +0.00606 |
| 1 | top_k | 3 | paired | -0.00364 | -0.00039 |
| 2 | – | 8 | paired | -0.00886 | -0.00034 |
| 4 | – | 3 | paired | -0.00600 | +0.00018 |
| 5 | backward_elimination | 8 | paired | -0.00232 | -0.00122 |
| 5 | best_party | 8 | paired | -0.00232 | -0.00122 |
| 5 | cost_aware | 8 | paired | -0.00232 | -0.00122 |
| 5 | diversity_selection | 8 | paired | -0.00232 | -0.00122 |
| 5 | dynamic_selection | 8 | paired | -0.02045 | +0.00582 |
| 5 | equal_weights | 8 | paired | -0.02046 | +0.00580 |
| 5 | exhaustive_selection | 8 | paired | -0.00232 | -0.00122 |
| 5 | forward_selection | 8 | paired | -0.00232 | -0.00122 |
| 5 | learned_weights | 8 | paired | -0.02046 | +0.00580 |
| 5 | stacking | 8 | paired | -0.02046 | +0.00580 |
| 5 | threshold | 8 | paired | -0.02046 | +0.00580 |
| 5 | top_k | 8 | paired | -0.00232 | -0.00122 |
| 6 | backward_elimination | 7 | paired | -0.00530 | -0.00102 |
| 6 | best_party | 7 | paired | -0.00530 | -0.00102 |
| 6 | cost_aware | 7 | paired | -0.00530 | -0.00102 |
| 6 | diversity_selection | 7 | paired | -0.00530 | -0.00102 |
| 6 | dynamic_selection | 7 | paired | -0.02193 | +0.00593 |
| 6 | equal_weights | 7 | paired | -0.02193 | +0.00593 |
| 6 | exhaustive_selection | 7 | paired | -0.00530 | -0.00102 |
| 6 | forward_selection | 7 | paired | -0.00530 | -0.00102 |
| 6 | learned_weights | 7 | paired | -0.02193 | +0.00593 |
| 6 | stacking | 7 | paired | -0.02193 | +0.00592 |
| 6 | threshold | 7 | paired | -0.02193 | +0.00593 |
| 6 | top_k | 7 | paired | -0.00530 | -0.00102 |
| 9 | – | 7 | paired | -0.01420 | +0.00042 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00009 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00088 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00593 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7462 | – | backward_elimination 94.3533, best_party 95.8803, cost_aware 109.3727, diversity_selection 105.7715, dynamic_selection 519.0590, equal_weights 527.0789, exhaustive_selection 100.8988, forward_selection 101.8691, learned_weights 485.8573, stacking 478.2949, threshold 522.3177, top_k 99.7830 | 33816576 | – |
| 2 | – | – | 52.3018 | 95.7631 | – | 8142848 | – |
| 3 | – | – | 9.1169 | 343.2366 | – | – | – |
| 4 | – | – | 0.6305 | 105.3985 | – | 7790592 | – |
| 5 | – | – | 7.3607 | – | backward_elimination 107.8261, best_party 112.9525, cost_aware 95.5827, diversity_selection 101.1693, dynamic_selection 526.2443, equal_weights 510.8899, exhaustive_selection 89.6819, forward_selection 87.0833, learned_weights 378.0676, stacking 368.8910, threshold 511.3234, top_k 104.8465 | 26632192 | – |
| 6 | – | – | 6.0725 | – | backward_elimination 105.4933, best_party 103.5047, cost_aware 98.4567, diversity_selection 105.7377, dynamic_selection 483.6265, equal_weights 499.5065, exhaustive_selection 107.3560, forward_selection 106.8966, learned_weights 501.2406, stacking 526.6363, threshold 529.7495, top_k 83.5992 | 34492416 | – |
| 7 | – | – | 8.6395 | 311.2413 | – | – | – |
| 8 | – | – | 6.5152 | 347.2545 | – | – | – |
| 9 | – | – | 0.3807 | 105.9780 | – | 7372800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
