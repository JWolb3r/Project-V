# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19871 | 0.42755 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19654 | 0.42633 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19871 | 0.42755 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19871 | 0.42755 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19681 | 0.42553 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24358 | 0.54074 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.18335 | 0.34975 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19681 | 0.42553 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19681 | 0.42553 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17476 | 0.34650 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30259 | 0.70205 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19871 | 0.42755 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19681 | 0.42553 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20202 | 0.44135 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19806 | 0.40462 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20202 | 0.44135 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20202 | 0.44135 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20845 | 0.44703 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22795 | 0.47320 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15078 | 0.29241 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20845 | 0.44703 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20845 | 0.44703 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19307 | 0.38953 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31358 | 0.67265 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20202 | 0.44135 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20845 | 0.44703 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19192 | 0.39906 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22913 | 0.47440 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19836 | 0.32223 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19836 | 0.32223 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22913 | 0.47440 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22827 | 0.49202 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17180 | 0.32499 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22913 | 0.47440 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22913 | 0.47440 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20009 | 0.34767 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30843 | 0.67542 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20754 | 0.46113 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22913 | 0.47440 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.01318 | -0.09768 |
| 3 | backward_elimination | 6 | paired | -0.01536 | -0.09890 |
| 3 | best_party | 6 | paired | -0.01318 | -0.09768 |
| 3 | cost_aware | 6 | paired | -0.01318 | -0.09768 |
| 3 | diversity_selection | 6 | paired | -0.01509 | -0.09970 |
| 3 | dynamic_selection | 6 | paired | +0.03169 | +0.01551 |
| 3 | equal_weights | 6 | paired | -0.02855 | -0.17549 |
| 3 | exhaustive_selection | 6 | paired | -0.01509 | -0.09970 |
| 3 | forward_selection | 6 | paired | -0.01509 | -0.09970 |
| 3 | learned_weights | 6 | paired | -0.03714 | -0.17873 |
| 3 | stacking | 6 | paired | +0.09070 | +0.17682 |
| 3 | threshold | 6 | paired | -0.01318 | -0.09768 |
| 3 | top_k | 6 | paired | -0.01509 | -0.09970 |
| 4 | – | 1 | paired | -0.01134 | -0.08438 |
| 5 | backward_elimination | 1 | paired | -0.01530 | -0.12111 |
| 5 | best_party | 1 | paired | -0.01134 | -0.08438 |
| 5 | cost_aware | 1 | paired | -0.01134 | -0.08438 |
| 5 | diversity_selection | 1 | paired | -0.00491 | -0.07870 |
| 5 | dynamic_selection | 1 | paired | +0.01459 | -0.05253 |
| 5 | equal_weights | 1 | paired | -0.06258 | -0.23332 |
| 5 | exhaustive_selection | 1 | paired | -0.00491 | -0.07870 |
| 5 | forward_selection | 1 | paired | -0.00491 | -0.07870 |
| 5 | learned_weights | 1 | paired | -0.02029 | -0.13620 |
| 5 | stacking | 1 | paired | +0.10023 | +0.14693 |
| 5 | threshold | 1 | paired | -0.01134 | -0.08438 |
| 5 | top_k | 1 | paired | -0.00491 | -0.07870 |
| 7 | – | 9 | paired | -0.01937 | -0.12985 |
| 8 | backward_elimination | 9 | paired | +0.01785 | -0.05451 |
| 8 | best_party | 9 | paired | -0.01293 | -0.20668 |
| 8 | cost_aware | 9 | paired | -0.01293 | -0.20668 |
| 8 | diversity_selection | 9 | paired | +0.01785 | -0.05451 |
| 8 | dynamic_selection | 9 | paired | +0.01699 | -0.03689 |
| 8 | equal_weights | 9 | paired | -0.03948 | -0.20392 |
| 8 | exhaustive_selection | 9 | paired | +0.01785 | -0.05451 |
| 8 | forward_selection | 9 | paired | +0.01785 | -0.05451 |
| 8 | learned_weights | 9 | paired | -0.01119 | -0.18125 |
| 8 | stacking | 9 | paired | +0.09714 | +0.14650 |
| 8 | threshold | 9 | paired | -0.00374 | -0.06778 |
| 8 | top_k | 9 | paired | +0.01785 | -0.05451 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09602 | +0.15675 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02288 | -0.16539 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00427 | -0.09151 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00072 | -0.07764 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00072 | -0.07764 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01463 | -0.10397 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00942 | -0.08328 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01248 | -0.12958 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00072 | -0.07764 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02109 | -0.02464 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04354 | -0.20424 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00072 | -0.07764 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01248 | -0.12958 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2635 | 8.7524 | – | – | – |
| 2 | – | – | 0.1710 | 7.9293 | – | 3932160 | – |
| 3 | – | – | 2.6076 | – | backward_elimination 8.0563, best_party 7.6074, cost_aware 7.0007, diversity_selection 7.9193, dynamic_selection 10.7012, equal_weights 9.6758, exhaustive_selection 7.1666, forward_selection 8.6610, learned_weights 9.9663, stacking 11.1119, threshold 6.9206, top_k 7.7840 | 23539712 | – |
| 4 | – | – | 0.1548 | 6.3020 | – | 4321280 | – |
| 5 | – | – | 2.1309 | – | backward_elimination 7.7976, best_party 7.1660, cost_aware 6.7619, diversity_selection 7.9814, dynamic_selection 9.0063, equal_weights 9.3630, exhaustive_selection 6.9824, forward_selection 9.2804, learned_weights 8.4203, stacking 8.3866, threshold 6.0561, top_k 7.2065 | 24576000 | – |
| 6 | – | – | 1.8499 | 9.5106 | – | – | – |
| 7 | – | – | 0.1066 | 7.3247 | – | 3170304 | – |
| 8 | – | – | 2.8471 | – | backward_elimination 7.2763, best_party 0.7228, cost_aware 0.7312, diversity_selection 7.0388, dynamic_selection 8.7088, equal_weights 8.0684, exhaustive_selection 6.7505, forward_selection 6.6223, learned_weights 7.3678, stacking 7.6782, threshold 5.5685, top_k 5.6994 | 26320896 | – |
| 9 | – | – | 1.1658 | 7.5860 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
