# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59012 | 0.73394 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61053 | 0.68906 |
| 3 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65279 | 0.76779 |
| 3 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61375 | 0.75073 |
| 3 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71702 | 0.77741 |
| 3 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 3 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65015 | 0.77030 |
| 4 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63218 | 0.68546 |
| 4 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67841 | 0.76905 |
| 4 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61287 | 0.74748 |
| 4 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73474 | 0.78035 |
| 4 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66701 | 0.77008 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 7 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65128 | 0.77162 |
| 7 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63662 | 0.75427 |
| 7 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63662 | 0.75427 |
| 7 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65128 | 0.77162 |
| 7 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65679 | 0.77149 |
| 7 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65128 | 0.77162 |
| 7 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65128 | 0.77162 |
| 7 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65128 | 0.77162 |
| 7 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63918 | 0.75637 |
| 7 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71952 | 0.77846 |
| 7 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63662 | 0.75427 |
| 7 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65128 | 0.77162 |
| 8 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63662 | 0.75427 |
| 9 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57584 | 0.72798 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.16072 | -0.07714 |
| 3 | backward_elimination | 6 | paired | -0.10069 | -0.04078 |
| 3 | best_party | 6 | paired | -0.14031 | -0.12202 |
| 3 | cost_aware | 6 | paired | -0.10069 | -0.04078 |
| 3 | diversity_selection | 6 | paired | -0.10069 | -0.04078 |
| 3 | dynamic_selection | 6 | paired | -0.09805 | -0.04329 |
| 3 | equal_weights | 6 | paired | -0.10069 | -0.04078 |
| 3 | exhaustive_selection | 6 | paired | -0.10069 | -0.04078 |
| 3 | forward_selection | 6 | paired | -0.10069 | -0.04078 |
| 3 | learned_weights | 6 | paired | -0.13708 | -0.06035 |
| 3 | stacking | 6 | paired | -0.03382 | -0.03367 |
| 3 | threshold | 6 | paired | -0.10069 | -0.04078 |
| 3 | top_k | 6 | paired | -0.10069 | -0.04078 |
| 4 | backward_elimination | 5 | paired | -0.08556 | -0.03834 |
| 4 | best_party | 5 | paired | -0.12039 | -0.12296 |
| 4 | cost_aware | 5 | paired | -0.08556 | -0.03834 |
| 4 | diversity_selection | 5 | paired | -0.08556 | -0.03834 |
| 4 | dynamic_selection | 5 | paired | -0.07416 | -0.03937 |
| 4 | equal_weights | 5 | paired | -0.08556 | -0.03834 |
| 4 | exhaustive_selection | 5 | paired | -0.08556 | -0.03834 |
| 4 | forward_selection | 5 | paired | -0.08556 | -0.03834 |
| 4 | learned_weights | 5 | paired | -0.13970 | -0.06095 |
| 4 | stacking | 5 | paired | -0.01783 | -0.02807 |
| 4 | threshold | 5 | paired | -0.08556 | -0.03834 |
| 4 | top_k | 5 | paired | -0.08556 | -0.03834 |
| 7 | backward_elimination | 2 | paired | -0.09658 | -0.04112 |
| 7 | best_party | 2 | paired | -0.11124 | -0.05847 |
| 7 | cost_aware | 2 | paired | -0.11124 | -0.05847 |
| 7 | diversity_selection | 2 | paired | -0.09658 | -0.04112 |
| 7 | dynamic_selection | 2 | paired | -0.09107 | -0.04124 |
| 7 | equal_weights | 2 | paired | -0.09658 | -0.04112 |
| 7 | exhaustive_selection | 2 | paired | -0.09658 | -0.04112 |
| 7 | forward_selection | 2 | paired | -0.09658 | -0.04112 |
| 7 | learned_weights | 2 | paired | -0.10868 | -0.05637 |
| 7 | stacking | 2 | paired | -0.02834 | -0.03428 |
| 7 | threshold | 2 | paired | -0.11124 | -0.05847 |
| 7 | top_k | 2 | paired | -0.09658 | -0.04112 |
| 8 | – | 2 | paired | -0.11124 | -0.05847 |
| 9 | – | 5 | paired | -0.17673 | -0.08045 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12849 | -0.05922 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12398 | -0.10115 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02666 | -0.03201 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08776 | -0.04130 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.14956 | -0.07202 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09916 | -0.04586 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09916 | -0.04586 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0424 | 0.7067 | – | – | – |
| 2 | – | – | 14.5326 | 0.6751 | – | – | – |
| 3 | – | – | 18.2521 | – | backward_elimination 1.1765, best_party 0.5904, cost_aware 1.1690, diversity_selection 1.1691, dynamic_selection 1.1694, equal_weights 1.1626, exhaustive_selection 1.1688, forward_selection 1.1704, learned_weights 1.1680, stacking 1.1712, threshold 1.1720, top_k 1.1924 | – | – |
| 4 | – | – | 18.3721 | – | backward_elimination 1.1583, best_party 0.5860, cost_aware 1.1774, diversity_selection 1.1917, dynamic_selection 1.2395, equal_weights 1.2801, exhaustive_selection 1.2686, forward_selection 1.2674, learned_weights 1.2616, stacking 1.2733, threshold 1.2721, top_k 1.2631 | – | – |
| 5 | – | – | 14.6537 | 0.6850 | – | – | – |
| 6 | – | – | 15.6138 | 0.7467 | – | – | – |
| 7 | – | – | 18.2401 | – | backward_elimination 1.1959, best_party 0.5871, cost_aware 0.6131, diversity_selection 1.1631, dynamic_selection 1.2916, equal_weights 1.2775, exhaustive_selection 1.2632, forward_selection 1.2600, learned_weights 1.2636, stacking 1.2416, threshold 0.6566, top_k 1.2769 | – | – |
| 8 | – | – | 0.0458 | 0.7158 | – | – | – |
| 9 | – | – | 0.0461 | 0.7076 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
