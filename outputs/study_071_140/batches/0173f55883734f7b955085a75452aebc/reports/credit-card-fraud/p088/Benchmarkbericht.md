# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88570 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84694 | 0.99935 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83019 | 0.99933 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81175 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81514 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88570 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78552 | 0.99921 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84730 | 0.99937 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76933 | 0.99907 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.00618 | -0.00004 |
| 3 | – | 9 | paired | -0.04977 | -0.00019 |
| 4 | backward_elimination | 1 | paired | -0.04817 | -0.00016 |
| 4 | best_party | 1 | paired | -0.00475 | -0.00002 |
| 4 | cost_aware | 1 | paired | -0.00475 | -0.00002 |
| 4 | diversity_selection | 1 | paired | -0.00475 | -0.00002 |
| 4 | dynamic_selection | 1 | paired | -0.07127 | -0.00023 |
| 4 | equal_weights | 1 | paired | -0.06534 | -0.00021 |
| 4 | exhaustive_selection | 1 | paired | -0.00475 | -0.00002 |
| 4 | forward_selection | 1 | paired | -0.00475 | -0.00002 |
| 4 | learned_weights | 1 | paired | -0.02660 | -0.00009 |
| 4 | stacking | 1 | paired | -0.02455 | -0.00009 |
| 4 | threshold | 1 | paired | -0.04264 | -0.00014 |
| 4 | top_k | 1 | paired | -0.00475 | -0.00002 |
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
| 6 | backward_elimination | 8 | paired | -0.01496 | -0.00005 |
| 6 | best_party | 8 | paired | -0.00618 | -0.00004 |
| 6 | cost_aware | 8 | paired | -0.01496 | -0.00005 |
| 6 | diversity_selection | 8 | paired | -0.01496 | -0.00005 |
| 6 | dynamic_selection | 8 | paired | -0.10636 | -0.00032 |
| 6 | equal_weights | 8 | paired | -0.09300 | -0.00028 |
| 6 | exhaustive_selection | 8 | paired | -0.01496 | -0.00005 |
| 6 | forward_selection | 8 | paired | -0.01496 | -0.00005 |
| 6 | learned_weights | 8 | paired | -0.04458 | -0.00016 |
| 6 | stacking | 8 | paired | -0.02012 | -0.00007 |
| 6 | threshold | 8 | paired | -0.01496 | -0.00005 |
| 6 | top_k | 8 | paired | -0.01496 | -0.00005 |
| 7 | – | 1 | paired | -0.13213 | -0.00049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00689 | -0.00003 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06269 | -0.00024 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02429 | -0.00008 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02580 | -0.00009 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02495 | -0.00009 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08753 | -0.00027 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00982 | -0.00004 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07998 | -0.00025 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02697 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 76.5536 | 0.2744 | – | – | – |
| 2 | – | – | 0.0245 | 0.2850 | – | – | – |
| 3 | – | – | 0.0220 | 0.2501 | – | – | – |
| 4 | – | – | 153.0537 | – | backward_elimination 0.7908, best_party 0.1972, cost_aware 0.1962, diversity_selection 0.1948, dynamic_selection 1.0043, equal_weights 0.9871, exhaustive_selection 0.1884, forward_selection 0.1912, learned_weights 0.9637, stacking 0.9671, threshold 0.6701, top_k 0.2526 | – | – |
| 5 | – | – | 148.3560 | – | backward_elimination 0.2392, best_party 0.2692, cost_aware 0.2333, diversity_selection 0.2469, dynamic_selection 1.2271, equal_weights 1.0917, exhaustive_selection 0.2143, forward_selection 0.2118, learned_weights 1.0118, stacking 1.0151, threshold 0.4123, top_k 0.2282 | – | – |
| 6 | – | – | 153.0641 | – | backward_elimination 0.4788, best_party 0.2407, cost_aware 0.4797, diversity_selection 0.4581, dynamic_selection 1.0496, equal_weights 1.2046, exhaustive_selection 0.4885, forward_selection 0.4961, learned_weights 1.1019, stacking 1.2531, threshold 0.5584, top_k 0.4352 | – | – |
| 7 | – | – | 0.0221 | 0.2569 | – | – | – |
| 8 | – | – | 72.5553 | 0.2146 | – | – | – |
| 9 | – | – | 76.5109 | 0.2213 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
