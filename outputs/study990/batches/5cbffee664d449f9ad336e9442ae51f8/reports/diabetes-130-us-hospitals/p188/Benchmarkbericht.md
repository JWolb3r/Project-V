# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 2 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35242 | 0.54306 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32663 | 0.54953 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35242 | 0.54306 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36352 | 0.53842 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32098 | 0.55131 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35242 | 0.54306 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 4 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 5 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35371 | 0.52417 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36415 | 0.53082 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35752 | 0.52682 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35752 | 0.52682 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35752 | 0.52682 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.54756 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33032 | 0.54800 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.54756 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35752 | 0.52682 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35752 | 0.52682 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36819 | 0.53993 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33023 | 0.55329 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.54756 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35752 | 0.52682 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36014 | 0.54623 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32839 | 0.54697 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36014 | 0.54623 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36838 | 0.54096 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32642 | 0.55387 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36014 | 0.54623 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35892 | 0.52456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00853 | -0.01035 |
| 3 | backward_elimination | 6 | paired | -0.00696 | -0.00864 |
| 3 | best_party | 6 | paired | -0.00696 | -0.00864 |
| 3 | cost_aware | 6 | paired | -0.00696 | -0.00864 |
| 3 | diversity_selection | 6 | paired | -0.01870 | +0.00360 |
| 3 | dynamic_selection | 6 | paired | -0.04449 | +0.01007 |
| 3 | equal_weights | 6 | paired | -0.01870 | +0.00360 |
| 3 | exhaustive_selection | 6 | paired | -0.00696 | -0.00864 |
| 3 | forward_selection | 6 | paired | -0.00696 | -0.00864 |
| 3 | learned_weights | 6 | paired | -0.00760 | -0.00104 |
| 3 | stacking | 6 | paired | -0.05014 | +0.01185 |
| 3 | threshold | 6 | paired | -0.01870 | +0.00360 |
| 3 | top_k | 6 | paired | -0.00696 | -0.00864 |
| 5 | – | 1 | paired | -0.01414 | -0.01688 |
| 7 | – | 6 | paired | -0.00696 | -0.00864 |
| 8 | backward_elimination | 1 | paired | -0.01032 | -0.01424 |
| 8 | best_party | 1 | paired | -0.01032 | -0.01424 |
| 8 | cost_aware | 1 | paired | -0.01032 | -0.01424 |
| 8 | diversity_selection | 1 | paired | -0.00704 | +0.00651 |
| 8 | dynamic_selection | 1 | paired | -0.03752 | +0.00695 |
| 8 | equal_weights | 1 | paired | -0.00704 | +0.00651 |
| 8 | exhaustive_selection | 1 | paired | -0.01032 | -0.01424 |
| 8 | forward_selection | 1 | paired | -0.01032 | -0.01424 |
| 8 | learned_weights | 1 | paired | +0.00035 | -0.00113 |
| 8 | stacking | 1 | paired | -0.03762 | +0.01223 |
| 8 | threshold | 1 | paired | -0.00704 | +0.00651 |
| 8 | top_k | 1 | paired | -0.01032 | -0.01424 |
| 9 | backward_elimination | 4 | paired | -0.00853 | -0.01035 |
| 9 | best_party | 4 | paired | -0.00853 | -0.01035 |
| 9 | cost_aware | 4 | paired | -0.00853 | -0.01035 |
| 9 | diversity_selection | 4 | paired | -0.00730 | +0.01133 |
| 9 | dynamic_selection | 4 | paired | -0.03906 | +0.01207 |
| 9 | equal_weights | 4 | paired | -0.00730 | +0.01133 |
| 9 | exhaustive_selection | 4 | paired | -0.00853 | -0.01035 |
| 9 | forward_selection | 4 | paired | -0.00853 | -0.01035 |
| 9 | learned_weights | 4 | paired | +0.00093 | +0.00606 |
| 9 | stacking | 4 | paired | -0.04103 | +0.01897 |
| 9 | threshold | 4 | paired | -0.00730 | +0.01133 |
| 9 | top_k | 4 | paired | -0.00853 | -0.01035 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01101 | +0.00715 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04036 | +0.00970 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00860 | -0.01107 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00211 | +0.00130 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00860 | -0.01107 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00860 | -0.01107 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00860 | -0.01107 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01101 | +0.00715 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01101 | +0.00715 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00988 | -0.01195 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00860 | -0.01107 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00860 | -0.01107 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04293 | +0.01435 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5215 | 58.1101 | – | – | – |
| 2 | – | – | 0.4885 | 36.1866 | – | 12881920 | – |
| 3 | – | – | 1.7763 | – | backward_elimination 35.1225, best_party 42.6993, cost_aware 37.9376, diversity_selection 97.7311, dynamic_selection 100.5644, equal_weights 101.9824, exhaustive_selection 34.2986, forward_selection 35.9873, learned_weights 90.3178, stacking 84.2317, threshold 96.7308, top_k 31.9080 | 91779072 | – |
| 4 | – | – | 3.2010 | 59.9410 | – | – | – |
| 5 | – | – | 0.4891 | 37.6201 | – | 12492800 | – |
| 6 | – | – | 3.3516 | 59.2219 | – | – | – |
| 7 | – | – | 0.3207 | 24.5829 | – | 15241216 | – |
| 8 | – | – | 1.8212 | – | backward_elimination 33.4268, best_party 31.8631, cost_aware 25.9980, diversity_selection 72.7742, dynamic_selection 80.4040, equal_weights 77.0160, exhaustive_selection 31.5344, forward_selection 30.0557, learned_weights 67.6418, stacking 79.8414, threshold 75.2432, top_k 30.7736 | 99090432 | – |
| 9 | – | – | 1.8018 | – | backward_elimination 50.3396, best_party 47.8642, cost_aware 44.2624, diversity_selection 83.2955, dynamic_selection 81.0906, equal_weights 87.6014, exhaustive_selection 43.2846, forward_selection 41.0706, learned_weights 73.7840, stacking 72.5598, threshold 77.7892, top_k 38.2201 | 96739328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
