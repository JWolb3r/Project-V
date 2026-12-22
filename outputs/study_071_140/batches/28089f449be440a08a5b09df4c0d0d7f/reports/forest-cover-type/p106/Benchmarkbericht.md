# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30333 | 0.66479 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30601 | 0.54942 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30601 | 0.54942 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29982 | 0.65243 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31476 | 0.66397 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28349 | 0.65029 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30333 | 0.66479 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30601 | 0.54942 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29213 | 0.66292 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50021 | 0.70874 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29982 | 0.65243 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30601 | 0.54942 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30314 | 0.66882 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30118 | 0.57380 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30118 | 0.57380 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29796 | 0.66041 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30078 | 0.66794 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27640 | 0.64695 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30118 | 0.57380 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30118 | 0.57380 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29922 | 0.66958 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49103 | 0.70749 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27640 | 0.64695 |
| 3 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30118 | 0.57380 |
| 4 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30453 | 0.55770 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30601 | 0.54942 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31453 | 0.66785 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32402 | 0.66679 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28746 | 0.64654 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29122 | 0.66494 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50195 | 0.70266 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34554 | 0.59986 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29236 | 0.55982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.19770 | -0.04737 |
| 2 | best_party | 7 | paired | -0.19502 | -0.16274 |
| 2 | cost_aware | 7 | paired | -0.19502 | -0.16274 |
| 2 | diversity_selection | 7 | paired | -0.20121 | -0.05973 |
| 2 | dynamic_selection | 7 | paired | -0.18627 | -0.04819 |
| 2 | equal_weights | 7 | paired | -0.21754 | -0.06187 |
| 2 | exhaustive_selection | 7 | paired | -0.19770 | -0.04737 |
| 2 | forward_selection | 7 | paired | -0.19502 | -0.16274 |
| 2 | learned_weights | 7 | paired | -0.20890 | -0.04924 |
| 2 | stacking | 7 | paired | -0.00082 | -0.00342 |
| 2 | threshold | 7 | paired | -0.20121 | -0.05973 |
| 2 | top_k | 7 | paired | -0.19502 | -0.16274 |
| 3 | backward_elimination | 8 | paired | -0.19160 | -0.04609 |
| 3 | best_party | 8 | paired | -0.19357 | -0.14112 |
| 3 | cost_aware | 8 | paired | -0.19357 | -0.14112 |
| 3 | diversity_selection | 8 | paired | -0.19678 | -0.05450 |
| 3 | dynamic_selection | 8 | paired | -0.19397 | -0.04697 |
| 3 | equal_weights | 8 | paired | -0.21834 | -0.06797 |
| 3 | exhaustive_selection | 8 | paired | -0.19357 | -0.14112 |
| 3 | forward_selection | 8 | paired | -0.19357 | -0.14112 |
| 3 | learned_weights | 8 | paired | -0.19552 | -0.04533 |
| 3 | stacking | 8 | paired | -0.00371 | -0.00743 |
| 3 | threshold | 8 | paired | -0.21834 | -0.06797 |
| 3 | top_k | 8 | paired | -0.19357 | -0.14112 |
| 4 | – | 1 | paired | -0.19259 | -0.15652 |
| 5 | – | 7 | paired | -0.19502 | -0.16274 |
| 6 | backward_elimination | 1 | paired | -0.18259 | -0.04637 |
| 6 | best_party | 1 | paired | -0.15158 | -0.11435 |
| 6 | cost_aware | 1 | paired | -0.15158 | -0.11435 |
| 6 | diversity_selection | 1 | paired | -0.15158 | -0.11435 |
| 6 | dynamic_selection | 1 | paired | -0.17310 | -0.04743 |
| 6 | equal_weights | 1 | paired | -0.20966 | -0.06767 |
| 6 | exhaustive_selection | 1 | paired | -0.15158 | -0.11435 |
| 6 | forward_selection | 1 | paired | -0.15158 | -0.11435 |
| 6 | learned_weights | 1 | paired | -0.20591 | -0.04928 |
| 6 | stacking | 1 | paired | +0.00483 | -0.01156 |
| 6 | threshold | 1 | paired | -0.15158 | -0.11435 |
| 6 | top_k | 1 | paired | -0.15158 | -0.11435 |
| 9 | – | 8 | paired | -0.20238 | -0.15509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19063 | -0.04661 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19666 | -0.15812 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18319 | -0.07619 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20344 | -0.04795 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19038 | -0.08068 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00010 | -0.00747 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18445 | -0.04753 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18095 | -0.10094 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21518 | -0.06584 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18006 | -0.13940 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 107.1190 | 0.1989 | – | – | – |
| 2 | – | – | 39.8219 | – | backward_elimination 0.1948, best_party 0.0905, cost_aware 0.0880, diversity_selection 0.1565, dynamic_selection 0.2645, equal_weights 0.2313, exhaustive_selection 0.1711, forward_selection 0.0843, learned_weights 0.2271, stacking 0.2315, threshold 0.1684, top_k 0.0795 | – | – |
| 3 | – | – | 37.0588 | – | backward_elimination 0.0857, best_party 0.0787, cost_aware 0.0846, diversity_selection 0.1702, dynamic_selection 0.2386, equal_weights 0.2416, exhaustive_selection 0.0798, forward_selection 0.0875, learned_weights 0.2532, stacking 0.2322, threshold 0.2316, top_k 0.0857 | – | – |
| 4 | – | – | 0.0282 | 0.1664 | – | – | – |
| 5 | – | – | 0.0264 | 0.1712 | – | – | – |
| 6 | – | – | 35.1797 | – | backward_elimination 0.1687, best_party 0.0800, cost_aware 0.0801, diversity_selection 0.0796, dynamic_selection 0.2410, equal_weights 0.2480, exhaustive_selection 0.0838, forward_selection 0.0849, learned_weights 0.2334, stacking 0.2304, threshold 0.0840, top_k 0.0920 | – | – |
| 7 | – | – | 109.1193 | 0.2040 | – | – | – |
| 8 | – | – | 114.2625 | 0.1895 | – | – | – |
| 9 | – | – | 0.0394 | 0.1835 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
