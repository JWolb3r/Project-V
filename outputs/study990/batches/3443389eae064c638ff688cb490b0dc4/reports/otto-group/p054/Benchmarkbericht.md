# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36529 | 0.36870 |
| 1 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30889 | 0.32927 |
| 1 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36529 | 0.36870 |
| 1 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36529 | 0.36870 |
| 1 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42837 | 0.57595 |
| 1 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32545 | 0.33201 |
| 1 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36529 | 0.36870 |
| 1 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36529 | 0.36870 |
| 1 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32590 | 0.32555 |
| 1 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58272 | 0.69837 |
| 1 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30889 | 0.32927 |
| 1 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36529 | 0.36870 |
| 2 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 3 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38748 | 0.42437 |
| 3 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32980 | 0.43754 |
| 3 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38748 | 0.42437 |
| 3 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38748 | 0.42437 |
| 3 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46586 | 0.63066 |
| 3 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33499 | 0.34817 |
| 3 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38748 | 0.42437 |
| 3 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38748 | 0.42437 |
| 3 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33989 | 0.40530 |
| 3 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57264 | 0.68996 |
| 3 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36257 | 0.41694 |
| 3 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38748 | 0.42437 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25812 | 0.22172 |
| 7 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23934 | 0.23360 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19492 | 0.25218 |
| 9 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35268 | 0.38356 |
| 9 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29239 | 0.41580 |
| 9 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35268 | 0.38356 |
| 9 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35268 | 0.38356 |
| 9 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46527 | 0.61918 |
| 9 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34056 | 0.34672 |
| 9 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35268 | 0.38356 |
| 9 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35268 | 0.38356 |
| 9 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30457 | 0.37856 |
| 9 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58560 | 0.69457 |
| 9 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30449 | 0.36886 |
| 9 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35268 | 0.38356 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.16700 | -0.24434 |
| 1 | best_party | 2 | paired | -0.22340 | -0.28378 |
| 1 | cost_aware | 2 | paired | -0.16700 | -0.24434 |
| 1 | diversity_selection | 2 | paired | -0.16700 | -0.24434 |
| 1 | dynamic_selection | 2 | paired | -0.10392 | -0.03709 |
| 1 | equal_weights | 2 | paired | -0.20685 | -0.28103 |
| 1 | exhaustive_selection | 2 | paired | -0.16700 | -0.24434 |
| 1 | forward_selection | 2 | paired | -0.16700 | -0.24434 |
| 1 | learned_weights | 2 | paired | -0.20639 | -0.28749 |
| 1 | stacking | 2 | paired | +0.05043 | +0.08533 |
| 1 | threshold | 2 | paired | -0.22340 | -0.28378 |
| 1 | top_k | 2 | paired | -0.16700 | -0.24434 |
| 3 | backward_elimination | 4 | paired | -0.14350 | -0.18916 |
| 3 | best_party | 4 | paired | -0.20118 | -0.17599 |
| 3 | cost_aware | 4 | paired | -0.14350 | -0.18916 |
| 3 | diversity_selection | 4 | paired | -0.14350 | -0.18916 |
| 3 | dynamic_selection | 4 | paired | -0.06513 | +0.01713 |
| 3 | equal_weights | 4 | paired | -0.19600 | -0.26535 |
| 3 | exhaustive_selection | 4 | paired | -0.14350 | -0.18916 |
| 3 | forward_selection | 4 | paired | -0.14350 | -0.18916 |
| 3 | learned_weights | 4 | paired | -0.19110 | -0.20823 |
| 3 | stacking | 4 | paired | +0.04165 | +0.07644 |
| 3 | threshold | 4 | paired | -0.16841 | -0.19659 |
| 3 | top_k | 4 | paired | -0.14350 | -0.18916 |
| 6 | – | 5 | paired | -0.28019 | -0.39544 |
| 7 | – | 4 | paired | -0.29164 | -0.37993 |
| 8 | – | 2 | paired | -0.33737 | -0.36086 |
| 9 | backward_elimination | 5 | paired | -0.18564 | -0.23360 |
| 9 | best_party | 5 | paired | -0.24593 | -0.20136 |
| 9 | cost_aware | 5 | paired | -0.18564 | -0.23360 |
| 9 | diversity_selection | 5 | paired | -0.18564 | -0.23360 |
| 9 | dynamic_selection | 5 | paired | -0.07304 | +0.00202 |
| 9 | equal_weights | 5 | paired | -0.19776 | -0.27044 |
| 9 | exhaustive_selection | 5 | paired | -0.18564 | -0.23360 |
| 9 | forward_selection | 5 | paired | -0.18564 | -0.23360 |
| 9 | learned_weights | 5 | paired | -0.23375 | -0.23861 |
| 9 | stacking | 5 | paired | +0.04729 | +0.07741 |
| 9 | threshold | 5 | paired | -0.23382 | -0.24830 |
| 9 | top_k | 5 | paired | -0.18564 | -0.23360 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20854 | -0.24289 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22350 | -0.22037 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30307 | -0.37874 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21041 | -0.24477 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04646 | +0.07972 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08070 | -0.00598 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20020 | -0.27227 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9534 | – | backward_elimination 0.3273, best_party 0.0742, cost_aware 0.2718, diversity_selection 0.2161, dynamic_selection 0.4594, equal_weights 0.3717, exhaustive_selection 0.2179, forward_selection 0.2052, learned_weights 0.4149, stacking 0.3776, threshold 0.0839, top_k 0.3041 | 12161024 | – |
| 2 | – | – | 0.6177 | 0.3475 | – | – | – |
| 3 | – | – | 1.3028 | – | backward_elimination 0.2272, best_party 0.0674, cost_aware 0.3144, diversity_selection 0.2173, dynamic_selection 0.4640, equal_weights 0.4748, exhaustive_selection 0.2216, forward_selection 0.2205, learned_weights 0.5040, stacking 0.3875, threshold 0.1928, top_k 0.2388 | 13971456 | – |
| 4 | – | – | 0.6518 | 0.3082 | – | – | – |
| 5 | – | – | 0.4553 | 0.3615 | – | – | – |
| 6 | – | – | 0.0361 | 0.1574 | – | 2084864 | – |
| 7 | – | – | 0.0338 | 0.2258 | – | 3010560 | – |
| 8 | – | – | 0.0374 | 0.1215 | – | 1622016 | – |
| 9 | – | – | 0.8510 | – | backward_elimination 0.2251, best_party 0.0756, cost_aware 0.2346, diversity_selection 0.2554, dynamic_selection 0.3728, equal_weights 0.4883, exhaustive_selection 0.2910, forward_selection 0.2293, learned_weights 0.3522, stacking 0.3623, threshold 0.1847, top_k 0.2428 | 11436032 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
