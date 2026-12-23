# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52025 | 0.91901 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48654 | 0.91940 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 6 | home-credit-default-risk | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52007 | 0.91877 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48313 | 0.91919 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48159 | 0.91934 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52092 | 0.91901 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48850 | 0.91943 |
| 9 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00684 | -0.00031 |
| 3 | backward_elimination | 4 | paired | -0.00986 | -0.00020 |
| 3 | best_party | 4 | paired | -0.00986 | -0.00020 |
| 3 | cost_aware | 4 | paired | -0.00986 | -0.00020 |
| 3 | diversity_selection | 4 | paired | -0.00986 | -0.00020 |
| 3 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 3 | equal_weights | 4 | paired | -0.01722 | -0.00031 |
| 3 | exhaustive_selection | 4 | paired | -0.00986 | -0.00020 |
| 3 | forward_selection | 4 | paired | -0.00986 | -0.00020 |
| 3 | learned_weights | 4 | paired | -0.01723 | -0.00033 |
| 3 | stacking | 4 | paired | +0.02385 | -0.00059 |
| 3 | threshold | 4 | paired | -0.01722 | -0.00031 |
| 3 | top_k | 4 | paired | -0.00986 | -0.00020 |
| 5 | – | 9 | paired | -0.01392 | -0.00020 |
| 6 | – | 4 | paired | -0.01683 | -0.00033 |
| 7 | backward_elimination | 9 | paired | -0.01392 | -0.00020 |
| 7 | best_party | 9 | paired | -0.01392 | -0.00020 |
| 7 | cost_aware | 9 | paired | -0.01392 | -0.00020 |
| 7 | diversity_selection | 9 | paired | -0.01392 | -0.00020 |
| 7 | dynamic_selection | 9 | paired | -0.01808 | -0.00011 |
| 7 | equal_weights | 9 | paired | -0.01767 | -0.00010 |
| 7 | exhaustive_selection | 9 | paired | -0.01392 | -0.00020 |
| 7 | forward_selection | 9 | paired | -0.01392 | -0.00020 |
| 7 | learned_weights | 9 | paired | -0.01788 | -0.00011 |
| 7 | stacking | 9 | paired | +0.02302 | -0.00062 |
| 7 | threshold | 9 | paired | -0.01767 | -0.00010 |
| 7 | top_k | 9 | paired | -0.01392 | -0.00020 |
| 8 | backward_elimination | 1 | paired | -0.00684 | -0.00031 |
| 8 | best_party | 1 | paired | -0.00684 | -0.00031 |
| 8 | cost_aware | 1 | paired | -0.00684 | -0.00031 |
| 8 | diversity_selection | 1 | paired | -0.00684 | -0.00031 |
| 8 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 8 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 8 | exhaustive_selection | 1 | paired | -0.00684 | -0.00031 |
| 8 | forward_selection | 1 | paired | -0.00684 | -0.00031 |
| 8 | learned_weights | 1 | paired | -0.01375 | -0.00041 |
| 8 | stacking | 1 | paired | +0.02558 | -0.00073 |
| 8 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 8 | top_k | 1 | paired | -0.00684 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02415 | -0.00064 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01709 | -0.00029 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01253 | -0.00028 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01628 | -0.00028 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01709 | -0.00029 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01020 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.7633 | 0.3380 | – | – | – |
| 2 | – | – | 0.0185 | 0.2832 | – | – | – |
| 3 | – | – | 7.0487 | – | backward_elimination 0.2008, best_party 0.1991, cost_aware 0.1939, diversity_selection 0.2300, dynamic_selection 0.3431, equal_weights 0.3577, exhaustive_selection 0.2192, forward_selection 0.2019, learned_weights 0.3710, stacking 0.3706, threshold 0.3522, top_k 0.2058 | – | – |
| 4 | – | – | 8.9275 | 0.3761 | – | – | – |
| 5 | – | – | 0.0203 | 0.2525 | – | – | – |
| 6 | – | – | 0.0174 | 0.2157 | – | – | – |
| 7 | – | – | 7.4142 | – | backward_elimination 0.1686, best_party 0.1718, cost_aware 0.1599, diversity_selection 0.1654, dynamic_selection 0.3347, equal_weights 0.3403, exhaustive_selection 0.2241, forward_selection 0.1707, learned_weights 0.3973, stacking 0.3522, threshold 0.3263, top_k 0.1603 | – | – |
| 8 | – | – | 7.1831 | – | backward_elimination 0.1853, best_party 0.2044, cost_aware 0.1747, diversity_selection 0.1753, dynamic_selection 0.4789, equal_weights 0.3533, exhaustive_selection 0.2040, forward_selection 0.2037, learned_weights 0.3971, stacking 0.3945, threshold 0.3901, top_k 0.2243 | – | – |
| 9 | – | – | 9.4237 | 0.3422 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
