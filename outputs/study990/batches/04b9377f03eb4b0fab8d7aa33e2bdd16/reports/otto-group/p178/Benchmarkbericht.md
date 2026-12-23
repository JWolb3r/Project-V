# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21007 | 0.49669 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 4 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 5 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25995 | 0.51519 |
| 6 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.14440 | 0.44562 |
| 7 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43750 | 0.67251 |
| 7 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32098 | 0.59527 |
| 7 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43688 | 0.66314 |
| 7 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43750 | 0.67251 |
| 7 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43770 | 0.67211 |
| 7 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41677 | 0.65950 |
| 7 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43750 | 0.67251 |
| 7 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43750 | 0.67251 |
| 7 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33959 | 0.62346 |
| 7 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58346 | 0.71170 |
| 7 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42054 | 0.64221 |
| 7 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43688 | 0.66314 |
| 8 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42369 | 0.63793 |
| 8 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40434 | 0.58735 |
| 8 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42369 | 0.63793 |
| 8 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42369 | 0.63793 |
| 8 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42514 | 0.65853 |
| 8 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41401 | 0.65328 |
| 8 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42369 | 0.63793 |
| 8 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42369 | 0.63793 |
| 8 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42586 | 0.64156 |
| 8 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56821 | 0.70685 |
| 8 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40434 | 0.58735 |
| 8 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42369 | 0.63793 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47974 | 0.67938 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44703 | 0.59009 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47252 | 0.66290 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47974 | 0.67938 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48368 | 0.68891 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45807 | 0.68245 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47974 | 0.67938 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47974 | 0.67938 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48664 | 0.67292 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61214 | 0.73408 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44703 | 0.59009 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47974 | 0.67938 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.16414 | +0.23618 |
| 5 | – | 3 | paired | -0.25868 | -0.19328 |
| 6 | – | 2 | paired | -0.32114 | -0.23715 |
| 7 | backward_elimination | 4 | paired | +0.39157 | +0.41201 |
| 7 | best_party | 4 | paired | +0.27505 | +0.33476 |
| 7 | cost_aware | 4 | paired | +0.39095 | +0.40263 |
| 7 | diversity_selection | 4 | paired | +0.39157 | +0.41201 |
| 7 | dynamic_selection | 4 | paired | +0.39177 | +0.41160 |
| 7 | equal_weights | 4 | paired | +0.37084 | +0.39900 |
| 7 | exhaustive_selection | 4 | paired | +0.39157 | +0.41201 |
| 7 | forward_selection | 4 | paired | +0.39157 | +0.41201 |
| 7 | learned_weights | 4 | paired | +0.29366 | +0.36296 |
| 7 | stacking | 4 | paired | +0.53753 | +0.45120 |
| 7 | threshold | 4 | paired | +0.37462 | +0.38171 |
| 7 | top_k | 4 | paired | +0.39095 | +0.40263 |
| 8 | backward_elimination | 2 | paired | -0.04185 | -0.04484 |
| 8 | best_party | 2 | paired | -0.06120 | -0.09543 |
| 8 | cost_aware | 2 | paired | -0.04185 | -0.04484 |
| 8 | diversity_selection | 2 | paired | -0.04185 | -0.04484 |
| 8 | dynamic_selection | 2 | paired | -0.04041 | -0.02424 |
| 8 | equal_weights | 2 | paired | -0.05153 | -0.02949 |
| 8 | exhaustive_selection | 2 | paired | -0.04185 | -0.04484 |
| 8 | forward_selection | 2 | paired | -0.04185 | -0.04484 |
| 8 | learned_weights | 2 | paired | -0.03969 | -0.04121 |
| 8 | stacking | 2 | paired | +0.10267 | +0.02408 |
| 8 | threshold | 2 | paired | -0.06120 | -0.09543 |
| 8 | top_k | 2 | paired | -0.04185 | -0.04484 |
| 9 | backward_elimination | 3 | paired | -0.03890 | -0.02909 |
| 9 | best_party | 3 | paired | -0.07160 | -0.11837 |
| 9 | cost_aware | 3 | paired | -0.04612 | -0.04557 |
| 9 | diversity_selection | 3 | paired | -0.03890 | -0.02909 |
| 9 | dynamic_selection | 3 | paired | -0.03495 | -0.01955 |
| 9 | equal_weights | 3 | paired | -0.06057 | -0.02602 |
| 9 | exhaustive_selection | 3 | paired | -0.03890 | -0.02909 |
| 9 | forward_selection | 3 | paired | -0.03890 | -0.02909 |
| 9 | learned_weights | 3 | paired | -0.03200 | -0.03555 |
| 9 | stacking | 3 | paired | +0.09350 | +0.02561 |
| 9 | threshold | 3 | paired | -0.07160 | -0.11837 |
| 9 | top_k | 3 | paired | -0.03890 | -0.02909 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.07399 | +0.09540 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13856 | -0.06475 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.08625 | +0.11450 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.24457 | +0.16696 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.04741 | +0.04032 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10340 | +0.10957 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.08060 | +0.05597 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10099 | +0.10407 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10547 | +0.12260 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0309 | 0.0939 | – | 1404928 | – |
| 2 | – | – | 81.5342 | 0.1327 | – | – | – |
| 3 | – | – | 81.4720 | 0.1329 | – | – | – |
| 4 | – | – | 1.9313 | 0.1793 | – | – | – |
| 5 | – | – | 0.0543 | 0.1531 | – | 1187840 | – |
| 6 | – | – | 0.0308 | 0.0765 | – | 1486848 | – |
| 7 | – | – | 333.2135 | – | backward_elimination 0.1687, best_party 0.0363, cost_aware 0.1122, diversity_selection 0.1444, dynamic_selection 0.5192, equal_weights 0.2849, exhaustive_selection 0.3469, forward_selection 0.2264, learned_weights 0.3790, stacking 0.2912, threshold 0.1440, top_k 0.2904 | 10825728 | – |
| 8 | – | – | 347.4629 | – | backward_elimination 0.1713, best_party 0.0586, cost_aware 0.1132, diversity_selection 0.1679, dynamic_selection 0.3098, equal_weights 0.3070, exhaustive_selection 0.1189, forward_selection 0.1243, learned_weights 0.3157, stacking 0.3036, threshold 0.0842, top_k 0.1769 | 13012992 | – |
| 9 | – | – | 360.8996 | – | backward_elimination 0.2763, best_party 0.0604, cost_aware 0.0923, diversity_selection 0.1930, dynamic_selection 0.3083, equal_weights 0.4659, exhaustive_selection 0.1158, forward_selection 0.1336, learned_weights 0.4764, stacking 0.4458, threshold 0.0869, top_k 0.2674 | 10747904 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
