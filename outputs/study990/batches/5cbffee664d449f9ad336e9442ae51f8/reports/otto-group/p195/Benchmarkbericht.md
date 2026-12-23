# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58530 | 0.67784 |
| 2 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.63594 | 0.72931 |
| 2 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61824 | 0.73877 |
| 2 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65404 | 0.75194 |
| 2 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65514 | 0.75016 |
| 2 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69503 | 0.76463 |
| 2 | otto-group | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.63594 | 0.72931 |
| 2 | otto-group | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65404 | 0.75194 |
| 3 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 3 | otto-group | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59350 | 0.67776 |
| 3 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 3 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 3 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61694 | 0.73497 |
| 3 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 3 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 3 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 3 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65358 | 0.74346 |
| 3 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68655 | 0.75743 |
| 3 | otto-group | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59350 | 0.67776 |
| 3 | otto-group | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65457 | 0.74750 |
| 4 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57683 | 0.67081 |
| 4 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61545 | 0.73885 |
| 4 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65610 | 0.75275 |
| 4 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69315 | 0.76220 |
| 4 | otto-group | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 4 | otto-group | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65675 | 0.75299 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57683 | 0.67081 |
| 7 | otto-group | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51956 | 0.63502 |
| 8 | otto-group | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58530 | 0.67784 |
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
| 3 | backward_elimination | 5 | paired | -0.05356 | -0.02004 |
| 3 | best_party | 5 | paired | -0.11463 | -0.08977 |
| 3 | cost_aware | 5 | paired | -0.05356 | -0.02004 |
| 3 | diversity_selection | 5 | paired | -0.05356 | -0.02004 |
| 3 | dynamic_selection | 5 | paired | -0.09119 | -0.03256 |
| 3 | equal_weights | 5 | paired | -0.05356 | -0.02004 |
| 3 | exhaustive_selection | 5 | paired | -0.05356 | -0.02004 |
| 3 | forward_selection | 5 | paired | -0.05356 | -0.02004 |
| 3 | learned_weights | 5 | paired | -0.05455 | -0.02408 |
| 3 | stacking | 5 | paired | -0.02157 | -0.01010 |
| 3 | threshold | 5 | paired | -0.11463 | -0.08977 |
| 3 | top_k | 5 | paired | -0.05356 | -0.02004 |
| 4 | backward_elimination | 9 | paired | -0.05080 | -0.01454 |
| 4 | best_party | 9 | paired | -0.13072 | -0.09672 |
| 4 | cost_aware | 9 | paired | -0.05080 | -0.01454 |
| 4 | diversity_selection | 9 | paired | -0.05080 | -0.01454 |
| 4 | dynamic_selection | 9 | paired | -0.09210 | -0.02868 |
| 4 | equal_weights | 9 | paired | -0.05080 | -0.01454 |
| 4 | exhaustive_selection | 9 | paired | -0.05080 | -0.01454 |
| 4 | forward_selection | 9 | paired | -0.05080 | -0.01454 |
| 4 | learned_weights | 9 | paired | -0.05145 | -0.01479 |
| 4 | stacking | 9 | paired | -0.01440 | -0.00533 |
| 4 | threshold | 9 | paired | -0.05080 | -0.01454 |
| 4 | top_k | 9 | paired | -0.05080 | -0.01454 |
| 6 | – | 9 | paired | -0.13072 | -0.09672 |
| 7 | – | 5 | paired | -0.18857 | -0.13251 |
| 8 | – | 1 | paired | -0.12155 | -0.08945 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07878 | -0.04743 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09063 | -0.02992 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14694 | -0.10623 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01593 | -0.00603 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05239 | -0.01665 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05842 | -0.02419 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05257 | -0.01867 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12230 | -0.09198 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3995 | 5.7783 | – | – | – |
| 2 | – | – | 0.6057 | – | backward_elimination 9.8966, best_party 3.1764, cost_aware 5.3259, diversity_selection 9.2892, dynamic_selection 7.1586, equal_weights 7.2870, exhaustive_selection 6.0968, forward_selection 8.0329, learned_weights 8.4744, stacking 8.6950, threshold 6.2505, top_k 6.1050 | 11186176 | – |
| 3 | – | – | 0.5622 | – | backward_elimination 9.3204, best_party 3.1507, cost_aware 9.4141, diversity_selection 6.1467, dynamic_selection 9.4427, equal_weights 9.1996, exhaustive_selection 9.2956, forward_selection 7.8328, learned_weights 7.5638, stacking 8.3746, threshold 2.0963, top_k 6.2061 | 10616832 | – |
| 4 | – | – | 0.5582 | – | backward_elimination 6.9583, best_party 2.9740, cost_aware 6.6160, diversity_selection 7.3955, dynamic_selection 7.4398, equal_weights 7.6025, exhaustive_selection 7.0900, forward_selection 5.2469, learned_weights 7.6145, stacking 7.7102, threshold 9.1695, top_k 8.9570 | 12136448 | – |
| 5 | – | – | 0.4622 | 4.0304 | – | – | – |
| 6 | – | – | 0.0527 | 2.1233 | – | 1236992 | – |
| 7 | – | – | 0.0629 | 2.1178 | – | 1216512 | – |
| 8 | – | – | 0.0729 | 2.2027 | – | 1204224 | – |
| 9 | – | – | 0.2785 | 3.4281 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
