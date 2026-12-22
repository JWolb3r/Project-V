# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27880 | 0.55505 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29069 | 0.55852 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30777 | 0.56229 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38746 | 0.58074 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29069 | 0.55852 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30450 | 0.54889 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32546 | 0.56410 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27586 | 0.55644 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29177 | 0.56123 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29891 | 0.56266 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38267 | 0.58047 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29177 | 0.56123 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27763 | 0.55643 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29039 | 0.56082 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30268 | 0.56392 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38757 | 0.58165 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29039 | 0.56082 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32712 | 0.56727 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31929 | 0.56295 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.04106 | -0.01610 |
| 1 | best_party | 6 | paired | -0.04106 | -0.01610 |
| 1 | cost_aware | 6 | paired | -0.04106 | -0.01610 |
| 1 | diversity_selection | 6 | paired | -0.04106 | -0.01610 |
| 1 | dynamic_selection | 6 | paired | -0.08773 | -0.02515 |
| 1 | equal_weights | 6 | paired | -0.07583 | -0.02168 |
| 1 | exhaustive_selection | 6 | paired | -0.04106 | -0.01610 |
| 1 | forward_selection | 6 | paired | -0.04106 | -0.01610 |
| 1 | learned_weights | 6 | paired | -0.05875 | -0.01791 |
| 1 | stacking | 6 | paired | +0.02094 | +0.00054 |
| 1 | threshold | 6 | paired | -0.07583 | -0.02168 |
| 1 | top_k | 6 | paired | -0.04106 | -0.01610 |
| 3 | – | 7 | paired | -0.05840 | -0.03251 |
| 4 | – | 6 | paired | -0.04106 | -0.01610 |
| 5 | backward_elimination | 2 | paired | -0.04777 | -0.01461 |
| 5 | best_party | 2 | paired | -0.04777 | -0.01461 |
| 5 | cost_aware | 2 | paired | -0.04777 | -0.01461 |
| 5 | diversity_selection | 2 | paired | -0.04777 | -0.01461 |
| 5 | dynamic_selection | 2 | paired | -0.09120 | -0.02112 |
| 5 | equal_weights | 2 | paired | -0.07529 | -0.01634 |
| 5 | exhaustive_selection | 2 | paired | -0.04777 | -0.01461 |
| 5 | forward_selection | 2 | paired | -0.04777 | -0.01461 |
| 5 | learned_weights | 2 | paired | -0.06815 | -0.01491 |
| 5 | stacking | 2 | paired | +0.01561 | +0.00291 |
| 5 | threshold | 2 | paired | -0.07529 | -0.01634 |
| 5 | top_k | 2 | paired | -0.04777 | -0.01461 |
| 8 | backward_elimination | 7 | paired | -0.03578 | -0.01414 |
| 8 | best_party | 7 | paired | -0.03578 | -0.01414 |
| 8 | cost_aware | 7 | paired | -0.03578 | -0.01414 |
| 8 | diversity_selection | 7 | paired | -0.03578 | -0.01414 |
| 8 | dynamic_selection | 7 | paired | -0.08528 | -0.02498 |
| 8 | equal_weights | 7 | paired | -0.07252 | -0.02059 |
| 8 | exhaustive_selection | 7 | paired | -0.03578 | -0.01414 |
| 8 | forward_selection | 7 | paired | -0.03578 | -0.01414 |
| 8 | learned_weights | 7 | paired | -0.06023 | -0.01749 |
| 8 | stacking | 7 | paired | +0.02466 | +0.00025 |
| 8 | threshold | 7 | paired | -0.07252 | -0.02059 |
| 8 | top_k | 7 | paired | -0.03578 | -0.01414 |
| 9 | – | 2 | paired | -0.04777 | -0.01461 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07455 | -0.01954 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04908 | -0.02107 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06238 | -0.01677 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07455 | -0.01954 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02040 | +0.00123 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08807 | -0.02375 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04154 | -0.01495 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0614 | – | backward_elimination 0.1583, best_party 0.1439, cost_aware 0.1395, diversity_selection 0.1442, dynamic_selection 0.4069, equal_weights 0.4020, exhaustive_selection 0.1468, forward_selection 0.1428, learned_weights 0.4026, stacking 0.3946, threshold 0.3971, top_k 0.1419 | – | – |
| 2 | – | – | 20.9484 | 0.2690 | – | – | – |
| 3 | – | – | 0.0141 | 0.1634 | – | – | – |
| 4 | – | – | 0.0127 | 0.1568 | – | – | – |
| 5 | – | – | 11.5354 | – | backward_elimination 0.1318, best_party 0.1306, cost_aware 0.1258, diversity_selection 0.1221, dynamic_selection 0.3573, equal_weights 0.4046, exhaustive_selection 0.1365, forward_selection 0.1408, learned_weights 0.4025, stacking 0.4314, threshold 0.4352, top_k 0.1539 | – | – |
| 6 | – | – | 16.4146 | 0.2238 | – | – | – |
| 7 | – | – | 21.2330 | 0.2750 | – | – | – |
| 8 | – | – | 11.5038 | – | backward_elimination 0.1579, best_party 0.1460, cost_aware 0.1407, diversity_selection 0.1418, dynamic_selection 0.4188, equal_weights 0.4562, exhaustive_selection 0.1520, forward_selection 0.1450, learned_weights 0.4264, stacking 0.4291, threshold 0.4583, top_k 0.1480 | – | – |
| 9 | – | – | 0.0123 | 0.1481 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
