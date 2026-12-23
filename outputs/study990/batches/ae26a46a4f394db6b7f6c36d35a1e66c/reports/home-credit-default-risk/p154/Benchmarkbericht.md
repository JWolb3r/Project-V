# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91930 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48457 | 0.91939 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48575 | 0.91937 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51220 | 0.91591 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48457 | 0.91939 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.91605 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48748 | 0.91878 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.91504 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50985 | 0.91537 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48748 | 0.91878 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51940 | 0.91384 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48719 | 0.91854 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49275 | 0.91778 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51885 | 0.91329 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.00463 | +0.00010 |
| 3 | – | 2 | paired | +0.01080 | -0.00415 |
| 4 | backward_elimination | 5 | paired | +0.00463 | +0.00010 |
| 4 | best_party | 5 | paired | +0.00463 | +0.00010 |
| 4 | cost_aware | 5 | paired | +0.00463 | +0.00010 |
| 4 | diversity_selection | 5 | paired | +0.00463 | +0.00010 |
| 4 | dynamic_selection | 5 | paired | -0.02829 | +0.00335 |
| 4 | equal_weights | 5 | paired | -0.02310 | +0.00343 |
| 4 | exhaustive_selection | 5 | paired | +0.00463 | +0.00010 |
| 4 | forward_selection | 5 | paired | +0.00463 | +0.00010 |
| 4 | learned_weights | 5 | paired | -0.02192 | +0.00341 |
| 4 | stacking | 5 | paired | +0.00454 | -0.00005 |
| 4 | threshold | 5 | paired | -0.02310 | +0.00343 |
| 4 | top_k | 5 | paired | +0.00463 | +0.00010 |
| 7 | backward_elimination | 6 | paired | +0.01335 | -0.00436 |
| 7 | best_party | 6 | paired | +0.01335 | -0.00436 |
| 7 | cost_aware | 6 | paired | +0.01335 | -0.00436 |
| 7 | diversity_selection | 6 | paired | +0.01335 | -0.00436 |
| 7 | dynamic_selection | 6 | paired | -0.02708 | +0.00107 |
| 7 | equal_weights | 6 | paired | -0.01858 | +0.00059 |
| 7 | exhaustive_selection | 6 | paired | +0.01335 | -0.00436 |
| 7 | forward_selection | 6 | paired | +0.01335 | -0.00436 |
| 7 | learned_weights | 6 | paired | +0.00526 | -0.00315 |
| 7 | stacking | 6 | paired | +0.00380 | -0.00283 |
| 7 | threshold | 6 | paired | -0.01858 | +0.00059 |
| 7 | top_k | 6 | paired | +0.01335 | -0.00436 |
| 8 | – | 6 | paired | +0.01335 | -0.00436 |
| 9 | backward_elimination | 2 | paired | +0.01080 | -0.00415 |
| 9 | best_party | 2 | paired | +0.01080 | -0.00415 |
| 9 | cost_aware | 2 | paired | +0.01080 | -0.00415 |
| 9 | diversity_selection | 2 | paired | +0.01080 | -0.00415 |
| 9 | dynamic_selection | 2 | paired | -0.02909 | +0.00182 |
| 9 | equal_weights | 2 | paired | -0.02910 | +0.00179 |
| 9 | exhaustive_selection | 2 | paired | +0.01080 | -0.00415 |
| 9 | forward_selection | 2 | paired | +0.01080 | -0.00415 |
| 9 | learned_weights | 2 | paired | -0.02086 | +0.00111 |
| 9 | stacking | 2 | paired | -0.01530 | +0.00034 |
| 9 | threshold | 2 | paired | -0.02910 | +0.00179 |
| 9 | top_k | 2 | paired | +0.01080 | -0.00415 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02359 | +0.00193 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00232 | -0.00085 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02815 | +0.00208 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02359 | +0.00193 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01251 | +0.00046 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00959 | -0.00280 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2366 | 1.0859 | – | 6709248 | – |
| 2 | – | – | 480.8617 | 1.1873 | – | – | – |
| 3 | – | – | 0.0963 | 1.2433 | – | 7999488 | – |
| 4 | – | – | 832.2585 | – | backward_elimination 1.0837, best_party 0.7649, cost_aware 0.6598, diversity_selection 0.8317, dynamic_selection 1.0621, equal_weights 1.2774, exhaustive_selection 0.6399, forward_selection 0.8948, learned_weights 1.5025, stacking 1.4620, threshold 1.1853, top_k 0.7412 | 34578432 | – |
| 5 | – | – | 549.1317 | 1.8801 | – | – | – |
| 6 | – | – | 558.4459 | 1.3941 | – | – | – |
| 7 | – | – | 755.9323 | – | backward_elimination 0.7705, best_party 0.7340, cost_aware 0.7332, diversity_selection 0.8565, dynamic_selection 1.4680, equal_weights 1.3885, exhaustive_selection 0.5661, forward_selection 0.7584, learned_weights 1.3525, stacking 1.6528, threshold 1.3969, top_k 0.6416 | 14745600 | – |
| 8 | – | – | 0.1183 | 0.9799 | – | 7467008 | – |
| 9 | – | – | 763.3920 | – | backward_elimination 0.8322, best_party 0.7085, cost_aware 0.6988, diversity_selection 0.9188, dynamic_selection 1.3357, equal_weights 1.2219, exhaustive_selection 0.6377, forward_selection 0.8709, learned_weights 1.2718, stacking 1.1259, threshold 1.0192, top_k 0.6603 | 26959872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
