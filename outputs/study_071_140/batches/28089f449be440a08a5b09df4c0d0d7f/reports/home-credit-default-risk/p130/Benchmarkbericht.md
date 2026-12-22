# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48701 | 0.91961 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52140 | 0.91898 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48855 | 0.91956 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52178 | 0.91882 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 6 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49418 | 0.91971 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49217 | 0.91947 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48888 | 0.91942 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52184 | 0.91890 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49459 | 0.91935 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00222 | +0.00011 |
| 1 | best_party | 4 | paired | -0.00222 | +0.00011 |
| 1 | cost_aware | 4 | paired | -0.00222 | +0.00011 |
| 1 | diversity_selection | 4 | paired | -0.00222 | +0.00011 |
| 1 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 1 | equal_weights | 4 | paired | -0.01722 | -0.00031 |
| 1 | exhaustive_selection | 4 | paired | -0.00222 | +0.00011 |
| 1 | forward_selection | 4 | paired | -0.00222 | +0.00011 |
| 1 | learned_weights | 4 | paired | -0.00939 | +0.00002 |
| 1 | stacking | 4 | paired | +0.02500 | -0.00062 |
| 1 | threshold | 4 | paired | -0.01722 | -0.00031 |
| 1 | top_k | 4 | paired | -0.00222 | +0.00011 |
| 3 | backward_elimination | 2 | paired | -0.00317 | -0.00028 |
| 3 | best_party | 2 | paired | -0.00317 | -0.00028 |
| 3 | cost_aware | 2 | paired | -0.00317 | -0.00028 |
| 3 | diversity_selection | 2 | paired | -0.00317 | -0.00028 |
| 3 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 3 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 3 | exhaustive_selection | 2 | paired | -0.00317 | -0.00028 |
| 3 | forward_selection | 2 | paired | -0.00317 | -0.00028 |
| 3 | learned_weights | 2 | paired | -0.00679 | -0.00018 |
| 3 | stacking | 2 | paired | +0.02644 | -0.00093 |
| 3 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 3 | top_k | 2 | paired | -0.00317 | -0.00028 |
| 5 | – | 7 | paired | -0.00246 | -0.00003 |
| 6 | – | 4 | paired | -0.00222 | +0.00011 |
| 8 | – | 2 | paired | -0.00317 | -0.00028 |
| 9 | backward_elimination | 7 | paired | -0.00246 | -0.00003 |
| 9 | best_party | 7 | paired | -0.00246 | -0.00003 |
| 9 | cost_aware | 7 | paired | -0.00246 | -0.00003 |
| 9 | diversity_selection | 7 | paired | -0.00246 | -0.00003 |
| 9 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 9 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 9 | exhaustive_selection | 7 | paired | -0.00246 | -0.00003 |
| 9 | forward_selection | 7 | paired | -0.00246 | -0.00003 |
| 9 | learned_weights | 7 | paired | -0.00817 | +0.00003 |
| 9 | stacking | 7 | paired | +0.02479 | -0.00049 |
| 9 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 9 | top_k | 7 | paired | -0.00246 | -0.00003 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00811 | -0.00004 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02541 | -0.00068 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00261 | -0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.9569 | – | backward_elimination 0.2349, best_party 0.2037, cost_aware 0.1940, diversity_selection 0.2068, dynamic_selection 0.3930, equal_weights 0.3658, exhaustive_selection 0.1976, forward_selection 0.1789, learned_weights 0.3185, stacking 0.3765, threshold 0.3663, top_k 0.1828 | – | – |
| 2 | – | – | 8.5112 | 0.3321 | – | – | – |
| 3 | – | – | 8.0645 | – | backward_elimination 0.1890, best_party 0.2028, cost_aware 0.2692, diversity_selection 0.2134, dynamic_selection 0.4168, equal_weights 0.3465, exhaustive_selection 0.1858, forward_selection 0.1818, learned_weights 0.3283, stacking 0.3476, threshold 0.3418, top_k 0.1894 | – | – |
| 4 | – | – | 9.3822 | 0.3648 | – | – | – |
| 5 | – | – | 0.0205 | 0.2359 | – | – | – |
| 6 | – | – | 0.0234 | 0.2568 | – | – | – |
| 7 | – | – | 9.9817 | 0.3567 | – | – | – |
| 8 | – | – | 0.0200 | 0.3151 | – | – | – |
| 9 | – | – | 7.5537 | – | backward_elimination 0.1600, best_party 0.1661, cost_aware 0.1654, diversity_selection 0.1629, dynamic_selection 0.3380, equal_weights 0.3220, exhaustive_selection 0.1692, forward_selection 0.1652, learned_weights 0.3328, stacking 0.3245, threshold 0.3270, top_k 0.1590 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
