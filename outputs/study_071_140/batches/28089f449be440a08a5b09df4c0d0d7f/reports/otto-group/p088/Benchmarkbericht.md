# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32748 | 0.53943 |
| 2 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40203 | 0.58258 |
| 3 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 4 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 4 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41501 | 0.58654 |
| 4 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 4 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 4 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54181 | 0.71348 |
| 4 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50436 | 0.69417 |
| 4 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 4 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 4 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50018 | 0.69126 |
| 4 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70374 | 0.76883 |
| 4 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 4 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51966 | 0.67712 |
| 5 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52572 | 0.70297 |
| 5 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48625 | 0.60819 |
| 5 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52734 | 0.67453 |
| 5 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52734 | 0.67453 |
| 5 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54954 | 0.71437 |
| 5 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51127 | 0.69926 |
| 5 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52734 | 0.67453 |
| 5 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52734 | 0.67453 |
| 5 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53414 | 0.69530 |
| 5 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70203 | 0.77335 |
| 5 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48625 | 0.60819 |
| 5 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52572 | 0.70297 |
| 6 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36156 | 0.57143 |
| 7 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 8 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53005 | 0.70564 |
| 8 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44279 | 0.59906 |
| 8 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52608 | 0.69619 |
| 8 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53005 | 0.70564 |
| 8 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54136 | 0.70976 |
| 8 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51449 | 0.69918 |
| 8 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53005 | 0.70564 |
| 8 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53005 | 0.70564 |
| 8 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51621 | 0.69247 |
| 8 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70376 | 0.76761 |
| 8 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48831 | 0.66621 |
| 8 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52095 | 0.69110 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.24660 | -0.19101 |
| 2 | – | 7 | paired | -0.18072 | -0.15110 |
| 4 | backward_elimination | 7 | paired | -0.06309 | -0.05656 |
| 4 | best_party | 7 | paired | -0.16774 | -0.14714 |
| 4 | cost_aware | 7 | paired | -0.06309 | -0.05656 |
| 4 | diversity_selection | 7 | paired | -0.06309 | -0.05656 |
| 4 | dynamic_selection | 7 | paired | -0.04094 | -0.02020 |
| 4 | equal_weights | 7 | paired | -0.07839 | -0.03951 |
| 4 | exhaustive_selection | 7 | paired | -0.06309 | -0.05656 |
| 4 | forward_selection | 7 | paired | -0.06309 | -0.05656 |
| 4 | learned_weights | 7 | paired | -0.08257 | -0.04242 |
| 4 | stacking | 7 | paired | +0.12099 | +0.03515 |
| 4 | threshold | 7 | paired | -0.06309 | -0.05656 |
| 4 | top_k | 7 | paired | -0.06309 | -0.05656 |
| 5 | backward_elimination | 3 | paired | -0.04836 | -0.02747 |
| 5 | best_party | 3 | paired | -0.08783 | -0.12225 |
| 5 | cost_aware | 3 | paired | -0.04673 | -0.05591 |
| 5 | diversity_selection | 3 | paired | -0.04673 | -0.05591 |
| 5 | dynamic_selection | 3 | paired | -0.02454 | -0.01608 |
| 5 | equal_weights | 3 | paired | -0.06281 | -0.03119 |
| 5 | exhaustive_selection | 3 | paired | -0.04673 | -0.05591 |
| 5 | forward_selection | 3 | paired | -0.04673 | -0.05591 |
| 5 | learned_weights | 3 | paired | -0.03994 | -0.03515 |
| 5 | stacking | 3 | paired | +0.12795 | +0.04291 |
| 5 | threshold | 3 | paired | -0.08783 | -0.12225 |
| 5 | top_k | 3 | paired | -0.04836 | -0.02747 |
| 6 | – | 9 | paired | -0.21823 | -0.15926 |
| 8 | backward_elimination | 9 | paired | -0.04973 | -0.02505 |
| 8 | best_party | 9 | paired | -0.13700 | -0.13163 |
| 8 | cost_aware | 9 | paired | -0.05371 | -0.03450 |
| 8 | diversity_selection | 9 | paired | -0.04973 | -0.02505 |
| 8 | dynamic_selection | 9 | paired | -0.03843 | -0.02093 |
| 8 | equal_weights | 9 | paired | -0.06529 | -0.03151 |
| 8 | exhaustive_selection | 9 | paired | -0.04973 | -0.02505 |
| 8 | forward_selection | 9 | paired | -0.04973 | -0.02505 |
| 8 | learned_weights | 9 | paired | -0.06358 | -0.03822 |
| 8 | stacking | 9 | paired | +0.12398 | +0.03693 |
| 8 | threshold | 9 | paired | -0.09147 | -0.06448 |
| 8 | top_k | 9 | paired | -0.05883 | -0.03959 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.21518 | -0.16712 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05318 | -0.04584 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05372 | -0.03636 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03463 | -0.01907 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05318 | -0.04584 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08080 | -0.08110 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06203 | -0.03860 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.12431 | +0.03833 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05676 | -0.04121 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13086 | -0.13367 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06883 | -0.03407 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05318 | -0.04584 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05451 | -0.04899 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0367 | 0.0691 | – | – | – |
| 2 | – | – | 0.0582 | 0.0767 | – | – | – |
| 3 | – | – | 2.3442 | 0.0896 | – | – | – |
| 4 | – | – | 6.2501 | – | backward_elimination 0.1954, best_party 0.0679, cost_aware 0.1920, diversity_selection 0.1917, dynamic_selection 0.3222, equal_weights 0.3156, exhaustive_selection 0.1877, forward_selection 0.1861, learned_weights 0.3243, stacking 0.3193, threshold 0.1876, top_k 0.1870 | – | – |
| 5 | – | – | 6.3457 | – | backward_elimination 0.2526, best_party 0.0663, cost_aware 0.1252, diversity_selection 0.1242, dynamic_selection 0.3142, equal_weights 0.3110, exhaustive_selection 0.1226, forward_selection 0.1232, learned_weights 0.3112, stacking 0.3105, threshold 0.0669, top_k 0.2517 | – | – |
| 6 | – | – | 0.0404 | 0.0759 | – | – | – |
| 7 | – | – | 2.2652 | 0.0889 | – | – | – |
| 8 | – | – | 8.5298 | – | backward_elimination 0.2602, best_party 0.0637, cost_aware 0.1914, diversity_selection 0.2544, dynamic_selection 0.3168, equal_weights 0.3216, exhaustive_selection 0.2548, forward_selection 0.2568, learned_weights 0.3164, stacking 0.3234, threshold 0.1307, top_k 0.1957 | – | – |
| 9 | – | – | 2.5168 | 0.1072 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
