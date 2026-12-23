# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 3 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 4 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.34245 | 0.68122 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35343 | 0.69102 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42300 | 0.74462 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39128 | 0.74754 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42235 | 0.74332 |
| 6 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35578 | 0.68168 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37042 | 0.69175 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44542 | 0.74430 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39346 | 0.74948 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.44578 | 0.74296 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.34593 | 0.69488 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36028 | 0.70500 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41803 | 0.74057 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39993 | 0.74705 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |
| 9 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.41731 | 0.73909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.03780 | +0.02506 |
| 4 | – | 1 | paired | +0.05449 | +0.02416 |
| 5 | backward_elimination | 6 | paired | +0.03780 | +0.02506 |
| 5 | best_party | 6 | paired | +0.03780 | +0.02506 |
| 5 | cost_aware | 6 | paired | +0.03780 | +0.02506 |
| 5 | diversity_selection | 6 | paired | +0.03780 | +0.02506 |
| 5 | dynamic_selection | 6 | paired | -0.04210 | -0.03705 |
| 5 | equal_weights | 6 | paired | -0.03112 | -0.02724 |
| 5 | exhaustive_selection | 6 | paired | +0.03780 | +0.02506 |
| 5 | forward_selection | 6 | paired | +0.03780 | +0.02506 |
| 5 | learned_weights | 6 | paired | +0.03845 | +0.02635 |
| 5 | stacking | 6 | paired | +0.00672 | +0.02927 |
| 5 | threshold | 6 | paired | +0.03780 | +0.02506 |
| 5 | top_k | 6 | paired | +0.03780 | +0.02506 |
| 7 | backward_elimination | 1 | paired | +0.05449 | +0.02416 |
| 7 | best_party | 1 | paired | +0.05449 | +0.02416 |
| 7 | cost_aware | 1 | paired | +0.05449 | +0.02416 |
| 7 | diversity_selection | 1 | paired | +0.05449 | +0.02416 |
| 7 | dynamic_selection | 1 | paired | -0.03552 | -0.03712 |
| 7 | equal_weights | 1 | paired | -0.02087 | -0.02704 |
| 7 | exhaustive_selection | 1 | paired | +0.05449 | +0.02416 |
| 7 | forward_selection | 1 | paired | +0.05449 | +0.02416 |
| 7 | learned_weights | 1 | paired | +0.05413 | +0.02550 |
| 7 | stacking | 1 | paired | +0.00217 | +0.03068 |
| 7 | threshold | 1 | paired | +0.05449 | +0.02416 |
| 7 | top_k | 1 | paired | +0.05449 | +0.02416 |
| 8 | backward_elimination | 3 | paired | +0.03064 | +0.02025 |
| 8 | best_party | 3 | paired | +0.03064 | +0.02025 |
| 8 | cost_aware | 3 | paired | +0.03064 | +0.02025 |
| 8 | diversity_selection | 3 | paired | +0.03064 | +0.02025 |
| 8 | dynamic_selection | 3 | paired | -0.04074 | -0.02395 |
| 8 | equal_weights | 3 | paired | -0.02639 | -0.01383 |
| 8 | exhaustive_selection | 3 | paired | +0.03064 | +0.02025 |
| 8 | forward_selection | 3 | paired | +0.03064 | +0.02025 |
| 8 | learned_weights | 3 | paired | +0.03136 | +0.02173 |
| 8 | stacking | 3 | paired | +0.01326 | +0.02822 |
| 8 | threshold | 3 | paired | +0.03064 | +0.02025 |
| 8 | top_k | 3 | paired | +0.03064 | +0.02025 |
| 9 | – | 3 | paired | +0.03064 | +0.02025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04131 | +0.02453 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00739 | +0.02939 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02613 | -0.02270 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04097 | +0.02316 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03945 | -0.03271 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8105 | 216.9457 | – | – | – |
| 2 | – | – | 0.4544 | 187.5691 | – | 4022272 | – |
| 3 | – | – | 0.6840 | 209.6068 | – | – | – |
| 4 | – | – | 0.4043 | 199.7163 | – | 4014080 | – |
| 5 | – | – | 1.1995 | – | backward_elimination 190.9672, best_party 184.7462, cost_aware 185.5587, diversity_selection 183.8453, dynamic_selection 238.2685, equal_weights 241.1025, exhaustive_selection 177.2313, forward_selection 178.6872, learned_weights 234.4345, stacking 230.7751, threshold 145.2377, top_k 136.4921 | 25325568 | – |
| 6 | – | – | 0.6460 | 205.5487 | – | – | – |
| 7 | – | – | 1.3727 | – | backward_elimination 158.5021, best_party 174.5654, cost_aware 176.1697, diversity_selection 179.5662, dynamic_selection 234.5577, equal_weights 225.0396, exhaustive_selection 178.5169, forward_selection 176.2723, learned_weights 226.4440, stacking 225.8548, threshold 175.1048, top_k 179.7290 | 26046464 | – |
| 8 | – | – | 1.2932 | – | backward_elimination 174.6855, best_party 168.1300, cost_aware 132.3457, diversity_selection 123.3538, dynamic_selection 199.4455, equal_weights 212.9440, exhaustive_selection 153.0079, forward_selection 146.6506, learned_weights 184.3209, stacking 180.6725, threshold 135.3030, top_k 133.4845 | 25370624 | – |
| 9 | – | – | 0.3386 | 192.8286 | – | 3346432 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
