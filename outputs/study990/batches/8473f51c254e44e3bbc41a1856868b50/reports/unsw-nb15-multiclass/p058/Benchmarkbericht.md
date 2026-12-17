# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22488 | 0.44573 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20758 | 0.42278 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20758 | 0.42278 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22488 | 0.44573 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29057 | 0.56947 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21855 | 0.44574 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22488 | 0.44573 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22488 | 0.44573 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23842 | 0.43545 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32003 | 0.69130 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21035 | 0.42573 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21242 | 0.44462 |
| 2 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.06896 | 0.07505 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.12837 | 0.25388 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19604 | 0.41319 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20978 | 0.47706 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20978 | 0.47706 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20978 | 0.47706 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25392 | 0.53504 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.17930 | 0.34923 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19610 | 0.39160 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20978 | 0.47706 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21406 | 0.47614 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32840 | 0.65893 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20978 | 0.47706 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20978 | 0.47706 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20758 | 0.42278 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21091 | 0.48196 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23759 | 0.52937 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.18913 | 0.35190 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22707 | 0.48650 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31471 | 0.67957 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.42887 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.01152 | -0.08000 |
| 1 | best_party | 4 | paired | -0.00578 | -0.10295 |
| 1 | cost_aware | 4 | paired | -0.00578 | -0.10295 |
| 1 | diversity_selection | 4 | paired | +0.01152 | -0.08000 |
| 1 | dynamic_selection | 4 | paired | +0.07721 | +0.04374 |
| 1 | equal_weights | 4 | paired | +0.00520 | -0.07999 |
| 1 | exhaustive_selection | 4 | paired | +0.01152 | -0.08000 |
| 1 | forward_selection | 4 | paired | +0.01152 | -0.08000 |
| 1 | learned_weights | 4 | paired | +0.02506 | -0.09028 |
| 1 | stacking | 4 | paired | +0.10668 | +0.16557 |
| 1 | threshold | 4 | paired | -0.00301 | -0.10000 |
| 1 | top_k | 4 | paired | -0.00094 | -0.08111 |
| 2 | – | 9 | paired | -0.14232 | -0.45386 |
| 3 | – | 6 | paired | -0.08352 | -0.27136 |
| 5 | backward_elimination | 9 | paired | -0.01525 | -0.11572 |
| 5 | best_party | 9 | paired | -0.00151 | -0.05185 |
| 5 | cost_aware | 9 | paired | -0.00151 | -0.05185 |
| 5 | diversity_selection | 9 | paired | -0.00151 | -0.05185 |
| 5 | dynamic_selection | 9 | paired | +0.04263 | +0.00613 |
| 5 | equal_weights | 9 | paired | -0.03199 | -0.17968 |
| 5 | exhaustive_selection | 9 | paired | -0.01518 | -0.13732 |
| 5 | forward_selection | 9 | paired | -0.00151 | -0.05185 |
| 5 | learned_weights | 9 | paired | +0.00277 | -0.05277 |
| 5 | stacking | 9 | paired | +0.11712 | +0.13002 |
| 5 | threshold | 9 | paired | -0.00151 | -0.05185 |
| 5 | top_k | 9 | paired | -0.00151 | -0.05185 |
| 7 | – | 4 | paired | -0.00578 | -0.10295 |
| 8 | backward_elimination | 6 | paired | -0.00179 | -0.09636 |
| 8 | best_party | 6 | paired | -0.00099 | -0.04328 |
| 8 | cost_aware | 6 | paired | -0.00179 | -0.09636 |
| 8 | diversity_selection | 6 | paired | -0.00179 | -0.09636 |
| 8 | dynamic_selection | 6 | paired | +0.02569 | +0.00413 |
| 8 | equal_weights | 6 | paired | -0.02277 | -0.17334 |
| 8 | exhaustive_selection | 6 | paired | -0.00179 | -0.09636 |
| 8 | forward_selection | 6 | paired | -0.00179 | -0.09636 |
| 8 | learned_weights | 6 | paired | +0.01517 | -0.03873 |
| 8 | stacking | 6 | paired | +0.10281 | +0.15434 |
| 8 | threshold | 6 | paired | -0.00179 | -0.09636 |
| 8 | top_k | 6 | paired | -0.00179 | -0.09636 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00274 | -0.07607 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00303 | -0.08372 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.04851 | +0.01800 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07721 | -0.27606 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01652 | -0.14434 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00141 | -0.07644 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00184 | -0.09736 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00276 | -0.06603 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00274 | -0.07607 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01433 | -0.06059 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00182 | -0.10456 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00210 | -0.08274 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10887 | +0.14997 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1368 | – | backward_elimination 3.2987, best_party 1.2950, cost_aware 1.1588, diversity_selection 2.9784, dynamic_selection 9.0003, equal_weights 10.5073, exhaustive_selection 2.8881, forward_selection 3.2486, learned_weights 9.9943, stacking 10.0182, threshold 1.6758, top_k 8.6254 | 23539712 | – |
| 2 | – | – | 0.1481 | 1.1016 | – | 4984832 | – |
| 3 | – | – | 0.0641 | 1.1880 | – | 4935680 | – |
| 4 | – | – | 1.4133 | 8.5612 | – | – | – |
| 5 | – | – | 2.5536 | – | backward_elimination 9.9945, best_party 0.8778, cost_aware 0.6722, diversity_selection 0.8726, dynamic_selection 10.5926, equal_weights 10.5486, exhaustive_selection 1.9797, forward_selection 0.7047, learned_weights 11.7266, stacking 9.7552, threshold 0.7983, top_k 0.9433 | 25354240 | – |
| 6 | – | – | 1.1290 | 7.7877 | – | – | – |
| 7 | – | – | 0.1183 | 2.1464 | – | 4530176 | – |
| 8 | – | – | 2.5322 | – | backward_elimination 2.4362, best_party 0.8433, cost_aware 2.1423, diversity_selection 2.2450, dynamic_selection 10.2971, equal_weights 10.8344, exhaustive_selection 2.0035, forward_selection 2.3328, learned_weights 10.5830, stacking 10.6222, threshold 1.7771, top_k 1.7853 | 23769088 | – |
| 9 | – | – | 1.2803 | 8.2940 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
