# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33348 | 0.57401 |
| 1 | otto-group | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45410 | 0.67073 |
| 1 | otto-group | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.43339 | 0.66322 |
| 1 | otto-group | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.43250 | 0.64827 |
| 1 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57362 | 0.70750 |
| 1 | otto-group | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39157 | 0.62524 |
| 1 | otto-group | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45235 | 0.67017 |
| 2 | otto-group | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23676 | 0.48707 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27250 | 0.58848 |
| 5 | otto-group | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24539 | 0.58145 |
| 5 | otto-group | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28067 | 0.58791 |
| 5 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52997 | 0.69037 |
| 5 | otto-group | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 5 | otto-group | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29898 | 0.54452 |
| 6 | otto-group | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20503 | 0.50234 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29931 | 0.57563 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48214 | 0.67356 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37802 | 0.56577 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48214 | 0.67356 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48214 | 0.67356 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50050 | 0.69966 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46695 | 0.68560 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48214 | 0.67356 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48214 | 0.67356 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45913 | 0.68609 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60807 | 0.73756 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37802 | 0.56577 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47820 | 0.68851 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.40642 | +0.40966 |
| 1 | best_party | 7 | paired | +0.28755 | +0.31351 |
| 1 | cost_aware | 7 | paired | +0.40642 | +0.40966 |
| 1 | diversity_selection | 7 | paired | +0.40642 | +0.40966 |
| 1 | dynamic_selection | 7 | paired | +0.40817 | +0.41023 |
| 1 | equal_weights | 7 | paired | +0.38747 | +0.40271 |
| 1 | exhaustive_selection | 7 | paired | +0.40642 | +0.40966 |
| 1 | forward_selection | 7 | paired | +0.40642 | +0.40966 |
| 1 | learned_weights | 7 | paired | +0.38657 | +0.38777 |
| 1 | stacking | 7 | paired | +0.52769 | +0.44699 |
| 1 | threshold | 7 | paired | +0.34564 | +0.36474 |
| 1 | top_k | 7 | paired | +0.40642 | +0.40966 |
| 2 | – | 7 | paired | +0.19083 | +0.22657 |
| 5 | backward_elimination | 3 | paired | -0.16656 | -0.13825 |
| 5 | best_party | 3 | paired | -0.16656 | -0.13825 |
| 5 | cost_aware | 3 | paired | -0.16656 | -0.13825 |
| 5 | diversity_selection | 3 | paired | -0.16656 | -0.13825 |
| 5 | dynamic_selection | 3 | paired | -0.19304 | -0.09430 |
| 5 | equal_weights | 3 | paired | -0.22016 | -0.10133 |
| 5 | exhaustive_selection | 3 | paired | -0.16656 | -0.13825 |
| 5 | forward_selection | 3 | paired | -0.16656 | -0.13825 |
| 5 | learned_weights | 3 | paired | -0.18487 | -0.09486 |
| 5 | stacking | 3 | paired | +0.06443 | +0.00760 |
| 5 | threshold | 3 | paired | -0.16656 | -0.13825 |
| 5 | top_k | 3 | paired | -0.16656 | -0.13825 |
| 6 | – | 3 | paired | -0.26051 | -0.18043 |
| 8 | – | 4 | paired | -0.21932 | -0.13284 |
| 9 | backward_elimination | 4 | paired | -0.03650 | -0.03491 |
| 9 | best_party | 4 | paired | -0.14061 | -0.14270 |
| 9 | cost_aware | 4 | paired | -0.03650 | -0.03491 |
| 9 | diversity_selection | 4 | paired | -0.03650 | -0.03491 |
| 9 | dynamic_selection | 4 | paired | -0.01813 | -0.00881 |
| 9 | equal_weights | 4 | paired | -0.05169 | -0.02287 |
| 9 | exhaustive_selection | 4 | paired | -0.03650 | -0.03491 |
| 9 | forward_selection | 4 | paired | -0.03650 | -0.03491 |
| 9 | learned_weights | 4 | paired | -0.05951 | -0.02238 |
| 9 | stacking | 4 | paired | +0.08943 | +0.02909 |
| 9 | threshold | 4 | paired | -0.14061 | -0.14270 |
| 9 | top_k | 4 | paired | -0.04043 | -0.01996 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06648 | +0.08382 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03854 | +0.09284 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.22718 | +0.16123 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01282 | +0.02793 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06567 | +0.10238 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09633 | -0.02890 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00654 | +0.01085 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04740 | +0.09017 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 368.1124 | – | backward_elimination 0.2510, best_party 0.0599, cost_aware 0.2156, diversity_selection 0.2727, dynamic_selection 0.2776, equal_weights 0.3071, exhaustive_selection 0.2848, forward_selection 0.2812, learned_weights 0.5762, stacking 0.5086, threshold 0.1845, top_k 0.2635 | 11059200 | – |
| 2 | – | – | 0.0323 | 0.0943 | – | 1466368 | – |
| 3 | – | – | 82.0996 | 0.1290 | – | – | – |
| 4 | – | – | 65.9867 | 0.1385 | – | – | – |
| 5 | – | – | 295.2651 | – | backward_elimination 0.0668, best_party 0.0567, cost_aware 0.0626, diversity_selection 0.0945, dynamic_selection 0.5444, equal_weights 0.4703, exhaustive_selection 0.1067, forward_selection 0.0923, learned_weights 0.5341, stacking 0.4925, threshold 0.0958, top_k 0.0493 | 12488704 | – |
| 6 | – | – | 0.0177 | 0.0957 | – | 1159168 | – |
| 7 | – | – | 1.4719 | 0.1303 | – | – | – |
| 8 | – | – | 0.0336 | 0.0800 | – | 950272 | – |
| 9 | – | – | 323.6570 | – | backward_elimination 0.2419, best_party 0.0785, cost_aware 0.1861, diversity_selection 0.1846, dynamic_selection 0.2446, equal_weights 0.2130, exhaustive_selection 0.2649, forward_selection 0.2432, learned_weights 0.4316, stacking 0.3965, threshold 0.0666, top_k 0.1841 | 10694656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
