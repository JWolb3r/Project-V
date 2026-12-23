# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83317 | 0.99933 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87385 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88154 | 0.99946 |
| 4 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84661 | 0.99933 |
| 5 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82741 | 0.99930 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84438 | 0.99935 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84172 | 0.99935 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83596 | 0.99932 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82439 | 0.99930 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86349 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86571 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87083 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87763 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.75468 | 0.99912 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.01034 | -0.00007 |
| 3 | backward_elimination | 5 | paired | -0.01034 | -0.00007 |
| 3 | best_party | 5 | paired | -0.01034 | -0.00007 |
| 3 | cost_aware | 5 | paired | -0.01034 | -0.00007 |
| 3 | diversity_selection | 5 | paired | -0.01034 | -0.00007 |
| 3 | dynamic_selection | 5 | paired | -0.05291 | -0.00018 |
| 3 | equal_weights | 5 | paired | -0.05871 | -0.00019 |
| 3 | exhaustive_selection | 5 | paired | -0.01034 | -0.00007 |
| 3 | forward_selection | 5 | paired | -0.01034 | -0.00007 |
| 3 | learned_weights | 5 | paired | -0.01034 | -0.00007 |
| 3 | stacking | 5 | paired | -0.01803 | -0.00007 |
| 3 | threshold | 5 | paired | -0.01034 | -0.00007 |
| 3 | top_k | 5 | paired | -0.01034 | -0.00007 |
| 4 | – | 8 | paired | -0.05010 | -0.00021 |
| 6 | backward_elimination | 1 | paired | -0.06550 | -0.00025 |
| 6 | best_party | 1 | paired | -0.06550 | -0.00025 |
| 6 | cost_aware | 1 | paired | -0.06550 | -0.00025 |
| 6 | diversity_selection | 1 | paired | -0.07405 | -0.00026 |
| 6 | dynamic_selection | 1 | paired | -0.10921 | -0.00033 |
| 6 | equal_weights | 1 | paired | -0.08346 | -0.00026 |
| 6 | exhaustive_selection | 1 | paired | -0.06550 | -0.00025 |
| 6 | forward_selection | 1 | paired | -0.06550 | -0.00025 |
| 6 | learned_weights | 1 | paired | -0.05709 | -0.00021 |
| 6 | stacking | 1 | paired | -0.05975 | -0.00021 |
| 6 | threshold | 1 | paired | -0.08346 | -0.00026 |
| 6 | top_k | 1 | paired | -0.06550 | -0.00025 |
| 7 | backward_elimination | 8 | paired | -0.01908 | -0.00012 |
| 7 | best_party | 8 | paired | -0.01908 | -0.00012 |
| 7 | cost_aware | 8 | paired | -0.01908 | -0.00012 |
| 7 | diversity_selection | 8 | paired | -0.01908 | -0.00012 |
| 7 | dynamic_selection | 8 | paired | -0.08440 | -0.00028 |
| 7 | equal_weights | 8 | paired | -0.07233 | -0.00025 |
| 7 | exhaustive_selection | 8 | paired | -0.01908 | -0.00012 |
| 7 | forward_selection | 8 | paired | -0.01908 | -0.00012 |
| 7 | learned_weights | 8 | paired | -0.03322 | -0.00012 |
| 7 | stacking | 8 | paired | -0.03100 | -0.00012 |
| 7 | threshold | 8 | paired | -0.02588 | -0.00011 |
| 7 | top_k | 8 | paired | -0.01908 | -0.00012 |
| 9 | – | 1 | paired | -0.14678 | -0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06907 | -0.00024 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03355 | -0.00013 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08217 | -0.00026 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03626 | -0.00013 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03989 | -0.00015 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03449 | -0.00015 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07150 | -0.00023 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03164 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 64.4928 | 0.2051 | – | – | – |
| 2 | – | – | 0.0211 | 0.2064 | – | – | – |
| 3 | – | – | 112.5032 | – | backward_elimination 0.1832, best_party 0.1733, cost_aware 0.1707, diversity_selection 0.1751, dynamic_selection 0.5158, equal_weights 0.5093, exhaustive_selection 0.1768, forward_selection 0.1716, learned_weights 0.4967, stacking 0.4987, threshold 0.1709, top_k 0.1740 | – | – |
| 4 | – | – | 0.0187 | 0.1906 | – | – | – |
| 5 | – | – | 59.5917 | 0.2017 | – | – | – |
| 6 | – | – | 118.1804 | – | backward_elimination 0.1545, best_party 0.1565, cost_aware 0.1554, diversity_selection 0.3235, dynamic_selection 0.5105, equal_weights 0.4967, exhaustive_selection 0.1598, forward_selection 0.1552, learned_weights 0.4958, stacking 0.4957, threshold 0.4977, top_k 0.1528 | – | – |
| 7 | – | – | 107.0503 | – | backward_elimination 0.1987, best_party 0.1983, cost_aware 0.2031, diversity_selection 0.1985, dynamic_selection 0.5332, equal_weights 0.5364, exhaustive_selection 0.2024, forward_selection 0.1999, learned_weights 0.5506, stacking 0.5698, threshold 0.3975, top_k 0.2119 | – | – |
| 8 | – | – | 56.9996 | 0.1912 | – | – | – |
| 9 | – | – | 0.0231 | 0.2260 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
