# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34744 | 0.67550 |
| 2 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27282 | 0.54086 |
| 3 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37697 | 0.61882 |
| 3 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34744 | 0.67550 |
| 3 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36739 | 0.68473 |
| 3 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36739 | 0.68473 |
| 3 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41263 | 0.72056 |
| 3 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30893 | 0.68274 |
| 3 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37697 | 0.61882 |
| 3 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36739 | 0.68473 |
| 3 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34707 | 0.67781 |
| 3 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64513 | 0.75679 |
| 3 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35031 | 0.69130 |
| 3 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35555 | 0.69839 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 5 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25020 | 0.53370 |
| 6 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37623 | 0.68799 |
| 6 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35059 | 0.67521 |
| 6 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37375 | 0.68919 |
| 6 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37623 | 0.68799 |
| 6 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40883 | 0.71675 |
| 6 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30163 | 0.68400 |
| 6 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37623 | 0.68799 |
| 6 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37623 | 0.68799 |
| 6 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34724 | 0.67996 |
| 6 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63958 | 0.75720 |
| 6 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33525 | 0.70573 |
| 6 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35059 | 0.67521 |
| 7 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39536 | 0.62763 |
| 9 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33798 | 0.67416 |
| 9 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39013 | 0.69450 |
| 9 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39013 | 0.69450 |
| 9 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44525 | 0.71711 |
| 9 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30422 | 0.67689 |
| 9 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39536 | 0.62763 |
| 9 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39013 | 0.69450 |
| 9 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35086 | 0.68236 |
| 9 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64493 | 0.75193 |
| 9 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39013 | 0.69450 |
| 9 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39013 | 0.69450 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.30304 | -0.10695 |
| 2 | – | 8 | paired | -0.37980 | -0.23760 |
| 3 | backward_elimination | 7 | paired | -0.27352 | -0.16363 |
| 3 | best_party | 7 | paired | -0.30304 | -0.10695 |
| 3 | cost_aware | 7 | paired | -0.28310 | -0.09772 |
| 3 | diversity_selection | 7 | paired | -0.28310 | -0.09772 |
| 3 | dynamic_selection | 7 | paired | -0.23786 | -0.06189 |
| 3 | equal_weights | 7 | paired | -0.34155 | -0.09971 |
| 3 | exhaustive_selection | 7 | paired | -0.27352 | -0.16363 |
| 3 | forward_selection | 7 | paired | -0.28310 | -0.09772 |
| 3 | learned_weights | 7 | paired | -0.30342 | -0.10464 |
| 3 | stacking | 7 | paired | -0.00535 | -0.02566 |
| 3 | threshold | 7 | paired | -0.30017 | -0.09115 |
| 3 | top_k | 7 | paired | -0.29493 | -0.08406 |
| 5 | – | 4 | paired | -0.40014 | -0.25145 |
| 6 | backward_elimination | 4 | paired | -0.27411 | -0.09716 |
| 6 | best_party | 4 | paired | -0.29975 | -0.10994 |
| 6 | cost_aware | 4 | paired | -0.27659 | -0.09595 |
| 6 | diversity_selection | 4 | paired | -0.27411 | -0.09716 |
| 6 | dynamic_selection | 4 | paired | -0.24151 | -0.06840 |
| 6 | equal_weights | 4 | paired | -0.34871 | -0.10114 |
| 6 | exhaustive_selection | 4 | paired | -0.27411 | -0.09716 |
| 6 | forward_selection | 4 | paired | -0.27411 | -0.09716 |
| 6 | learned_weights | 4 | paired | -0.30310 | -0.10519 |
| 6 | stacking | 4 | paired | -0.01076 | -0.02794 |
| 6 | threshold | 4 | paired | -0.31508 | -0.07941 |
| 6 | top_k | 4 | paired | -0.29975 | -0.10994 |
| 9 | backward_elimination | 8 | paired | -0.25726 | -0.15084 |
| 9 | best_party | 8 | paired | -0.31464 | -0.10431 |
| 9 | cost_aware | 8 | paired | -0.26249 | -0.08397 |
| 9 | diversity_selection | 8 | paired | -0.26249 | -0.08397 |
| 9 | dynamic_selection | 8 | paired | -0.20737 | -0.06136 |
| 9 | equal_weights | 8 | paired | -0.34840 | -0.10157 |
| 9 | exhaustive_selection | 8 | paired | -0.25726 | -0.15084 |
| 9 | forward_selection | 8 | paired | -0.26249 | -0.08397 |
| 9 | learned_weights | 8 | paired | -0.30176 | -0.09611 |
| 9 | stacking | 8 | paired | -0.00769 | -0.02654 |
| 9 | threshold | 8 | paired | -0.26249 | -0.08397 |
| 9 | top_k | 8 | paired | -0.26249 | -0.08397 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.26830 | -0.13721 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34622 | -0.10081 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.30581 | -0.10707 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.28572 | -0.09265 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.26830 | -0.13721 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.29258 | -0.08484 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00793 | -0.02671 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.36099 | -0.19867 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.30276 | -0.10198 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22891 | -0.06388 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.27406 | -0.09254 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.27323 | -0.09295 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.27323 | -0.09295 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0738 | 0.9689 | – | – | – |
| 2 | – | – | 0.1293 | 0.8007 | – | – | – |
| 3 | – | – | 83.1592 | – | backward_elimination 1.8138, best_party 0.8552, cost_aware 1.7722, diversity_selection 1.7653, dynamic_selection 4.6620, equal_weights 4.9611, exhaustive_selection 2.2046, forward_selection 1.7354, learned_weights 4.5888, stacking 4.8523, threshold 2.9526, top_k 1.9782 | – | – |
| 4 | – | – | 29.6833 | 1.0665 | – | – | – |
| 5 | – | – | 0.1259 | 0.7853 | – | – | – |
| 6 | – | – | 81.5407 | – | backward_elimination 2.9648, best_party 0.9432, cost_aware 1.7583, diversity_selection 2.5605, dynamic_selection 4.3522, equal_weights 4.9343, exhaustive_selection 2.9286, forward_selection 2.4003, learned_weights 4.0789, stacking 4.0924, threshold 1.7611, top_k 0.7325 | – | – |
| 7 | – | – | 29.3773 | 1.0860 | – | – | – |
| 8 | – | – | 30.0296 | 1.0438 | – | – | – |
| 9 | – | – | 82.7113 | – | backward_elimination 1.5246, best_party 0.8132, cost_aware 2.3182, diversity_selection 2.3361, dynamic_selection 3.8747, equal_weights 3.8895, exhaustive_selection 1.5498, forward_selection 2.3312, learned_weights 3.8491, stacking 3.8570, threshold 2.3500, top_k 2.3418 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
