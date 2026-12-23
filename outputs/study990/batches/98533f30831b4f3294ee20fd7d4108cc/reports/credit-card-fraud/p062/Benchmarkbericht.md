# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 2 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 3 | credit-card-fraud | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84172 | 0.99935 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84730 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84730 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 5 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 8 | credit-card-fraud | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00989 | -0.00004 |
| 1 | best_party | 2 | paired | -0.00989 | -0.00004 |
| 1 | cost_aware | 2 | paired | -0.00989 | -0.00004 |
| 1 | diversity_selection | 2 | paired | -0.00989 | -0.00004 |
| 1 | dynamic_selection | 2 | paired | -0.07063 | -0.00023 |
| 1 | equal_weights | 2 | paired | -0.06462 | -0.00021 |
| 1 | exhaustive_selection | 2 | paired | -0.00989 | -0.00004 |
| 1 | forward_selection | 2 | paired | -0.00989 | -0.00004 |
| 1 | learned_weights | 2 | paired | -0.01496 | -0.00005 |
| 1 | stacking | 2 | paired | -0.06462 | -0.00021 |
| 1 | threshold | 2 | paired | -0.00989 | -0.00004 |
| 1 | top_k | 2 | paired | -0.00989 | -0.00004 |
| 3 | – | 2 | paired | -0.00989 | -0.00004 |
| 4 | backward_elimination | 6 | paired | -0.01284 | -0.00005 |
| 4 | best_party | 6 | paired | -0.01284 | -0.00005 |
| 4 | cost_aware | 6 | paired | -0.01284 | -0.00005 |
| 4 | diversity_selection | 6 | paired | -0.01284 | -0.00005 |
| 4 | dynamic_selection | 6 | paired | -0.05499 | -0.00019 |
| 4 | equal_weights | 6 | paired | -0.04941 | -0.00018 |
| 4 | exhaustive_selection | 6 | paired | -0.01284 | -0.00005 |
| 4 | forward_selection | 6 | paired | -0.01284 | -0.00005 |
| 4 | learned_weights | 6 | paired | -0.02800 | -0.00011 |
| 4 | stacking | 6 | paired | -0.04392 | -0.00016 |
| 4 | threshold | 6 | paired | -0.04941 | -0.00018 |
| 4 | top_k | 6 | paired | -0.01284 | -0.00005 |
| 7 | – | 5 | paired | -0.31640 | -0.00075 |
| 8 | – | 6 | paired | -0.01284 | -0.00005 |
| 9 | backward_elimination | 5 | paired | -0.00475 | -0.00002 |
| 9 | best_party | 5 | paired | -0.00475 | -0.00002 |
| 9 | cost_aware | 5 | paired | -0.00475 | -0.00002 |
| 9 | diversity_selection | 5 | paired | -0.00475 | -0.00002 |
| 9 | dynamic_selection | 5 | paired | -0.11595 | -0.00035 |
| 9 | equal_weights | 5 | paired | -0.10259 | -0.00032 |
| 9 | exhaustive_selection | 5 | paired | -0.00475 | -0.00002 |
| 9 | forward_selection | 5 | paired | -0.00475 | -0.00002 |
| 9 | learned_weights | 5 | paired | -0.00475 | -0.00002 |
| 9 | stacking | 5 | paired | -0.02970 | -0.00011 |
| 9 | threshold | 5 | paired | -0.00475 | -0.00002 |
| 9 | top_k | 5 | paired | -0.00475 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01591 | -0.00006 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07221 | -0.00023 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04608 | -0.00016 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02135 | -0.00008 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08052 | -0.00026 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11304 | -0.00028 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 151.3776 | – | backward_elimination 0.3272, best_party 0.3421, cost_aware 0.3304, diversity_selection 0.3376, dynamic_selection 0.6888, equal_weights 0.8537, exhaustive_selection 0.3426, forward_selection 0.3296, learned_weights 0.6728, stacking 0.7439, threshold 0.3600, top_k 0.4615 | 11120640 | – |
| 2 | – | – | 126.1496 | 0.4281 | – | – | – |
| 3 | – | – | 0.0755 | 0.5510 | – | 12578816 | – |
| 4 | – | – | 168.8979 | – | backward_elimination 0.3130, best_party 0.3491, cost_aware 0.3230, diversity_selection 0.3354, dynamic_selection 0.6683, equal_weights 0.7063, exhaustive_selection 0.2894, forward_selection 0.3338, learned_weights 0.7331, stacking 0.7578, threshold 0.8056, top_k 0.3864 | 10694656 | – |
| 5 | – | – | 123.8453 | 0.3995 | – | – | – |
| 6 | – | – | 162.1305 | 0.3983 | – | – | – |
| 7 | – | – | 0.0825 | 0.4443 | – | 12120064 | – |
| 8 | – | – | 0.0695 | 0.4571 | – | 10690560 | – |
| 9 | – | – | 146.2206 | – | backward_elimination 0.3503, best_party 0.4318, cost_aware 0.3510, diversity_selection 0.3622, dynamic_selection 0.6859, equal_weights 0.6658, exhaustive_selection 0.3917, forward_selection 0.3334, learned_weights 0.7837, stacking 0.6580, threshold 0.3954, top_k 0.3268 | 13193216 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
