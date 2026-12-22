# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50041 | 0.91838 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 4 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 5 | home-credit-default-risk | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91922 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49975 | 0.91887 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50240 | 0.91838 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48039 | 0.91934 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00888 | -0.00008 |
| 2 | backward_elimination | 9 | paired | -0.01090 | -0.00026 |
| 2 | best_party | 9 | paired | -0.01070 | -0.00024 |
| 2 | cost_aware | 9 | paired | -0.01070 | -0.00024 |
| 2 | diversity_selection | 9 | paired | -0.01070 | -0.00024 |
| 2 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 2 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | exhaustive_selection | 9 | paired | -0.01070 | -0.00024 |
| 2 | forward_selection | 9 | paired | -0.01070 | -0.00024 |
| 2 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | stacking | 9 | paired | +0.01014 | -0.00112 |
| 2 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 2 | top_k | 9 | paired | -0.01070 | -0.00024 |
| 5 | – | 4 | paired | -0.00822 | +0.00021 |
| 6 | – | 9 | paired | -0.01109 | -0.00021 |
| 7 | backward_elimination | 4 | paired | -0.00803 | +0.00018 |
| 7 | best_party | 4 | paired | -0.00782 | +0.00023 |
| 7 | cost_aware | 4 | paired | -0.00782 | +0.00023 |
| 7 | diversity_selection | 4 | paired | -0.00782 | +0.00023 |
| 7 | dynamic_selection | 4 | paired | -0.00822 | +0.00023 |
| 7 | equal_weights | 4 | paired | -0.00822 | +0.00023 |
| 7 | exhaustive_selection | 4 | paired | -0.00782 | +0.00023 |
| 7 | forward_selection | 4 | paired | -0.00782 | +0.00023 |
| 7 | learned_weights | 4 | paired | -0.00822 | +0.00023 |
| 7 | stacking | 4 | paired | +0.01256 | -0.00018 |
| 7 | threshold | 4 | paired | -0.00822 | +0.00023 |
| 7 | top_k | 4 | paired | -0.00782 | +0.00023 |
| 8 | backward_elimination | 3 | paired | -0.00888 | -0.00008 |
| 8 | best_party | 3 | paired | -0.00888 | -0.00008 |
| 8 | cost_aware | 3 | paired | -0.00888 | -0.00008 |
| 8 | diversity_selection | 3 | paired | -0.00888 | -0.00008 |
| 8 | dynamic_selection | 3 | paired | -0.01030 | -0.00015 |
| 8 | equal_weights | 3 | paired | -0.01030 | -0.00015 |
| 8 | exhaustive_selection | 3 | paired | -0.00888 | -0.00008 |
| 8 | forward_selection | 3 | paired | -0.00888 | -0.00008 |
| 8 | learned_weights | 3 | paired | -0.01009 | -0.00013 |
| 8 | stacking | 3 | paired | +0.01313 | -0.00104 |
| 8 | threshold | 3 | paired | -0.01030 | -0.00015 |
| 8 | top_k | 3 | paired | -0.00888 | -0.00008 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00003 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00940 | -0.00003 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00003 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00003 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00003 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00003 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00927 | -0.00005 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01195 | -0.00078 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00003 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0273 | 0.2136 | – | – | – |
| 2 | – | – | 16.4848 | – | backward_elimination 0.1111, best_party 0.1039, cost_aware 0.1038, diversity_selection 0.0890, dynamic_selection 0.3090, equal_weights 0.3161, exhaustive_selection 0.1046, forward_selection 0.1037, learned_weights 0.3108, stacking 0.3071, threshold 0.3096, top_k 0.1043 | – | – |
| 3 | – | – | 65.8970 | 0.2725 | – | – | – |
| 4 | – | – | 75.8419 | 0.3408 | – | – | – |
| 5 | – | – | 0.0269 | 0.2155 | – | – | – |
| 6 | – | – | 0.0281 | 0.2015 | – | – | – |
| 7 | – | – | 26.8819 | – | backward_elimination 0.1109, best_party 0.1048, cost_aware 0.1073, diversity_selection 0.1126, dynamic_selection 0.3258, equal_weights 0.3028, exhaustive_selection 0.0960, forward_selection 0.1005, learned_weights 0.3228, stacking 0.3324, threshold 0.3154, top_k 0.0965 | – | – |
| 8 | – | – | 32.5340 | – | backward_elimination 0.1293, best_party 0.1256, cost_aware 0.1266, diversity_selection 0.1239, dynamic_selection 0.3466, equal_weights 0.3233, exhaustive_selection 0.1268, forward_selection 0.1268, learned_weights 0.3178, stacking 0.3035, threshold 0.3083, top_k 0.1297 | – | – |
| 9 | – | – | 77.2807 | 0.3693 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
