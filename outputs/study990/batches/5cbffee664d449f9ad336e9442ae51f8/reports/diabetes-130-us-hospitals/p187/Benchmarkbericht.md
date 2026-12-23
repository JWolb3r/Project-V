# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34579 | 0.51380 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35376 | 0.53127 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35376 | 0.53127 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35376 | 0.53127 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34902 | 0.54184 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32680 | 0.54707 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34902 | 0.54184 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35376 | 0.53127 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35376 | 0.53127 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35981 | 0.53807 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32226 | 0.55040 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34902 | 0.54184 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35376 | 0.53127 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34887 | 0.51977 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35730 | 0.52865 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35730 | 0.52865 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35730 | 0.52865 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34983 | 0.54121 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32705 | 0.54604 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34983 | 0.54121 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35730 | 0.52865 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35730 | 0.52865 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35904 | 0.53796 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31685 | 0.55348 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34983 | 0.54121 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35730 | 0.52865 |
| 6 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34084 | 0.51032 |
| 7 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36222 | 0.53388 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36222 | 0.53388 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36222 | 0.53388 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35414 | 0.54711 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32979 | 0.55101 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35414 | 0.54711 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36222 | 0.53388 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36222 | 0.53388 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36343 | 0.53976 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32301 | 0.55594 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35414 | 0.54711 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36222 | 0.53388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02205 | -0.02726 |
| 3 | backward_elimination | 2 | paired | -0.01408 | -0.00979 |
| 3 | best_party | 2 | paired | -0.01408 | -0.00979 |
| 3 | cost_aware | 2 | paired | -0.01408 | -0.00979 |
| 3 | diversity_selection | 2 | paired | -0.01883 | +0.00078 |
| 3 | dynamic_selection | 2 | paired | -0.04104 | +0.00602 |
| 3 | equal_weights | 2 | paired | -0.01883 | +0.00078 |
| 3 | exhaustive_selection | 2 | paired | -0.01408 | -0.00979 |
| 3 | forward_selection | 2 | paired | -0.01408 | -0.00979 |
| 3 | learned_weights | 2 | paired | -0.00803 | -0.00298 |
| 3 | stacking | 2 | paired | -0.04558 | +0.00935 |
| 3 | threshold | 2 | paired | -0.01883 | +0.00078 |
| 3 | top_k | 2 | paired | -0.01408 | -0.00979 |
| 4 | – | 8 | paired | -0.02224 | -0.01969 |
| 5 | backward_elimination | 7 | paired | -0.01014 | -0.00626 |
| 5 | best_party | 7 | paired | -0.01014 | -0.00626 |
| 5 | cost_aware | 7 | paired | -0.01014 | -0.00626 |
| 5 | diversity_selection | 7 | paired | -0.01761 | +0.00631 |
| 5 | dynamic_selection | 7 | paired | -0.04039 | +0.01113 |
| 5 | equal_weights | 7 | paired | -0.01761 | +0.00631 |
| 5 | exhaustive_selection | 7 | paired | -0.01014 | -0.00626 |
| 5 | forward_selection | 7 | paired | -0.01014 | -0.00626 |
| 5 | learned_weights | 7 | paired | -0.00840 | +0.00305 |
| 5 | stacking | 7 | paired | -0.05060 | +0.01857 |
| 5 | threshold | 7 | paired | -0.01761 | +0.00631 |
| 5 | top_k | 7 | paired | -0.01014 | -0.00626 |
| 6 | – | 7 | paired | -0.02660 | -0.02458 |
| 9 | backward_elimination | 8 | paired | -0.00890 | -0.00558 |
| 9 | best_party | 8 | paired | -0.00890 | -0.00558 |
| 9 | cost_aware | 8 | paired | -0.00890 | -0.00558 |
| 9 | diversity_selection | 8 | paired | -0.01698 | +0.00765 |
| 9 | dynamic_selection | 8 | paired | -0.04132 | +0.01155 |
| 9 | equal_weights | 8 | paired | -0.01698 | +0.00765 |
| 9 | exhaustive_selection | 8 | paired | -0.00890 | -0.00558 |
| 9 | forward_selection | 8 | paired | -0.00890 | -0.00558 |
| 9 | learned_weights | 8 | paired | -0.00768 | +0.00030 |
| 9 | stacking | 8 | paired | -0.04810 | +0.01648 |
| 9 | threshold | 8 | paired | -0.01698 | +0.00765 |
| 9 | top_k | 8 | paired | -0.00890 | -0.00558 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01780 | +0.00491 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01104 | -0.00721 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04092 | +0.00957 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01104 | -0.00721 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01104 | -0.00721 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01780 | +0.00491 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02363 | -0.02384 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04809 | +0.01480 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01780 | +0.00491 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01104 | -0.00721 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01104 | -0.00721 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00804 | +0.00012 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01104 | -0.00721 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4043 | 30.7979 | – | 26357760 | – |
| 2 | – | – | 3.4545 | 58.6923 | – | – | – |
| 3 | – | – | 1.8977 | – | backward_elimination 48.7904, best_party 42.5549, cost_aware 44.3891, diversity_selection 92.2276, dynamic_selection 95.3717, equal_weights 93.7601, exhaustive_selection 39.6206, forward_selection 42.4647, learned_weights 93.5381, stacking 83.8366, threshold 95.6030, top_k 44.0600 | 102969344 | – |
| 4 | – | – | 0.4443 | 30.8214 | – | 26910720 | – |
| 5 | – | – | 1.8008 | – | backward_elimination 38.0304, best_party 41.2821, cost_aware 42.1126, diversity_selection 75.3406, dynamic_selection 85.3044, equal_weights 82.3742, exhaustive_selection 38.2049, forward_selection 38.7865, learned_weights 84.9532, stacking 77.4487, threshold 86.5761, top_k 40.0953 | 97361920 | – |
| 6 | – | – | 0.3667 | 33.3862 | – | 26849280 | – |
| 7 | – | – | 3.2879 | 59.5975 | – | – | – |
| 8 | – | – | 3.3880 | 61.1765 | – | – | – |
| 9 | – | – | 1.8437 | – | backward_elimination 39.8167, best_party 40.3002, cost_aware 38.5718, diversity_selection 82.9968, dynamic_selection 86.6940, equal_weights 74.9028, exhaustive_selection 37.9621, forward_selection 36.9819, learned_weights 69.9164, stacking 70.6316, threshold 68.8336, top_k 41.3227 | 97951744 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
