# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71851 | 0.99905 |
| 1 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76450 | 0.99916 |
| 1 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88877 | 0.99951 |
| 1 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 2 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89358 | 0.99953 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62763 | 0.99888 |
| 5 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73447 | 0.99909 |
| 5 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88199 | 0.99949 |
| 5 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 6 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88332 | 0.99946 |
| 7 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 9 | credit-card-fraud | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81801 | 0.99930 |
| 9 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71028 | 0.99903 |
| 9 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76450 | 0.99916 |
| 9 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81514 | 0.99928 |
| 9 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83019 | 0.99933 |
| 9 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79888 | 0.99925 |
| 9 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00474 | -0.00002 |
| 1 | best_party | 8 | paired | -0.00474 | -0.00002 |
| 1 | cost_aware | 8 | paired | -0.00474 | -0.00002 |
| 1 | diversity_selection | 8 | paired | -0.00474 | -0.00002 |
| 1 | dynamic_selection | 8 | paired | -0.17981 | -0.00049 |
| 1 | equal_weights | 8 | paired | -0.13383 | -0.00039 |
| 1 | exhaustive_selection | 8 | paired | -0.00474 | -0.00002 |
| 1 | forward_selection | 8 | paired | -0.00474 | -0.00002 |
| 1 | learned_weights | 8 | paired | -0.00956 | -0.00004 |
| 1 | stacking | 8 | paired | -0.01829 | -0.00005 |
| 1 | threshold | 8 | paired | -0.00474 | -0.00002 |
| 1 | top_k | 8 | paired | -0.00474 | -0.00002 |
| 2 | – | 8 | paired | -0.00474 | -0.00002 |
| 5 | backward_elimination | 3 | paired | -0.01500 | -0.00009 |
| 5 | best_party | 3 | paired | -0.01500 | -0.00009 |
| 5 | cost_aware | 3 | paired | -0.01500 | -0.00009 |
| 5 | diversity_selection | 3 | paired | -0.01500 | -0.00009 |
| 5 | dynamic_selection | 3 | paired | -0.27070 | -0.00067 |
| 5 | equal_weights | 3 | paired | -0.16386 | -0.00046 |
| 5 | exhaustive_selection | 3 | paired | -0.01500 | -0.00009 |
| 5 | forward_selection | 3 | paired | -0.01500 | -0.00009 |
| 5 | learned_weights | 3 | paired | -0.01500 | -0.00009 |
| 5 | stacking | 3 | paired | -0.01634 | -0.00005 |
| 5 | threshold | 3 | paired | -0.01500 | -0.00009 |
| 5 | top_k | 3 | paired | -0.01500 | -0.00009 |
| 6 | – | 3 | paired | -0.01500 | -0.00009 |
| 7 | – | 4 | paired | -0.07707 | -0.00025 |
| 9 | backward_elimination | 4 | paired | -0.08032 | -0.00025 |
| 9 | best_party | 4 | paired | -0.07707 | -0.00025 |
| 9 | cost_aware | 4 | paired | -0.07707 | -0.00025 |
| 9 | diversity_selection | 4 | paired | -0.07707 | -0.00025 |
| 9 | dynamic_selection | 4 | paired | -0.18804 | -0.00051 |
| 9 | equal_weights | 4 | paired | -0.13383 | -0.00039 |
| 9 | exhaustive_selection | 4 | paired | -0.07707 | -0.00025 |
| 9 | forward_selection | 4 | paired | -0.07707 | -0.00025 |
| 9 | learned_weights | 4 | paired | -0.08319 | -0.00026 |
| 9 | stacking | 4 | paired | -0.06813 | -0.00021 |
| 9 | threshold | 4 | paired | -0.09945 | -0.00030 |
| 9 | top_k | 4 | paired | -0.07707 | -0.00025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03973 | -0.00013 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03425 | -0.00011 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.21285 | -0.00056 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03592 | -0.00013 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03335 | -0.00012 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14384 | -0.00041 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.9127 | – | backward_elimination 4.3176, best_party 3.8746, cost_aware 4.8065, diversity_selection 5.8888, dynamic_selection 27.4319, equal_weights 36.9791, exhaustive_selection 5.3736, forward_selection 5.3546, learned_weights 20.4949, stacking 20.7322, threshold 3.9350, top_k 3.1335 | 9715712 | – |
| 2 | – | – | 0.2136 | 4.6389 | – | 8740864 | – |
| 3 | – | – | 0.5909 | 44.5253 | – | – | – |
| 4 | – | – | 0.6644 | 46.8311 | – | – | – |
| 5 | – | – | 6.0041 | – | backward_elimination 3.9487, best_party 2.6448, cost_aware 2.6754, diversity_selection 3.5557, dynamic_selection 29.5779, equal_weights 31.7138, exhaustive_selection 7.4298, forward_selection 6.0920, learned_weights 49.1467, stacking 48.3027, threshold 9.1272, top_k 4.9903 | 10465280 | – |
| 6 | – | – | 0.2022 | 4.6329 | – | 9605120 | – |
| 7 | – | – | 0.1946 | 5.9805 | – | 6971392 | – |
| 8 | – | – | 0.5786 | 44.5444 | – | – | – |
| 9 | – | – | 5.9152 | – | backward_elimination 28.4366, best_party 6.5780, cost_aware 10.9229, diversity_selection 7.6239, dynamic_selection 49.1534, equal_weights 41.5904, exhaustive_selection 7.8310, forward_selection 8.7235, learned_weights 47.5363, stacking 44.4253, threshold 26.3223, top_k 6.8960 | 9785344 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
