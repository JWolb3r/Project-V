# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30601 | 0.54942 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31453 | 0.66785 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32402 | 0.66679 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28746 | 0.64654 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29122 | 0.66494 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50195 | 0.70266 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34554 | 0.59986 |
| 4 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30453 | 0.55770 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30314 | 0.66882 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30118 | 0.57380 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30118 | 0.57380 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29796 | 0.66041 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30078 | 0.66794 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27640 | 0.64695 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30118 | 0.57380 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30118 | 0.57380 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29922 | 0.66958 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49103 | 0.70749 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27640 | 0.64695 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30118 | 0.57380 |
| 6 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29236 | 0.55982 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30333 | 0.66479 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30601 | 0.54942 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30601 | 0.54942 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29982 | 0.65243 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31476 | 0.66397 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28349 | 0.65029 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30333 | 0.66479 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30601 | 0.54942 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29213 | 0.66292 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50021 | 0.70874 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29982 | 0.65243 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30601 | 0.54942 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.19502 | -0.16274 |
| 3 | backward_elimination | 1 | paired | -0.18259 | -0.04637 |
| 3 | best_party | 1 | paired | -0.15158 | -0.11435 |
| 3 | cost_aware | 1 | paired | -0.15158 | -0.11435 |
| 3 | diversity_selection | 1 | paired | -0.15158 | -0.11435 |
| 3 | dynamic_selection | 1 | paired | -0.17310 | -0.04743 |
| 3 | equal_weights | 1 | paired | -0.20966 | -0.06767 |
| 3 | exhaustive_selection | 1 | paired | -0.15158 | -0.11435 |
| 3 | forward_selection | 1 | paired | -0.15158 | -0.11435 |
| 3 | learned_weights | 1 | paired | -0.20591 | -0.04928 |
| 3 | stacking | 1 | paired | +0.00483 | -0.01156 |
| 3 | threshold | 1 | paired | -0.15158 | -0.11435 |
| 3 | top_k | 1 | paired | -0.15158 | -0.11435 |
| 4 | – | 1 | paired | -0.19259 | -0.15652 |
| 5 | backward_elimination | 9 | paired | -0.19160 | -0.04609 |
| 5 | best_party | 9 | paired | -0.19357 | -0.14112 |
| 5 | cost_aware | 9 | paired | -0.19357 | -0.14112 |
| 5 | diversity_selection | 9 | paired | -0.19678 | -0.05450 |
| 5 | dynamic_selection | 9 | paired | -0.19397 | -0.04697 |
| 5 | equal_weights | 9 | paired | -0.21834 | -0.06797 |
| 5 | exhaustive_selection | 9 | paired | -0.19357 | -0.14112 |
| 5 | forward_selection | 9 | paired | -0.19357 | -0.14112 |
| 5 | learned_weights | 9 | paired | -0.19552 | -0.04533 |
| 5 | stacking | 9 | paired | -0.00371 | -0.00743 |
| 5 | threshold | 9 | paired | -0.21834 | -0.06797 |
| 5 | top_k | 9 | paired | -0.19357 | -0.14112 |
| 6 | – | 9 | paired | -0.20238 | -0.15509 |
| 8 | backward_elimination | 7 | paired | -0.19770 | -0.04737 |
| 8 | best_party | 7 | paired | -0.19502 | -0.16274 |
| 8 | cost_aware | 7 | paired | -0.19502 | -0.16274 |
| 8 | diversity_selection | 7 | paired | -0.20121 | -0.05973 |
| 8 | dynamic_selection | 7 | paired | -0.18627 | -0.04819 |
| 8 | equal_weights | 7 | paired | -0.21754 | -0.06187 |
| 8 | exhaustive_selection | 7 | paired | -0.19770 | -0.04737 |
| 8 | forward_selection | 7 | paired | -0.19502 | -0.16274 |
| 8 | learned_weights | 7 | paired | -0.20890 | -0.04924 |
| 8 | stacking | 7 | paired | -0.00082 | -0.00342 |
| 8 | threshold | 7 | paired | -0.20121 | -0.05973 |
| 8 | top_k | 7 | paired | -0.19502 | -0.16274 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19038 | -0.08068 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18319 | -0.07619 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19666 | -0.15812 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18445 | -0.04753 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19063 | -0.04661 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20344 | -0.04795 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21518 | -0.06584 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00010 | -0.00747 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18095 | -0.10094 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 108.0598 | 0.1869 | – | – | – |
| 2 | – | – | 0.0370 | 0.1632 | – | – | – |
| 3 | – | – | 35.3994 | – | backward_elimination 0.1834, best_party 0.0866, cost_aware 0.0998, diversity_selection 0.0966, dynamic_selection 0.2707, equal_weights 0.2229, exhaustive_selection 0.0849, forward_selection 0.0919, learned_weights 0.2503, stacking 0.2580, threshold 0.0788, top_k 0.0794 | – | – |
| 4 | – | – | 0.0373 | 0.1644 | – | – | – |
| 5 | – | – | 36.4482 | – | backward_elimination 0.0911, best_party 0.0799, cost_aware 0.0900, diversity_selection 0.1514, dynamic_selection 0.2346, equal_weights 0.2529, exhaustive_selection 0.0891, forward_selection 0.0813, learned_weights 0.2218, stacking 0.2296, threshold 0.2608, top_k 0.0817 | – | – |
| 6 | – | – | 0.0391 | 0.1633 | – | – | – |
| 7 | – | – | 110.2151 | 0.1894 | – | – | – |
| 8 | – | – | 38.5317 | – | backward_elimination 0.1577, best_party 0.0846, cost_aware 0.0858, diversity_selection 0.1562, dynamic_selection 0.2397, equal_weights 0.2276, exhaustive_selection 0.1580, forward_selection 0.0789, learned_weights 0.2279, stacking 0.2303, threshold 0.1769, top_k 0.0789 | – | – |
| 9 | – | – | 114.5625 | 0.1946 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
