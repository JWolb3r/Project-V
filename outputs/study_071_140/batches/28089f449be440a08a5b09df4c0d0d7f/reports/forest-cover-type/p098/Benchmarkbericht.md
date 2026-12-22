# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42591 | 0.67968 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35096 | 0.67231 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36303 | 0.67038 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50343 | 0.69478 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35096 | 0.67231 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37432 | 0.58659 |
| 3 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33466 | 0.66990 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35830 | 0.66554 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32465 | 0.66265 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32818 | 0.67028 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48223 | 0.69577 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32465 | 0.66265 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35698 | 0.59856 |
| 5 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35170 | 0.67357 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40909 | 0.68935 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36726 | 0.68029 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34909 | 0.68464 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51505 | 0.70801 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36726 | 0.68029 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38986 | 0.60390 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36051 | 0.66668 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.12670 | -0.12557 |
| 2 | best_party | 7 | paired | -0.12670 | -0.12557 |
| 2 | cost_aware | 7 | paired | -0.12670 | -0.12557 |
| 2 | diversity_selection | 7 | paired | -0.12670 | -0.12557 |
| 2 | dynamic_selection | 7 | paired | -0.07512 | -0.03248 |
| 2 | equal_weights | 7 | paired | -0.15007 | -0.03984 |
| 2 | exhaustive_selection | 7 | paired | -0.12670 | -0.12557 |
| 2 | forward_selection | 7 | paired | -0.12670 | -0.12557 |
| 2 | learned_weights | 7 | paired | -0.13799 | -0.04178 |
| 2 | stacking | 7 | paired | +0.00240 | -0.01737 |
| 2 | threshold | 7 | paired | -0.15007 | -0.03984 |
| 2 | top_k | 7 | paired | -0.12670 | -0.12557 |
| 3 | – | 1 | paired | -0.16246 | -0.04432 |
| 4 | backward_elimination | 1 | paired | -0.14014 | -0.11565 |
| 4 | best_party | 1 | paired | -0.14014 | -0.11565 |
| 4 | cost_aware | 1 | paired | -0.14014 | -0.11565 |
| 4 | diversity_selection | 1 | paired | -0.14014 | -0.11565 |
| 4 | dynamic_selection | 1 | paired | -0.13882 | -0.04867 |
| 4 | equal_weights | 1 | paired | -0.17247 | -0.05156 |
| 4 | exhaustive_selection | 1 | paired | -0.14014 | -0.11565 |
| 4 | forward_selection | 1 | paired | -0.14014 | -0.11565 |
| 4 | learned_weights | 1 | paired | -0.16894 | -0.04393 |
| 4 | stacking | 1 | paired | -0.01489 | -0.01845 |
| 4 | threshold | 1 | paired | -0.17247 | -0.05156 |
| 4 | top_k | 1 | paired | -0.14014 | -0.11565 |
| 5 | – | 9 | paired | -0.14304 | -0.04134 |
| 6 | backward_elimination | 9 | paired | -0.10488 | -0.11101 |
| 6 | best_party | 9 | paired | -0.10488 | -0.11101 |
| 6 | cost_aware | 9 | paired | -0.10488 | -0.11101 |
| 6 | diversity_selection | 9 | paired | -0.10488 | -0.11101 |
| 6 | dynamic_selection | 9 | paired | -0.08565 | -0.02557 |
| 6 | equal_weights | 9 | paired | -0.12748 | -0.03462 |
| 6 | exhaustive_selection | 9 | paired | -0.10488 | -0.11101 |
| 6 | forward_selection | 9 | paired | -0.10488 | -0.11101 |
| 6 | learned_weights | 9 | paired | -0.14565 | -0.03027 |
| 6 | stacking | 9 | paired | +0.02030 | -0.00690 |
| 6 | threshold | 9 | paired | -0.12748 | -0.03462 |
| 6 | top_k | 9 | paired | -0.10488 | -0.11101 |
| 8 | – | 7 | paired | -0.14052 | -0.04548 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09986 | -0.03557 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.15086 | -0.03866 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.14867 | -0.04371 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.15001 | -0.04201 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.15001 | -0.04201 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00260 | -0.01424 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12391 | -0.11741 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 95.9378 | 0.1825 | – | – | – |
| 2 | – | – | 91.4297 | – | backward_elimination 0.0999, best_party 0.0888, cost_aware 0.0852, diversity_selection 0.0899, dynamic_selection 0.1835, equal_weights 0.1821, exhaustive_selection 0.0929, forward_selection 0.0892, learned_weights 0.1765, stacking 0.1871, threshold 0.1731, top_k 0.0946 | – | – |
| 3 | – | – | 0.0325 | 0.1636 | – | – | – |
| 4 | – | – | 46.0659 | – | backward_elimination 0.1020, best_party 0.0907, cost_aware 0.0894, diversity_selection 0.0878, dynamic_selection 0.1716, equal_weights 0.1586, exhaustive_selection 0.0826, forward_selection 0.1019, learned_weights 0.1703, stacking 0.1829, threshold 0.1651, top_k 0.0906 | – | – |
| 5 | – | – | 0.0252 | 0.1546 | – | – | – |
| 6 | – | – | 50.7732 | – | backward_elimination 0.0994, best_party 0.0879, cost_aware 0.0858, diversity_selection 0.0856, dynamic_selection 0.1722, equal_weights 0.1838, exhaustive_selection 0.0949, forward_selection 0.0888, learned_weights 0.1743, stacking 0.1784, threshold 0.1750, top_k 0.0911 | – | – |
| 7 | – | – | 176.9034 | 0.3798 | – | – | – |
| 8 | – | – | 0.0763 | 0.3518 | – | – | – |
| 9 | – | – | 101.6680 | 0.1666 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
