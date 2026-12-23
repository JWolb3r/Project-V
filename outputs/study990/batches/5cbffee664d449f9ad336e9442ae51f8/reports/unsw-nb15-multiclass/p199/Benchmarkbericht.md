# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31568 | 0.67304 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34250 | 0.69643 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38178 | 0.71967 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37149 | 0.72846 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 4 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38233 | 0.71558 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34200 | 0.69814 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37093 | 0.71604 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40420 | 0.73307 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39502 | 0.74065 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40200 | 0.72894 |
| 6 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38463 | 0.72688 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38995 | 0.70398 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38995 | 0.70398 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38463 | 0.72688 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33906 | 0.70693 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36933 | 0.72905 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38463 | 0.72688 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38463 | 0.72688 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38838 | 0.73485 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40264 | 0.75066 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38463 | 0.72688 |
| 7 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38463 | 0.72688 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37341 | 0.70984 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00896 | -0.00322 |
| 1 | best_party | 2 | paired | -0.00896 | -0.00322 |
| 1 | cost_aware | 2 | paired | -0.00896 | -0.00322 |
| 1 | diversity_selection | 2 | paired | -0.00896 | -0.00322 |
| 1 | dynamic_selection | 2 | paired | -0.07562 | -0.04576 |
| 1 | equal_weights | 2 | paired | -0.04879 | -0.02237 |
| 1 | exhaustive_selection | 2 | paired | -0.00896 | -0.00322 |
| 1 | forward_selection | 2 | paired | -0.00896 | -0.00322 |
| 1 | learned_weights | 2 | paired | -0.00951 | +0.00087 |
| 1 | stacking | 2 | paired | -0.01980 | +0.00966 |
| 1 | threshold | 2 | paired | -0.00896 | -0.00322 |
| 1 | top_k | 2 | paired | -0.00896 | -0.00322 |
| 3 | – | 8 | paired | +0.01745 | +0.01068 |
| 4 | – | 2 | paired | -0.00896 | -0.00322 |
| 5 | backward_elimination | 8 | paired | +0.01745 | +0.01068 |
| 5 | best_party | 8 | paired | +0.01745 | +0.01068 |
| 5 | cost_aware | 8 | paired | +0.01745 | +0.01068 |
| 5 | diversity_selection | 8 | paired | +0.01745 | +0.01068 |
| 5 | dynamic_selection | 8 | paired | -0.04255 | -0.02012 |
| 5 | equal_weights | 8 | paired | -0.01362 | -0.00222 |
| 5 | exhaustive_selection | 8 | paired | +0.01745 | +0.01068 |
| 5 | forward_selection | 8 | paired | +0.01745 | +0.01068 |
| 5 | learned_weights | 8 | paired | +0.01965 | +0.01481 |
| 5 | stacking | 8 | paired | +0.01047 | +0.02238 |
| 5 | threshold | 8 | paired | +0.01745 | +0.01068 |
| 5 | top_k | 8 | paired | +0.01745 | +0.01068 |
| 7 | backward_elimination | 6 | paired | -0.00204 | +0.00805 |
| 7 | best_party | 6 | paired | +0.00327 | -0.01486 |
| 7 | cost_aware | 6 | paired | +0.00327 | -0.01486 |
| 7 | diversity_selection | 6 | paired | -0.00204 | +0.00805 |
| 7 | dynamic_selection | 6 | paired | -0.04761 | -0.01190 |
| 7 | equal_weights | 6 | paired | -0.01734 | +0.01022 |
| 7 | exhaustive_selection | 6 | paired | -0.00204 | +0.00805 |
| 7 | forward_selection | 6 | paired | -0.00204 | +0.00805 |
| 7 | learned_weights | 6 | paired | +0.00171 | +0.01602 |
| 7 | stacking | 6 | paired | +0.01597 | +0.03183 |
| 7 | threshold | 6 | paired | -0.00204 | +0.00805 |
| 7 | top_k | 6 | paired | -0.00204 | +0.00805 |
| 9 | – | 6 | paired | -0.01326 | -0.00899 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00215 | +0.00517 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00395 | +0.01057 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02658 | -0.00479 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00392 | -0.00247 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00221 | +0.02129 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00215 | +0.00517 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00392 | -0.00247 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00159 | -0.00051 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00215 | +0.00517 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05526 | -0.02593 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00215 | +0.00517 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00215 | +0.00517 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00215 | +0.00517 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2424 | – | backward_elimination 87.9750, best_party 87.0480, cost_aware 87.2769, diversity_selection 91.8717, dynamic_selection 217.7123, equal_weights 221.9822, exhaustive_selection 88.5421, forward_selection 86.4810, learned_weights 263.2330, stacking 272.1268, threshold 88.2421, top_k 88.0844 | 24027136 | – |
| 2 | – | – | 0.6616 | 203.8046 | – | – | – |
| 3 | – | – | 0.2046 | 96.1222 | – | 3796992 | – |
| 4 | – | – | 0.2235 | 90.9435 | – | 4079616 | – |
| 5 | – | – | 1.5542 | – | backward_elimination 84.6195, best_party 87.9825, cost_aware 85.0302, diversity_selection 82.9208, dynamic_selection 253.8804, equal_weights 257.2721, exhaustive_selection 87.5282, forward_selection 87.0618, learned_weights 259.4151, stacking 255.5150, threshold 81.4398, top_k 65.8294 | 24383488 | – |
| 6 | – | – | 0.6531 | 202.3051 | – | – | – |
| 7 | – | – | 1.3987 | – | backward_elimination 125.3649, best_party 59.7040, cost_aware 63.3896, diversity_selection 166.1186, dynamic_selection 236.3734, equal_weights 217.6446, exhaustive_selection 142.4812, forward_selection 132.1284, learned_weights 200.9853, stacking 197.1541, threshold 116.6718, top_k 105.9738 | 26890240 | – |
| 8 | – | – | 0.7361 | 226.0300 | – | – | – |
| 9 | – | – | 0.2020 | 98.2380 | – | 4251648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
