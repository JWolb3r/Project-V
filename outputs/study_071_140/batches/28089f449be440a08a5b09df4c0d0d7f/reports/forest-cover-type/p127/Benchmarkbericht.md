# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57584 | 0.72798 |
| 3 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63218 | 0.68546 |
| 3 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67841 | 0.76905 |
| 3 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61287 | 0.74748 |
| 3 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73474 | 0.78035 |
| 3 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 3 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66701 | 0.77008 |
| 4 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 5 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63662 | 0.75427 |
| 6 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 7 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61053 | 0.68906 |
| 7 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65279 | 0.76779 |
| 7 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61375 | 0.75073 |
| 7 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71702 | 0.77741 |
| 7 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 7 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65015 | 0.77030 |
| 8 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59012 | 0.73394 |
| 9 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65128 | 0.77162 |
| 9 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63662 | 0.75427 |
| 9 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63662 | 0.75427 |
| 9 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65128 | 0.77162 |
| 9 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65679 | 0.77149 |
| 9 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65128 | 0.77162 |
| 9 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65128 | 0.77162 |
| 9 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65128 | 0.77162 |
| 9 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63918 | 0.75637 |
| 9 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71952 | 0.77846 |
| 9 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63662 | 0.75427 |
| 9 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65128 | 0.77162 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.17673 | -0.08045 |
| 3 | backward_elimination | 4 | paired | -0.08556 | -0.03834 |
| 3 | best_party | 4 | paired | -0.12039 | -0.12296 |
| 3 | cost_aware | 4 | paired | -0.08556 | -0.03834 |
| 3 | diversity_selection | 4 | paired | -0.08556 | -0.03834 |
| 3 | dynamic_selection | 4 | paired | -0.07416 | -0.03937 |
| 3 | equal_weights | 4 | paired | -0.08556 | -0.03834 |
| 3 | exhaustive_selection | 4 | paired | -0.08556 | -0.03834 |
| 3 | forward_selection | 4 | paired | -0.08556 | -0.03834 |
| 3 | learned_weights | 4 | paired | -0.13970 | -0.06095 |
| 3 | stacking | 4 | paired | -0.01783 | -0.02807 |
| 3 | threshold | 4 | paired | -0.08556 | -0.03834 |
| 3 | top_k | 4 | paired | -0.08556 | -0.03834 |
| 5 | – | 1 | paired | -0.11124 | -0.05847 |
| 7 | backward_elimination | 6 | paired | -0.10069 | -0.04078 |
| 7 | best_party | 6 | paired | -0.14031 | -0.12202 |
| 7 | cost_aware | 6 | paired | -0.10069 | -0.04078 |
| 7 | diversity_selection | 6 | paired | -0.10069 | -0.04078 |
| 7 | dynamic_selection | 6 | paired | -0.09805 | -0.04329 |
| 7 | equal_weights | 6 | paired | -0.10069 | -0.04078 |
| 7 | exhaustive_selection | 6 | paired | -0.10069 | -0.04078 |
| 7 | forward_selection | 6 | paired | -0.10069 | -0.04078 |
| 7 | learned_weights | 6 | paired | -0.13708 | -0.06035 |
| 7 | stacking | 6 | paired | -0.03382 | -0.03367 |
| 7 | threshold | 6 | paired | -0.10069 | -0.04078 |
| 7 | top_k | 6 | paired | -0.10069 | -0.04078 |
| 8 | – | 6 | paired | -0.16072 | -0.07714 |
| 9 | backward_elimination | 1 | paired | -0.09658 | -0.04112 |
| 9 | best_party | 1 | paired | -0.11124 | -0.05847 |
| 9 | cost_aware | 1 | paired | -0.11124 | -0.05847 |
| 9 | diversity_selection | 1 | paired | -0.09658 | -0.04112 |
| 9 | dynamic_selection | 1 | paired | -0.09107 | -0.04124 |
| 9 | equal_weights | 1 | paired | -0.09658 | -0.04112 |
| 9 | exhaustive_selection | 1 | paired | -0.09658 | -0.04112 |
| 9 | forward_selection | 1 | paired | -0.09658 | -0.04112 |
| 9 | learned_weights | 1 | paired | -0.10868 | -0.05637 |
| 9 | stacking | 1 | paired | -0.02834 | -0.03428 |
| 9 | threshold | 1 | paired | -0.11124 | -0.05847 |
| 9 | top_k | 1 | paired | -0.09658 | -0.04112 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09916 | -0.04586 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08776 | -0.04130 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.14956 | -0.07202 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02666 | -0.03201 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09916 | -0.04586 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12849 | -0.05922 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12398 | -0.10115 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09427 | -0.04008 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09427 | -0.04008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.7156 | 0.7446 | – | – | – |
| 2 | – | – | 0.0402 | 0.7008 | – | – | – |
| 3 | – | – | 17.1873 | – | backward_elimination 1.2744, best_party 0.6187, cost_aware 1.2383, diversity_selection 1.2552, dynamic_selection 1.2301, equal_weights 1.2592, exhaustive_selection 1.2615, forward_selection 1.2561, learned_weights 1.2645, stacking 1.2009, threshold 1.1494, top_k 1.2031 | – | – |
| 4 | – | – | 14.5368 | 0.6842 | – | – | – |
| 5 | – | – | 0.0409 | 0.7301 | – | – | – |
| 6 | – | – | 15.6637 | 0.7581 | – | – | – |
| 7 | – | – | 17.4435 | – | backward_elimination 1.1621, best_party 0.5769, cost_aware 1.1695, diversity_selection 1.1422, dynamic_selection 1.1919, equal_weights 1.4554, exhaustive_selection 1.5182, forward_selection 1.5109, learned_weights 1.6418, stacking 1.4951, threshold 1.4920, top_k 1.1549 | – | – |
| 8 | – | – | 0.0492 | 0.7487 | – | – | – |
| 9 | – | – | 17.1779 | – | backward_elimination 1.1846, best_party 0.6033, cost_aware 0.5926, diversity_selection 1.1651, dynamic_selection 1.1764, equal_weights 1.1682, exhaustive_selection 1.1652, forward_selection 1.1639, learned_weights 1.1656, stacking 1.1768, threshold 0.5957, top_k 1.1698 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
