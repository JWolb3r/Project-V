# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52565 | 0.99872 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.74249 | 0.99907 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86205 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87865 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.77864 | 0.99919 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85818 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87195 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87195 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70176 | 0.99896 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84129 | 0.99932 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87678 | 0.99944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00000 | +0.00000 |
| 2 | – | 4 | paired | +0.00957 | +0.00004 |
| 5 | backward_elimination | 4 | paired | +0.00957 | +0.00004 |
| 5 | best_party | 4 | paired | +0.00957 | +0.00004 |
| 5 | cost_aware | 4 | paired | +0.00957 | +0.00004 |
| 5 | diversity_selection | 4 | paired | +0.00957 | +0.00004 |
| 5 | dynamic_selection | 4 | paired | -0.34343 | -0.00068 |
| 5 | equal_weights | 4 | paired | -0.12660 | -0.00033 |
| 5 | exhaustive_selection | 4 | paired | +0.00957 | +0.00004 |
| 5 | forward_selection | 4 | paired | +0.00957 | +0.00004 |
| 5 | learned_weights | 4 | paired | +0.00957 | +0.00004 |
| 5 | stacking | 4 | paired | -0.00703 | -0.00002 |
| 5 | threshold | 4 | paired | +0.00957 | +0.00004 |
| 5 | top_k | 4 | paired | +0.00957 | +0.00004 |
| 6 | backward_elimination | 3 | paired | +0.00770 | +0.00004 |
| 6 | best_party | 3 | paired | +0.00770 | +0.00004 |
| 6 | cost_aware | 3 | paired | +0.00770 | +0.00004 |
| 6 | diversity_selection | 3 | paired | +0.00770 | +0.00004 |
| 6 | dynamic_selection | 3 | paired | -0.09044 | -0.00021 |
| 6 | equal_weights | 3 | paired | -0.01090 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | +0.00770 | +0.00004 |
| 6 | forward_selection | 3 | paired | +0.00770 | +0.00004 |
| 6 | learned_weights | 3 | paired | +0.00287 | +0.00002 |
| 6 | stacking | 3 | paired | +0.00287 | +0.00002 |
| 6 | threshold | 3 | paired | +0.00770 | +0.00004 |
| 6 | top_k | 3 | paired | +0.00770 | +0.00004 |
| 8 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 7 | paired | -0.16732 | -0.00044 |
| 8 | equal_weights | 7 | paired | -0.02779 | -0.00009 |
| 8 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 7 | paired | -0.00204 | +0.00000 |
| 8 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 9 | – | 3 | paired | +0.00770 | +0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00414 | +0.00002 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00207 | +0.00000 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.20040 | -0.00044 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05509 | -0.00014 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00576 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0138 | 0.1308 | – | – | – |
| 2 | – | – | 0.0163 | 0.2068 | – | – | – |
| 3 | – | – | 2.0882 | 0.1512 | – | – | – |
| 4 | – | – | 1.9259 | 0.1373 | – | – | – |
| 5 | – | – | 1.9632 | – | backward_elimination 0.0960, best_party 0.0953, cost_aware 0.0948, diversity_selection 0.0869, dynamic_selection 0.1945, equal_weights 0.1763, exhaustive_selection 0.0948, forward_selection 0.1098, learned_weights 0.2022, stacking 0.2180, threshold 0.1129, top_k 0.1085 | – | – |
| 6 | – | – | 2.0313 | – | backward_elimination 0.0876, best_party 0.0858, cost_aware 0.0839, diversity_selection 0.0838, dynamic_selection 0.1661, equal_weights 0.1614, exhaustive_selection 0.0795, forward_selection 0.0826, learned_weights 0.1653, stacking 0.1677, threshold 0.0853, top_k 0.0881 | – | – |
| 7 | – | – | 2.0802 | 0.1660 | – | – | – |
| 8 | – | – | 2.2129 | – | backward_elimination 0.0872, best_party 0.0872, cost_aware 0.0870, diversity_selection 0.0873, dynamic_selection 0.1771, equal_weights 0.1734, exhaustive_selection 0.0860, forward_selection 0.1048, learned_weights 0.1706, stacking 0.1666, threshold 0.0792, top_k 0.0834 | – | – |
| 9 | – | – | 0.0165 | 0.1449 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
