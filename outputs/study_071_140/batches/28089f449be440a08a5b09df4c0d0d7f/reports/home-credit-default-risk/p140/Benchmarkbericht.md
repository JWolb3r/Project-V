# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48972 | 0.91958 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52247 | 0.91885 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 3 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 6 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49586 | 0.91966 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48636 | 0.91945 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51671 | 0.91857 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49368 | 0.91943 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49140 | 0.91947 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52415 | 0.91867 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49347 | 0.91940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00053 | -0.00008 |
| 2 | best_party | 1 | paired | +0.00053 | -0.00008 |
| 2 | cost_aware | 1 | paired | +0.00053 | -0.00008 |
| 2 | diversity_selection | 1 | paired | +0.00053 | -0.00008 |
| 2 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 2 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 2 | exhaustive_selection | 1 | paired | +0.00053 | -0.00008 |
| 2 | forward_selection | 1 | paired | +0.00053 | -0.00008 |
| 2 | learned_weights | 1 | paired | -0.00562 | -0.00016 |
| 2 | stacking | 1 | paired | +0.02713 | -0.00089 |
| 2 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 2 | top_k | 1 | paired | +0.00053 | -0.00008 |
| 3 | – | 4 | paired | -0.00292 | -0.00020 |
| 5 | – | 7 | paired | -0.00337 | +0.00005 |
| 6 | – | 1 | paired | +0.00053 | -0.00008 |
| 8 | backward_elimination | 7 | paired | -0.00337 | +0.00005 |
| 8 | best_party | 7 | paired | -0.00337 | +0.00005 |
| 8 | cost_aware | 7 | paired | -0.00337 | +0.00005 |
| 8 | diversity_selection | 7 | paired | -0.00337 | +0.00005 |
| 8 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 8 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 8 | exhaustive_selection | 7 | paired | -0.00337 | +0.00005 |
| 8 | forward_selection | 7 | paired | -0.00337 | +0.00005 |
| 8 | learned_weights | 7 | paired | -0.01068 | +0.00007 |
| 8 | stacking | 7 | paired | +0.01967 | -0.00081 |
| 8 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 8 | top_k | 7 | paired | -0.00337 | +0.00005 |
| 9 | backward_elimination | 4 | paired | -0.00292 | -0.00020 |
| 9 | best_party | 4 | paired | -0.00292 | -0.00020 |
| 9 | cost_aware | 4 | paired | -0.00292 | -0.00020 |
| 9 | diversity_selection | 4 | paired | -0.00292 | -0.00020 |
| 9 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 9 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 9 | exhaustive_selection | 4 | paired | -0.00292 | -0.00020 |
| 9 | forward_selection | 4 | paired | -0.00292 | -0.00020 |
| 9 | learned_weights | 4 | paired | -0.00499 | -0.00013 |
| 9 | stacking | 4 | paired | +0.02776 | -0.00093 |
| 9 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 9 | top_k | 4 | paired | -0.00292 | -0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02485 | -0.00088 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00192 | -0.00008 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00710 | -0.00008 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.2512 | 0.3254 | – | – | – |
| 2 | – | – | 6.9282 | – | backward_elimination 0.1856, best_party 0.1641, cost_aware 0.1998, diversity_selection 0.2097, dynamic_selection 0.5541, equal_weights 0.4172, exhaustive_selection 0.1706, forward_selection 0.1783, learned_weights 0.3733, stacking 0.3960, threshold 0.4104, top_k 0.1627 | – | – |
| 3 | – | – | 0.0180 | 0.2374 | – | – | – |
| 4 | – | – | 10.2776 | 0.4076 | – | – | – |
| 5 | – | – | 0.0209 | 0.2382 | – | – | – |
| 6 | – | – | 0.0176 | 0.2508 | – | – | – |
| 7 | – | – | 8.9690 | 0.3347 | – | – | – |
| 8 | – | – | 6.9958 | – | backward_elimination 0.1402, best_party 0.1587, cost_aware 0.1434, diversity_selection 0.1498, dynamic_selection 0.3938, equal_weights 0.4221, exhaustive_selection 0.1422, forward_selection 0.1378, learned_weights 0.3738, stacking 0.3900, threshold 0.5857, top_k 0.1515 | – | – |
| 9 | – | – | 7.0863 | – | backward_elimination 0.1639, best_party 0.1782, cost_aware 0.1632, diversity_selection 0.1759, dynamic_selection 0.4165, equal_weights 0.4107, exhaustive_selection 0.1678, forward_selection 0.1663, learned_weights 0.4008, stacking 0.3941, threshold 0.3888, top_k 0.1768 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
