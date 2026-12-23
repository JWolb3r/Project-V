# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39631 | 0.71176 |
| 3 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40705 | 0.71459 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41379 | 0.73183 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40705 | 0.71459 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40705 | 0.71459 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41379 | 0.73183 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37256 | 0.71662 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40547 | 0.73249 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41379 | 0.73183 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41379 | 0.73183 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41050 | 0.73645 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41189 | 0.74874 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41379 | 0.73183 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41379 | 0.73183 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40316 | 0.69825 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36225 | 0.70782 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39161 | 0.72442 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39996 | 0.72761 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41085 | 0.73982 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41081 | 0.72435 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38069 | 0.71044 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41675 | 0.72605 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42354 | 0.72806 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41184 | 0.73887 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41854 | 0.72313 |
| 7 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32748 | 0.68381 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00502 | -0.00704 |
| 3 | – | 8 | paired | +0.02250 | -0.00367 |
| 4 | backward_elimination | 8 | paired | +0.02924 | +0.01357 |
| 4 | best_party | 8 | paired | +0.02250 | -0.00367 |
| 4 | cost_aware | 8 | paired | +0.02250 | -0.00367 |
| 4 | diversity_selection | 8 | paired | +0.02924 | +0.01357 |
| 4 | dynamic_selection | 8 | paired | -0.01199 | -0.00165 |
| 4 | equal_weights | 8 | paired | +0.02092 | +0.01423 |
| 4 | exhaustive_selection | 8 | paired | +0.02924 | +0.01357 |
| 4 | forward_selection | 8 | paired | +0.02924 | +0.01357 |
| 4 | learned_weights | 8 | paired | +0.02595 | +0.01819 |
| 4 | stacking | 8 | paired | +0.02734 | +0.03047 |
| 4 | threshold | 8 | paired | +0.02924 | +0.01357 |
| 4 | top_k | 8 | paired | +0.02924 | +0.01357 |
| 5 | backward_elimination | 7 | paired | +0.02414 | +0.00551 |
| 5 | best_party | 7 | paired | +0.01649 | -0.02059 |
| 5 | cost_aware | 7 | paired | +0.02414 | +0.00551 |
| 5 | diversity_selection | 7 | paired | +0.02414 | +0.00551 |
| 5 | dynamic_selection | 7 | paired | -0.02442 | -0.01102 |
| 5 | equal_weights | 7 | paired | +0.00493 | +0.00559 |
| 5 | exhaustive_selection | 7 | paired | +0.02414 | +0.00551 |
| 5 | forward_selection | 7 | paired | +0.02414 | +0.00551 |
| 5 | learned_weights | 7 | paired | +0.01329 | +0.00877 |
| 5 | stacking | 7 | paired | +0.02418 | +0.02099 |
| 5 | threshold | 7 | paired | +0.02414 | +0.00551 |
| 5 | top_k | 7 | paired | +0.02414 | +0.00551 |
| 6 | backward_elimination | 1 | paired | +0.02725 | +0.00433 |
| 6 | best_party | 1 | paired | +0.02725 | +0.00433 |
| 6 | cost_aware | 1 | paired | +0.02725 | +0.00433 |
| 6 | diversity_selection | 1 | paired | +0.02725 | +0.00433 |
| 6 | dynamic_selection | 1 | paired | -0.01060 | -0.00836 |
| 6 | equal_weights | 1 | paired | +0.02546 | +0.00725 |
| 6 | exhaustive_selection | 1 | paired | +0.02725 | +0.00433 |
| 6 | forward_selection | 1 | paired | +0.02725 | +0.00433 |
| 6 | learned_weights | 1 | paired | +0.03225 | +0.00926 |
| 6 | stacking | 1 | paired | +0.02055 | +0.02007 |
| 6 | threshold | 1 | paired | +0.02725 | +0.00433 |
| 6 | top_k | 1 | paired | +0.02725 | +0.00433 |
| 9 | – | 7 | paired | -0.05920 | -0.03502 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02688 | +0.00780 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02688 | +0.00780 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01056 | -0.01524 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02688 | +0.00780 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01567 | -0.00701 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02688 | +0.00780 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02688 | +0.00780 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02688 | +0.00780 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02402 | +0.02384 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02208 | -0.00664 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02383 | +0.01207 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02463 | +0.00206 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01710 | +0.00902 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7127 | 210.6923 | – | – | – |
| 2 | – | – | 0.2147 | 90.1864 | – | 3862528 | – |
| 3 | – | – | 0.2202 | 95.1608 | – | 3432448 | – |
| 4 | – | – | 1.6445 | – | backward_elimination 176.8492, best_party 87.3790, cost_aware 86.6620, diversity_selection 176.5379, dynamic_selection 264.3459, equal_weights 226.3814, exhaustive_selection 133.8906, forward_selection 154.7314, learned_weights 255.4084, stacking 258.2296, threshold 176.2675, top_k 175.4191 | 23597056 | – |
| 5 | – | – | 1.5085 | – | backward_elimination 168.6083, best_party 85.1381, cost_aware 170.8617, diversity_selection 172.8424, dynamic_selection 255.9368, equal_weights 256.1661, exhaustive_selection 171.1812, forward_selection 170.7761, learned_weights 238.0528, stacking 185.7158, threshold 143.0612, top_k 164.5377 | 26632192 | – |
| 6 | – | – | 1.3905 | – | backward_elimination 82.5614, best_party 79.4868, cost_aware 75.8675, diversity_selection 76.5469, dynamic_selection 223.1476, equal_weights 212.0208, exhaustive_selection 68.2665, forward_selection 69.1750, learned_weights 202.8148, stacking 175.4345, threshold 46.8749, top_k 43.4516 | 24481792 | – |
| 7 | – | – | 0.6722 | 207.4585 | – | – | – |
| 8 | – | – | 0.7461 | 203.8334 | – | – | – |
| 9 | – | – | 0.2040 | 97.1113 | – | 3997696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
