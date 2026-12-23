# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35115 | 0.51863 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31748 | 0.54573 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34212 | 0.54000 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34641 | 0.53976 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.54923 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34212 | 0.54000 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33765 | 0.48805 |
| 4 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34700 | 0.51086 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36122 | 0.51574 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36122 | 0.51574 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34700 | 0.51086 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31347 | 0.54426 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33627 | 0.53791 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34700 | 0.51086 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34700 | 0.51086 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34051 | 0.53737 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30221 | 0.54904 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33627 | 0.53791 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34700 | 0.51086 |
| 6 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33285 | 0.49785 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35841 | 0.52554 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35841 | 0.52554 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35841 | 0.52554 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35398 | 0.52740 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31509 | 0.54355 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34300 | 0.54110 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35841 | 0.52554 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35841 | 0.52554 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34752 | 0.54218 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32486 | 0.55074 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34300 | 0.54110 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35841 | 0.52554 |
| 9 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36000 | 0.50215 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01111 | -0.03731 |
| 1 | best_party | 7 | paired | -0.01111 | -0.03731 |
| 1 | cost_aware | 7 | paired | -0.01111 | -0.03731 |
| 1 | diversity_selection | 7 | paired | -0.01996 | -0.02083 |
| 1 | dynamic_selection | 7 | paired | -0.05364 | +0.00627 |
| 1 | equal_weights | 7 | paired | -0.02899 | +0.00054 |
| 1 | exhaustive_selection | 7 | paired | -0.01111 | -0.03731 |
| 1 | forward_selection | 7 | paired | -0.01111 | -0.03731 |
| 1 | learned_weights | 7 | paired | -0.02471 | +0.00030 |
| 1 | stacking | 7 | paired | -0.06066 | +0.00977 |
| 1 | threshold | 7 | paired | -0.02899 | +0.00054 |
| 1 | top_k | 7 | paired | -0.01111 | -0.03731 |
| 3 | – | 4 | paired | -0.02980 | -0.04685 |
| 5 | backward_elimination | 4 | paired | -0.02045 | -0.02404 |
| 5 | best_party | 4 | paired | -0.00622 | -0.01916 |
| 5 | cost_aware | 4 | paired | -0.00622 | -0.01916 |
| 5 | diversity_selection | 4 | paired | -0.02045 | -0.02404 |
| 5 | dynamic_selection | 4 | paired | -0.05398 | +0.00936 |
| 5 | equal_weights | 4 | paired | -0.03118 | +0.00301 |
| 5 | exhaustive_selection | 4 | paired | -0.02045 | -0.02404 |
| 5 | forward_selection | 4 | paired | -0.02045 | -0.02404 |
| 5 | learned_weights | 4 | paired | -0.02693 | +0.00246 |
| 5 | stacking | 4 | paired | -0.06523 | +0.01414 |
| 5 | threshold | 4 | paired | -0.03118 | +0.00301 |
| 5 | top_k | 4 | paired | -0.02045 | -0.02404 |
| 6 | – | 2 | paired | -0.03499 | -0.04321 |
| 8 | backward_elimination | 2 | paired | -0.00944 | -0.01551 |
| 8 | best_party | 2 | paired | -0.00944 | -0.01551 |
| 8 | cost_aware | 2 | paired | -0.00944 | -0.01551 |
| 8 | diversity_selection | 2 | paired | -0.01386 | -0.01365 |
| 8 | dynamic_selection | 2 | paired | -0.05275 | +0.00250 |
| 8 | equal_weights | 2 | paired | -0.02484 | +0.00005 |
| 8 | exhaustive_selection | 2 | paired | -0.00944 | -0.01551 |
| 8 | forward_selection | 2 | paired | -0.00944 | -0.01551 |
| 8 | learned_weights | 2 | paired | -0.02032 | +0.00113 |
| 8 | stacking | 2 | paired | -0.04298 | +0.00969 |
| 8 | threshold | 2 | paired | -0.02484 | +0.00005 |
| 8 | top_k | 2 | paired | -0.00944 | -0.01551 |
| 9 | – | 7 | paired | -0.01111 | -0.03731 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02834 | +0.00120 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01809 | -0.01951 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01367 | -0.02562 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00892 | -0.02400 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05346 | +0.00604 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00892 | -0.02400 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01367 | -0.02562 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05629 | +0.01120 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01367 | -0.02562 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01367 | -0.02562 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02834 | +0.00120 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02399 | +0.00129 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02530 | -0.04246 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1507 | – | backward_elimination 16.2787, best_party 20.8008, cost_aware 19.1378, diversity_selection 37.8094, dynamic_selection 96.0440, equal_weights 94.1141, exhaustive_selection 19.4803, forward_selection 20.8499, learned_weights 101.4786, stacking 95.6110, threshold 93.6001, top_k 22.1371 | 95965184 | – |
| 2 | – | – | 3.1956 | 56.8397 | – | – | – |
| 3 | – | – | 0.1653 | 14.9506 | – | 27283456 | – |
| 4 | – | – | 3.2985 | 57.9098 | – | – | – |
| 5 | – | – | 2.1930 | – | backward_elimination 39.4116, best_party 17.2159, cost_aware 24.5183, diversity_selection 38.4218, dynamic_selection 103.3945, equal_weights 96.7290, exhaustive_selection 39.6061, forward_selection 40.8072, learned_weights 108.1593, stacking 96.2575, threshold 96.6143, top_k 42.9225 | 94158848 | – |
| 6 | – | – | 0.1516 | 14.0250 | – | 24309760 | – |
| 7 | – | – | 3.3363 | 56.6474 | – | – | – |
| 8 | – | – | 2.1217 | – | backward_elimination 16.0855, best_party 18.3414, cost_aware 18.9952, diversity_selection 42.8562, dynamic_selection 90.1797, equal_weights 113.5605, exhaustive_selection 25.6104, forward_selection 31.5389, learned_weights 110.5594, stacking 100.3571, threshold 99.0047, top_k 23.3381 | 98852864 | – |
| 9 | – | – | 0.1531 | 14.3092 | – | 26181632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
