# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56243 | 0.72996 |
| 1 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50648 | 0.68116 |
| 1 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56127 | 0.71622 |
| 1 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56243 | 0.72996 |
| 1 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57098 | 0.73101 |
| 1 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56243 | 0.72996 |
| 1 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56243 | 0.72996 |
| 1 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56243 | 0.72996 |
| 1 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52550 | 0.70968 |
| 1 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66064 | 0.76059 |
| 1 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50648 | 0.68116 |
| 1 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56243 | 0.72996 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 4 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24018 | 0.58654 |
| 4 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23716 | 0.55979 |
| 4 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23716 | 0.55979 |
| 4 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24018 | 0.58654 |
| 4 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23483 | 0.57571 |
| 4 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24018 | 0.58654 |
| 4 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24018 | 0.58654 |
| 4 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24018 | 0.58654 |
| 4 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23766 | 0.57587 |
| 4 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43083 | 0.66322 |
| 4 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24004 | 0.57951 |
| 4 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24018 | 0.58654 |
| 5 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 5 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48866 | 0.64657 |
| 5 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 5 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 5 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53002 | 0.70645 |
| 5 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51932 | 0.70952 |
| 5 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 5 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 5 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54957 | 0.71202 |
| 5 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61141 | 0.73691 |
| 5 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 5 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54683 | 0.71000 |
| 6 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19026 | 0.48279 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35382 | 0.57426 |
| 9 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22573 | 0.54501 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.04380 | +0.02149 |
| 1 | best_party | 3 | paired | -0.01216 | -0.02731 |
| 1 | cost_aware | 3 | paired | +0.04263 | +0.00776 |
| 1 | diversity_selection | 3 | paired | +0.04380 | +0.02149 |
| 1 | dynamic_selection | 3 | paired | +0.05234 | +0.02254 |
| 1 | equal_weights | 3 | paired | +0.04380 | +0.02149 |
| 1 | exhaustive_selection | 3 | paired | +0.04380 | +0.02149 |
| 1 | forward_selection | 3 | paired | +0.04380 | +0.02149 |
| 1 | learned_weights | 3 | paired | +0.00687 | +0.00121 |
| 1 | stacking | 3 | paired | +0.14201 | +0.05212 |
| 1 | threshold | 3 | paired | -0.01216 | -0.02731 |
| 1 | top_k | 3 | paired | +0.04380 | +0.02149 |
| 4 | backward_elimination | 2 | paired | -0.22536 | -0.09623 |
| 4 | best_party | 2 | paired | -0.22838 | -0.12298 |
| 4 | cost_aware | 2 | paired | -0.22838 | -0.12298 |
| 4 | diversity_selection | 2 | paired | -0.22536 | -0.09623 |
| 4 | dynamic_selection | 2 | paired | -0.23072 | -0.10706 |
| 4 | equal_weights | 2 | paired | -0.22536 | -0.09623 |
| 4 | exhaustive_selection | 2 | paired | -0.22536 | -0.09623 |
| 4 | forward_selection | 2 | paired | -0.22536 | -0.09623 |
| 4 | learned_weights | 2 | paired | -0.22788 | -0.10690 |
| 4 | stacking | 2 | paired | -0.03471 | -0.01955 |
| 4 | threshold | 2 | paired | -0.22551 | -0.10326 |
| 4 | top_k | 2 | paired | -0.22536 | -0.09623 |
| 5 | backward_elimination | 7 | paired | +0.50090 | +0.44950 |
| 5 | best_party | 7 | paired | +0.44273 | +0.38607 |
| 5 | cost_aware | 7 | paired | +0.50090 | +0.44950 |
| 5 | diversity_selection | 7 | paired | +0.50090 | +0.44950 |
| 5 | dynamic_selection | 7 | paired | +0.48409 | +0.44594 |
| 5 | equal_weights | 7 | paired | +0.47339 | +0.44901 |
| 5 | exhaustive_selection | 7 | paired | +0.50090 | +0.44950 |
| 5 | forward_selection | 7 | paired | +0.50090 | +0.44950 |
| 5 | learned_weights | 7 | paired | +0.50364 | +0.45152 |
| 5 | stacking | 7 | paired | +0.56549 | +0.47641 |
| 5 | threshold | 7 | paired | +0.50090 | +0.44950 |
| 5 | top_k | 7 | paired | +0.50090 | +0.44950 |
| 6 | – | 2 | paired | -0.27528 | -0.19998 |
| 8 | – | 3 | paired | -0.16482 | -0.13421 |
| 9 | – | 7 | paired | +0.17980 | +0.28450 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10645 | +0.12492 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10645 | +0.12492 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08677 | -0.01656 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10645 | +0.12492 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.22426 | +0.16966 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10645 | +0.12492 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.09727 | +0.12476 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06740 | +0.07859 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08775 | +0.10631 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10191 | +0.12048 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10645 | +0.12492 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.09421 | +0.11528 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10505 | +0.11143 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 220.8949 | – | backward_elimination 0.1523, best_party 0.0483, cost_aware 0.2074, diversity_selection 0.1676, dynamic_selection 0.1989, equal_weights 0.1823, exhaustive_selection 0.1914, forward_selection 0.2729, learned_weights 0.1936, stacking 0.1919, threshold 0.0631, top_k 0.2039 | 11079680 | – |
| 2 | – | – | 90.9480 | 0.3257 | – | – | – |
| 3 | – | – | 84.9716 | 0.3025 | – | – | – |
| 4 | – | – | 226.2075 | – | backward_elimination 0.2143, best_party 0.0515, cost_aware 0.0643, diversity_selection 0.1342, dynamic_selection 0.1456, equal_weights 0.1443, exhaustive_selection 0.1996, forward_selection 0.2510, learned_weights 0.2045, stacking 0.1614, threshold 0.2272, top_k 0.2040 | 12427264 | – |
| 5 | – | – | 220.9648 | – | backward_elimination 0.1792, best_party 0.0747, cost_aware 0.1616, diversity_selection 0.2037, dynamic_selection 0.3471, equal_weights 0.2982, exhaustive_selection 0.1674, forward_selection 0.1410, learned_weights 0.2156, stacking 0.3100, threshold 0.2514, top_k 0.2113 | 11091968 | – |
| 6 | – | – | 0.0673 | 0.1273 | – | 1499136 | – |
| 7 | – | – | 1.6063 | 0.3071 | – | – | – |
| 8 | – | – | 0.0517 | 0.1223 | – | 1400832 | – |
| 9 | – | – | 0.0763 | 0.1304 | – | 1232896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
