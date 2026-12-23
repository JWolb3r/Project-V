# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89589 | 0.90417 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88969 | 0.89840 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88969 | 0.89840 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89589 | 0.90417 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89467 | 0.90295 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89412 | 0.90238 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89589 | 0.90417 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89589 | 0.90417 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89788 | 0.90630 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89885 | 0.90715 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89412 | 0.90238 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89412 | 0.90238 |
| 2 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87255 | 0.88144 |
| 3 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89020 | 0.89845 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88792 | 0.89636 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88792 | 0.89636 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89020 | 0.89845 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89334 | 0.90188 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89284 | 0.90130 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89020 | 0.89845 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89020 | 0.89845 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88792 | 0.89636 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89314 | 0.90148 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89284 | 0.90130 |
| 4 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89020 | 0.89845 |
| 5 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 6 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88801 | 0.89628 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89127 | 0.89954 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88928 | 0.89751 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89350 | 0.90175 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88928 | 0.89751 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89017 | 0.89849 |
| 8 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89736 | 0.90581 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00293 | +0.00302 |
| 1 | best_party | 9 | paired | -0.00327 | -0.00275 |
| 1 | cost_aware | 9 | paired | -0.00327 | -0.00275 |
| 1 | diversity_selection | 9 | paired | +0.00293 | +0.00302 |
| 1 | dynamic_selection | 9 | paired | +0.00172 | +0.00180 |
| 1 | equal_weights | 9 | paired | +0.00116 | +0.00123 |
| 1 | exhaustive_selection | 9 | paired | +0.00293 | +0.00302 |
| 1 | forward_selection | 9 | paired | +0.00293 | +0.00302 |
| 1 | learned_weights | 9 | paired | +0.00492 | +0.00515 |
| 1 | stacking | 9 | paired | +0.00590 | +0.00600 |
| 1 | threshold | 9 | paired | +0.00116 | +0.00123 |
| 1 | top_k | 9 | paired | +0.00116 | +0.00123 |
| 2 | – | 6 | paired | -0.02053 | -0.01982 |
| 3 | – | 5 | paired | -0.00202 | -0.00184 |
| 4 | backward_elimination | 6 | paired | -0.00288 | -0.00282 |
| 4 | best_party | 6 | paired | -0.00516 | -0.00491 |
| 4 | cost_aware | 6 | paired | -0.00516 | -0.00491 |
| 4 | diversity_selection | 6 | paired | -0.00288 | -0.00282 |
| 4 | dynamic_selection | 6 | paired | +0.00026 | +0.00062 |
| 4 | equal_weights | 6 | paired | -0.00024 | +0.00003 |
| 4 | exhaustive_selection | 6 | paired | -0.00288 | -0.00282 |
| 4 | forward_selection | 6 | paired | -0.00288 | -0.00282 |
| 4 | learned_weights | 6 | paired | -0.00516 | -0.00491 |
| 4 | stacking | 6 | paired | +0.00006 | +0.00021 |
| 4 | threshold | 6 | paired | -0.00024 | +0.00003 |
| 4 | top_k | 6 | paired | -0.00288 | -0.00282 |
| 7 | backward_elimination | 5 | paired | -0.00202 | -0.00184 |
| 7 | best_party | 5 | paired | -0.00202 | -0.00184 |
| 7 | cost_aware | 5 | paired | -0.00202 | -0.00184 |
| 7 | diversity_selection | 5 | paired | -0.00419 | -0.00406 |
| 7 | dynamic_selection | 5 | paired | -0.00092 | -0.00079 |
| 7 | equal_weights | 5 | paired | -0.00292 | -0.00282 |
| 7 | exhaustive_selection | 5 | paired | -0.00202 | -0.00184 |
| 7 | forward_selection | 5 | paired | -0.00202 | -0.00184 |
| 7 | learned_weights | 5 | paired | -0.00202 | -0.00184 |
| 7 | stacking | 5 | paired | +0.00131 | +0.00141 |
| 7 | threshold | 5 | paired | -0.00292 | -0.00282 |
| 7 | top_k | 5 | paired | -0.00202 | -0.00184 |
| 8 | – | 9 | paired | +0.00441 | +0.00465 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00348 | -0.00317 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00125 | -0.00114 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00035 | +0.00054 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00066 | -0.00055 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00066 | -0.00052 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00348 | -0.00317 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00075 | -0.00053 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00066 | -0.00055 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00066 | -0.00055 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00138 | -0.00129 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00605 | -0.00567 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00066 | -0.00052 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00242 | +0.00254 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7236 | – | backward_elimination 1.3084, best_party 0.6441, cost_aware 0.6409, diversity_selection 1.2005, dynamic_selection 1.8034, equal_weights 1.7962, exhaustive_selection 1.6951, forward_selection 1.3978, learned_weights 2.0838, stacking 2.0271, threshold 1.9235, top_k 1.9475 | – | – |
| 2 | – | – | 0.0189 | 1.0817 | – | – | – |
| 3 | – | – | 0.0296 | 0.6263 | – | – | – |
| 4 | – | – | 8.0607 | – | backward_elimination 1.3382, best_party 0.6796, cost_aware 0.6496, diversity_selection 1.2010, dynamic_selection 1.8137, equal_weights 1.8658, exhaustive_selection 1.2037, forward_selection 1.1887, learned_weights 1.8603, stacking 1.8309, threshold 1.8295, top_k 1.2420 | – | – |
| 5 | – | – | 10.9091 | 0.8482 | – | – | – |
| 6 | – | – | 3.4438 | 0.8724 | – | – | – |
| 7 | – | – | 7.9042 | – | backward_elimination 0.6687, best_party 0.6577, cost_aware 0.6487, diversity_selection 1.2767, dynamic_selection 1.9583, equal_weights 1.8746, exhaustive_selection 0.6659, forward_selection 0.6309, learned_weights 1.9665, stacking 1.9748, threshold 1.9968, top_k 0.6839 | – | – |
| 8 | – | – | 0.0215 | 0.6250 | – | – | – |
| 9 | – | – | 3.3706 | 0.8608 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
