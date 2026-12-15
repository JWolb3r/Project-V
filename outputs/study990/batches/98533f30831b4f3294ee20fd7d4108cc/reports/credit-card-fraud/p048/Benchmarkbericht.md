# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50925 | 0.97728 |
| 2 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56656 | 0.98847 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56598 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56656 | 0.98847 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56656 | 0.98847 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56656 | 0.98847 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.58439 | 0.99391 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56598 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56598 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56656 | 0.98847 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56496 | 0.98838 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56598 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56598 | 0.98815 |
| 4 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54498 | 0.98095 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55306 | 0.99426 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54743 | 0.98752 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56882 | 0.98787 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59413 | 0.99089 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55897 | 0.98599 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56907 | 0.98811 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56907 | 0.98811 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56907 | 0.98811 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57305 | 0.99263 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55897 | 0.98599 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56907 | 0.98811 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56907 | 0.98811 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56643 | 0.98803 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55897 | 0.98599 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56907 | 0.98811 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03123 | -0.00181 |
| 2 | – | 7 | paired | +0.02608 | +0.00937 |
| 3 | backward_elimination | 7 | paired | +0.02550 | +0.00906 |
| 3 | best_party | 7 | paired | +0.02608 | +0.00937 |
| 3 | cost_aware | 7 | paired | +0.02608 | +0.00937 |
| 3 | diversity_selection | 7 | paired | +0.02608 | +0.00937 |
| 3 | dynamic_selection | 7 | paired | +0.04391 | +0.01482 |
| 3 | equal_weights | 7 | paired | +0.02550 | +0.00906 |
| 3 | exhaustive_selection | 7 | paired | +0.02550 | +0.00906 |
| 3 | forward_selection | 7 | paired | +0.02608 | +0.00937 |
| 3 | learned_weights | 7 | paired | +0.02448 | +0.00929 |
| 3 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 7 | paired | +0.02550 | +0.00906 |
| 3 | top_k | 7 | paired | +0.02550 | +0.00906 |
| 4 | – | 5 | paired | +0.00450 | +0.00186 |
| 6 | backward_elimination | 9 | paired | +0.05365 | +0.01180 |
| 6 | best_party | 9 | paired | +0.05365 | +0.01180 |
| 6 | cost_aware | 9 | paired | +0.05365 | +0.01180 |
| 6 | diversity_selection | 9 | paired | +0.05365 | +0.01180 |
| 6 | dynamic_selection | 9 | paired | +0.01258 | +0.01517 |
| 6 | equal_weights | 9 | paired | +0.00695 | +0.00843 |
| 6 | exhaustive_selection | 9 | paired | +0.05365 | +0.01180 |
| 6 | forward_selection | 9 | paired | +0.05365 | +0.01180 |
| 6 | learned_weights | 9 | paired | +0.05365 | +0.01180 |
| 6 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 6 | threshold | 9 | paired | +0.02834 | +0.00878 |
| 6 | top_k | 9 | paired | +0.05365 | +0.01180 |
| 8 | backward_elimination | 5 | paired | +0.01849 | +0.00690 |
| 8 | best_party | 5 | paired | +0.02859 | +0.00902 |
| 8 | cost_aware | 5 | paired | +0.02859 | +0.00902 |
| 8 | diversity_selection | 5 | paired | +0.02859 | +0.00902 |
| 8 | dynamic_selection | 5 | paired | +0.03257 | +0.01354 |
| 8 | equal_weights | 5 | paired | +0.01849 | +0.00690 |
| 8 | exhaustive_selection | 5 | paired | +0.02859 | +0.00902 |
| 8 | forward_selection | 5 | paired | +0.02859 | +0.00902 |
| 8 | learned_weights | 5 | paired | +0.02595 | +0.00894 |
| 8 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 5 | paired | +0.01849 | +0.00690 |
| 8 | top_k | 5 | paired | +0.02859 | +0.00902 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03255 | +0.00925 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01698 | +0.00813 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03592 | +0.00996 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02411 | +0.00825 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03592 | +0.00996 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03470 | +0.01001 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00022 | +0.00314 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02969 | +0.01451 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03611 | +0.01007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0465 | 0.1829 | – | 10027008 | – |
| 2 | – | – | 0.0322 | 0.1703 | – | 8286208 | – |
| 3 | – | – | 0.7501 | – | backward_elimination 0.3564, best_party 0.1146, cost_aware 0.1144, diversity_selection 0.1266, dynamic_selection 0.5111, equal_weights 0.4430, exhaustive_selection 0.3032, forward_selection 0.0844, learned_weights 0.3758, stacking 0.3634, threshold 0.3188, top_k 0.3849 | 10379264 | – |
| 4 | – | – | 0.0385 | 0.2132 | – | 10977280 | – |
| 5 | – | – | 0.6772 | 0.2506 | – | – | – |
| 6 | – | – | 0.8475 | – | backward_elimination 0.1240, best_party 0.1423, cost_aware 0.1051, diversity_selection 0.1051, dynamic_selection 0.3333, equal_weights 0.3551, exhaustive_selection 0.1645, forward_selection 0.1187, learned_weights 0.3309, stacking 0.3225, threshold 0.2093, top_k 0.0942 | 11935744 | – |
| 7 | – | – | 0.7185 | 0.2945 | – | – | – |
| 8 | – | – | 0.7104 | – | backward_elimination 0.3088, best_party 0.1094, cost_aware 0.0946, diversity_selection 0.0981, dynamic_selection 0.3946, equal_weights 0.3673, exhaustive_selection 0.1169, forward_selection 0.0897, learned_weights 0.3233, stacking 0.3037, threshold 0.2883, top_k 0.1212 | 9809920 | – |
| 9 | – | – | 0.9174 | 0.3152 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
