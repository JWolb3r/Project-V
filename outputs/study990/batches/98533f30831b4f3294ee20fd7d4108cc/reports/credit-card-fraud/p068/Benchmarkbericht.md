# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86653 | 0.99944 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88697 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90146 | 0.99956 |
| 4 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84467 | 0.99937 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85027 | 0.99939 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90299 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85578 | 0.99940 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87176 | 0.99946 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88387 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.01111 | +0.00004 |
| 2 | – | 6 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 6 | paired | -0.03494 | -0.00012 |
| 3 | equal_weights | 6 | paired | -0.02970 | -0.00011 |
| 3 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 6 | paired | -0.01449 | -0.00005 |
| 3 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 5 | – | 8 | paired | -0.01284 | -0.00005 |
| 7 | backward_elimination | 4 | paired | +0.01111 | +0.00004 |
| 7 | best_party | 4 | paired | +0.01111 | +0.00004 |
| 7 | cost_aware | 4 | paired | +0.01111 | +0.00004 |
| 7 | diversity_selection | 4 | paired | +0.01111 | +0.00004 |
| 7 | dynamic_selection | 4 | paired | -0.04721 | -0.00016 |
| 7 | equal_weights | 4 | paired | -0.04161 | -0.00014 |
| 7 | exhaustive_selection | 4 | paired | +0.01111 | +0.00004 |
| 7 | forward_selection | 4 | paired | +0.01111 | +0.00004 |
| 7 | learned_weights | 4 | paired | +0.00170 | +0.00000 |
| 7 | stacking | 4 | paired | -0.02536 | -0.00009 |
| 7 | threshold | 4 | paired | +0.01111 | +0.00004 |
| 7 | top_k | 4 | paired | +0.01111 | +0.00004 |
| 9 | backward_elimination | 8 | paired | -0.01284 | -0.00005 |
| 9 | best_party | 8 | paired | -0.01284 | -0.00005 |
| 9 | cost_aware | 8 | paired | -0.01284 | -0.00005 |
| 9 | diversity_selection | 8 | paired | -0.01284 | -0.00005 |
| 9 | dynamic_selection | 8 | paired | -0.04093 | -0.00014 |
| 9 | equal_weights | 8 | paired | -0.03551 | -0.00012 |
| 9 | exhaustive_selection | 8 | paired | -0.01284 | -0.00005 |
| 9 | forward_selection | 8 | paired | -0.01284 | -0.00005 |
| 9 | learned_weights | 8 | paired | -0.01781 | -0.00007 |
| 9 | stacking | 8 | paired | -0.02495 | -0.00009 |
| 9 | threshold | 8 | paired | -0.01284 | -0.00005 |
| 9 | top_k | 8 | paired | -0.01284 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03561 | -0.00012 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00537 | -0.00002 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04103 | -0.00014 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02160 | -0.00008 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00058 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0867 | 0.5135 | – | 8679424 | – |
| 2 | – | – | 0.0610 | 0.4529 | – | 8732672 | – |
| 3 | – | – | 148.0328 | – | backward_elimination 0.3004, best_party 0.3022, cost_aware 0.3083, diversity_selection 0.3041, dynamic_selection 0.6336, equal_weights 0.6377, exhaustive_selection 0.3461, forward_selection 0.3470, learned_weights 0.7540, stacking 0.7021, threshold 0.3689, top_k 0.3150 | 12902400 | – |
| 4 | – | – | 119.3830 | 0.5374 | – | – | – |
| 5 | – | – | 0.0634 | 0.4487 | – | 7069696 | – |
| 6 | – | – | 120.3730 | 0.4592 | – | – | – |
| 7 | – | – | 151.1097 | – | backward_elimination 0.3369, best_party 0.3347, cost_aware 0.3532, diversity_selection 0.3428, dynamic_selection 0.6480, equal_weights 0.8216, exhaustive_selection 0.3843, forward_selection 0.3748, learned_weights 0.6443, stacking 0.6234, threshold 0.3210, top_k 0.3721 | 10862592 | – |
| 8 | – | – | 145.2223 | 0.5423 | – | – | – |
| 9 | – | – | 169.1228 | – | backward_elimination 0.3091, best_party 0.3050, cost_aware 0.2961, diversity_selection 0.3035, dynamic_selection 0.6655, equal_weights 0.7468, exhaustive_selection 0.3127, forward_selection 0.3106, learned_weights 0.5607, stacking 0.5254, threshold 0.2613, top_k 0.2511 | 10215424 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
