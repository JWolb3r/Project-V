# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56598 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56656 | 0.98847 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56656 | 0.98847 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56656 | 0.98847 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58439 | 0.99391 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56598 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56598 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56656 | 0.98847 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56496 | 0.98838 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56598 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56598 | 0.98815 |
| 2 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50925 | 0.97728 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55897 | 0.98599 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56907 | 0.98811 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56907 | 0.98811 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56907 | 0.98811 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57305 | 0.99263 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55897 | 0.98599 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56907 | 0.98811 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56907 | 0.98811 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56643 | 0.98803 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55897 | 0.98599 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56907 | 0.98811 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55306 | 0.99426 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54743 | 0.98752 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56882 | 0.98787 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59413 | 0.99089 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56656 | 0.98847 |
| 8 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |
| 9 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54498 | 0.98095 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.02550 | +0.00906 |
| 1 | best_party | 6 | paired | +0.02608 | +0.00937 |
| 1 | cost_aware | 6 | paired | +0.02608 | +0.00937 |
| 1 | diversity_selection | 6 | paired | +0.02608 | +0.00937 |
| 1 | dynamic_selection | 6 | paired | +0.04391 | +0.01482 |
| 1 | equal_weights | 6 | paired | +0.02550 | +0.00906 |
| 1 | exhaustive_selection | 6 | paired | +0.02550 | +0.00906 |
| 1 | forward_selection | 6 | paired | +0.02608 | +0.00937 |
| 1 | learned_weights | 6 | paired | +0.02448 | +0.00929 |
| 1 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 6 | paired | +0.02550 | +0.00906 |
| 1 | top_k | 6 | paired | +0.02550 | +0.00906 |
| 2 | – | 8 | paired | -0.03123 | -0.00181 |
| 3 | backward_elimination | 5 | paired | +0.01849 | +0.00690 |
| 3 | best_party | 5 | paired | +0.02859 | +0.00902 |
| 3 | cost_aware | 5 | paired | +0.02859 | +0.00902 |
| 3 | diversity_selection | 5 | paired | +0.02859 | +0.00902 |
| 3 | dynamic_selection | 5 | paired | +0.03257 | +0.01354 |
| 3 | equal_weights | 5 | paired | +0.01849 | +0.00690 |
| 3 | exhaustive_selection | 5 | paired | +0.02859 | +0.00902 |
| 3 | forward_selection | 5 | paired | +0.02859 | +0.00902 |
| 3 | learned_weights | 5 | paired | +0.02595 | +0.00894 |
| 3 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 5 | paired | +0.01849 | +0.00690 |
| 3 | top_k | 5 | paired | +0.02859 | +0.00902 |
| 4 | backward_elimination | 8 | paired | +0.05365 | +0.01180 |
| 4 | best_party | 8 | paired | +0.05365 | +0.01180 |
| 4 | cost_aware | 8 | paired | +0.05365 | +0.01180 |
| 4 | diversity_selection | 8 | paired | +0.05365 | +0.01180 |
| 4 | dynamic_selection | 8 | paired | +0.01258 | +0.01517 |
| 4 | equal_weights | 8 | paired | +0.00695 | +0.00843 |
| 4 | exhaustive_selection | 8 | paired | +0.05365 | +0.01180 |
| 4 | forward_selection | 8 | paired | +0.05365 | +0.01180 |
| 4 | learned_weights | 8 | paired | +0.05365 | +0.01180 |
| 4 | stacking | 8 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 8 | paired | +0.02834 | +0.00878 |
| 4 | top_k | 8 | paired | +0.05365 | +0.01180 |
| 7 | – | 6 | paired | +0.02608 | +0.00937 |
| 9 | – | 5 | paired | +0.00450 | +0.00186 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03592 | +0.00996 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02411 | +0.00825 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03470 | +0.01001 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03592 | +0.00996 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03255 | +0.00925 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02969 | +0.01451 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03611 | +0.01007 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01698 | +0.00813 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00022 | +0.00314 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9043 | – | backward_elimination 0.3402, best_party 0.1907, cost_aware 0.1024, diversity_selection 0.1549, dynamic_selection 0.3405, equal_weights 0.2733, exhaustive_selection 0.3211, forward_selection 0.1346, learned_weights 0.3301, stacking 0.3094, threshold 0.3514, top_k 0.3082 | 9842688 | – |
| 2 | – | – | 0.0525 | 0.2453 | – | 9424896 | – |
| 3 | – | – | 0.8270 | – | backward_elimination 0.3343, best_party 0.1002, cost_aware 0.1341, diversity_selection 0.1279, dynamic_selection 0.3502, equal_weights 0.3980, exhaustive_selection 0.1541, forward_selection 0.1082, learned_weights 0.3603, stacking 0.4088, threshold 0.2933, top_k 0.1177 | 11124736 | – |
| 4 | – | – | 1.1374 | – | backward_elimination 0.1365, best_party 0.1061, cost_aware 0.1170, diversity_selection 0.1229, dynamic_selection 0.2765, equal_weights 0.3745, exhaustive_selection 0.1088, forward_selection 0.1019, learned_weights 0.3242, stacking 0.4433, threshold 0.2263, top_k 0.1598 | 10698752 | – |
| 5 | – | – | 0.7061 | 0.2659 | – | – | – |
| 6 | – | – | 0.7280 | 0.2560 | – | – | – |
| 7 | – | – | 0.0404 | 0.2112 | – | 6889472 | – |
| 8 | – | – | 0.9522 | 0.3627 | – | – | – |
| 9 | – | – | 0.0479 | 0.2707 | – | 8359936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
