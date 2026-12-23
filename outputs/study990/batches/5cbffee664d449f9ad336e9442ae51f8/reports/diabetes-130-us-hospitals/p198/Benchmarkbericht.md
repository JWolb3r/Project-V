# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34194 | 0.49401 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34203 | 0.50861 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36004 | 0.51431 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36004 | 0.51431 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36004 | 0.51431 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35271 | 0.52214 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33521 | 0.54244 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35148 | 0.53599 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36004 | 0.51431 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36004 | 0.51431 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35797 | 0.53446 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32168 | 0.55126 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35148 | 0.53599 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36004 | 0.51431 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35796 | 0.51893 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35796 | 0.51893 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35796 | 0.51893 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36177 | 0.54341 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33607 | 0.55135 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35222 | 0.54622 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35796 | 0.51893 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35796 | 0.51893 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35848 | 0.54415 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32095 | 0.55644 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35222 | 0.54622 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35796 | 0.51893 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36856 | 0.53313 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36856 | 0.53313 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36856 | 0.53313 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35586 | 0.54198 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34111 | 0.55123 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35647 | 0.54977 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36856 | 0.53313 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36856 | 0.53313 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36457 | 0.54835 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33565 | 0.55637 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35647 | 0.54977 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36856 | 0.53313 |
| 9 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35263 | 0.51774 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02551 | -0.04089 |
| 3 | – | 2 | paired | -0.02581 | -0.03244 |
| 4 | backward_elimination | 5 | paired | -0.00740 | -0.02059 |
| 4 | best_party | 5 | paired | -0.00740 | -0.02059 |
| 4 | cost_aware | 5 | paired | -0.00740 | -0.02059 |
| 4 | diversity_selection | 5 | paired | -0.01474 | -0.01276 |
| 4 | dynamic_selection | 5 | paired | -0.03224 | +0.00754 |
| 4 | equal_weights | 5 | paired | -0.01597 | +0.00108 |
| 4 | exhaustive_selection | 5 | paired | -0.00740 | -0.02059 |
| 4 | forward_selection | 5 | paired | -0.00740 | -0.02059 |
| 4 | learned_weights | 5 | paired | -0.00947 | -0.00044 |
| 4 | stacking | 5 | paired | -0.04577 | +0.01636 |
| 4 | threshold | 5 | paired | -0.01597 | +0.00108 |
| 4 | top_k | 5 | paired | -0.00740 | -0.02059 |
| 6 | backward_elimination | 7 | paired | -0.01316 | -0.02053 |
| 6 | best_party | 7 | paired | -0.01316 | -0.02053 |
| 6 | cost_aware | 7 | paired | -0.01316 | -0.02053 |
| 6 | diversity_selection | 7 | paired | -0.00935 | +0.00395 |
| 6 | dynamic_selection | 7 | paired | -0.03505 | +0.01189 |
| 6 | equal_weights | 7 | paired | -0.01890 | +0.00676 |
| 6 | exhaustive_selection | 7 | paired | -0.01316 | -0.02053 |
| 6 | forward_selection | 7 | paired | -0.01316 | -0.02053 |
| 6 | learned_weights | 7 | paired | -0.01264 | +0.00469 |
| 6 | stacking | 7 | paired | -0.05017 | +0.01698 |
| 6 | threshold | 7 | paired | -0.01890 | +0.00676 |
| 6 | top_k | 7 | paired | -0.01316 | -0.02053 |
| 8 | backward_elimination | 2 | paired | +0.00072 | -0.00793 |
| 8 | best_party | 2 | paired | +0.00072 | -0.00793 |
| 8 | cost_aware | 2 | paired | +0.00072 | -0.00793 |
| 8 | diversity_selection | 2 | paired | -0.01199 | +0.00093 |
| 8 | dynamic_selection | 2 | paired | -0.02674 | +0.01018 |
| 8 | equal_weights | 2 | paired | -0.01137 | +0.00871 |
| 8 | exhaustive_selection | 2 | paired | +0.00072 | -0.00793 |
| 8 | forward_selection | 2 | paired | +0.00072 | -0.00793 |
| 8 | learned_weights | 2 | paired | -0.00327 | +0.00729 |
| 8 | stacking | 2 | paired | -0.03220 | +0.01532 |
| 8 | threshold | 2 | paired | -0.01137 | +0.00871 |
| 8 | top_k | 2 | paired | +0.00072 | -0.00793 |
| 9 | – | 7 | paired | -0.01848 | -0.02172 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00661 | -0.01635 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00661 | -0.01635 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00846 | +0.00385 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02327 | -0.03168 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00661 | -0.01635 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04271 | +0.01622 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00661 | -0.01635 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01541 | +0.00552 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00661 | -0.01635 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01541 | +0.00552 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03134 | +0.00987 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00661 | -0.01635 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01202 | -0.00263 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2754 | 22.3124 | – | 13549568 | – |
| 2 | – | – | 2.6888 | 61.1305 | – | – | – |
| 3 | – | – | 0.2473 | 20.2645 | – | 14036992 | – |
| 4 | – | – | 1.9334 | – | backward_elimination 26.8437, best_party 23.5647, cost_aware 25.8500, diversity_selection 50.5624, dynamic_selection 76.7605, equal_weights 76.1486, exhaustive_selection 20.9958, forward_selection 22.4621, learned_weights 72.2590, stacking 69.9876, threshold 78.1019, top_k 25.1774 | 98635776 | – |
| 5 | – | – | 3.3392 | 59.3626 | – | – | – |
| 6 | – | – | 1.9364 | – | backward_elimination 25.2045, best_party 23.9353, cost_aware 24.2407, diversity_selection 50.3990, dynamic_selection 80.6155, equal_weights 78.7122, exhaustive_selection 25.6907, forward_selection 23.1572, learned_weights 73.8718, stacking 78.0501, threshold 82.5915, top_k 26.7946 | 99586048 | – |
| 7 | – | – | 3.3920 | 59.6753 | – | – | – |
| 8 | – | – | 2.3534 | – | backward_elimination 13.2237, best_party 14.8742, cost_aware 12.6955, diversity_selection 36.0971, dynamic_selection 77.0149, equal_weights 73.8860, exhaustive_selection 11.5115, forward_selection 11.7145, learned_weights 76.4767, stacking 74.9654, threshold 76.4133, top_k 14.7937 | 104177664 | – |
| 9 | – | – | 0.2565 | 21.7411 | – | 13139968 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
