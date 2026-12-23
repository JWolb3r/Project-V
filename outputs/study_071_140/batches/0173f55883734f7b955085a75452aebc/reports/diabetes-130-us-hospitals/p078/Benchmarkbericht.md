# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24230 | 0.54233 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24961 | 0.54536 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39537 | 0.58925 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34970 | 0.57722 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24064 | 0.54343 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27278 | 0.55037 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.54633 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24769 | 0.54732 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28324 | 0.55855 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38236 | 0.58555 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31852 | 0.56495 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28661 | 0.55197 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24085 | 0.54519 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24541 | 0.54667 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28679 | 0.55940 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37961 | 0.58502 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31120 | 0.56350 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.04330 | +0.01267 |
| 2 | best_party | 9 | paired | +0.04330 | +0.01267 |
| 2 | cost_aware | 9 | paired | +0.04330 | +0.01267 |
| 2 | diversity_selection | 9 | paired | +0.04330 | +0.01267 |
| 2 | dynamic_selection | 9 | paired | -0.06410 | -0.02222 |
| 2 | equal_weights | 9 | paired | -0.05679 | -0.01918 |
| 2 | exhaustive_selection | 9 | paired | +0.04330 | +0.01267 |
| 2 | forward_selection | 9 | paired | +0.04330 | +0.01267 |
| 2 | learned_weights | 9 | paired | +0.04330 | +0.01267 |
| 2 | stacking | 9 | paired | +0.08897 | +0.02471 |
| 2 | threshold | 9 | paired | +0.04330 | +0.01267 |
| 2 | top_k | 9 | paired | +0.04330 | +0.01267 |
| 3 | – | 1 | paired | -0.05566 | -0.01842 |
| 4 | – | 6 | paired | -0.03966 | -0.01959 |
| 5 | backward_elimination | 1 | paired | +0.02222 | +0.00310 |
| 5 | best_party | 1 | paired | +0.02222 | +0.00310 |
| 5 | cost_aware | 1 | paired | +0.02222 | +0.00310 |
| 5 | diversity_selection | 1 | paired | +0.02222 | +0.00310 |
| 5 | dynamic_selection | 1 | paired | -0.05126 | -0.01552 |
| 5 | equal_weights | 1 | paired | -0.04862 | -0.01453 |
| 5 | exhaustive_selection | 1 | paired | +0.02222 | +0.00310 |
| 5 | forward_selection | 1 | paired | +0.02222 | +0.00310 |
| 5 | learned_weights | 1 | paired | -0.01307 | -0.00330 |
| 5 | stacking | 1 | paired | +0.08605 | +0.02370 |
| 5 | threshold | 1 | paired | +0.02222 | +0.00310 |
| 5 | top_k | 1 | paired | +0.02222 | +0.00310 |
| 7 | – | 9 | paired | -0.01979 | -0.01258 |
| 8 | backward_elimination | 6 | paired | -0.00124 | -0.00647 |
| 8 | best_party | 6 | paired | -0.00124 | -0.00647 |
| 8 | cost_aware | 6 | paired | -0.00124 | -0.00647 |
| 8 | diversity_selection | 6 | paired | -0.00124 | -0.00647 |
| 8 | dynamic_selection | 6 | paired | -0.07159 | -0.02478 |
| 8 | equal_weights | 6 | paired | -0.06703 | -0.02330 |
| 8 | exhaustive_selection | 6 | paired | -0.00124 | -0.00647 |
| 8 | forward_selection | 6 | paired | -0.00124 | -0.00647 |
| 8 | learned_weights | 6 | paired | -0.02565 | -0.01056 |
| 8 | stacking | 6 | paired | +0.06717 | +0.01505 |
| 8 | threshold | 6 | paired | -0.00124 | -0.00647 |
| 8 | top_k | 6 | paired | -0.00124 | -0.00647 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03837 | -0.01686 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08073 | +0.02115 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06232 | -0.02084 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00153 | -0.00040 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05748 | -0.01900 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02142 | +0.00310 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.9758 | 0.4923 | – | – | – |
| 2 | – | – | 12.6022 | – | backward_elimination 0.2452, best_party 0.2373, cost_aware 0.2326, diversity_selection 0.2377, dynamic_selection 0.6244, equal_weights 0.6186, exhaustive_selection 0.2452, forward_selection 0.2469, learned_weights 0.6440, stacking 0.6395, threshold 0.2324, top_k 0.2375 | – | – |
| 3 | – | – | 0.0396 | 0.2452 | – | – | – |
| 4 | – | – | 0.1415 | 0.2506 | – | – | – |
| 5 | – | – | 11.3556 | – | backward_elimination 0.2134, best_party 0.2094, cost_aware 0.2085, diversity_selection 0.2117, dynamic_selection 0.6446, equal_weights 1.0351, exhaustive_selection 0.4078, forward_selection 0.2458, learned_weights 0.6247, stacking 0.5874, threshold 0.1966, top_k 0.2089 | – | – |
| 6 | – | – | 8.3828 | 0.4325 | – | – | – |
| 7 | – | – | 0.0465 | 0.2387 | – | – | – |
| 8 | – | – | 11.9523 | – | backward_elimination 0.2023, best_party 0.1968, cost_aware 0.2036, diversity_selection 0.1961, dynamic_selection 0.6191, equal_weights 0.5793, exhaustive_selection 0.1777, forward_selection 0.1741, learned_weights 0.5728, stacking 0.5884, threshold 0.1652, top_k 0.1663 | – | – |
| 9 | – | – | 7.7502 | 0.4031 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
