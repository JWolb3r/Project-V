# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70896 | 0.78495 |
| 2 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66461 | 0.76792 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66461 | 0.76792 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63960 | 0.78566 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67535 | 0.78211 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67400 | 0.78495 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69257 | 0.78921 |
| 4 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66461 | 0.76792 |
| 5 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69690 | 0.77715 |
| 6 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69690 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69690 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64533 | 0.77289 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71644 | 0.79276 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69880 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71666 | 0.79418 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72277 | 0.79986 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72277 | 0.79986 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69222 | 0.80057 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73088 | 0.80979 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72090 | 0.80908 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73604 | 0.81263 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00917 | -0.01561 |
| 3 | backward_elimination | 6 | paired | -0.01430 | -0.00497 |
| 3 | best_party | 6 | paired | -0.04225 | -0.02626 |
| 3 | cost_aware | 6 | paired | -0.04225 | -0.02626 |
| 3 | diversity_selection | 6 | paired | -0.01430 | -0.00497 |
| 3 | dynamic_selection | 6 | paired | -0.06727 | -0.00852 |
| 3 | equal_weights | 6 | paired | -0.01430 | -0.00497 |
| 3 | exhaustive_selection | 6 | paired | -0.01430 | -0.00497 |
| 3 | forward_selection | 6 | paired | -0.01430 | -0.00497 |
| 3 | learned_weights | 6 | paired | -0.03151 | -0.01207 |
| 3 | stacking | 6 | paired | -0.03286 | -0.00923 |
| 3 | threshold | 6 | paired | -0.01430 | -0.00497 |
| 3 | top_k | 6 | paired | -0.01430 | -0.00497 |
| 4 | – | 6 | paired | -0.04225 | -0.02626 |
| 5 | – | 2 | paired | -0.01424 | -0.01561 |
| 8 | backward_elimination | 2 | paired | +0.00553 | +0.00142 |
| 8 | best_party | 2 | paired | -0.01424 | -0.01561 |
| 8 | cost_aware | 2 | paired | -0.01424 | -0.01561 |
| 8 | diversity_selection | 2 | paired | +0.00553 | +0.00142 |
| 8 | dynamic_selection | 2 | paired | -0.06581 | -0.01987 |
| 8 | equal_weights | 2 | paired | +0.00553 | +0.00142 |
| 8 | exhaustive_selection | 2 | paired | +0.00553 | +0.00142 |
| 8 | forward_selection | 2 | paired | +0.00553 | +0.00142 |
| 8 | learned_weights | 2 | paired | +0.00530 | +0.00000 |
| 8 | stacking | 2 | paired | -0.01234 | -0.00284 |
| 8 | threshold | 2 | paired | +0.00553 | +0.00142 |
| 8 | top_k | 2 | paired | +0.00553 | +0.00142 |
| 9 | backward_elimination | 7 | paired | +0.01791 | +0.01207 |
| 9 | best_party | 7 | paired | +0.00464 | -0.00071 |
| 9 | cost_aware | 7 | paired | +0.00464 | -0.00071 |
| 9 | diversity_selection | 7 | paired | +0.01791 | +0.01207 |
| 9 | dynamic_selection | 7 | paired | -0.02591 | +0.00000 |
| 9 | equal_weights | 7 | paired | +0.01791 | +0.01207 |
| 9 | exhaustive_selection | 7 | paired | +0.01791 | +0.01207 |
| 9 | forward_selection | 7 | paired | +0.01791 | +0.01207 |
| 9 | learned_weights | 7 | paired | +0.01275 | +0.00923 |
| 9 | stacking | 7 | paired | +0.00277 | +0.00852 |
| 9 | threshold | 7 | paired | +0.01791 | +0.01207 |
| 9 | top_k | 7 | paired | +0.01791 | +0.01207 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01728 | -0.01419 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02189 | -0.01916 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01728 | -0.01419 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01414 | -0.00118 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05299 | -0.00946 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00284 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00449 | -0.00095 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0988 | 0.0424 | – | 32768 | – |
| 2 | – | – | 0.5854 | 0.0543 | – | – | – |
| 3 | – | – | 1.3042 | – | backward_elimination 0.0761, best_party 0.0440, cost_aware 0.0410, diversity_selection 0.0721, dynamic_selection 0.0938, equal_weights 0.1440, exhaustive_selection 0.0740, forward_selection 0.0891, learned_weights 0.0814, stacking 0.0765, threshold 0.0861, top_k 0.0870 | 6586368 | – |
| 4 | – | – | 0.1004 | 0.0398 | – | 147456 | – |
| 5 | – | – | 0.1034 | 0.0398 | – | 143360 | – |
| 6 | – | – | 0.6439 | 0.0835 | – | – | – |
| 7 | – | – | 0.5458 | 0.0517 | – | – | – |
| 8 | – | – | 1.0041 | – | backward_elimination 0.0835, best_party 0.0367, cost_aware 0.0411, diversity_selection 0.0783, dynamic_selection 0.0808, equal_weights 0.0804, exhaustive_selection 0.0805, forward_selection 0.0892, learned_weights 0.0876, stacking 0.0821, threshold 0.0761, top_k 0.0990 | 5836800 | – |
| 9 | – | – | 1.2448 | – | backward_elimination 0.0875, best_party 0.0415, cost_aware 0.0445, diversity_selection 0.0979, dynamic_selection 0.0930, equal_weights 0.0838, exhaustive_selection 0.0842, forward_selection 0.0844, learned_weights 0.0795, stacking 0.0742, threshold 0.0727, top_k 0.0793 | 5464064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
