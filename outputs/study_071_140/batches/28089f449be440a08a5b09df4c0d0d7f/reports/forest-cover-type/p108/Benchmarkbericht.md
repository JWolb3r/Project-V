# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30307 | 0.67425 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27120 | 0.64617 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29706 | 0.67358 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51816 | 0.71638 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25383 | 0.59368 |
| 4 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33696 | 0.58528 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31426 | 0.61592 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31675 | 0.60097 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31675 | 0.60097 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31426 | 0.61592 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30890 | 0.65986 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27331 | 0.64155 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31426 | 0.61592 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31426 | 0.61592 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28443 | 0.66142 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50616 | 0.70690 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26918 | 0.64091 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31675 | 0.60097 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29692 | 0.61708 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28868 | 0.65584 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28868 | 0.65584 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29232 | 0.66577 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31361 | 0.64888 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26836 | 0.63812 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29692 | 0.61708 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29232 | 0.66577 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28662 | 0.66349 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51386 | 0.69968 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29232 | 0.66577 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29232 | 0.66577 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31675 | 0.60097 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.15778 | -0.12964 |
| 1 | best_party | 9 | paired | -0.15778 | -0.12964 |
| 1 | cost_aware | 9 | paired | -0.15778 | -0.12964 |
| 1 | diversity_selection | 9 | paired | -0.15778 | -0.12964 |
| 1 | dynamic_selection | 9 | paired | -0.19167 | -0.04066 |
| 1 | equal_weights | 9 | paired | -0.22354 | -0.06874 |
| 1 | exhaustive_selection | 9 | paired | -0.15778 | -0.12964 |
| 1 | forward_selection | 9 | paired | -0.15778 | -0.12964 |
| 1 | learned_weights | 9 | paired | -0.19768 | -0.04133 |
| 1 | stacking | 9 | paired | +0.02342 | +0.00146 |
| 1 | threshold | 9 | paired | -0.15778 | -0.12964 |
| 1 | top_k | 9 | paired | -0.15778 | -0.12964 |
| 3 | – | 2 | paired | -0.24329 | -0.12054 |
| 4 | – | 9 | paired | -0.15778 | -0.12964 |
| 5 | backward_elimination | 7 | paired | -0.18676 | -0.09624 |
| 5 | best_party | 7 | paired | -0.18427 | -0.11119 |
| 5 | cost_aware | 7 | paired | -0.18427 | -0.11119 |
| 5 | diversity_selection | 7 | paired | -0.18676 | -0.09624 |
| 5 | dynamic_selection | 7 | paired | -0.19213 | -0.05230 |
| 5 | equal_weights | 7 | paired | -0.22771 | -0.07061 |
| 5 | exhaustive_selection | 7 | paired | -0.18676 | -0.09624 |
| 5 | forward_selection | 7 | paired | -0.18676 | -0.09624 |
| 5 | learned_weights | 7 | paired | -0.21659 | -0.05074 |
| 5 | stacking | 7 | paired | +0.00513 | -0.00526 |
| 5 | threshold | 7 | paired | -0.23184 | -0.07125 |
| 5 | top_k | 7 | paired | -0.18427 | -0.11119 |
| 6 | backward_elimination | 2 | paired | -0.20020 | -0.09713 |
| 6 | best_party | 2 | paired | -0.20844 | -0.05837 |
| 6 | cost_aware | 2 | paired | -0.20844 | -0.05837 |
| 6 | diversity_selection | 2 | paired | -0.20480 | -0.04844 |
| 6 | dynamic_selection | 2 | paired | -0.18351 | -0.06533 |
| 6 | equal_weights | 2 | paired | -0.22876 | -0.07610 |
| 6 | exhaustive_selection | 2 | paired | -0.20020 | -0.09713 |
| 6 | forward_selection | 2 | paired | -0.20480 | -0.04844 |
| 6 | learned_weights | 2 | paired | -0.21050 | -0.05072 |
| 6 | stacking | 2 | paired | +0.01674 | -0.01453 |
| 6 | threshold | 2 | paired | -0.20480 | -0.04844 |
| 6 | top_k | 2 | paired | -0.20480 | -0.04844 |
| 8 | – | 7 | paired | -0.18427 | -0.11119 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18158 | -0.10767 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19814 | -0.08311 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18910 | -0.05276 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18350 | -0.09973 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18350 | -0.09973 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.22667 | -0.07182 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.20826 | -0.04760 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19512 | -0.12046 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18228 | -0.09642 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18158 | -0.10767 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18312 | -0.09144 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01510 | -0.00611 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18312 | -0.09144 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 43.4725 | – | backward_elimination 0.0949, best_party 0.0827, cost_aware 0.0883, diversity_selection 0.0906, dynamic_selection 0.2706, equal_weights 0.2573, exhaustive_selection 0.0929, forward_selection 0.0786, learned_weights 0.2235, stacking 0.2510, threshold 0.0793, top_k 0.0842 | – | – |
| 2 | – | – | 107.6335 | 0.1895 | – | – | – |
| 3 | – | – | 0.0314 | 0.1725 | – | – | – |
| 4 | – | – | 0.0522 | 0.2018 | – | – | – |
| 5 | – | – | 47.8386 | – | backward_elimination 0.1573, best_party 0.0891, cost_aware 0.0901, diversity_selection 0.1661, dynamic_selection 0.2592, equal_weights 0.2465, exhaustive_selection 0.1577, forward_selection 0.1544, learned_weights 0.2398, stacking 0.2513, threshold 0.1662, top_k 0.0787 | – | – |
| 6 | – | – | 42.0081 | – | backward_elimination 0.1539, best_party 0.0901, cost_aware 0.0859, diversity_selection 0.1885, dynamic_selection 0.2795, equal_weights 0.2548, exhaustive_selection 0.1621, forward_selection 0.1652, learned_weights 0.2590, stacking 0.2558, threshold 0.2064, top_k 0.2115 | – | – |
| 7 | – | – | 108.9706 | 0.1945 | – | – | – |
| 8 | – | – | 0.0483 | 0.1924 | – | – | – |
| 9 | – | – | 113.0119 | 0.2133 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
