# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.03511 | 0.04759 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12352 | 0.09797 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12438 | 0.18100 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12438 | 0.18100 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12438 | 0.18100 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21026 | 0.31809 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.05957 | 0.05281 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12922 | 0.13927 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12438 | 0.18100 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12482 | 0.18095 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35971 | 0.61573 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12438 | 0.18100 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12438 | 0.18100 |
| 3 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.07598 | 0.05417 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15210 | 0.15836 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12052 | 0.07749 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15210 | 0.15836 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15210 | 0.15836 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15374 | 0.18945 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.05908 | 0.05187 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15210 | 0.15836 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15210 | 0.15836 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.05980 | 0.05019 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35209 | 0.61586 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12052 | 0.07749 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15210 | 0.15836 |
| 5 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15017 | 0.36552 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24010 | 0.43921 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.06987 | 0.06112 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19360 | 0.37382 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15076 | 0.36554 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41995 | 0.68429 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15017 | 0.36552 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15017 | 0.36552 |
| 7 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.02585 | 0.06875 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.08970 | -0.03924 |
| 2 | backward_elimination | 7 | paired | -0.00480 | +0.00917 |
| 2 | best_party | 7 | paired | -0.00393 | +0.09221 |
| 2 | cost_aware | 7 | paired | -0.00393 | +0.09221 |
| 2 | diversity_selection | 7 | paired | -0.00393 | +0.09221 |
| 2 | dynamic_selection | 7 | paired | +0.08194 | +0.22930 |
| 2 | equal_weights | 7 | paired | -0.06874 | -0.03598 |
| 2 | exhaustive_selection | 7 | paired | +0.00091 | +0.05048 |
| 2 | forward_selection | 7 | paired | -0.00393 | +0.09221 |
| 2 | learned_weights | 7 | paired | -0.00350 | +0.09216 |
| 2 | stacking | 7 | paired | +0.23139 | +0.52694 |
| 2 | threshold | 7 | paired | -0.00393 | +0.09221 |
| 2 | top_k | 7 | paired | -0.00393 | +0.09221 |
| 3 | – | 7 | paired | -0.05233 | -0.03462 |
| 4 | backward_elimination | 5 | paired | +0.02730 | +0.07153 |
| 4 | best_party | 5 | paired | -0.00428 | -0.00934 |
| 4 | cost_aware | 5 | paired | +0.02730 | +0.07153 |
| 4 | diversity_selection | 5 | paired | +0.02730 | +0.07153 |
| 4 | dynamic_selection | 5 | paired | +0.02893 | +0.10262 |
| 4 | equal_weights | 5 | paired | -0.06573 | -0.03496 |
| 4 | exhaustive_selection | 5 | paired | +0.02730 | +0.07153 |
| 4 | forward_selection | 5 | paired | +0.02730 | +0.07153 |
| 4 | learned_weights | 5 | paired | -0.06500 | -0.03664 |
| 4 | stacking | 5 | paired | +0.22728 | +0.52903 |
| 4 | threshold | 5 | paired | -0.00428 | -0.00934 |
| 4 | top_k | 5 | paired | +0.02730 | +0.07153 |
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
| 9 | – | 8 | paired | -0.10325 | -0.02089 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06457 | -0.03316 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.07396 | +0.22716 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08176 | -0.03159 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02929 | +0.14930 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02929 | +0.14930 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00429 | +0.11958 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00429 | +0.11958 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02929 | +0.14930 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03090 | +0.13540 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02900 | +0.12163 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01561 | +0.11047 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01481 | +0.14654 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.24984 | +0.55020 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2824 | 1.5816 | – | 18481152 | – |
| 2 | – | – | 6.2152 | – | backward_elimination 3.1466, best_party 1.2703, cost_aware 1.5023, diversity_selection 1.0096, dynamic_selection 4.0396, equal_weights 4.4119, exhaustive_selection 1.7333, forward_selection 1.5382, learned_weights 4.6593, stacking 6.2208, threshold 1.4729, top_k 1.1553 | 20819968 | – |
| 3 | – | – | 0.2860 | 1.3797 | – | 12820480 | – |
| 4 | – | – | 7.8420 | – | backward_elimination 2.3873, best_party 1.2158, cost_aware 2.0007, diversity_selection 2.1465, dynamic_selection 5.4659, equal_weights 6.4696, exhaustive_selection 2.3991, forward_selection 2.0108, learned_weights 5.7346, stacking 5.0679, threshold 1.2771, top_k 2.5246 | 24907776 | – |
| 5 | – | – | 3.9878 | 2.8197 | – | – | – |
| 6 | – | – | 6.0202 | – | backward_elimination 2.3448, best_party 1.0226, cost_aware 2.0866, diversity_selection 2.0190, dynamic_selection 5.3558, equal_weights 5.6875, exhaustive_selection 2.0544, forward_selection 2.3205, learned_weights 5.0018, stacking 5.0622, threshold 0.9637, top_k 0.9728 | 18042880 | – |
| 7 | – | – | 3.4180 | 2.3910 | – | – | – |
| 8 | – | – | 5.5903 | 2.7931 | – | – | – |
| 9 | – | – | 0.2144 | 0.9055 | – | 11206656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
