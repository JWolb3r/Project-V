# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44488 | 0.60003 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42247 | 0.57999 |
| 4 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 4 | otto-group | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49901 | 0.56529 |
| 4 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 4 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 4 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60436 | 0.72010 |
| 4 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 4 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 4 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 4 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62569 | 0.73101 |
| 4 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68300 | 0.75703 |
| 4 | otto-group | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60058 | 0.66637 |
| 4 | otto-group | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62564 | 0.72697 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 6 | otto-group | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53836 | 0.60100 |
| 6 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 6 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 6 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61447 | 0.72826 |
| 6 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 6 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 6 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 6 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62977 | 0.73352 |
| 6 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68376 | 0.75614 |
| 6 | otto-group | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62009 | 0.69174 |
| 6 | otto-group | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64185 | 0.73699 |
| 7 | otto-group | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41199 | 0.56868 |
| 8 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63141 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54956 | 0.61538 |
| 8 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61846 | 0.69724 |
| 8 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63141 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61597 | 0.72778 |
| 8 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63141 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63141 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63141 | 0.73093 |
| 8 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63230 | 0.72899 |
| 8 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67465 | 0.75154 |
| 8 | otto-group | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61846 | 0.69724 |
| 8 | otto-group | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63141 | 0.73093 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.26267 | -0.16750 |
| 3 | – | 2 | paired | -0.28437 | -0.18730 |
| 4 | backward_elimination | 2 | paired | -0.08121 | -0.04032 |
| 4 | best_party | 2 | paired | -0.20784 | -0.20200 |
| 4 | cost_aware | 2 | paired | -0.08121 | -0.04032 |
| 4 | diversity_selection | 2 | paired | -0.08121 | -0.04032 |
| 4 | dynamic_selection | 2 | paired | -0.10248 | -0.04719 |
| 4 | equal_weights | 2 | paired | -0.08121 | -0.04032 |
| 4 | exhaustive_selection | 2 | paired | -0.08121 | -0.04032 |
| 4 | forward_selection | 2 | paired | -0.08121 | -0.04032 |
| 4 | learned_weights | 2 | paired | -0.08116 | -0.03628 |
| 4 | stacking | 2 | paired | -0.02385 | -0.01026 |
| 4 | threshold | 2 | paired | -0.10627 | -0.10092 |
| 4 | top_k | 2 | paired | -0.08121 | -0.04032 |
| 6 | backward_elimination | 9 | paired | -0.06570 | -0.03054 |
| 6 | best_party | 9 | paired | -0.16919 | -0.16653 |
| 6 | cost_aware | 9 | paired | -0.06570 | -0.03054 |
| 6 | diversity_selection | 9 | paired | -0.06570 | -0.03054 |
| 6 | dynamic_selection | 9 | paired | -0.09308 | -0.03927 |
| 6 | equal_weights | 9 | paired | -0.06570 | -0.03054 |
| 6 | exhaustive_selection | 9 | paired | -0.06570 | -0.03054 |
| 6 | forward_selection | 9 | paired | -0.06570 | -0.03054 |
| 6 | learned_weights | 9 | paired | -0.07778 | -0.03402 |
| 6 | stacking | 9 | paired | -0.02379 | -0.01139 |
| 6 | threshold | 9 | paired | -0.08746 | -0.07579 |
| 6 | top_k | 9 | paired | -0.06570 | -0.03054 |
| 7 | – | 5 | paired | -0.29614 | -0.19885 |
| 8 | backward_elimination | 5 | paired | -0.07672 | -0.03660 |
| 8 | best_party | 5 | paired | -0.15857 | -0.15215 |
| 8 | cost_aware | 5 | paired | -0.08967 | -0.07030 |
| 8 | diversity_selection | 5 | paired | -0.07672 | -0.03660 |
| 8 | dynamic_selection | 5 | paired | -0.09216 | -0.03975 |
| 8 | equal_weights | 5 | paired | -0.07672 | -0.03660 |
| 8 | exhaustive_selection | 5 | paired | -0.07672 | -0.03660 |
| 8 | forward_selection | 5 | paired | -0.07672 | -0.03660 |
| 8 | learned_weights | 5 | paired | -0.07583 | -0.03854 |
| 8 | stacking | 5 | paired | -0.03348 | -0.01600 |
| 8 | threshold | 5 | paired | -0.08967 | -0.07030 |
| 8 | top_k | 5 | paired | -0.07672 | -0.03660 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.28106 | -0.18455 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17853 | -0.17356 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07886 | -0.04705 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09591 | -0.04207 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07454 | -0.03582 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02704 | -0.01255 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09447 | -0.08234 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07826 | -0.03628 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0445 | 1.6790 | – | 1429504 | – |
| 2 | – | – | 0.2747 | 3.4530 | – | – | – |
| 3 | – | – | 0.0672 | 1.7304 | – | 1249280 | – |
| 4 | – | – | 0.4538 | – | backward_elimination 6.7994, best_party 2.0418, cost_aware 7.0445, diversity_selection 9.3626, dynamic_selection 8.8204, equal_weights 8.0232, exhaustive_selection 9.3765, forward_selection 8.1310, learned_weights 7.5013, stacking 6.2166, threshold 4.7806, top_k 8.2783 | 10891264 | – |
| 5 | – | – | 0.2640 | 3.3931 | – | – | – |
| 6 | – | – | 0.5084 | – | backward_elimination 8.3788, best_party 2.2167, cost_aware 8.3250, diversity_selection 7.7173, dynamic_selection 7.3491, equal_weights 9.0389, exhaustive_selection 8.6156, forward_selection 8.1675, learned_weights 8.5691, stacking 6.1827, threshold 4.3509, top_k 7.7010 | 12611584 | – |
| 7 | – | – | 0.0557 | 2.1266 | – | 1318912 | – |
| 8 | – | – | 0.5489 | – | backward_elimination 8.1439, best_party 1.9809, cost_aware 4.5186, diversity_selection 7.5463, dynamic_selection 7.3488, equal_weights 7.9488, exhaustive_selection 6.4639, forward_selection 7.1027, learned_weights 8.9320, stacking 6.1675, threshold 5.5828, top_k 8.8149 | 10797056 | – |
| 9 | – | – | 0.3107 | 4.6768 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
