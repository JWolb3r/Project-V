# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42568 | 0.53450 |
| 2 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47861 | 0.63082 |
| 2 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47298 | 0.56408 |
| 2 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54852 | 0.67057 |
| 2 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 2 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48088 | 0.56505 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42291 | 0.49127 |
| 5 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47092 | 0.62613 |
| 5 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46906 | 0.55931 |
| 5 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54384 | 0.67372 |
| 5 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48206 | 0.56949 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42568 | 0.53450 |
| 7 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42580 | 0.51123 |
| 7 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48679 | 0.64544 |
| 7 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46430 | 0.55389 |
| 7 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54074 | 0.67275 |
| 7 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 7 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47699 | 0.56795 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40040 | 0.48723 |
| 9 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42580 | 0.51123 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.05743 | -0.05212 |
| 2 | best_party | 4 | paired | -0.11264 | -0.08266 |
| 2 | cost_aware | 4 | paired | -0.05743 | -0.05212 |
| 2 | diversity_selection | 4 | paired | -0.05743 | -0.05212 |
| 2 | dynamic_selection | 4 | paired | -0.05971 | +0.01366 |
| 2 | equal_weights | 4 | paired | -0.05743 | -0.05212 |
| 2 | exhaustive_selection | 4 | paired | -0.05743 | -0.05212 |
| 2 | forward_selection | 4 | paired | -0.05743 | -0.05212 |
| 2 | learned_weights | 4 | paired | -0.06533 | -0.05309 |
| 2 | stacking | 4 | paired | +0.01021 | +0.05341 |
| 2 | threshold | 4 | paired | -0.05743 | -0.05212 |
| 2 | top_k | 4 | paired | -0.05743 | -0.05212 |
| 5 | backward_elimination | 1 | paired | -0.05023 | -0.04355 |
| 5 | best_party | 1 | paired | -0.10938 | -0.12177 |
| 5 | cost_aware | 1 | paired | -0.05023 | -0.04355 |
| 5 | diversity_selection | 1 | paired | -0.05023 | -0.04355 |
| 5 | dynamic_selection | 1 | paired | -0.06138 | +0.01309 |
| 5 | equal_weights | 1 | paired | -0.05023 | -0.04355 |
| 5 | exhaustive_selection | 1 | paired | -0.05023 | -0.04355 |
| 5 | forward_selection | 1 | paired | -0.05023 | -0.04355 |
| 5 | learned_weights | 1 | paired | -0.06323 | -0.05373 |
| 5 | stacking | 1 | paired | +0.01155 | +0.06068 |
| 5 | threshold | 1 | paired | -0.05023 | -0.04355 |
| 5 | top_k | 1 | paired | -0.05023 | -0.04355 |
| 6 | – | 4 | paired | -0.11264 | -0.08266 |
| 7 | backward_elimination | 3 | paired | -0.05399 | -0.04557 |
| 7 | best_party | 3 | paired | -0.10518 | -0.10229 |
| 7 | cost_aware | 3 | paired | -0.05399 | -0.04557 |
| 7 | diversity_selection | 3 | paired | -0.05399 | -0.04557 |
| 7 | dynamic_selection | 3 | paired | -0.04419 | +0.03192 |
| 7 | equal_weights | 3 | paired | -0.05399 | -0.04557 |
| 7 | exhaustive_selection | 3 | paired | -0.05399 | -0.04557 |
| 7 | forward_selection | 3 | paired | -0.05399 | -0.04557 |
| 7 | learned_weights | 3 | paired | -0.06668 | -0.05963 |
| 7 | stacking | 3 | paired | +0.00975 | +0.05923 |
| 7 | threshold | 3 | paired | -0.05399 | -0.04557 |
| 7 | top_k | 3 | paired | -0.05399 | -0.04557 |
| 8 | – | 1 | paired | -0.13189 | -0.12581 |
| 9 | – | 3 | paired | -0.10518 | -0.10229 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05509 | +0.01955 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10907 | -0.10224 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11657 | -0.10359 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06508 | -0.05548 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01050 | +0.05777 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4427 | 0.4673 | – | – | – |
| 2 | – | – | 0.7384 | – | backward_elimination 0.4723, best_party 0.1506, cost_aware 0.3307, diversity_selection 0.4622, dynamic_selection 0.4192, equal_weights 0.3957, exhaustive_selection 0.3165, forward_selection 0.4300, learned_weights 0.3895, stacking 0.3849, threshold 0.3870, top_k 0.3034 | 10907648 | – |
| 3 | – | – | 0.5295 | 0.3142 | – | – | – |
| 4 | – | – | 0.5340 | 0.3199 | – | – | – |
| 5 | – | – | 0.5250 | – | backward_elimination 0.3328, best_party 0.1305, cost_aware 0.3483, diversity_selection 0.3276, dynamic_selection 0.3249, equal_weights 0.3454, exhaustive_selection 0.4154, forward_selection 0.3166, learned_weights 0.3176, stacking 0.4426, threshold 0.3499, top_k 0.2854 | 11165696 | – |
| 6 | – | – | 0.0416 | 0.1491 | – | 2478080 | – |
| 7 | – | – | 0.5858 | – | backward_elimination 0.3108, best_party 0.1000, cost_aware 0.3296, diversity_selection 0.4396, dynamic_selection 0.3592, equal_weights 0.2874, exhaustive_selection 0.3480, forward_selection 0.3268, learned_weights 0.3542, stacking 0.3907, threshold 0.3817, top_k 0.3642 | 13422592 | – |
| 8 | – | – | 0.0472 | 0.2071 | – | 1273856 | – |
| 9 | – | – | 0.0420 | 0.1747 | – | 3952640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
