# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12352 | 0.09797 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12438 | 0.18100 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12438 | 0.18100 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12438 | 0.18100 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.21026 | 0.31809 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.05957 | 0.05281 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12922 | 0.13927 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12438 | 0.18100 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12482 | 0.18095 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35971 | 0.61573 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12438 | 0.18100 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12438 | 0.18100 |
| 2 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 3 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.03511 | 0.04759 |
| 4 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15210 | 0.15836 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12052 | 0.07749 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15210 | 0.15836 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15210 | 0.15836 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15374 | 0.18945 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.05908 | 0.05187 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15210 | 0.15836 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15210 | 0.15836 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.05980 | 0.05019 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35209 | 0.61586 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.12052 | 0.07749 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15210 | 0.15836 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15017 | 0.36552 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24010 | 0.43921 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.06987 | 0.06112 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15076 | 0.36554 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41995 | 0.68429 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15017 | 0.36552 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15017 | 0.36552 |
| 7 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.02585 | 0.06875 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.07598 | 0.05417 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00480 | +0.00917 |
| 1 | best_party | 4 | paired | -0.00393 | +0.09221 |
| 1 | cost_aware | 4 | paired | -0.00393 | +0.09221 |
| 1 | diversity_selection | 4 | paired | -0.00393 | +0.09221 |
| 1 | dynamic_selection | 4 | paired | +0.08194 | +0.22930 |
| 1 | equal_weights | 4 | paired | -0.06874 | -0.03598 |
| 1 | exhaustive_selection | 4 | paired | +0.00091 | +0.05048 |
| 1 | forward_selection | 4 | paired | -0.00393 | +0.09221 |
| 1 | learned_weights | 4 | paired | -0.00350 | +0.09216 |
| 1 | stacking | 4 | paired | +0.23139 | +0.52694 |
| 1 | threshold | 4 | paired | -0.00393 | +0.09221 |
| 1 | top_k | 4 | paired | -0.00393 | +0.09221 |
| 3 | – | 2 | paired | -0.08970 | -0.03924 |
| 5 | backward_elimination | 2 | paired | +0.02730 | +0.07153 |
| 5 | best_party | 2 | paired | -0.00428 | -0.00934 |
| 5 | cost_aware | 2 | paired | +0.02730 | +0.07153 |
| 5 | diversity_selection | 2 | paired | +0.02730 | +0.07153 |
| 5 | dynamic_selection | 2 | paired | +0.02893 | +0.10262 |
| 5 | equal_weights | 2 | paired | -0.06573 | -0.03496 |
| 5 | exhaustive_selection | 2 | paired | +0.02730 | +0.07153 |
| 5 | forward_selection | 2 | paired | +0.02730 | +0.07153 |
| 5 | learned_weights | 2 | paired | -0.06500 | -0.03664 |
| 5 | stacking | 2 | paired | +0.22728 | +0.52903 |
| 5 | threshold | 2 | paired | -0.00428 | -0.00934 |
| 5 | top_k | 2 | paired | +0.02730 | +0.07153 |
| 6 | backward_elimination | 8 | paired | +0.06450 | +0.28418 |
| 6 | best_party | 8 | paired | +0.02108 | +0.27587 |
| 6 | cost_aware | 8 | paired | +0.06450 | +0.28418 |
| 6 | diversity_selection | 8 | paired | +0.06450 | +0.28418 |
| 6 | dynamic_selection | 8 | paired | +0.11101 | +0.34956 |
| 6 | equal_weights | 8 | paired | -0.05923 | -0.02853 |
| 6 | exhaustive_selection | 8 | paired | +0.06450 | +0.28418 |
| 6 | forward_selection | 8 | paired | +0.06450 | +0.28418 |
| 6 | learned_weights | 8 | paired | +0.02166 | +0.27590 |
| 6 | stacking | 8 | paired | +0.29085 | +0.59464 |
| 6 | threshold | 8 | paired | +0.02108 | +0.27587 |
| 6 | top_k | 8 | paired | +0.02108 | +0.27587 |
| 7 | – | 8 | paired | -0.10325 | -0.02089 |
| 9 | – | 4 | paired | -0.05233 | -0.03462 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02929 | +0.14930 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02929 | +0.14930 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08176 | -0.03159 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02929 | +0.14930 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01561 | +0.11047 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.24984 | +0.55020 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02900 | +0.12163 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00429 | +0.11958 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01481 | +0.14654 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00429 | +0.11958 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06457 | -0.03316 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.07396 | +0.22716 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03090 | +0.13540 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7619 | – | backward_elimination 2.6176, best_party 0.5421, cost_aware 0.5662, diversity_selection 0.7499, dynamic_selection 4.0815, equal_weights 4.7248, exhaustive_selection 2.3531, forward_selection 1.2971, learned_weights 4.2402, stacking 3.9375, threshold 0.9049, top_k 0.7695 | 25866240 | – |
| 2 | – | – | 5.2372 | 3.1369 | – | – | – |
| 3 | – | – | 0.3351 | 1.1481 | – | 18907136 | – |
| 4 | – | – | 4.6595 | 2.3244 | – | – | – |
| 5 | – | – | 6.3574 | – | backward_elimination 2.1821, best_party 0.7259, cost_aware 2.0513, diversity_selection 2.4001, dynamic_selection 5.1890, equal_weights 5.5505, exhaustive_selection 2.2455, forward_selection 2.3149, learned_weights 6.2367, stacking 5.2026, threshold 1.1613, top_k 2.6849 | 25763840 | – |
| 6 | – | – | 7.7112 | – | backward_elimination 2.2522, best_party 1.6397, cost_aware 1.6642, diversity_selection 1.3180, dynamic_selection 6.4176, equal_weights 4.5815, exhaustive_selection 2.0040, forward_selection 1.7770, learned_weights 5.2623, stacking 5.5001, threshold 1.1062, top_k 0.8830 | 19083264 | – |
| 7 | – | – | 0.2797 | 1.3104 | – | 11206656 | – |
| 8 | – | – | 4.0927 | 2.9469 | – | – | – |
| 9 | – | – | 0.3133 | 1.4653 | – | 14385152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
