# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84943 | 0.99935 |
| 1 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84943 | 0.99935 |
| 1 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81801 | 0.99930 |
| 1 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 1 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89989 | 0.99954 |
| 1 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80537 | 0.99926 |
| 2 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 2 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 3 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83019 | 0.99933 |
| 3 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 3 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89505 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77864 | 0.99919 |
| 9 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89218 | 0.99951 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01445 | -0.00005 |
| 1 | best_party | 7 | paired | -0.04889 | -0.00019 |
| 1 | cost_aware | 7 | paired | -0.04889 | -0.00019 |
| 1 | diversity_selection | 7 | paired | -0.01445 | -0.00005 |
| 1 | dynamic_selection | 7 | paired | -0.08032 | -0.00025 |
| 1 | equal_weights | 7 | paired | -0.03406 | -0.00011 |
| 1 | exhaustive_selection | 7 | paired | -0.01445 | -0.00005 |
| 1 | forward_selection | 7 | paired | -0.01445 | -0.00005 |
| 1 | learned_weights | 7 | paired | +0.00156 | +0.00000 |
| 1 | stacking | 7 | paired | -0.01829 | -0.00005 |
| 1 | threshold | 7 | paired | -0.01445 | -0.00005 |
| 1 | top_k | 7 | paired | -0.01445 | -0.00005 |
| 2 | backward_elimination | 6 | paired | -0.01829 | -0.00005 |
| 2 | best_party | 6 | paired | -0.02051 | -0.00009 |
| 2 | cost_aware | 6 | paired | -0.02051 | -0.00009 |
| 2 | diversity_selection | 6 | paired | -0.01829 | -0.00005 |
| 2 | dynamic_selection | 6 | paired | -0.09295 | -0.00028 |
| 2 | equal_weights | 6 | paired | -0.02871 | -0.00009 |
| 2 | exhaustive_selection | 6 | paired | -0.01829 | -0.00005 |
| 2 | forward_selection | 6 | paired | -0.01829 | -0.00005 |
| 2 | learned_weights | 6 | paired | -0.00328 | +0.00000 |
| 2 | stacking | 6 | paired | -0.02346 | -0.00007 |
| 2 | threshold | 6 | paired | -0.01829 | -0.00005 |
| 2 | top_k | 6 | paired | -0.01829 | -0.00005 |
| 3 | backward_elimination | 5 | paired | -0.00328 | +0.00000 |
| 3 | best_party | 5 | paired | -0.00161 | +0.00000 |
| 3 | cost_aware | 5 | paired | -0.00161 | +0.00000 |
| 3 | diversity_selection | 5 | paired | -0.00328 | +0.00000 |
| 3 | dynamic_selection | 5 | paired | -0.06813 | -0.00021 |
| 3 | equal_weights | 5 | paired | -0.03406 | -0.00011 |
| 3 | exhaustive_selection | 5 | paired | -0.00328 | +0.00000 |
| 3 | forward_selection | 5 | paired | -0.00328 | +0.00000 |
| 3 | learned_weights | 5 | paired | -0.00161 | +0.00000 |
| 3 | stacking | 5 | paired | -0.02346 | -0.00007 |
| 3 | threshold | 5 | paired | -0.00328 | +0.00000 |
| 3 | top_k | 5 | paired | -0.00328 | +0.00000 |
| 4 | – | 6 | paired | -0.02051 | -0.00009 |
| 8 | – | 5 | paired | -0.11968 | -0.00035 |
| 9 | – | 7 | paired | -0.00614 | -0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02367 | -0.00009 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02173 | -0.00006 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04877 | -0.00016 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02367 | -0.00009 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00111 | +0.00000 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01200 | -0.00004 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08047 | -0.00025 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03228 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.9689 | – | backward_elimination 101.4743, best_party 40.4078, cost_aware 39.6672, diversity_selection 77.1537, dynamic_selection 158.8727, equal_weights 170.6460, exhaustive_selection 121.0265, forward_selection 124.1621, learned_weights 166.7377, stacking 164.0606, threshold 128.6092, top_k 129.1176 | 10645504 | – |
| 2 | – | – | 5.9758 | – | backward_elimination 123.8426, best_party 63.7694, cost_aware 62.3052, diversity_selection 123.5898, dynamic_selection 183.8183, equal_weights 187.4676, exhaustive_selection 125.4284, forward_selection 125.3476, learned_weights 183.8342, stacking 185.0616, threshold 125.8994, top_k 131.3014 | 9691136 | – |
| 3 | – | – | 6.5288 | – | backward_elimination 123.5846, best_party 69.6736, cost_aware 65.6726, diversity_selection 115.1560, dynamic_selection 186.2017, equal_weights 184.9327, exhaustive_selection 117.3279, forward_selection 149.0959, learned_weights 209.5714, stacking 200.1303, threshold 132.6576, top_k 138.6135 | 10018816 | – |
| 4 | – | – | 0.2583 | 48.3323 | – | 9441280 | – |
| 5 | – | – | 0.5071 | 49.0978 | – | – | – |
| 6 | – | – | 0.6030 | 44.4172 | – | – | – |
| 7 | – | – | 0.5282 | 40.6635 | – | – | – |
| 8 | – | – | 0.3406 | 53.7991 | – | 6770688 | – |
| 9 | – | – | 0.2861 | 59.6654 | – | 6541312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
