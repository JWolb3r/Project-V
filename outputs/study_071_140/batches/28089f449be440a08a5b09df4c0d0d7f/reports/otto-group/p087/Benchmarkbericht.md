# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53005 | 0.70564 |
| 1 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44279 | 0.59906 |
| 1 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52608 | 0.69619 |
| 1 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53005 | 0.70564 |
| 1 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54136 | 0.70976 |
| 1 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51449 | 0.69918 |
| 1 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53005 | 0.70564 |
| 1 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53005 | 0.70564 |
| 1 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51621 | 0.69247 |
| 1 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70376 | 0.76761 |
| 1 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48831 | 0.66621 |
| 1 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52095 | 0.69110 |
| 2 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 3 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32748 | 0.53943 |
| 4 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40203 | 0.58258 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52572 | 0.70297 |
| 6 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48625 | 0.60819 |
| 6 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52734 | 0.67453 |
| 6 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52734 | 0.67453 |
| 6 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54954 | 0.71437 |
| 6 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51127 | 0.69926 |
| 6 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52734 | 0.67453 |
| 6 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52734 | 0.67453 |
| 6 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53414 | 0.69530 |
| 6 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70203 | 0.77335 |
| 6 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48625 | 0.60819 |
| 6 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52572 | 0.70297 |
| 7 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 7 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41501 | 0.58654 |
| 7 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 7 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 7 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54181 | 0.71348 |
| 7 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50436 | 0.69417 |
| 7 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 7 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 7 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50018 | 0.69126 |
| 7 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70374 | 0.76883 |
| 7 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 7 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51966 | 0.67712 |
| 8 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36156 | 0.57143 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.04973 | -0.02505 |
| 1 | best_party | 9 | paired | -0.13700 | -0.13163 |
| 1 | cost_aware | 9 | paired | -0.05371 | -0.03450 |
| 1 | diversity_selection | 9 | paired | -0.04973 | -0.02505 |
| 1 | dynamic_selection | 9 | paired | -0.03843 | -0.02093 |
| 1 | equal_weights | 9 | paired | -0.06529 | -0.03151 |
| 1 | exhaustive_selection | 9 | paired | -0.04973 | -0.02505 |
| 1 | forward_selection | 9 | paired | -0.04973 | -0.02505 |
| 1 | learned_weights | 9 | paired | -0.06358 | -0.03822 |
| 1 | stacking | 9 | paired | +0.12398 | +0.03693 |
| 1 | threshold | 9 | paired | -0.09147 | -0.06448 |
| 1 | top_k | 9 | paired | -0.05883 | -0.03959 |
| 3 | – | 2 | paired | -0.24660 | -0.19101 |
| 4 | – | 5 | paired | -0.18072 | -0.15110 |
| 6 | backward_elimination | 2 | paired | -0.04836 | -0.02747 |
| 6 | best_party | 2 | paired | -0.08783 | -0.12225 |
| 6 | cost_aware | 2 | paired | -0.04673 | -0.05591 |
| 6 | diversity_selection | 2 | paired | -0.04673 | -0.05591 |
| 6 | dynamic_selection | 2 | paired | -0.02454 | -0.01608 |
| 6 | equal_weights | 2 | paired | -0.06281 | -0.03119 |
| 6 | exhaustive_selection | 2 | paired | -0.04673 | -0.05591 |
| 6 | forward_selection | 2 | paired | -0.04673 | -0.05591 |
| 6 | learned_weights | 2 | paired | -0.03994 | -0.03515 |
| 6 | stacking | 2 | paired | +0.12795 | +0.04291 |
| 6 | threshold | 2 | paired | -0.08783 | -0.12225 |
| 6 | top_k | 2 | paired | -0.04836 | -0.02747 |
| 7 | backward_elimination | 5 | paired | -0.06309 | -0.05656 |
| 7 | best_party | 5 | paired | -0.16774 | -0.14714 |
| 7 | cost_aware | 5 | paired | -0.06309 | -0.05656 |
| 7 | diversity_selection | 5 | paired | -0.06309 | -0.05656 |
| 7 | dynamic_selection | 5 | paired | -0.04094 | -0.02020 |
| 7 | equal_weights | 5 | paired | -0.07839 | -0.03951 |
| 7 | exhaustive_selection | 5 | paired | -0.06309 | -0.05656 |
| 7 | forward_selection | 5 | paired | -0.06309 | -0.05656 |
| 7 | learned_weights | 5 | paired | -0.08257 | -0.04242 |
| 7 | stacking | 5 | paired | +0.12099 | +0.03515 |
| 7 | threshold | 5 | paired | -0.06309 | -0.05656 |
| 7 | top_k | 5 | paired | -0.06309 | -0.05656 |
| 8 | – | 9 | paired | -0.21823 | -0.15926 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13086 | -0.13367 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05318 | -0.04584 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.21518 | -0.16712 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05318 | -0.04584 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05372 | -0.03636 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05451 | -0.04899 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06883 | -0.03407 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05676 | -0.04121 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06203 | -0.03860 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08080 | -0.08110 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03463 | -0.01907 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.12431 | +0.03833 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05318 | -0.04584 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.8642 | – | backward_elimination 0.2649, best_party 0.0656, cost_aware 0.1959, diversity_selection 0.2675, dynamic_selection 0.3414, equal_weights 0.3231, exhaustive_selection 0.2595, forward_selection 0.2686, learned_weights 0.3225, stacking 0.3169, threshold 0.1256, top_k 0.1894 | – | – |
| 2 | – | – | 2.3958 | 0.0924 | – | – | – |
| 3 | – | – | 0.0383 | 0.0716 | – | – | – |
| 4 | – | – | 0.0572 | 0.0776 | – | – | – |
| 5 | – | – | 2.4062 | 0.0924 | – | – | – |
| 6 | – | – | 6.3486 | – | backward_elimination 0.2581, best_party 0.0682, cost_aware 0.1237, diversity_selection 0.1226, dynamic_selection 0.3245, equal_weights 0.3184, exhaustive_selection 0.1244, forward_selection 0.1227, learned_weights 0.3096, stacking 0.3117, threshold 0.0667, top_k 0.2527 | – | – |
| 7 | – | – | 6.2243 | – | backward_elimination 0.1850, best_party 0.0656, cost_aware 0.1881, diversity_selection 0.1868, dynamic_selection 0.3208, equal_weights 0.3251, exhaustive_selection 0.1853, forward_selection 0.1875, learned_weights 0.3125, stacking 0.3181, threshold 0.1869, top_k 0.1865 | – | – |
| 8 | – | – | 0.0586 | 0.1087 | – | – | – |
| 9 | – | – | 2.3494 | 0.0943 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
