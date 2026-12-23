# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 2 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51769 | 0.61320 |
| 2 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 2 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 2 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65852 | 0.75420 |
| 2 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 2 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 2 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 2 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64492 | 0.75452 |
| 2 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72631 | 0.78596 |
| 2 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62291 | 0.71881 |
| 2 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64816 | 0.75549 |
| 3 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44979 | 0.61740 |
| 4 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46485 | 0.63365 |
| 5 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42625 | 0.60294 |
| 6 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66488 | 0.76123 |
| 6 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57364 | 0.65514 |
| 6 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65233 | 0.74378 |
| 6 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66488 | 0.76123 |
| 6 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67024 | 0.75719 |
| 6 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66488 | 0.76123 |
| 6 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66488 | 0.76123 |
| 6 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66488 | 0.76123 |
| 6 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65213 | 0.74968 |
| 6 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72914 | 0.78458 |
| 6 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65233 | 0.74378 |
| 6 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66488 | 0.76123 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66744 | 0.76220 |
| 8 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56841 | 0.64916 |
| 8 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64779 | 0.73053 |
| 8 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66744 | 0.76220 |
| 8 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67206 | 0.75800 |
| 8 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66744 | 0.76220 |
| 8 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66744 | 0.76220 |
| 8 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66744 | 0.76220 |
| 8 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64679 | 0.75428 |
| 8 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73302 | 0.78644 |
| 8 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64779 | 0.73053 |
| 8 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66744 | 0.76220 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.09967 | -0.04476 |
| 2 | best_party | 9 | paired | -0.23014 | -0.18706 |
| 2 | cost_aware | 9 | paired | -0.09967 | -0.04476 |
| 2 | diversity_selection | 9 | paired | -0.09967 | -0.04476 |
| 2 | dynamic_selection | 9 | paired | -0.08930 | -0.04606 |
| 2 | equal_weights | 9 | paired | -0.09967 | -0.04476 |
| 2 | exhaustive_selection | 9 | paired | -0.09967 | -0.04476 |
| 2 | forward_selection | 9 | paired | -0.09967 | -0.04476 |
| 2 | learned_weights | 9 | paired | -0.10290 | -0.04573 |
| 2 | stacking | 9 | paired | -0.02152 | -0.01430 |
| 2 | threshold | 9 | paired | -0.12491 | -0.08145 |
| 2 | top_k | 9 | paired | -0.09967 | -0.04476 |
| 3 | – | 9 | paired | -0.29804 | -0.18285 |
| 4 | – | 7 | paired | -0.28161 | -0.16540 |
| 5 | – | 1 | paired | -0.31973 | -0.19497 |
| 6 | backward_elimination | 1 | paired | -0.08111 | -0.03668 |
| 6 | best_party | 1 | paired | -0.17235 | -0.14278 |
| 6 | cost_aware | 1 | paired | -0.09366 | -0.05414 |
| 6 | diversity_selection | 1 | paired | -0.08111 | -0.03668 |
| 6 | dynamic_selection | 1 | paired | -0.07575 | -0.04072 |
| 6 | equal_weights | 1 | paired | -0.08111 | -0.03668 |
| 6 | exhaustive_selection | 1 | paired | -0.08111 | -0.03668 |
| 6 | forward_selection | 1 | paired | -0.08111 | -0.03668 |
| 6 | learned_weights | 1 | paired | -0.09386 | -0.04824 |
| 6 | stacking | 1 | paired | -0.01685 | -0.01333 |
| 6 | threshold | 1 | paired | -0.09366 | -0.05414 |
| 6 | top_k | 1 | paired | -0.08111 | -0.03668 |
| 8 | backward_elimination | 7 | paired | -0.07902 | -0.03685 |
| 8 | best_party | 7 | paired | -0.17805 | -0.14989 |
| 8 | cost_aware | 7 | paired | -0.09867 | -0.06852 |
| 8 | diversity_selection | 7 | paired | -0.07902 | -0.03685 |
| 8 | dynamic_selection | 7 | paired | -0.07440 | -0.04105 |
| 8 | equal_weights | 7 | paired | -0.07902 | -0.03685 |
| 8 | exhaustive_selection | 7 | paired | -0.07902 | -0.03685 |
| 8 | forward_selection | 7 | paired | -0.07902 | -0.03685 |
| 8 | learned_weights | 7 | paired | -0.09967 | -0.04476 |
| 8 | stacking | 7 | paired | -0.01344 | -0.01261 |
| 8 | threshold | 7 | paired | -0.09867 | -0.06852 |
| 8 | top_k | 7 | paired | -0.07902 | -0.03685 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09733 | -0.05581 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09881 | -0.04625 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19351 | -0.15991 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01727 | -0.01341 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07982 | -0.04261 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29979 | -0.18108 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10574 | -0.06803 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7713 | 0.1277 | – | – | – |
| 2 | – | – | 5.9854 | – | backward_elimination 0.3252, best_party 0.1004, cost_aware 0.2966, diversity_selection 0.2916, dynamic_selection 0.2765, equal_weights 0.2756, exhaustive_selection 0.2733, forward_selection 0.2740, learned_weights 0.2735, stacking 0.2747, threshold 0.1845, top_k 0.2746 | – | – |
| 3 | – | – | 0.0156 | 0.1027 | – | – | – |
| 4 | – | – | 0.0160 | 0.1051 | – | – | – |
| 5 | – | – | 0.0447 | 0.1365 | – | – | – |
| 6 | – | – | 5.4926 | – | backward_elimination 0.2896, best_party 0.0943, cost_aware 0.1992, diversity_selection 0.2812, dynamic_selection 0.2867, equal_weights 0.2772, exhaustive_selection 0.3477, forward_selection 0.3369, learned_weights 0.2991, stacking 0.2865, threshold 0.1838, top_k 0.2860 | – | – |
| 7 | – | – | 4.9803 | 0.1161 | – | – | – |
| 8 | – | – | 6.5953 | – | backward_elimination 0.2999, best_party 0.0965, cost_aware 0.1889, diversity_selection 0.2848, dynamic_selection 0.2857, equal_weights 0.2790, exhaustive_selection 0.2838, forward_selection 0.3038, learned_weights 0.2898, stacking 0.2865, threshold 0.1851, top_k 0.2768 | – | – |
| 9 | – | – | 4.9806 | 0.1152 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
