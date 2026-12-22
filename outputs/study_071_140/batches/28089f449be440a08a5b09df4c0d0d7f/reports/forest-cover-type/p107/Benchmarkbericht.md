# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31426 | 0.61592 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31675 | 0.60097 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31675 | 0.60097 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31426 | 0.61592 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30890 | 0.65986 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27331 | 0.64155 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31426 | 0.61592 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31426 | 0.61592 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28443 | 0.66142 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50616 | 0.70690 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26918 | 0.64091 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31675 | 0.60097 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29692 | 0.61708 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28868 | 0.65584 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28868 | 0.65584 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29232 | 0.66577 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31361 | 0.64888 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26836 | 0.63812 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29692 | 0.61708 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29232 | 0.66577 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28662 | 0.66349 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51386 | 0.69968 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29232 | 0.66577 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29232 | 0.66577 |
| 4 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31675 | 0.60097 |
| 5 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30307 | 0.67425 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27120 | 0.64617 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29706 | 0.67358 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51816 | 0.71638 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 6 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33696 | 0.58528 |
| 7 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.25383 | 0.59368 |
| 8 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.18676 | -0.09624 |
| 2 | best_party | 8 | paired | -0.18427 | -0.11119 |
| 2 | cost_aware | 8 | paired | -0.18427 | -0.11119 |
| 2 | diversity_selection | 8 | paired | -0.18676 | -0.09624 |
| 2 | dynamic_selection | 8 | paired | -0.19213 | -0.05230 |
| 2 | equal_weights | 8 | paired | -0.22771 | -0.07061 |
| 2 | exhaustive_selection | 8 | paired | -0.18676 | -0.09624 |
| 2 | forward_selection | 8 | paired | -0.18676 | -0.09624 |
| 2 | learned_weights | 8 | paired | -0.21659 | -0.05074 |
| 2 | stacking | 8 | paired | +0.00513 | -0.00526 |
| 2 | threshold | 8 | paired | -0.23184 | -0.07125 |
| 2 | top_k | 8 | paired | -0.18427 | -0.11119 |
| 3 | backward_elimination | 1 | paired | -0.20020 | -0.09713 |
| 3 | best_party | 1 | paired | -0.20844 | -0.05837 |
| 3 | cost_aware | 1 | paired | -0.20844 | -0.05837 |
| 3 | diversity_selection | 1 | paired | -0.20480 | -0.04844 |
| 3 | dynamic_selection | 1 | paired | -0.18351 | -0.06533 |
| 3 | equal_weights | 1 | paired | -0.22876 | -0.07610 |
| 3 | exhaustive_selection | 1 | paired | -0.20020 | -0.09713 |
| 3 | forward_selection | 1 | paired | -0.20480 | -0.04844 |
| 3 | learned_weights | 1 | paired | -0.21050 | -0.05072 |
| 3 | stacking | 1 | paired | +0.01674 | -0.01453 |
| 3 | threshold | 1 | paired | -0.20480 | -0.04844 |
| 3 | top_k | 1 | paired | -0.20480 | -0.04844 |
| 4 | – | 8 | paired | -0.18427 | -0.11119 |
| 5 | – | 9 | paired | -0.15778 | -0.12964 |
| 6 | backward_elimination | 9 | paired | -0.15778 | -0.12964 |
| 6 | best_party | 9 | paired | -0.15778 | -0.12964 |
| 6 | cost_aware | 9 | paired | -0.15778 | -0.12964 |
| 6 | diversity_selection | 9 | paired | -0.15778 | -0.12964 |
| 6 | dynamic_selection | 9 | paired | -0.19167 | -0.04066 |
| 6 | equal_weights | 9 | paired | -0.22354 | -0.06874 |
| 6 | exhaustive_selection | 9 | paired | -0.15778 | -0.12964 |
| 6 | forward_selection | 9 | paired | -0.15778 | -0.12964 |
| 6 | learned_weights | 9 | paired | -0.19768 | -0.04133 |
| 6 | stacking | 9 | paired | +0.02342 | +0.00146 |
| 6 | threshold | 9 | paired | -0.15778 | -0.12964 |
| 6 | top_k | 9 | paired | -0.15778 | -0.12964 |
| 7 | – | 1 | paired | -0.24329 | -0.12054 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18350 | -0.09973 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19814 | -0.08311 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18158 | -0.10767 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18312 | -0.09144 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18910 | -0.05276 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19512 | -0.12046 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.20826 | -0.04760 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22667 | -0.07182 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18228 | -0.09642 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01510 | -0.00611 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18312 | -0.09144 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18158 | -0.10767 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18350 | -0.09973 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 107.8961 | 0.1945 | – | – | – |
| 2 | – | – | 42.8127 | – | backward_elimination 0.1651, best_party 0.0821, cost_aware 0.0849, diversity_selection 0.1566, dynamic_selection 0.2436, equal_weights 0.2296, exhaustive_selection 0.1567, forward_selection 0.1559, learned_weights 0.2241, stacking 0.2344, threshold 0.1561, top_k 0.0802 | – | – |
| 3 | – | – | 40.7713 | – | backward_elimination 0.1846, best_party 0.0840, cost_aware 0.0839, diversity_selection 0.1719, dynamic_selection 0.2515, equal_weights 0.2525, exhaustive_selection 0.1710, forward_selection 0.1727, learned_weights 0.2516, stacking 0.2455, threshold 0.1514, top_k 0.1509 | – | – |
| 4 | – | – | 0.0366 | 0.1672 | – | – | – |
| 5 | – | – | 0.0257 | 0.1639 | – | – | – |
| 6 | – | – | 43.5700 | – | backward_elimination 0.0865, best_party 0.0856, cost_aware 0.0792, diversity_selection 0.0803, dynamic_selection 0.2609, equal_weights 0.2431, exhaustive_selection 0.0897, forward_selection 0.0925, learned_weights 0.2544, stacking 0.2604, threshold 0.0908, top_k 0.0796 | – | – |
| 7 | – | – | 0.0379 | 0.1735 | – | – | – |
| 8 | – | – | 109.5156 | 0.1901 | – | – | – |
| 9 | – | – | 114.3895 | 0.1940 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
