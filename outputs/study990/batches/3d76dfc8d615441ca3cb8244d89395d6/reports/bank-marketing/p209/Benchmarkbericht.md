# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47088 | 0.88322 |
| 3 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47750 | 0.88367 |
| 3 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 3 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49054 | 0.88488 |
| 3 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55005 | 0.88842 |
| 3 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53736 | 0.88687 |
| 3 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59008 | 0.88875 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 5 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46991 | 0.88311 |
| 5 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48592 | 0.88444 |
| 5 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55182 | 0.88654 |
| 5 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 5 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 6 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 6 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46987 | 0.88300 |
| 6 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48691 | 0.88466 |
| 6 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56276 | 0.88831 |
| 6 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 6 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 7 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61652 | 0.88157 |
| 8 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61756 | 0.88676 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.02383 | +0.00221 |
| 3 | backward_elimination | 9 | paired | -0.02383 | +0.00221 |
| 3 | best_party | 9 | paired | -0.02383 | +0.00221 |
| 3 | cost_aware | 9 | paired | -0.02383 | +0.00221 |
| 3 | diversity_selection | 9 | paired | -0.02383 | +0.00221 |
| 3 | dynamic_selection | 9 | paired | -0.14304 | -0.00332 |
| 3 | equal_weights | 9 | paired | -0.13641 | -0.00288 |
| 3 | exhaustive_selection | 9 | paired | -0.02383 | +0.00221 |
| 3 | forward_selection | 9 | paired | -0.02383 | +0.00221 |
| 3 | learned_weights | 9 | paired | -0.12337 | -0.00166 |
| 3 | stacking | 9 | paired | -0.06386 | +0.00188 |
| 3 | threshold | 9 | paired | -0.07655 | +0.00033 |
| 3 | top_k | 9 | paired | -0.02383 | +0.00221 |
| 5 | backward_elimination | 4 | paired | -0.00988 | -0.00553 |
| 5 | best_party | 4 | paired | -0.00988 | -0.00553 |
| 5 | cost_aware | 4 | paired | -0.00988 | -0.00553 |
| 5 | diversity_selection | 4 | paired | -0.00988 | -0.00553 |
| 5 | dynamic_selection | 4 | paired | -0.15746 | -0.00409 |
| 5 | equal_weights | 4 | paired | -0.15649 | -0.00398 |
| 5 | exhaustive_selection | 4 | paired | -0.00988 | -0.00553 |
| 5 | forward_selection | 4 | paired | -0.00988 | -0.00553 |
| 5 | learned_weights | 4 | paired | -0.14047 | -0.00265 |
| 5 | stacking | 4 | paired | -0.07458 | -0.00055 |
| 5 | threshold | 4 | paired | -0.00988 | -0.00553 |
| 5 | top_k | 4 | paired | -0.00988 | -0.00553 |
| 6 | backward_elimination | 1 | paired | +0.00273 | +0.00188 |
| 6 | best_party | 1 | paired | +0.00273 | +0.00188 |
| 6 | cost_aware | 1 | paired | +0.00273 | +0.00188 |
| 6 | diversity_selection | 1 | paired | +0.00273 | +0.00188 |
| 6 | dynamic_selection | 1 | paired | -0.14590 | -0.00188 |
| 6 | equal_weights | 1 | paired | -0.14496 | -0.00188 |
| 6 | exhaustive_selection | 1 | paired | +0.00273 | +0.00188 |
| 6 | forward_selection | 1 | paired | +0.00273 | +0.00188 |
| 6 | learned_weights | 1 | paired | -0.12792 | -0.00022 |
| 6 | stacking | 1 | paired | -0.05207 | +0.00343 |
| 6 | threshold | 1 | paired | +0.00273 | +0.00188 |
| 6 | top_k | 1 | paired | +0.00273 | +0.00188 |
| 7 | – | 4 | paired | -0.00988 | -0.00553 |
| 8 | – | 1 | paired | +0.00273 | +0.00188 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13059 | -0.00151 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06350 | +0.00159 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02790 | -0.00111 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14595 | -0.00291 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14880 | -0.00310 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01032 | -0.00048 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1780 | 1.7807 | – | – | – |
| 2 | – | – | 0.0420 | 0.6435 | – | 36864 | – |
| 3 | – | – | 0.6480 | – | backward_elimination 0.4989, best_party 0.4670, cost_aware 0.5227, diversity_selection 0.4982, dynamic_selection 2.0073, equal_weights 2.2272, exhaustive_selection 0.6275, forward_selection 0.4303, learned_weights 2.1205, stacking 2.3396, threshold 1.1160, top_k 0.6902 | 6672384 | – |
| 4 | – | – | 0.1563 | 1.7801 | – | – | – |
| 5 | – | – | 0.7419 | – | backward_elimination 0.1480, best_party 0.2103, cost_aware 0.1987, diversity_selection 0.2284, dynamic_selection 2.9986, equal_weights 2.4605, exhaustive_selection 0.1965, forward_selection 0.1952, learned_weights 2.5343, stacking 2.3124, threshold 0.1606, top_k 0.1383 | 5410816 | – |
| 6 | – | – | 0.8260 | – | backward_elimination 0.1408, best_party 0.1564, cost_aware 0.1560, diversity_selection 0.1444, dynamic_selection 1.7933, equal_weights 1.8075, exhaustive_selection 0.1472, forward_selection 0.1666, learned_weights 3.2115, stacking 3.5034, threshold 0.1628, top_k 0.1522 | 6651904 | – |
| 7 | – | – | 0.0427 | 0.3000 | – | 413696 | – |
| 8 | – | – | 0.0523 | 0.3556 | – | 167936 | – |
| 9 | – | – | 0.1834 | 1.5186 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
