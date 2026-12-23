# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87605 | 0.88707 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87605 | 0.88707 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88967 | 0.90052 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88077 | 0.89157 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88424 | 0.89456 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 2 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88576 | 0.89637 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86590 | 0.87688 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86900 | 0.87938 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87308 | 0.88374 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86900 | 0.87938 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86388 | 0.87392 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86639 | 0.87662 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86900 | 0.87938 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86368 | 0.87367 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87605 | 0.88707 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84452 | 0.85574 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87997 | 0.88996 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87430 | 0.88454 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87672 | 0.88661 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87509 | 0.88489 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | +0.01975 | +0.02118 |
| 2 | best_party | 3 | paired | +0.01004 | +0.01188 |
| 2 | cost_aware | 3 | paired | +0.01004 | +0.01188 |
| 2 | diversity_selection | 3 | paired | +0.01975 | +0.02118 |
| 2 | dynamic_selection | 3 | paired | +0.02366 | +0.02533 |
| 2 | equal_weights | 3 | paired | +0.01975 | +0.02118 |
| 2 | exhaustive_selection | 3 | paired | +0.01975 | +0.02118 |
| 2 | forward_selection | 3 | paired | +0.01975 | +0.02118 |
| 2 | learned_weights | 3 | paired | +0.01476 | +0.01637 |
| 2 | stacking | 3 | paired | +0.01823 | +0.01937 |
| 2 | threshold | 3 | paired | +0.01975 | +0.02118 |
| 2 | top_k | 3 | paired | +0.01975 | +0.02118 |
| 4 | – | 7 | paired | -0.00216 | -0.00147 |
| 5 | – | 1 | paired | -0.00028 | +0.00149 |
| 6 | backward_elimination | 7 | paired | -0.00216 | -0.00147 |
| 6 | best_party | 7 | paired | -0.00216 | -0.00147 |
| 6 | cost_aware | 7 | paired | -0.00216 | -0.00147 |
| 6 | diversity_selection | 7 | paired | +0.00316 | +0.00424 |
| 6 | dynamic_selection | 7 | paired | +0.00724 | +0.00860 |
| 6 | equal_weights | 7 | paired | +0.00316 | +0.00424 |
| 6 | exhaustive_selection | 7 | paired | -0.00216 | -0.00147 |
| 6 | forward_selection | 7 | paired | -0.00216 | -0.00147 |
| 6 | learned_weights | 7 | paired | -0.00196 | -0.00122 |
| 6 | stacking | 7 | paired | +0.00055 | +0.00148 |
| 6 | threshold | 7 | paired | +0.00316 | +0.00424 |
| 6 | top_k | 7 | paired | -0.00216 | -0.00147 |
| 8 | – | 3 | paired | +0.01004 | +0.01188 |
| 9 | backward_elimination | 1 | paired | +0.00891 | +0.00950 |
| 9 | best_party | 1 | paired | -0.02166 | -0.01965 |
| 9 | cost_aware | 1 | paired | +0.00891 | +0.00950 |
| 9 | diversity_selection | 1 | paired | +0.00891 | +0.00950 |
| 9 | dynamic_selection | 1 | paired | +0.01379 | +0.01457 |
| 9 | equal_weights | 1 | paired | +0.00891 | +0.00950 |
| 9 | exhaustive_selection | 1 | paired | +0.00891 | +0.00950 |
| 9 | forward_selection | 1 | paired | +0.00891 | +0.00950 |
| 9 | learned_weights | 1 | paired | +0.00812 | +0.00915 |
| 9 | stacking | 1 | paired | +0.01054 | +0.01122 |
| 9 | threshold | 1 | paired | +0.00891 | +0.00950 |
| 9 | top_k | 1 | paired | +0.00891 | +0.00950 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00884 | +0.00974 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01489 | +0.01616 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00253 | +0.00397 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00884 | +0.00974 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00560 | +0.00664 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01061 | +0.01164 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01061 | +0.01164 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00698 | +0.00810 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00459 | -0.00308 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00884 | +0.00974 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00884 | +0.00974 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01061 | +0.01164 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00977 | +0.01069 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.3707 | 0.4727 | – | – | – |
| 2 | – | – | 3.4214 | – | backward_elimination 0.7502, best_party 0.2916, cost_aware 0.2526, diversity_selection 0.4917, dynamic_selection 0.6088, equal_weights 0.5427, exhaustive_selection 0.5846, forward_selection 0.5941, learned_weights 0.5920, stacking 0.5919, threshold 0.6085, top_k 0.5555 | – | – |
| 3 | – | – | 6.0184 | 0.3927 | – | – | – |
| 4 | – | – | 0.0080 | 0.2950 | – | – | – |
| 5 | – | – | 0.0117 | 0.3709 | – | – | – |
| 6 | – | – | 4.8998 | – | backward_elimination 0.3277, best_party 0.3553, cost_aware 0.2804, diversity_selection 0.5706, dynamic_selection 0.5553, equal_weights 0.5054, exhaustive_selection 0.2813, forward_selection 0.2729, learned_weights 0.5325, stacking 0.5373, threshold 0.5308, top_k 0.3036 | – | – |
| 7 | – | – | 10.1973 | 0.4490 | – | – | – |
| 8 | – | – | 0.0105 | 0.3584 | – | – | – |
| 9 | – | – | 1.9901 | – | backward_elimination 0.5763, best_party 0.2829, cost_aware 0.5704, diversity_selection 0.5883, dynamic_selection 0.6530, equal_weights 0.6230, exhaustive_selection 0.6660, forward_selection 0.5839, learned_weights 0.5003, stacking 0.5207, threshold 0.5578, top_k 0.5070 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
