# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35170 | 0.67357 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42591 | 0.67968 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35096 | 0.67231 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36303 | 0.67038 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50343 | 0.69478 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35096 | 0.67231 |
| 3 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37432 | 0.58659 |
| 4 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36051 | 0.66668 |
| 5 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33466 | 0.66990 |
| 6 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35830 | 0.66554 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32465 | 0.66265 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32818 | 0.67028 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48223 | 0.69577 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32465 | 0.66265 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35698 | 0.59856 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40909 | 0.68935 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36726 | 0.68029 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34909 | 0.68464 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51505 | 0.70801 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36726 | 0.68029 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38986 | 0.60390 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.14304 | -0.04134 |
| 3 | backward_elimination | 6 | paired | -0.12670 | -0.12557 |
| 3 | best_party | 6 | paired | -0.12670 | -0.12557 |
| 3 | cost_aware | 6 | paired | -0.12670 | -0.12557 |
| 3 | diversity_selection | 6 | paired | -0.12670 | -0.12557 |
| 3 | dynamic_selection | 6 | paired | -0.07512 | -0.03248 |
| 3 | equal_weights | 6 | paired | -0.15007 | -0.03984 |
| 3 | exhaustive_selection | 6 | paired | -0.12670 | -0.12557 |
| 3 | forward_selection | 6 | paired | -0.12670 | -0.12557 |
| 3 | learned_weights | 6 | paired | -0.13799 | -0.04178 |
| 3 | stacking | 6 | paired | +0.00240 | -0.01737 |
| 3 | threshold | 6 | paired | -0.15007 | -0.03984 |
| 3 | top_k | 6 | paired | -0.12670 | -0.12557 |
| 4 | – | 6 | paired | -0.14052 | -0.04548 |
| 5 | – | 1 | paired | -0.16246 | -0.04432 |
| 7 | backward_elimination | 1 | paired | -0.14014 | -0.11565 |
| 7 | best_party | 1 | paired | -0.14014 | -0.11565 |
| 7 | cost_aware | 1 | paired | -0.14014 | -0.11565 |
| 7 | diversity_selection | 1 | paired | -0.14014 | -0.11565 |
| 7 | dynamic_selection | 1 | paired | -0.13882 | -0.04867 |
| 7 | equal_weights | 1 | paired | -0.17247 | -0.05156 |
| 7 | exhaustive_selection | 1 | paired | -0.14014 | -0.11565 |
| 7 | forward_selection | 1 | paired | -0.14014 | -0.11565 |
| 7 | learned_weights | 1 | paired | -0.16894 | -0.04393 |
| 7 | stacking | 1 | paired | -0.01489 | -0.01845 |
| 7 | threshold | 1 | paired | -0.17247 | -0.05156 |
| 7 | top_k | 1 | paired | -0.14014 | -0.11565 |
| 8 | backward_elimination | 9 | paired | -0.10488 | -0.11101 |
| 8 | best_party | 9 | paired | -0.10488 | -0.11101 |
| 8 | cost_aware | 9 | paired | -0.10488 | -0.11101 |
| 8 | diversity_selection | 9 | paired | -0.10488 | -0.11101 |
| 8 | dynamic_selection | 9 | paired | -0.08565 | -0.02557 |
| 8 | equal_weights | 9 | paired | -0.12748 | -0.03462 |
| 8 | exhaustive_selection | 9 | paired | -0.10488 | -0.11101 |
| 8 | forward_selection | 9 | paired | -0.10488 | -0.11101 |
| 8 | learned_weights | 9 | paired | -0.14565 | -0.03027 |
| 8 | stacking | 9 | paired | +0.02030 | -0.00690 |
| 8 | threshold | 9 | paired | -0.12748 | -0.03462 |
| 8 | top_k | 9 | paired | -0.10488 | -0.11101 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.15001 | -0.04201 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00260 | -0.01424 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.15001 | -0.04201 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.14867 | -0.04371 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.15086 | -0.03866 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09986 | -0.03557 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 96.1773 | 0.1747 | – | – | – |
| 2 | – | – | 0.0418 | 0.1629 | – | – | – |
| 3 | – | – | 89.7071 | – | backward_elimination 0.0935, best_party 0.0831, cost_aware 0.0842, diversity_selection 0.0902, dynamic_selection 0.1918, equal_weights 0.1653, exhaustive_selection 0.0897, forward_selection 0.0921, learned_weights 0.1873, stacking 0.1919, threshold 0.1824, top_k 0.0892 | – | – |
| 4 | – | – | 0.0791 | 0.3488 | – | – | – |
| 5 | – | – | 0.0309 | 0.1684 | – | – | – |
| 6 | – | – | 178.6064 | 0.3930 | – | – | – |
| 7 | – | – | 46.1532 | – | backward_elimination 0.0910, best_party 0.0844, cost_aware 0.0822, diversity_selection 0.0824, dynamic_selection 0.1855, equal_weights 0.1589, exhaustive_selection 0.0903, forward_selection 0.0940, learned_weights 0.1740, stacking 0.1780, threshold 0.1627, top_k 0.0922 | – | – |
| 8 | – | – | 50.6912 | – | backward_elimination 0.0888, best_party 0.0833, cost_aware 0.0829, diversity_selection 0.0822, dynamic_selection 0.1803, equal_weights 0.1625, exhaustive_selection 0.0896, forward_selection 0.0904, learned_weights 0.1840, stacking 0.1907, threshold 0.1788, top_k 0.0870 | – | – |
| 9 | – | – | 103.0104 | 0.1768 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
