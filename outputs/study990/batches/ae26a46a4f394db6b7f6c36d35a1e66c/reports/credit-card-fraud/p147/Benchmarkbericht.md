# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 2 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82011 | 0.99919 |
| 3 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76091 | 0.99888 |
| 4 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87390 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83867 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73447 | 0.99909 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77864 | 0.99919 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83316 | 0.99930 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86051 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85027 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85330 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.03296 | -0.00005 |
| 1 | best_party | 7 | paired | +0.02450 | +0.00012 |
| 1 | cost_aware | 7 | paired | +0.02450 | +0.00012 |
| 1 | diversity_selection | 7 | paired | +0.02450 | +0.00012 |
| 1 | dynamic_selection | 7 | paired | -0.07020 | -0.00016 |
| 1 | equal_weights | 7 | paired | -0.02713 | -0.00004 |
| 1 | exhaustive_selection | 7 | paired | +0.02450 | +0.00012 |
| 1 | forward_selection | 7 | paired | +0.02450 | +0.00012 |
| 1 | learned_weights | 7 | paired | +0.02450 | +0.00012 |
| 1 | stacking | 7 | paired | +0.01096 | +0.00009 |
| 1 | threshold | 7 | paired | +0.01662 | +0.00009 |
| 1 | top_k | 7 | paired | +0.02450 | +0.00012 |
| 2 | – | 7 | paired | -0.04897 | -0.00021 |
| 3 | – | 8 | paired | -0.10817 | -0.00053 |
| 4 | – | 6 | paired | +0.00482 | +0.00002 |
| 5 | backward_elimination | 6 | paired | -0.00858 | +0.00000 |
| 5 | best_party | 6 | paired | -0.03041 | -0.00009 |
| 5 | cost_aware | 6 | paired | -0.00858 | +0.00000 |
| 5 | diversity_selection | 6 | paired | -0.00858 | +0.00000 |
| 5 | dynamic_selection | 6 | paired | -0.13462 | -0.00032 |
| 5 | equal_weights | 6 | paired | -0.09044 | -0.00021 |
| 5 | exhaustive_selection | 6 | paired | -0.00858 | +0.00000 |
| 5 | forward_selection | 6 | paired | -0.00858 | +0.00000 |
| 5 | learned_weights | 6 | paired | -0.03592 | -0.00011 |
| 5 | stacking | 6 | paired | +0.00268 | +0.00005 |
| 5 | threshold | 6 | paired | -0.00858 | +0.00000 |
| 5 | top_k | 6 | paired | -0.00858 | +0.00000 |
| 9 | backward_elimination | 8 | paired | +0.00579 | +0.00007 |
| 9 | best_party | 8 | paired | +0.01789 | +0.00011 |
| 9 | cost_aware | 8 | paired | +0.01789 | +0.00011 |
| 9 | diversity_selection | 8 | paired | -0.01881 | -0.00002 |
| 9 | dynamic_selection | 8 | paired | -0.04493 | -0.00009 |
| 9 | equal_weights | 8 | paired | +0.00579 | +0.00007 |
| 9 | exhaustive_selection | 8 | paired | +0.01789 | +0.00011 |
| 9 | forward_selection | 8 | paired | +0.01789 | +0.00011 |
| 9 | learned_weights | 8 | paired | +0.02104 | +0.00012 |
| 9 | stacking | 8 | paired | +0.01096 | +0.00009 |
| 9 | threshold | 8 | paired | -0.01578 | +0.00000 |
| 9 | top_k | 8 | paired | +0.01789 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00399 | +0.00005 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03726 | -0.00006 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08325 | -0.00019 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01192 | +0.00001 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00820 | +0.00008 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00321 | +0.00005 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00258 | +0.00003 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00096 | +0.00004 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01127 | +0.00008 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05077 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.6089 | – | backward_elimination 0.4556, best_party 0.1437, cost_aware 0.1682, diversity_selection 0.1488, dynamic_selection 0.8482, equal_weights 0.7564, exhaustive_selection 0.1448, forward_selection 0.1467, learned_weights 0.7518, stacking 0.5848, threshold 0.2567, top_k 0.1349 | 9572352 | – |
| 2 | – | – | 0.0330 | 0.2903 | – | 5591040 | – |
| 3 | – | – | 0.0393 | 0.2774 | – | 9515008 | – |
| 4 | – | – | 0.0455 | 0.3362 | – | 7815168 | – |
| 5 | – | – | 6.3630 | – | backward_elimination 0.2449, best_party 0.1522, cost_aware 0.2764, diversity_selection 0.2996, dynamic_selection 0.7188, equal_weights 0.7106, exhaustive_selection 0.2804, forward_selection 0.2887, learned_weights 0.6911, stacking 0.6689, threshold 0.2496, top_k 0.2839 | 11018240 | – |
| 6 | – | – | 5.1124 | 0.4031 | – | – | – |
| 7 | – | – | 4.3226 | 0.3161 | – | – | – |
| 8 | – | – | 3.8892 | 0.3704 | – | – | – |
| 9 | – | – | 5.9811 | – | backward_elimination 0.6602, best_party 0.1653, cost_aware 0.1567, diversity_selection 0.2510, dynamic_selection 1.2703, equal_weights 0.8765, exhaustive_selection 0.1007, forward_selection 0.1146, learned_weights 0.6686, stacking 0.5678, threshold 0.4592, top_k 0.1482 | 11194368 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
