# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77482 | 0.96775 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77482 | 0.96775 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78778 | 0.97162 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77533 | 0.96788 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78210 | 0.96950 |
| 2 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78778 | 0.97162 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77558 | 0.96794 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77541 | 0.96825 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77558 | 0.96794 |
| 4 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 5 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76278 | 0.96488 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76594 | 0.96494 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76907 | 0.96650 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76907 | 0.96650 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78981 | 0.97175 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76858 | 0.96637 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77687 | 0.96825 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.01474 | +0.00400 |
| 1 | best_party | 6 | paired | +0.00745 | +0.00225 |
| 1 | cost_aware | 6 | paired | +0.00745 | +0.00225 |
| 1 | diversity_selection | 6 | paired | +0.01474 | +0.00400 |
| 1 | dynamic_selection | 6 | paired | +0.02041 | +0.00612 |
| 1 | equal_weights | 6 | paired | +0.01474 | +0.00400 |
| 1 | exhaustive_selection | 6 | paired | +0.01474 | +0.00400 |
| 1 | forward_selection | 6 | paired | +0.01474 | +0.00400 |
| 1 | learned_weights | 6 | paired | +0.00796 | +0.00238 |
| 1 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 1 | threshold | 6 | paired | +0.01474 | +0.00400 |
| 1 | top_k | 6 | paired | +0.01474 | +0.00400 |
| 2 | – | 8 | paired | +0.01370 | +0.00444 |
| 4 | backward_elimination | 8 | paired | +0.01370 | +0.00444 |
| 4 | best_party | 8 | paired | +0.01370 | +0.00444 |
| 4 | cost_aware | 8 | paired | +0.01370 | +0.00444 |
| 4 | diversity_selection | 8 | paired | +0.01370 | +0.00444 |
| 4 | dynamic_selection | 8 | paired | +0.02618 | +0.00775 |
| 4 | equal_weights | 8 | paired | +0.01399 | +0.00406 |
| 4 | exhaustive_selection | 8 | paired | +0.01370 | +0.00444 |
| 4 | forward_selection | 8 | paired | +0.01370 | +0.00444 |
| 4 | learned_weights | 8 | paired | +0.01381 | +0.00438 |
| 4 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 4 | threshold | 8 | paired | +0.01399 | +0.00406 |
| 4 | top_k | 8 | paired | +0.01370 | +0.00444 |
| 5 | – | 6 | paired | -0.00458 | -0.00062 |
| 7 | – | 3 | paired | +0.00341 | +0.00081 |
| 9 | backward_elimination | 3 | paired | +0.01434 | +0.00413 |
| 9 | best_party | 3 | paired | +0.00655 | +0.00238 |
| 9 | cost_aware | 3 | paired | +0.00655 | +0.00238 |
| 9 | diversity_selection | 3 | paired | +0.01434 | +0.00413 |
| 9 | dynamic_selection | 3 | paired | +0.02729 | +0.00762 |
| 9 | equal_weights | 3 | paired | +0.01434 | +0.00413 |
| 9 | exhaustive_selection | 3 | paired | +0.01434 | +0.00413 |
| 9 | forward_selection | 3 | paired | +0.01434 | +0.00413 |
| 9 | learned_weights | 3 | paired | +0.00606 | +0.00225 |
| 9 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 9 | threshold | 3 | paired | +0.01434 | +0.00413 |
| 9 | top_k | 3 | paired | +0.01434 | +0.00413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02463 | +0.00717 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01436 | +0.00406 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00923 | +0.00302 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00923 | +0.00302 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00928 | +0.00300 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00418 | +0.00154 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01436 | +0.00406 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9540 | – | backward_elimination 0.4808, best_party 0.1629, cost_aware 0.1472, diversity_selection 0.4382, dynamic_selection 0.3827, equal_weights 0.2895, exhaustive_selection 0.3085, forward_selection 0.3470, learned_weights 0.2879, stacking 0.3430, threshold 0.4147, top_k 0.2991 | 22777856 | – |
| 2 | – | – | 0.0673 | 0.2660 | – | 6418432 | – |
| 3 | – | – | 1.7579 | 0.4912 | – | – | – |
| 4 | – | – | 0.7705 | – | backward_elimination 0.1567, best_party 0.1471, cost_aware 0.1520, diversity_selection 0.1562, dynamic_selection 0.2919, equal_weights 0.2979, exhaustive_selection 0.1498, forward_selection 0.1463, learned_weights 0.3211, stacking 0.3059, threshold 0.2877, top_k 0.1271 | 23408640 | – |
| 5 | – | – | 0.0545 | 0.2054 | – | 5357568 | – |
| 6 | – | – | 1.6365 | 0.3198 | – | – | – |
| 7 | – | – | 0.0760 | 0.2857 | – | 4345856 | – |
| 8 | – | – | 1.9573 | 0.3789 | – | – | – |
| 9 | – | – | 0.7929 | – | backward_elimination 0.5288, best_party 0.2155, cost_aware 0.2523, diversity_selection 0.4650, dynamic_selection 0.3948, equal_weights 0.2589, exhaustive_selection 0.2851, forward_selection 0.3296, learned_weights 0.2888, stacking 0.5960, threshold 0.3685, top_k 0.3342 | 25153536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
