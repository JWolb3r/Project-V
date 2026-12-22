# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44979 | 0.61740 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66744 | 0.76220 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56841 | 0.64916 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64779 | 0.73053 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66744 | 0.76220 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67206 | 0.75800 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66744 | 0.76220 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66744 | 0.76220 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66744 | 0.76220 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64679 | 0.75428 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.73302 | 0.78644 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64779 | 0.73053 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66744 | 0.76220 |
| 4 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 4 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51769 | 0.61320 |
| 4 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 4 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 4 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65852 | 0.75420 |
| 4 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 4 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 4 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 4 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64492 | 0.75452 |
| 4 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72631 | 0.78596 |
| 4 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62291 | 0.71881 |
| 4 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64816 | 0.75549 |
| 5 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66488 | 0.76123 |
| 5 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57364 | 0.65514 |
| 5 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65233 | 0.74378 |
| 5 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66488 | 0.76123 |
| 5 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67024 | 0.75719 |
| 5 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66488 | 0.76123 |
| 5 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66488 | 0.76123 |
| 5 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66488 | 0.76123 |
| 5 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65213 | 0.74968 |
| 5 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72914 | 0.78458 |
| 5 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65233 | 0.74378 |
| 5 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66488 | 0.76123 |
| 6 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42625 | 0.60294 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 9 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46485 | 0.63365 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.29804 | -0.18285 |
| 3 | backward_elimination | 7 | paired | -0.07902 | -0.03685 |
| 3 | best_party | 7 | paired | -0.17805 | -0.14989 |
| 3 | cost_aware | 7 | paired | -0.09867 | -0.06852 |
| 3 | diversity_selection | 7 | paired | -0.07902 | -0.03685 |
| 3 | dynamic_selection | 7 | paired | -0.07440 | -0.04105 |
| 3 | equal_weights | 7 | paired | -0.07902 | -0.03685 |
| 3 | exhaustive_selection | 7 | paired | -0.07902 | -0.03685 |
| 3 | forward_selection | 7 | paired | -0.07902 | -0.03685 |
| 3 | learned_weights | 7 | paired | -0.09967 | -0.04476 |
| 3 | stacking | 7 | paired | -0.01344 | -0.01261 |
| 3 | threshold | 7 | paired | -0.09867 | -0.06852 |
| 3 | top_k | 7 | paired | -0.07902 | -0.03685 |
| 4 | backward_elimination | 8 | paired | -0.09967 | -0.04476 |
| 4 | best_party | 8 | paired | -0.23014 | -0.18706 |
| 4 | cost_aware | 8 | paired | -0.09967 | -0.04476 |
| 4 | diversity_selection | 8 | paired | -0.09967 | -0.04476 |
| 4 | dynamic_selection | 8 | paired | -0.08930 | -0.04606 |
| 4 | equal_weights | 8 | paired | -0.09967 | -0.04476 |
| 4 | exhaustive_selection | 8 | paired | -0.09967 | -0.04476 |
| 4 | forward_selection | 8 | paired | -0.09967 | -0.04476 |
| 4 | learned_weights | 8 | paired | -0.10290 | -0.04573 |
| 4 | stacking | 8 | paired | -0.02152 | -0.01430 |
| 4 | threshold | 8 | paired | -0.12491 | -0.08145 |
| 4 | top_k | 8 | paired | -0.09967 | -0.04476 |
| 5 | backward_elimination | 1 | paired | -0.08111 | -0.03668 |
| 5 | best_party | 1 | paired | -0.17235 | -0.14278 |
| 5 | cost_aware | 1 | paired | -0.09366 | -0.05414 |
| 5 | diversity_selection | 1 | paired | -0.08111 | -0.03668 |
| 5 | dynamic_selection | 1 | paired | -0.07575 | -0.04072 |
| 5 | equal_weights | 1 | paired | -0.08111 | -0.03668 |
| 5 | exhaustive_selection | 1 | paired | -0.08111 | -0.03668 |
| 5 | forward_selection | 1 | paired | -0.08111 | -0.03668 |
| 5 | learned_weights | 1 | paired | -0.09386 | -0.04824 |
| 5 | stacking | 1 | paired | -0.01685 | -0.01333 |
| 5 | threshold | 1 | paired | -0.09366 | -0.05414 |
| 5 | top_k | 1 | paired | -0.08111 | -0.03668 |
| 6 | – | 1 | paired | -0.31973 | -0.19497 |
| 9 | – | 7 | paired | -0.28161 | -0.16540 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09881 | -0.04625 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01727 | -0.01341 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.29979 | -0.18108 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10574 | -0.06803 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09733 | -0.05581 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07982 | -0.04261 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19351 | -0.15991 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08660 | -0.03943 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7853 | 0.1258 | – | – | – |
| 2 | – | – | 0.0156 | 0.1016 | – | – | – |
| 3 | – | – | 6.6214 | – | backward_elimination 0.3137, best_party 0.1011, cost_aware 0.1990, diversity_selection 0.2924, dynamic_selection 0.2775, equal_weights 0.2749, exhaustive_selection 0.2751, forward_selection 0.2739, learned_weights 0.2753, stacking 0.2755, threshold 0.1861, top_k 0.2757 | – | – |
| 4 | – | – | 6.0199 | – | backward_elimination 0.2768, best_party 0.1014, cost_aware 0.2789, diversity_selection 0.2926, dynamic_selection 0.2844, equal_weights 0.2848, exhaustive_selection 0.3286, forward_selection 0.2952, learned_weights 0.3462, stacking 0.2932, threshold 0.1940, top_k 0.2753 | – | – |
| 5 | – | – | 5.5187 | – | backward_elimination 0.3219, best_party 0.1005, cost_aware 0.1976, diversity_selection 0.2824, dynamic_selection 0.2911, equal_weights 0.2842, exhaustive_selection 0.2856, forward_selection 0.2935, learned_weights 0.2996, stacking 0.2889, threshold 0.2048, top_k 0.2786 | – | – |
| 6 | – | – | 0.0211 | 0.1303 | – | – | – |
| 7 | – | – | 4.9909 | 0.1200 | – | – | – |
| 8 | – | – | 4.9858 | 0.1171 | – | – | – |
| 9 | – | – | 0.0158 | 0.1033 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
