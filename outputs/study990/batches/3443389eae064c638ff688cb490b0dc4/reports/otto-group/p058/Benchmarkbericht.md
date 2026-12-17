# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34606 | 0.37233 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42669 | 0.49200 |
| 4 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37512 | 0.44279 |
| 4 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42669 | 0.49200 |
| 4 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42669 | 0.49200 |
| 4 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45939 | 0.62783 |
| 4 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42456 | 0.48788 |
| 4 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42669 | 0.49200 |
| 4 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42669 | 0.49200 |
| 4 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42821 | 0.49135 |
| 4 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57692 | 0.69384 |
| 4 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38938 | 0.45265 |
| 4 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42373 | 0.50008 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41202 | 0.47616 |
| 6 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34606 | 0.37233 |
| 6 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46910 | 0.63453 |
| 6 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41202 | 0.47616 |
| 6 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41512 | 0.48344 |
| 6 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56987 | 0.68746 |
| 6 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41439 | 0.47083 |
| 6 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42475 | 0.48457 |
| 7 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43911 | 0.53224 |
| 7 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37732 | 0.48408 |
| 7 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43911 | 0.53224 |
| 7 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43911 | 0.53224 |
| 7 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46774 | 0.63268 |
| 7 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41188 | 0.47107 |
| 7 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43911 | 0.53224 |
| 7 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43911 | 0.53224 |
| 7 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43420 | 0.50986 |
| 7 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56018 | 0.68487 |
| 7 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40558 | 0.48311 |
| 7 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43911 | 0.53224 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26315 | 0.32531 |
| 9 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33593 | 0.40118 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.19226 | -0.24483 |
| 4 | backward_elimination | 3 | paired | -0.10429 | -0.12153 |
| 4 | best_party | 3 | paired | -0.15587 | -0.17073 |
| 4 | cost_aware | 3 | paired | -0.10429 | -0.12153 |
| 4 | diversity_selection | 3 | paired | -0.10429 | -0.12153 |
| 4 | dynamic_selection | 3 | paired | -0.07160 | +0.01430 |
| 4 | equal_weights | 3 | paired | -0.10642 | -0.12565 |
| 4 | exhaustive_selection | 3 | paired | -0.10429 | -0.12153 |
| 4 | forward_selection | 3 | paired | -0.10429 | -0.12153 |
| 4 | learned_weights | 3 | paired | -0.10277 | -0.12217 |
| 4 | stacking | 3 | paired | +0.04594 | +0.08032 |
| 4 | threshold | 3 | paired | -0.14160 | -0.16088 |
| 4 | top_k | 3 | paired | -0.10725 | -0.11345 |
| 6 | backward_elimination | 5 | paired | -0.12630 | -0.14100 |
| 6 | best_party | 5 | paired | -0.19226 | -0.24483 |
| 6 | cost_aware | 5 | paired | -0.11357 | -0.13260 |
| 6 | diversity_selection | 5 | paired | -0.11357 | -0.13260 |
| 6 | dynamic_selection | 5 | paired | -0.06921 | +0.01737 |
| 6 | equal_weights | 5 | paired | -0.12630 | -0.14100 |
| 6 | exhaustive_selection | 5 | paired | -0.11357 | -0.13260 |
| 6 | forward_selection | 5 | paired | -0.11357 | -0.13260 |
| 6 | learned_weights | 5 | paired | -0.12319 | -0.13373 |
| 6 | stacking | 5 | paired | +0.03156 | +0.07030 |
| 6 | threshold | 5 | paired | -0.12393 | -0.14633 |
| 6 | top_k | 5 | paired | -0.11357 | -0.13260 |
| 7 | backward_elimination | 1 | paired | -0.09318 | -0.08080 |
| 7 | best_party | 1 | paired | -0.15497 | -0.12896 |
| 7 | cost_aware | 1 | paired | -0.09318 | -0.08080 |
| 7 | diversity_selection | 1 | paired | -0.09318 | -0.08080 |
| 7 | dynamic_selection | 1 | paired | -0.06456 | +0.01963 |
| 7 | equal_weights | 1 | paired | -0.12041 | -0.14197 |
| 7 | exhaustive_selection | 1 | paired | -0.09318 | -0.08080 |
| 7 | forward_selection | 1 | paired | -0.09318 | -0.08080 |
| 7 | learned_weights | 1 | paired | -0.09810 | -0.10318 |
| 7 | stacking | 1 | paired | +0.02789 | +0.07183 |
| 7 | threshold | 1 | paired | -0.12671 | -0.12993 |
| 7 | top_k | 1 | paired | -0.09318 | -0.08080 |
| 8 | – | 1 | paired | -0.26914 | -0.28773 |
| 9 | – | 3 | paired | -0.19506 | -0.21235 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06846 | +0.01710 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10792 | -0.11444 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10368 | -0.11164 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.21882 | -0.24830 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11771 | -0.13620 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16770 | -0.18151 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03513 | +0.07415 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10802 | -0.11969 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10368 | -0.11164 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10368 | -0.11164 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10467 | -0.10895 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13075 | -0.14571 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10368 | -0.11164 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4524 | 0.4173 | – | – | – |
| 2 | – | – | 0.0316 | 0.1182 | – | 1646592 | – |
| 3 | – | – | 0.5250 | 0.3631 | – | – | – |
| 4 | – | – | 0.6574 | – | backward_elimination 0.2392, best_party 0.0739, cost_aware 0.3669, diversity_selection 0.2894, dynamic_selection 0.3874, equal_weights 0.4000, exhaustive_selection 0.1965, forward_selection 0.2446, learned_weights 0.3883, stacking 0.3719, threshold 0.1707, top_k 0.1948 | 13152256 | – |
| 5 | – | – | 0.4542 | 0.3414 | – | – | – |
| 6 | – | – | 0.6806 | – | backward_elimination 0.4135, best_party 0.0742, cost_aware 0.2498, diversity_selection 0.2132, dynamic_selection 0.4468, equal_weights 0.3826, exhaustive_selection 0.2414, forward_selection 0.2448, learned_weights 0.3819, stacking 0.4245, threshold 0.3193, top_k 0.2038 | 11718656 | – |
| 7 | – | – | 0.6091 | – | backward_elimination 0.2019, best_party 0.0804, cost_aware 0.2647, diversity_selection 0.2149, dynamic_selection 0.3895, equal_weights 0.3530, exhaustive_selection 0.2042, forward_selection 0.2118, learned_weights 0.3672, stacking 0.3561, threshold 0.1366, top_k 0.2120 | 11325440 | – |
| 8 | – | – | 0.0232 | 0.1427 | – | 2351104 | – |
| 9 | – | – | 0.0257 | 0.0914 | – | 3411968 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
