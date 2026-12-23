# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81232 | 0.99926 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82439 | 0.99930 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86349 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86571 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87083 | 0.99944 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87763 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.75468 | 0.99912 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83596 | 0.99932 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83596 | 0.99932 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83596 | 0.99932 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82741 | 0.99930 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81801 | 0.99930 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83596 | 0.99932 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83596 | 0.99932 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84438 | 0.99935 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84172 | 0.99935 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81801 | 0.99930 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83596 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83317 | 0.99933 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87385 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88154 | 0.99946 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.05010 | -0.00021 |
| 3 | backward_elimination | 9 | paired | -0.01908 | -0.00012 |
| 3 | best_party | 9 | paired | -0.01908 | -0.00012 |
| 3 | cost_aware | 9 | paired | -0.01908 | -0.00012 |
| 3 | diversity_selection | 9 | paired | -0.01908 | -0.00012 |
| 3 | dynamic_selection | 9 | paired | -0.08440 | -0.00028 |
| 3 | equal_weights | 9 | paired | -0.07233 | -0.00025 |
| 3 | exhaustive_selection | 9 | paired | -0.01908 | -0.00012 |
| 3 | forward_selection | 9 | paired | -0.01908 | -0.00012 |
| 3 | learned_weights | 9 | paired | -0.03322 | -0.00012 |
| 3 | stacking | 9 | paired | -0.03100 | -0.00012 |
| 3 | threshold | 9 | paired | -0.02588 | -0.00011 |
| 3 | top_k | 9 | paired | -0.01908 | -0.00012 |
| 4 | – | 2 | paired | -0.14678 | -0.00044 |
| 5 | backward_elimination | 2 | paired | -0.06550 | -0.00025 |
| 5 | best_party | 2 | paired | -0.06550 | -0.00025 |
| 5 | cost_aware | 2 | paired | -0.06550 | -0.00025 |
| 5 | diversity_selection | 2 | paired | -0.07405 | -0.00026 |
| 5 | dynamic_selection | 2 | paired | -0.10921 | -0.00033 |
| 5 | equal_weights | 2 | paired | -0.08346 | -0.00026 |
| 5 | exhaustive_selection | 2 | paired | -0.06550 | -0.00025 |
| 5 | forward_selection | 2 | paired | -0.06550 | -0.00025 |
| 5 | learned_weights | 2 | paired | -0.05709 | -0.00021 |
| 5 | stacking | 2 | paired | -0.05975 | -0.00021 |
| 5 | threshold | 2 | paired | -0.08346 | -0.00026 |
| 5 | top_k | 2 | paired | -0.06550 | -0.00025 |
| 6 | backward_elimination | 7 | paired | -0.01034 | -0.00007 |
| 6 | best_party | 7 | paired | -0.01034 | -0.00007 |
| 6 | cost_aware | 7 | paired | -0.01034 | -0.00007 |
| 6 | diversity_selection | 7 | paired | -0.01034 | -0.00007 |
| 6 | dynamic_selection | 7 | paired | -0.05291 | -0.00018 |
| 6 | equal_weights | 7 | paired | -0.05871 | -0.00019 |
| 6 | exhaustive_selection | 7 | paired | -0.01034 | -0.00007 |
| 6 | forward_selection | 7 | paired | -0.01034 | -0.00007 |
| 6 | learned_weights | 7 | paired | -0.01034 | -0.00007 |
| 6 | stacking | 7 | paired | -0.01803 | -0.00007 |
| 6 | threshold | 7 | paired | -0.01034 | -0.00007 |
| 6 | top_k | 7 | paired | -0.01034 | -0.00007 |
| 8 | – | 7 | paired | -0.01034 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03989 | -0.00015 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03626 | -0.00013 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07150 | -0.00023 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06907 | -0.00024 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03355 | -0.00013 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03449 | -0.00015 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03164 | -0.00015 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08217 | -0.00026 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0202 | 0.2050 | – | – | – |
| 2 | – | – | 64.3603 | 0.2052 | – | – | – |
| 3 | – | – | 107.0863 | – | backward_elimination 0.2038, best_party 0.2052, cost_aware 0.2102, diversity_selection 0.2049, dynamic_selection 0.5457, equal_weights 0.5428, exhaustive_selection 0.1992, forward_selection 0.2025, learned_weights 0.5425, stacking 0.5382, threshold 0.3663, top_k 0.1972 | – | – |
| 4 | – | – | 0.0219 | 0.2204 | – | – | – |
| 5 | – | – | 117.9273 | – | backward_elimination 0.1583, best_party 0.1603, cost_aware 0.1553, diversity_selection 0.3231, dynamic_selection 0.4988, equal_weights 0.4908, exhaustive_selection 0.1560, forward_selection 0.1562, learned_weights 0.5007, stacking 0.5022, threshold 0.4931, top_k 0.1541 | – | – |
| 6 | – | – | 112.1940 | – | backward_elimination 0.1759, best_party 0.1755, cost_aware 0.1745, diversity_selection 0.1739, dynamic_selection 0.5118, equal_weights 0.5071, exhaustive_selection 0.1709, forward_selection 0.1766, learned_weights 0.5118, stacking 0.5117, threshold 0.1844, top_k 0.1836 | – | – |
| 7 | – | – | 59.4788 | 0.1893 | – | – | – |
| 8 | – | – | 0.0219 | 0.2129 | – | – | – |
| 9 | – | – | 56.9283 | 0.1877 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
