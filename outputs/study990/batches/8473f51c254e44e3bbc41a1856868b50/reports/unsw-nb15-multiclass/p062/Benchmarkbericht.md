# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36323 | 0.72896 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37466 | 0.73827 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37487 | 0.74061 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41924 | 0.75916 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37466 | 0.73827 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39224 | 0.72866 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37454 | 0.74152 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36717 | 0.72791 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39018 | 0.74005 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.43700 | 0.75236 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41233 | 0.73811 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35212 | 0.73881 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36089 | 0.73978 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39352 | 0.74438 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.43838 | 0.75866 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42497 | 0.74754 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00640 | -0.01537 |
| 1 | best_party | 5 | paired | +0.00640 | -0.01537 |
| 1 | cost_aware | 5 | paired | +0.00640 | -0.01537 |
| 1 | diversity_selection | 5 | paired | +0.00640 | -0.01537 |
| 1 | dynamic_selection | 5 | paired | -0.02261 | -0.01507 |
| 1 | equal_weights | 5 | paired | -0.01119 | -0.00576 |
| 1 | exhaustive_selection | 5 | paired | +0.00640 | -0.01537 |
| 1 | forward_selection | 5 | paired | +0.00640 | -0.01537 |
| 1 | learned_weights | 5 | paired | -0.01097 | -0.00342 |
| 1 | stacking | 5 | paired | +0.03339 | +0.01513 |
| 1 | threshold | 5 | paired | -0.01119 | -0.00576 |
| 1 | top_k | 5 | paired | +0.00640 | -0.01537 |
| 2 | – | 8 | paired | +0.03195 | -0.00685 |
| 3 | – | 5 | paired | -0.01131 | -0.00251 |
| 4 | backward_elimination | 8 | paired | +0.03195 | -0.00685 |
| 4 | best_party | 8 | paired | +0.03195 | -0.00685 |
| 4 | cost_aware | 8 | paired | +0.03195 | -0.00685 |
| 4 | diversity_selection | 8 | paired | +0.03195 | -0.00685 |
| 4 | dynamic_selection | 8 | paired | -0.01321 | -0.01705 |
| 4 | equal_weights | 8 | paired | +0.00979 | -0.00491 |
| 4 | exhaustive_selection | 8 | paired | +0.03195 | -0.00685 |
| 4 | forward_selection | 8 | paired | +0.03195 | -0.00685 |
| 4 | learned_weights | 8 | paired | +0.03195 | -0.00685 |
| 4 | stacking | 8 | paired | +0.05661 | +0.00740 |
| 4 | threshold | 8 | paired | +0.03195 | -0.00685 |
| 4 | top_k | 8 | paired | +0.03195 | -0.00685 |
| 6 | – | 7 | paired | -0.02370 | -0.00643 |
| 9 | backward_elimination | 7 | paired | +0.04915 | +0.00231 |
| 9 | best_party | 7 | paired | +0.04915 | +0.00231 |
| 9 | cost_aware | 7 | paired | +0.04915 | +0.00231 |
| 9 | diversity_selection | 7 | paired | +0.04915 | +0.00231 |
| 9 | dynamic_selection | 7 | paired | -0.01493 | -0.00545 |
| 9 | equal_weights | 7 | paired | +0.01770 | -0.00085 |
| 9 | exhaustive_selection | 7 | paired | +0.04915 | +0.00231 |
| 9 | forward_selection | 7 | paired | +0.04915 | +0.00231 |
| 9 | learned_weights | 7 | paired | +0.04915 | +0.00231 |
| 9 | stacking | 7 | paired | +0.06256 | +0.01343 |
| 9 | threshold | 7 | paired | +0.04915 | +0.00231 |
| 9 | top_k | 7 | paired | +0.04915 | +0.00231 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05086 | +0.01199 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00544 | -0.00384 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00102 | -0.00526 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02330 | -0.00343 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02917 | -0.00664 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02338 | -0.00265 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01692 | -0.01252 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.1325 | – | backward_elimination 3.0505, best_party 3.6079, cost_aware 3.0561, diversity_selection 3.5502, dynamic_selection 7.3528, equal_weights 7.3767, exhaustive_selection 5.4194, forward_selection 3.2964, learned_weights 6.4923, stacking 7.8127, threshold 7.4120, top_k 3.5955 | 25350144 | – |
| 2 | – | – | 0.3394 | 2.9806 | – | 3284992 | – |
| 3 | – | – | 0.2188 | 4.1813 | – | 3624960 | – |
| 4 | – | – | 19.3010 | – | backward_elimination 3.4705, best_party 2.2445, cost_aware 3.8055, diversity_selection 2.7302, dynamic_selection 6.7065, equal_weights 6.8019, exhaustive_selection 2.8571, forward_selection 2.5013, learned_weights 6.3607, stacking 7.1396, threshold 3.8157, top_k 3.2089 | 24260608 | – |
| 5 | – | – | 10.9158 | 5.1063 | – | – | – |
| 6 | – | – | 0.3756 | 5.6869 | – | 3125248 | – |
| 7 | – | – | 12.9430 | 4.1699 | – | – | – |
| 8 | – | – | 12.8113 | 3.8810 | – | – | – |
| 9 | – | – | 21.2618 | – | backward_elimination 3.1409, best_party 2.7385, cost_aware 2.6155, diversity_selection 2.6153, dynamic_selection 6.8948, equal_weights 6.4739, exhaustive_selection 2.7252, forward_selection 2.9044, learned_weights 7.1368, stacking 7.4708, threshold 3.0097, top_k 2.7737 | 25276416 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
