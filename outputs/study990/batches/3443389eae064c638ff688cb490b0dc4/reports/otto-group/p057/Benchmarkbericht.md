# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34606 | 0.37233 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42669 | 0.49200 |
| 5 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37512 | 0.44279 |
| 5 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42669 | 0.49200 |
| 5 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42669 | 0.49200 |
| 5 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45939 | 0.62783 |
| 5 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42456 | 0.48788 |
| 5 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42669 | 0.49200 |
| 5 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42669 | 0.49200 |
| 5 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42821 | 0.49135 |
| 5 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57692 | 0.69384 |
| 5 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38938 | 0.45265 |
| 5 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42373 | 0.50008 |
| 6 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41202 | 0.47616 |
| 6 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34606 | 0.37233 |
| 6 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46910 | 0.63453 |
| 6 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41202 | 0.47616 |
| 6 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42475 | 0.48457 |
| 6 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41512 | 0.48344 |
| 6 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56987 | 0.68746 |
| 6 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41439 | 0.47083 |
| 6 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42475 | 0.48457 |
| 7 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33593 | 0.40118 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26315 | 0.32531 |
| 9 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43911 | 0.53224 |
| 9 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37732 | 0.48408 |
| 9 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43911 | 0.53224 |
| 9 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43911 | 0.53224 |
| 9 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46774 | 0.63268 |
| 9 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41188 | 0.47107 |
| 9 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43911 | 0.53224 |
| 9 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43911 | 0.53224 |
| 9 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43420 | 0.50986 |
| 9 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56018 | 0.68487 |
| 9 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40558 | 0.48311 |
| 9 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43911 | 0.53224 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 4 | paired | -0.19226 | -0.24483 |
| 5 | backward_elimination | 2 | paired | -0.10429 | -0.12153 |
| 5 | best_party | 2 | paired | -0.15587 | -0.17073 |
| 5 | cost_aware | 2 | paired | -0.10429 | -0.12153 |
| 5 | diversity_selection | 2 | paired | -0.10429 | -0.12153 |
| 5 | dynamic_selection | 2 | paired | -0.07160 | +0.01430 |
| 5 | equal_weights | 2 | paired | -0.10642 | -0.12565 |
| 5 | exhaustive_selection | 2 | paired | -0.10429 | -0.12153 |
| 5 | forward_selection | 2 | paired | -0.10429 | -0.12153 |
| 5 | learned_weights | 2 | paired | -0.10277 | -0.12217 |
| 5 | stacking | 2 | paired | +0.04594 | +0.08032 |
| 5 | threshold | 2 | paired | -0.14160 | -0.16088 |
| 5 | top_k | 2 | paired | -0.10725 | -0.11345 |
| 6 | backward_elimination | 4 | paired | -0.12630 | -0.14100 |
| 6 | best_party | 4 | paired | -0.19226 | -0.24483 |
| 6 | cost_aware | 4 | paired | -0.11357 | -0.13260 |
| 6 | diversity_selection | 4 | paired | -0.11357 | -0.13260 |
| 6 | dynamic_selection | 4 | paired | -0.06921 | +0.01737 |
| 6 | equal_weights | 4 | paired | -0.12630 | -0.14100 |
| 6 | exhaustive_selection | 4 | paired | -0.11357 | -0.13260 |
| 6 | forward_selection | 4 | paired | -0.11357 | -0.13260 |
| 6 | learned_weights | 4 | paired | -0.12319 | -0.13373 |
| 6 | stacking | 4 | paired | +0.03156 | +0.07030 |
| 6 | threshold | 4 | paired | -0.12393 | -0.14633 |
| 6 | top_k | 4 | paired | -0.11357 | -0.13260 |
| 7 | – | 2 | paired | -0.19506 | -0.21235 |
| 8 | – | 1 | paired | -0.26914 | -0.28773 |
| 9 | backward_elimination | 1 | paired | -0.09318 | -0.08080 |
| 9 | best_party | 1 | paired | -0.15497 | -0.12896 |
| 9 | cost_aware | 1 | paired | -0.09318 | -0.08080 |
| 9 | diversity_selection | 1 | paired | -0.09318 | -0.08080 |
| 9 | dynamic_selection | 1 | paired | -0.06456 | +0.01963 |
| 9 | equal_weights | 1 | paired | -0.12041 | -0.14197 |
| 9 | exhaustive_selection | 1 | paired | -0.09318 | -0.08080 |
| 9 | forward_selection | 1 | paired | -0.09318 | -0.08080 |
| 9 | learned_weights | 1 | paired | -0.09810 | -0.10318 |
| 9 | stacking | 1 | paired | +0.02789 | +0.07183 |
| 9 | threshold | 1 | paired | -0.12671 | -0.12993 |
| 9 | top_k | 1 | paired | -0.09318 | -0.08080 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06846 | +0.01710 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03513 | +0.07415 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.16770 | -0.18151 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10467 | -0.10895 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10368 | -0.11164 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11771 | -0.13620 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10368 | -0.11164 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10792 | -0.11444 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.21882 | -0.24830 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13075 | -0.14571 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10802 | -0.11969 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10368 | -0.11164 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10368 | -0.11164 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5392 | 0.3058 | – | – | – |
| 2 | – | – | 0.4545 | 0.3311 | – | – | – |
| 3 | – | – | 0.0442 | 0.1295 | – | 1540096 | – |
| 4 | – | – | 0.4911 | 0.3896 | – | – | – |
| 5 | – | – | 0.8395 | – | backward_elimination 0.2056, best_party 0.0730, cost_aware 0.2535, diversity_selection 0.2565, dynamic_selection 0.4164, equal_weights 0.3506, exhaustive_selection 0.1943, forward_selection 0.1734, learned_weights 0.4397, stacking 0.3467, threshold 0.1466, top_k 0.2652 | 13672448 | – |
| 6 | – | – | 0.9636 | – | backward_elimination 0.3554, best_party 0.0783, cost_aware 0.2221, diversity_selection 0.2583, dynamic_selection 0.4381, equal_weights 0.3444, exhaustive_selection 0.1951, forward_selection 0.2069, learned_weights 0.3571, stacking 0.3928, threshold 0.3400, top_k 0.2075 | 11485184 | – |
| 7 | – | – | 0.0332 | 0.1119 | – | 3379200 | – |
| 8 | – | – | 0.0313 | 0.1261 | – | 1720320 | – |
| 9 | – | – | 0.8497 | – | backward_elimination 0.2102, best_party 0.0761, cost_aware 0.2231, diversity_selection 0.2131, dynamic_selection 0.4065, equal_weights 0.3702, exhaustive_selection 0.3018, forward_selection 0.2390, learned_weights 0.4011, stacking 0.3957, threshold 0.1382, top_k 0.2146 | 11497472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
