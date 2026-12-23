# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58530 | 0.67784 |
| 2 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63594 | 0.72931 |
| 2 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61824 | 0.73877 |
| 2 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65514 | 0.75016 |
| 2 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69503 | 0.76463 |
| 2 | otto-group | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63594 | 0.72931 |
| 2 | otto-group | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65404 | 0.75194 |
| 3 | otto-group | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58530 | 0.67784 |
| 4 | otto-group | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51956 | 0.63502 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57683 | 0.67081 |
| 7 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57683 | 0.67081 |
| 7 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61545 | 0.73885 |
| 7 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65610 | 0.75275 |
| 7 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69315 | 0.76220 |
| 7 | otto-group | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 7 | otto-group | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65675 | 0.75299 |
| 8 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 8 | otto-group | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59350 | 0.67776 |
| 8 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 8 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 8 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61694 | 0.73497 |
| 8 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 8 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 8 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 8 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65358 | 0.74346 |
| 8 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68655 | 0.75743 |
| 8 | otto-group | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59350 | 0.67776 |
| 8 | otto-group | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65457 | 0.74750 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.05280 | -0.01535 |
| 2 | best_party | 1 | paired | -0.12155 | -0.08945 |
| 2 | cost_aware | 1 | paired | -0.07091 | -0.03798 |
| 2 | diversity_selection | 1 | paired | -0.05280 | -0.01535 |
| 2 | dynamic_selection | 1 | paired | -0.08861 | -0.02852 |
| 2 | equal_weights | 1 | paired | -0.05280 | -0.01535 |
| 2 | exhaustive_selection | 1 | paired | -0.05280 | -0.01535 |
| 2 | forward_selection | 1 | paired | -0.05280 | -0.01535 |
| 2 | learned_weights | 1 | paired | -0.05171 | -0.01713 |
| 2 | stacking | 1 | paired | -0.01182 | -0.00267 |
| 2 | threshold | 1 | paired | -0.07091 | -0.03798 |
| 2 | top_k | 1 | paired | -0.05280 | -0.01535 |
| 3 | – | 1 | paired | -0.12155 | -0.08945 |
| 4 | – | 5 | paired | -0.18857 | -0.13251 |
| 6 | – | 9 | paired | -0.13072 | -0.09672 |
| 7 | backward_elimination | 9 | paired | -0.05080 | -0.01454 |
| 7 | best_party | 9 | paired | -0.13072 | -0.09672 |
| 7 | cost_aware | 9 | paired | -0.05080 | -0.01454 |
| 7 | diversity_selection | 9 | paired | -0.05080 | -0.01454 |
| 7 | dynamic_selection | 9 | paired | -0.09210 | -0.02868 |
| 7 | equal_weights | 9 | paired | -0.05080 | -0.01454 |
| 7 | exhaustive_selection | 9 | paired | -0.05080 | -0.01454 |
| 7 | forward_selection | 9 | paired | -0.05080 | -0.01454 |
| 7 | learned_weights | 9 | paired | -0.05145 | -0.01479 |
| 7 | stacking | 9 | paired | -0.01440 | -0.00533 |
| 7 | threshold | 9 | paired | -0.05080 | -0.01454 |
| 7 | top_k | 9 | paired | -0.05080 | -0.01454 |
| 8 | backward_elimination | 5 | paired | -0.05356 | -0.02004 |
| 8 | best_party | 5 | paired | -0.11463 | -0.08977 |
| 8 | cost_aware | 5 | paired | -0.05356 | -0.02004 |
| 8 | diversity_selection | 5 | paired | -0.05356 | -0.02004 |
| 8 | dynamic_selection | 5 | paired | -0.09119 | -0.03256 |
| 8 | equal_weights | 5 | paired | -0.05356 | -0.02004 |
| 8 | exhaustive_selection | 5 | paired | -0.05356 | -0.02004 |
| 8 | forward_selection | 5 | paired | -0.05356 | -0.02004 |
| 8 | learned_weights | 5 | paired | -0.05455 | -0.02408 |
| 8 | stacking | 5 | paired | -0.02157 | -0.01010 |
| 8 | threshold | 5 | paired | -0.11463 | -0.08977 |
| 8 | top_k | 5 | paired | -0.05356 | -0.02004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12230 | -0.09198 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05842 | -0.02419 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07878 | -0.04743 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05257 | -0.01867 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14694 | -0.10623 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01593 | -0.00603 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09063 | -0.02992 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2733 | 3.0990 | – | – | – |
| 2 | – | – | 0.5008 | – | backward_elimination 9.0235, best_party 2.5546, cost_aware 6.2860, diversity_selection 8.7284, dynamic_selection 7.1110, equal_weights 7.9429, exhaustive_selection 8.5405, forward_selection 8.7741, learned_weights 8.1481, stacking 6.9761, threshold 6.4213, top_k 9.0055 | 10874880 | – |
| 3 | – | – | 0.0428 | 1.7537 | – | 1183744 | – |
| 4 | – | – | 0.0578 | 2.0376 | – | 1339392 | – |
| 5 | – | – | 0.3502 | 4.6230 | – | – | – |
| 6 | – | – | 0.0490 | 1.6350 | – | 1372160 | – |
| 7 | – | – | 0.4334 | – | backward_elimination 7.9748, best_party 2.4879, cost_aware 6.2358, diversity_selection 7.5105, dynamic_selection 9.3765, equal_weights 7.8814, exhaustive_selection 9.4820, forward_selection 9.4203, learned_weights 9.4268, stacking 9.1287, threshold 6.0557, top_k 6.1490 | 12967936 | – |
| 8 | – | – | 0.5909 | – | backward_elimination 8.6216, best_party 3.1287, cost_aware 9.1235, diversity_selection 9.3985, dynamic_selection 8.1421, equal_weights 6.1890, exhaustive_selection 6.7981, forward_selection 6.8648, learned_weights 7.8037, stacking 6.2519, threshold 2.1092, top_k 7.9197 | 10809344 | – |
| 9 | – | – | 0.2562 | 3.1420 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
