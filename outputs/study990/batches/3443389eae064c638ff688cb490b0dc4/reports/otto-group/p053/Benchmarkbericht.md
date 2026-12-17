# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36529 | 0.36870 |
| 2 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30889 | 0.32927 |
| 2 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36529 | 0.36870 |
| 2 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36529 | 0.36870 |
| 2 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42837 | 0.57595 |
| 2 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32545 | 0.33201 |
| 2 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36529 | 0.36870 |
| 2 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36529 | 0.36870 |
| 2 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32590 | 0.32555 |
| 2 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58272 | 0.69837 |
| 2 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30889 | 0.32927 |
| 2 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36529 | 0.36870 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19492 | 0.25218 |
| 6 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35268 | 0.38356 |
| 6 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29239 | 0.41580 |
| 6 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35268 | 0.38356 |
| 6 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35268 | 0.38356 |
| 6 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46527 | 0.61918 |
| 6 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34056 | 0.34672 |
| 6 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35268 | 0.38356 |
| 6 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35268 | 0.38356 |
| 6 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30457 | 0.37856 |
| 6 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58560 | 0.69457 |
| 6 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30449 | 0.36886 |
| 6 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35268 | 0.38356 |
| 7 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38748 | 0.42437 |
| 7 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32980 | 0.43754 |
| 7 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38748 | 0.42437 |
| 7 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38748 | 0.42437 |
| 7 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46586 | 0.63066 |
| 7 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33499 | 0.34817 |
| 7 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38748 | 0.42437 |
| 7 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38748 | 0.42437 |
| 7 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33989 | 0.40530 |
| 7 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57264 | 0.68996 |
| 7 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36257 | 0.41694 |
| 7 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38748 | 0.42437 |
| 8 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23934 | 0.23360 |
| 9 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25812 | 0.22172 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.16700 | -0.24434 |
| 2 | best_party | 1 | paired | -0.22340 | -0.28378 |
| 2 | cost_aware | 1 | paired | -0.16700 | -0.24434 |
| 2 | diversity_selection | 1 | paired | -0.16700 | -0.24434 |
| 2 | dynamic_selection | 1 | paired | -0.10392 | -0.03709 |
| 2 | equal_weights | 1 | paired | -0.20685 | -0.28103 |
| 2 | exhaustive_selection | 1 | paired | -0.16700 | -0.24434 |
| 2 | forward_selection | 1 | paired | -0.16700 | -0.24434 |
| 2 | learned_weights | 1 | paired | -0.20639 | -0.28749 |
| 2 | stacking | 1 | paired | +0.05043 | +0.08533 |
| 2 | threshold | 1 | paired | -0.22340 | -0.28378 |
| 2 | top_k | 1 | paired | -0.16700 | -0.24434 |
| 5 | – | 1 | paired | -0.33737 | -0.36086 |
| 6 | backward_elimination | 4 | paired | -0.18564 | -0.23360 |
| 6 | best_party | 4 | paired | -0.24593 | -0.20136 |
| 6 | cost_aware | 4 | paired | -0.18564 | -0.23360 |
| 6 | diversity_selection | 4 | paired | -0.18564 | -0.23360 |
| 6 | dynamic_selection | 4 | paired | -0.07304 | +0.00202 |
| 6 | equal_weights | 4 | paired | -0.19776 | -0.27044 |
| 6 | exhaustive_selection | 4 | paired | -0.18564 | -0.23360 |
| 6 | forward_selection | 4 | paired | -0.18564 | -0.23360 |
| 6 | learned_weights | 4 | paired | -0.23375 | -0.23861 |
| 6 | stacking | 4 | paired | +0.04729 | +0.07741 |
| 6 | threshold | 4 | paired | -0.23382 | -0.24830 |
| 6 | top_k | 4 | paired | -0.18564 | -0.23360 |
| 7 | backward_elimination | 3 | paired | -0.14350 | -0.18916 |
| 7 | best_party | 3 | paired | -0.20118 | -0.17599 |
| 7 | cost_aware | 3 | paired | -0.14350 | -0.18916 |
| 7 | diversity_selection | 3 | paired | -0.14350 | -0.18916 |
| 7 | dynamic_selection | 3 | paired | -0.06513 | +0.01713 |
| 7 | equal_weights | 3 | paired | -0.19600 | -0.26535 |
| 7 | exhaustive_selection | 3 | paired | -0.14350 | -0.18916 |
| 7 | forward_selection | 3 | paired | -0.14350 | -0.18916 |
| 7 | learned_weights | 3 | paired | -0.19110 | -0.20823 |
| 7 | stacking | 3 | paired | +0.04165 | +0.07644 |
| 7 | threshold | 3 | paired | -0.16841 | -0.19659 |
| 7 | top_k | 3 | paired | -0.14350 | -0.18916 |
| 8 | – | 3 | paired | -0.29164 | -0.37993 |
| 9 | – | 4 | paired | -0.28019 | -0.39544 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21041 | -0.24477 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08070 | -0.00598 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30307 | -0.37874 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22350 | -0.22037 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20854 | -0.24289 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04646 | +0.07972 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16538 | -0.22237 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20020 | -0.27227 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6467 | 0.4045 | – | – | – |
| 2 | – | – | 0.9661 | – | backward_elimination 0.2701, best_party 0.0953, cost_aware 0.2509, diversity_selection 0.1796, dynamic_selection 0.3685, equal_weights 0.3296, exhaustive_selection 0.1960, forward_selection 0.1810, learned_weights 0.3455, stacking 0.4508, threshold 0.0611, top_k 0.2155 | 12058624 | – |
| 3 | – | – | 0.5841 | 0.3603 | – | – | – |
| 4 | – | – | 0.5606 | 0.3411 | – | – | – |
| 5 | – | – | 0.0319 | 0.1356 | – | 2641920 | – |
| 6 | – | – | 0.9021 | – | backward_elimination 0.4752, best_party 0.0900, cost_aware 0.2111, diversity_selection 0.2189, dynamic_selection 0.4012, equal_weights 0.3449, exhaustive_selection 0.1993, forward_selection 0.2084, learned_weights 0.3803, stacking 0.3725, threshold 0.1393, top_k 0.2339 | 11862016 | – |
| 7 | – | – | 0.9531 | – | backward_elimination 0.2423, best_party 0.0615, cost_aware 0.3092, diversity_selection 0.2898, dynamic_selection 0.3881, equal_weights 0.3997, exhaustive_selection 0.2054, forward_selection 0.2414, learned_weights 0.3922, stacking 0.4346, threshold 0.1996, top_k 0.2463 | 13930496 | – |
| 8 | – | – | 0.0570 | 0.1535 | – | 3837952 | – |
| 9 | – | – | 0.0386 | 0.1110 | – | 1318912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
