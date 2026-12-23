# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34512 | 0.52006 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34670 | 0.51791 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36087 | 0.52475 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36087 | 0.52475 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36087 | 0.52475 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35946 | 0.54776 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33024 | 0.54884 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35946 | 0.54776 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36087 | 0.52475 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36087 | 0.52475 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36803 | 0.54077 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32661 | 0.55377 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35946 | 0.54776 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36087 | 0.52475 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35915 | 0.53151 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35915 | 0.53151 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35915 | 0.53151 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35304 | 0.54536 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33326 | 0.54727 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35304 | 0.54536 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35915 | 0.53151 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35915 | 0.53151 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36374 | 0.54115 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32423 | 0.55202 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35304 | 0.54536 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35915 | 0.53151 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35837 | 0.52702 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36828 | 0.53531 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36828 | 0.53531 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36828 | 0.53531 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35790 | 0.54953 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33059 | 0.55111 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35790 | 0.54953 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36828 | 0.53531 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36828 | 0.53531 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37074 | 0.54632 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32804 | 0.55664 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35790 | 0.54953 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36828 | 0.53531 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02599 | -0.01940 |
| 3 | – | 2 | paired | -0.02114 | -0.02315 |
| 4 | backward_elimination | 6 | paired | -0.00658 | -0.01015 |
| 4 | best_party | 6 | paired | -0.00658 | -0.01015 |
| 4 | cost_aware | 6 | paired | -0.00658 | -0.01015 |
| 4 | diversity_selection | 6 | paired | -0.00799 | +0.01286 |
| 4 | dynamic_selection | 6 | paired | -0.03720 | +0.01394 |
| 4 | equal_weights | 6 | paired | -0.00799 | +0.01286 |
| 4 | exhaustive_selection | 6 | paired | -0.00658 | -0.01015 |
| 4 | forward_selection | 6 | paired | -0.00658 | -0.01015 |
| 4 | learned_weights | 6 | paired | +0.00058 | +0.00586 |
| 4 | stacking | 6 | paired | -0.04084 | +0.01887 |
| 4 | threshold | 6 | paired | -0.00799 | +0.01286 |
| 4 | top_k | 6 | paired | -0.00658 | -0.01015 |
| 5 | backward_elimination | 2 | paired | -0.00869 | -0.00954 |
| 5 | best_party | 2 | paired | -0.00869 | -0.00954 |
| 5 | cost_aware | 2 | paired | -0.00869 | -0.00954 |
| 5 | diversity_selection | 2 | paired | -0.01480 | +0.00431 |
| 5 | dynamic_selection | 2 | paired | -0.03458 | +0.00621 |
| 5 | equal_weights | 2 | paired | -0.01480 | +0.00431 |
| 5 | exhaustive_selection | 2 | paired | -0.00869 | -0.00954 |
| 5 | forward_selection | 2 | paired | -0.00869 | -0.00954 |
| 5 | learned_weights | 2 | paired | -0.00410 | +0.00010 |
| 5 | stacking | 2 | paired | -0.04361 | +0.01096 |
| 5 | threshold | 2 | paired | -0.01480 | +0.00431 |
| 5 | top_k | 2 | paired | -0.00869 | -0.00954 |
| 8 | – | 6 | paired | -0.00908 | -0.00788 |
| 9 | backward_elimination | 7 | paired | -0.00283 | -0.00415 |
| 9 | best_party | 7 | paired | -0.00283 | -0.00415 |
| 9 | cost_aware | 7 | paired | -0.00283 | -0.00415 |
| 9 | diversity_selection | 7 | paired | -0.01322 | +0.01007 |
| 9 | dynamic_selection | 7 | paired | -0.04052 | +0.01165 |
| 9 | equal_weights | 7 | paired | -0.01322 | +0.01007 |
| 9 | exhaustive_selection | 7 | paired | -0.00283 | -0.00415 |
| 9 | forward_selection | 7 | paired | -0.00283 | -0.00415 |
| 9 | learned_weights | 7 | paired | -0.00038 | +0.00686 |
| 9 | stacking | 7 | paired | -0.04308 | +0.01718 |
| 9 | threshold | 7 | paired | -0.01322 | +0.01007 |
| 9 | top_k | 7 | paired | -0.00283 | -0.00415 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00795 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00130 | +0.00427 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01200 | +0.00908 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00795 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03743 | +0.01060 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00795 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00795 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01200 | +0.00908 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04251 | +0.01567 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00795 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00795 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01874 | -0.01681 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01200 | +0.00908 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4740 | 37.3679 | – | 13586432 | – |
| 2 | – | – | 3.0785 | 60.4780 | – | – | – |
| 3 | – | – | 0.4775 | 36.8974 | – | 12599296 | – |
| 4 | – | – | 1.8143 | – | backward_elimination 26.3487, best_party 29.6749, cost_aware 29.5955, diversity_selection 72.4147, dynamic_selection 71.8674, equal_weights 91.0763, exhaustive_selection 26.6065, forward_selection 30.0797, learned_weights 83.2377, stacking 82.1742, threshold 85.7890, top_k 37.1360 | 95080448 | – |
| 5 | – | – | 1.8044 | – | backward_elimination 34.7670, best_party 36.8065, cost_aware 33.8537, diversity_selection 82.4556, dynamic_selection 83.5571, equal_weights 83.0140, exhaustive_selection 35.9754, forward_selection 34.9425, learned_weights 89.0677, stacking 91.0772, threshold 91.4300, top_k 37.1863 | 99004416 | – |
| 6 | – | – | 3.4700 | 58.5761 | – | – | – |
| 7 | – | – | 2.7748 | 55.5224 | – | – | – |
| 8 | – | – | 0.5012 | 41.1993 | – | 15425536 | – |
| 9 | – | – | 1.8547 | – | backward_elimination 34.1436, best_party 36.5233, cost_aware 32.7827, diversity_selection 87.1488, dynamic_selection 85.6372, equal_weights 91.2520, exhaustive_selection 31.8463, forward_selection 33.6329, learned_weights 96.6410, stacking 100.2326, threshold 98.0862, top_k 30.1399 | 90255360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
