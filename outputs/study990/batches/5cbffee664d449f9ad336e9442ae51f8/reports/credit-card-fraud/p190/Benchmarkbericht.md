# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 3 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56219 | 0.99877 |
| 3 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56219 | 0.99877 |
| 3 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88082 | 0.99947 |
| 3 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 4 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67557 | 0.99896 |
| 4 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67557 | 0.99896 |
| 4 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83019 | 0.99933 |
| 4 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60685 | 0.99884 |
| 7 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60685 | 0.99884 |
| 7 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 7 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87486 | 0.99944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.02264 | +0.00009 |
| 3 | backward_elimination | 8 | paired | +0.00615 | +0.00002 |
| 3 | best_party | 8 | paired | +0.00615 | +0.00002 |
| 3 | cost_aware | 8 | paired | +0.00615 | +0.00002 |
| 3 | diversity_selection | 8 | paired | +0.00615 | +0.00002 |
| 3 | dynamic_selection | 8 | paired | -0.33613 | -0.00077 |
| 3 | equal_weights | 8 | paired | -0.33613 | -0.00077 |
| 3 | exhaustive_selection | 8 | paired | +0.00615 | +0.00002 |
| 3 | forward_selection | 8 | paired | +0.00615 | +0.00002 |
| 3 | learned_weights | 8 | paired | +0.00615 | +0.00002 |
| 3 | stacking | 8 | paired | -0.01750 | -0.00007 |
| 3 | threshold | 8 | paired | +0.00615 | +0.00002 |
| 3 | top_k | 8 | paired | +0.00615 | +0.00002 |
| 4 | backward_elimination | 5 | paired | -0.02346 | -0.00011 |
| 4 | best_party | 5 | paired | -0.02346 | -0.00011 |
| 4 | cost_aware | 5 | paired | -0.02346 | -0.00011 |
| 4 | diversity_selection | 5 | paired | -0.02346 | -0.00011 |
| 4 | dynamic_selection | 5 | paired | -0.22276 | -0.00058 |
| 4 | equal_weights | 5 | paired | -0.22276 | -0.00058 |
| 4 | exhaustive_selection | 5 | paired | -0.02346 | -0.00011 |
| 4 | forward_selection | 5 | paired | -0.02346 | -0.00011 |
| 4 | learned_weights | 5 | paired | -0.02346 | -0.00011 |
| 4 | stacking | 5 | paired | -0.06813 | -0.00021 |
| 4 | threshold | 5 | paired | -0.02346 | -0.00011 |
| 4 | top_k | 5 | paired | -0.02346 | -0.00011 |
| 6 | – | 8 | paired | +0.00615 | +0.00002 |
| 7 | backward_elimination | 1 | paired | +0.02264 | +0.00009 |
| 7 | best_party | 1 | paired | +0.02264 | +0.00009 |
| 7 | cost_aware | 1 | paired | +0.02264 | +0.00009 |
| 7 | diversity_selection | 1 | paired | +0.02264 | +0.00009 |
| 7 | dynamic_selection | 1 | paired | -0.29147 | -0.00070 |
| 7 | equal_weights | 1 | paired | -0.29147 | -0.00070 |
| 7 | exhaustive_selection | 1 | paired | +0.02264 | +0.00009 |
| 7 | forward_selection | 1 | paired | +0.02264 | +0.00009 |
| 7 | learned_weights | 1 | paired | +0.02264 | +0.00009 |
| 7 | stacking | 1 | paired | -0.02346 | -0.00007 |
| 7 | threshold | 1 | paired | +0.02264 | +0.00009 |
| 7 | top_k | 1 | paired | +0.02264 | +0.00009 |
| 9 | – | 5 | paired | -0.02346 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.28345 | -0.00068 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03636 | -0.00012 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.28345 | -0.00068 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7807 | 46.7229 | – | – | – |
| 2 | – | – | 0.4230 | 90.9800 | – | 8011776 | – |
| 3 | – | – | 5.2501 | – | backward_elimination 94.3961, best_party 95.6223, cost_aware 126.4240, diversity_selection 131.4425, dynamic_selection 384.0110, equal_weights 380.5311, exhaustive_selection 133.7638, forward_selection 133.5065, learned_weights 377.6105, stacking 386.5140, threshold 126.3083, top_k 121.0430 | 10444800 | – |
| 4 | – | – | 5.5485 | – | backward_elimination 105.6493, best_party 111.2655, cost_aware 103.1925, diversity_selection 108.0414, dynamic_selection 375.1786, equal_weights 326.9196, exhaustive_selection 82.2982, forward_selection 90.6649, learned_weights 370.7644, stacking 366.7295, threshold 106.6045, top_k 110.5845 | 9805824 | – |
| 5 | – | – | 0.8193 | 55.3836 | – | – | – |
| 6 | – | – | 0.4174 | 113.0931 | – | 6488064 | – |
| 7 | – | – | 5.7636 | – | backward_elimination 116.3967, best_party 107.5375, cost_aware 111.2730, diversity_selection 103.5972, dynamic_selection 361.9094, equal_weights 363.0263, exhaustive_selection 101.7177, forward_selection 100.8931, learned_weights 375.4592, stacking 360.5345, threshold 107.5171, top_k 114.1581 | 9703424 | – |
| 8 | – | – | 0.8174 | 48.2308 | – | – | – |
| 9 | – | – | 0.5138 | 90.2842 | – | 7958528 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
