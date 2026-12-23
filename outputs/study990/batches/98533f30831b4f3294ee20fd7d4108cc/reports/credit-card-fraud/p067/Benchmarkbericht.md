# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85578 | 0.99940 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87176 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85027 | 0.99939 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89358 | 0.99953 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86653 | 0.99944 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 4 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90146 | 0.99956 |
| 6 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90299 | 0.99956 |
| 9 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88387 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01284 | -0.00005 |
| 1 | best_party | 7 | paired | -0.01284 | -0.00005 |
| 1 | cost_aware | 7 | paired | -0.01284 | -0.00005 |
| 1 | diversity_selection | 7 | paired | -0.01284 | -0.00005 |
| 1 | dynamic_selection | 7 | paired | -0.04093 | -0.00014 |
| 1 | equal_weights | 7 | paired | -0.03551 | -0.00012 |
| 1 | exhaustive_selection | 7 | paired | -0.01284 | -0.00005 |
| 1 | forward_selection | 7 | paired | -0.01284 | -0.00005 |
| 1 | learned_weights | 7 | paired | -0.01781 | -0.00007 |
| 1 | stacking | 7 | paired | -0.02495 | -0.00009 |
| 1 | threshold | 7 | paired | -0.01284 | -0.00005 |
| 1 | top_k | 7 | paired | -0.01284 | -0.00005 |
| 2 | – | 6 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 4 | paired | +0.01111 | +0.00004 |
| 3 | best_party | 4 | paired | +0.01111 | +0.00004 |
| 3 | cost_aware | 4 | paired | +0.01111 | +0.00004 |
| 3 | diversity_selection | 4 | paired | +0.01111 | +0.00004 |
| 3 | dynamic_selection | 4 | paired | -0.04721 | -0.00016 |
| 3 | equal_weights | 4 | paired | -0.04161 | -0.00014 |
| 3 | exhaustive_selection | 4 | paired | +0.01111 | +0.00004 |
| 3 | forward_selection | 4 | paired | +0.01111 | +0.00004 |
| 3 | learned_weights | 4 | paired | +0.00170 | +0.00000 |
| 3 | stacking | 4 | paired | -0.02536 | -0.00009 |
| 3 | threshold | 4 | paired | +0.01111 | +0.00004 |
| 3 | top_k | 4 | paired | +0.01111 | +0.00004 |
| 5 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 5 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 5 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 5 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 6 | paired | -0.03494 | -0.00012 |
| 5 | equal_weights | 6 | paired | -0.02970 | -0.00011 |
| 5 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 5 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 5 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 6 | paired | -0.01449 | -0.00005 |
| 5 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 8 | – | 4 | paired | +0.01111 | +0.00004 |
| 9 | – | 7 | paired | -0.01284 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00537 | -0.00002 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04103 | -0.00014 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03561 | -0.00012 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02160 | -0.00008 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00058 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 167.2890 | – | backward_elimination 0.3538, best_party 0.3349, cost_aware 0.3131, diversity_selection 0.3235, dynamic_selection 0.6460, equal_weights 0.6849, exhaustive_selection 0.3560, forward_selection 0.3610, learned_weights 0.6976, stacking 0.7048, threshold 0.3273, top_k 0.3402 | 11026432 | – |
| 2 | – | – | 0.0724 | 0.4031 | – | 10186752 | – |
| 3 | – | – | 152.9858 | – | backward_elimination 0.3477, best_party 0.3270, cost_aware 0.3433, diversity_selection 0.3419, dynamic_selection 0.6502, equal_weights 0.7455, exhaustive_selection 0.3800, forward_selection 0.3326, learned_weights 0.6326, stacking 0.6447, threshold 0.3458, top_k 0.3773 | 12730368 | – |
| 4 | – | – | 121.8829 | 0.4692 | – | – | – |
| 5 | – | – | 149.0623 | – | backward_elimination 0.2839, best_party 0.2905, cost_aware 0.2677, diversity_selection 0.2653, dynamic_selection 0.6775, equal_weights 0.7432, exhaustive_selection 0.4921, forward_selection 0.2872, learned_weights 0.6272, stacking 0.5550, threshold 0.2422, top_k 0.2473 | 13746176 | – |
| 6 | – | – | 120.3854 | 0.4770 | – | – | – |
| 7 | – | – | 148.6560 | 0.4437 | – | – | – |
| 8 | – | – | 0.0851 | 0.4860 | – | 8925184 | – |
| 9 | – | – | 0.0583 | 0.4123 | – | 10604544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
