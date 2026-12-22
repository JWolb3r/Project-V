# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77864 | 0.99919 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85818 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87195 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87195 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87678 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52565 | 0.99872 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74249 | 0.99907 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86205 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87865 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70176 | 0.99896 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84129 | 0.99932 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86704 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00770 | +0.00004 |
| 2 | backward_elimination | 4 | paired | +0.00770 | +0.00004 |
| 2 | best_party | 4 | paired | +0.00770 | +0.00004 |
| 2 | cost_aware | 4 | paired | +0.00770 | +0.00004 |
| 2 | diversity_selection | 4 | paired | +0.00770 | +0.00004 |
| 2 | dynamic_selection | 4 | paired | -0.09044 | -0.00021 |
| 2 | equal_weights | 4 | paired | -0.01090 | +0.00000 |
| 2 | exhaustive_selection | 4 | paired | +0.00770 | +0.00004 |
| 2 | forward_selection | 4 | paired | +0.00770 | +0.00004 |
| 2 | learned_weights | 4 | paired | +0.00287 | +0.00002 |
| 2 | stacking | 4 | paired | +0.00287 | +0.00002 |
| 2 | threshold | 4 | paired | +0.00770 | +0.00004 |
| 2 | top_k | 4 | paired | +0.00770 | +0.00004 |
| 3 | – | 8 | paired | +0.00000 | +0.00000 |
| 6 | – | 5 | paired | +0.00957 | +0.00004 |
| 7 | backward_elimination | 5 | paired | +0.00957 | +0.00004 |
| 7 | best_party | 5 | paired | +0.00957 | +0.00004 |
| 7 | cost_aware | 5 | paired | +0.00957 | +0.00004 |
| 7 | diversity_selection | 5 | paired | +0.00957 | +0.00004 |
| 7 | dynamic_selection | 5 | paired | -0.34343 | -0.00068 |
| 7 | equal_weights | 5 | paired | -0.12660 | -0.00033 |
| 7 | exhaustive_selection | 5 | paired | +0.00957 | +0.00004 |
| 7 | forward_selection | 5 | paired | +0.00957 | +0.00004 |
| 7 | learned_weights | 5 | paired | +0.00957 | +0.00004 |
| 7 | stacking | 5 | paired | -0.00703 | -0.00002 |
| 7 | threshold | 5 | paired | +0.00957 | +0.00004 |
| 7 | top_k | 5 | paired | +0.00957 | +0.00004 |
| 9 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 8 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 8 | paired | -0.16732 | -0.00044 |
| 9 | equal_weights | 8 | paired | -0.02779 | -0.00009 |
| 9 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 8 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 8 | paired | -0.00204 | +0.00000 |
| 9 | threshold | 8 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 8 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05509 | -0.00014 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.20040 | -0.00044 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00207 | +0.00000 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00414 | +0.00002 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0140 | 0.1381 | – | – | – |
| 2 | – | – | 2.1916 | – | backward_elimination 0.0951, best_party 0.0862, cost_aware 0.0896, diversity_selection 0.0927, dynamic_selection 0.1862, equal_weights 0.2119, exhaustive_selection 0.0895, forward_selection 0.0917, learned_weights 0.1954, stacking 0.1892, threshold 0.0940, top_k 0.0941 | – | – |
| 3 | – | – | 0.0141 | 0.1363 | – | – | – |
| 4 | – | – | 2.5610 | 0.1682 | – | – | – |
| 5 | – | – | 1.9458 | 0.1432 | – | – | – |
| 6 | – | – | 0.0138 | 0.1318 | – | – | – |
| 7 | – | – | 2.0348 | – | backward_elimination 0.1138, best_party 0.1077, cost_aware 0.0873, diversity_selection 0.0919, dynamic_selection 0.1751, equal_weights 0.1637, exhaustive_selection 0.0841, forward_selection 0.0832, learned_weights 0.1634, stacking 0.1611, threshold 0.0836, top_k 0.0842 | – | – |
| 8 | – | – | 2.0090 | 0.1648 | – | – | – |
| 9 | – | – | 2.3603 | – | backward_elimination 0.0892, best_party 0.0864, cost_aware 0.1050, diversity_selection 0.0861, dynamic_selection 0.1782, equal_weights 0.1786, exhaustive_selection 0.0874, forward_selection 0.0825, learned_weights 0.1731, stacking 0.1672, threshold 0.0891, top_k 0.1061 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
