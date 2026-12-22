# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88570 | 0.99949 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78552 | 0.99921 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84730 | 0.99937 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87176 | 0.99946 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84694 | 0.99935 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76933 | 0.99907 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81175 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81514 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88570 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83019 | 0.99933 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.01496 | -0.00005 |
| 2 | best_party | 7 | paired | -0.00618 | -0.00004 |
| 2 | cost_aware | 7 | paired | -0.01496 | -0.00005 |
| 2 | diversity_selection | 7 | paired | -0.01496 | -0.00005 |
| 2 | dynamic_selection | 7 | paired | -0.10636 | -0.00032 |
| 2 | equal_weights | 7 | paired | -0.09300 | -0.00028 |
| 2 | exhaustive_selection | 7 | paired | -0.01496 | -0.00005 |
| 2 | forward_selection | 7 | paired | -0.01496 | -0.00005 |
| 2 | learned_weights | 7 | paired | -0.04458 | -0.00016 |
| 2 | stacking | 7 | paired | -0.02012 | -0.00007 |
| 2 | threshold | 7 | paired | -0.01496 | -0.00005 |
| 2 | top_k | 7 | paired | -0.01496 | -0.00005 |
| 3 | – | 9 | paired | -0.04977 | -0.00019 |
| 4 | – | 1 | paired | -0.13213 | -0.00049 |
| 5 | backward_elimination | 9 | paired | -0.00974 | -0.00004 |
| 5 | best_party | 9 | paired | -0.00974 | -0.00004 |
| 5 | cost_aware | 9 | paired | -0.00974 | -0.00004 |
| 5 | diversity_selection | 9 | paired | -0.00974 | -0.00004 |
| 5 | dynamic_selection | 9 | paired | -0.08496 | -0.00026 |
| 5 | equal_weights | 9 | paired | -0.08158 | -0.00026 |
| 5 | exhaustive_selection | 9 | paired | -0.00974 | -0.00004 |
| 5 | forward_selection | 9 | paired | -0.00974 | -0.00004 |
| 5 | learned_weights | 9 | paired | -0.00974 | -0.00004 |
| 5 | stacking | 9 | paired | -0.03019 | -0.00011 |
| 5 | threshold | 9 | paired | -0.01979 | -0.00007 |
| 5 | top_k | 9 | paired | -0.00974 | -0.00004 |
| 6 | – | 7 | paired | -0.00618 | -0.00004 |
| 8 | backward_elimination | 1 | paired | -0.04817 | -0.00016 |
| 8 | best_party | 1 | paired | -0.00475 | -0.00002 |
| 8 | cost_aware | 1 | paired | -0.00475 | -0.00002 |
| 8 | diversity_selection | 1 | paired | -0.00475 | -0.00002 |
| 8 | dynamic_selection | 1 | paired | -0.07127 | -0.00023 |
| 8 | equal_weights | 1 | paired | -0.06534 | -0.00021 |
| 8 | exhaustive_selection | 1 | paired | -0.00475 | -0.00002 |
| 8 | forward_selection | 1 | paired | -0.00475 | -0.00002 |
| 8 | learned_weights | 1 | paired | -0.02660 | -0.00009 |
| 8 | stacking | 1 | paired | -0.02455 | -0.00009 |
| 8 | threshold | 1 | paired | -0.04264 | -0.00014 |
| 8 | top_k | 1 | paired | -0.00475 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00689 | -0.00003 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02697 | -0.00009 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07998 | -0.00025 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02580 | -0.00009 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08753 | -0.00027 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06269 | -0.00024 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02495 | -0.00009 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02429 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 77.1588 | 0.2151 | – | – | – |
| 2 | – | – | 154.4845 | – | backward_elimination 0.4278, best_party 0.2210, cost_aware 0.4201, diversity_selection 0.4219, dynamic_selection 0.9816, equal_weights 0.9784, exhaustive_selection 0.4522, forward_selection 0.5633, learned_weights 1.2249, stacking 1.2571, threshold 0.4829, top_k 0.4528 | – | – |
| 3 | – | – | 0.0220 | 0.2488 | – | – | – |
| 4 | – | – | 0.0226 | 0.2567 | – | – | – |
| 5 | – | – | 150.0605 | – | backward_elimination 0.2105, best_party 0.2028, cost_aware 0.2033, diversity_selection 0.2087, dynamic_selection 1.0330, equal_weights 1.0876, exhaustive_selection 0.2307, forward_selection 0.2172, learned_weights 1.0586, stacking 1.0572, threshold 0.4307, top_k 0.2472 | – | – |
| 6 | – | – | 0.0277 | 0.2803 | – | – | – |
| 7 | – | – | 73.2464 | 0.2230 | – | – | – |
| 8 | – | – | 154.2410 | – | backward_elimination 0.8629, best_party 0.2179, cost_aware 0.2164, diversity_selection 0.2220, dynamic_selection 1.3288, equal_weights 0.9934, exhaustive_selection 0.1963, forward_selection 0.1952, learned_weights 0.9931, stacking 1.0261, threshold 0.6116, top_k 0.2349 | – | – |
| 9 | – | – | 77.3222 | 0.2113 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
