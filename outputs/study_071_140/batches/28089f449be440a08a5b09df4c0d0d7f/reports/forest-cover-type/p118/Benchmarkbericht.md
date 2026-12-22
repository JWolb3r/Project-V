# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22486 | 0.53378 |
| 3 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22723 | 0.52116 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27526 | 0.64549 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26420 | 0.65074 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27526 | 0.64549 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27526 | 0.64549 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26940 | 0.63513 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23902 | 0.61184 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27526 | 0.64549 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27526 | 0.64549 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26420 | 0.65074 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51033 | 0.71366 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24436 | 0.63230 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26420 | 0.65074 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27412 | 0.64671 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26493 | 0.65313 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26493 | 0.65313 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27412 | 0.64671 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26997 | 0.63814 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23914 | 0.61298 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27412 | 0.64671 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27412 | 0.64671 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26454 | 0.65321 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50333 | 0.70899 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26493 | 0.65313 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26493 | 0.65313 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25097 | 0.61639 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28041 | 0.56044 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28041 | 0.56044 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27503 | 0.63045 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25097 | 0.61639 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26462 | 0.64960 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52489 | 0.71275 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28134 | 0.64454 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28134 | 0.64454 |
| 7 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26420 | 0.65074 |
| 8 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.26988 | -0.18113 |
| 3 | – | 8 | paired | -0.27380 | -0.19100 |
| 4 | backward_elimination | 1 | paired | -0.22186 | -0.06872 |
| 4 | best_party | 1 | paired | -0.23292 | -0.06348 |
| 4 | cost_aware | 1 | paired | -0.22186 | -0.06872 |
| 4 | diversity_selection | 1 | paired | -0.22186 | -0.06872 |
| 4 | dynamic_selection | 1 | paired | -0.22772 | -0.07909 |
| 4 | equal_weights | 1 | paired | -0.25810 | -0.10237 |
| 4 | exhaustive_selection | 1 | paired | -0.22186 | -0.06872 |
| 4 | forward_selection | 1 | paired | -0.22186 | -0.06872 |
| 4 | learned_weights | 1 | paired | -0.23292 | -0.06348 |
| 4 | stacking | 1 | paired | +0.01321 | -0.00055 |
| 4 | threshold | 1 | paired | -0.25276 | -0.08192 |
| 4 | top_k | 1 | paired | -0.23292 | -0.06348 |
| 5 | backward_elimination | 9 | paired | -0.22062 | -0.06820 |
| 5 | best_party | 9 | paired | -0.22981 | -0.06178 |
| 5 | cost_aware | 9 | paired | -0.22981 | -0.06178 |
| 5 | diversity_selection | 9 | paired | -0.22062 | -0.06820 |
| 5 | dynamic_selection | 9 | paired | -0.22477 | -0.07677 |
| 5 | equal_weights | 9 | paired | -0.25561 | -0.10193 |
| 5 | exhaustive_selection | 9 | paired | -0.22062 | -0.06820 |
| 5 | forward_selection | 9 | paired | -0.22062 | -0.06820 |
| 5 | learned_weights | 9 | paired | -0.23020 | -0.06170 |
| 5 | stacking | 9 | paired | +0.00859 | -0.00592 |
| 5 | threshold | 9 | paired | -0.22981 | -0.06178 |
| 5 | top_k | 9 | paired | -0.22981 | -0.06178 |
| 6 | backward_elimination | 8 | paired | -0.25005 | -0.09577 |
| 6 | best_party | 8 | paired | -0.22061 | -0.15172 |
| 6 | cost_aware | 8 | paired | -0.22061 | -0.15172 |
| 6 | diversity_selection | 8 | paired | -0.21969 | -0.06761 |
| 6 | dynamic_selection | 8 | paired | -0.22600 | -0.08171 |
| 6 | equal_weights | 8 | paired | -0.25005 | -0.09577 |
| 6 | exhaustive_selection | 8 | paired | -0.21969 | -0.06761 |
| 6 | forward_selection | 8 | paired | -0.21969 | -0.06761 |
| 6 | learned_weights | 8 | paired | -0.23640 | -0.06255 |
| 6 | stacking | 8 | paired | +0.02387 | +0.00059 |
| 6 | threshold | 8 | paired | -0.21969 | -0.06761 |
| 6 | top_k | 8 | paired | -0.21969 | -0.06761 |
| 7 | – | 1 | paired | -0.23292 | -0.06348 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22409 | -0.09407 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.23317 | -0.06258 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22747 | -0.06429 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.25459 | -0.10003 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.23409 | -0.07044 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22072 | -0.06818 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22072 | -0.06818 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.25887 | -0.14520 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22616 | -0.07919 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01522 | -0.00196 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.23084 | -0.07757 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22778 | -0.09232 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22072 | -0.06818 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 120.7764 | 0.2548 | – | – | – |
| 2 | – | – | 0.0482 | 0.1986 | – | – | – |
| 3 | – | – | 0.0458 | 0.1938 | – | – | – |
| 4 | – | – | 30.6473 | – | backward_elimination 0.1879, best_party 0.0859, cost_aware 0.1853, diversity_selection 0.1835, dynamic_selection 0.4603, equal_weights 0.4342, exhaustive_selection 0.1691, forward_selection 0.1917, learned_weights 0.3856, stacking 0.5338, threshold 0.2175, top_k 0.1100 | – | – |
| 5 | – | – | 28.4645 | – | backward_elimination 0.2405, best_party 0.1100, cost_aware 0.1111, diversity_selection 0.2130, dynamic_selection 0.5433, equal_weights 0.5104, exhaustive_selection 0.1836, forward_selection 0.1812, learned_weights 0.4603, stacking 0.4961, threshold 0.0970, top_k 0.0959 | – | – |
| 6 | – | – | 32.2687 | – | backward_elimination 0.4849, best_party 0.1006, cost_aware 0.1043, diversity_selection 0.1961, dynamic_selection 0.5084, equal_weights 0.4792, exhaustive_selection 0.1951, forward_selection 0.1964, learned_weights 0.4645, stacking 0.4658, threshold 0.1866, top_k 0.1905 | – | – |
| 7 | – | – | 0.0445 | 0.1832 | – | – | – |
| 8 | – | – | 121.4634 | 0.1929 | – | – | – |
| 9 | – | – | 129.8412 | 0.2460 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
