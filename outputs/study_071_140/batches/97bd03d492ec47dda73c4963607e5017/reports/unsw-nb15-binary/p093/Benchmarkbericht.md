# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87336 | 0.88286 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86632 | 0.87549 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87336 | 0.88286 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86611 | 0.87529 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86807 | 0.87729 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86608 | 0.87525 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87388 | 0.88341 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86674 | 0.87593 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87388 | 0.88341 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86675 | 0.87594 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87912 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86673 | 0.87592 |
| 8 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40632 | 0.68096 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87303 | 0.88264 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86602 | 0.87533 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87303 | 0.88264 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86544 | 0.87475 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86794 | 0.87735 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86542 | 0.87473 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.00042 | -0.00041 |
| 4 | – | 3 | paired | +0.00007 | +0.00006 |
| 6 | backward_elimination | 3 | paired | +0.00007 | +0.00006 |
| 6 | best_party | 3 | paired | +0.00007 | +0.00006 |
| 6 | cost_aware | 3 | paired | +0.00007 | +0.00006 |
| 6 | diversity_selection | 3 | paired | +0.00735 | +0.00767 |
| 6 | dynamic_selection | 3 | paired | +0.00031 | +0.00030 |
| 6 | equal_weights | 3 | paired | +0.00735 | +0.00767 |
| 6 | exhaustive_selection | 3 | paired | +0.00007 | +0.00006 |
| 6 | forward_selection | 3 | paired | +0.00007 | +0.00006 |
| 6 | learned_weights | 3 | paired | +0.00010 | +0.00010 |
| 6 | stacking | 3 | paired | +0.00206 | +0.00210 |
| 6 | threshold | 3 | paired | +0.00007 | +0.00006 |
| 6 | top_k | 3 | paired | +0.00007 | +0.00006 |
| 7 | backward_elimination | 1 | paired | +0.00055 | +0.00052 |
| 7 | best_party | 1 | paired | +0.00055 | +0.00052 |
| 7 | cost_aware | 1 | paired | +0.00055 | +0.00052 |
| 7 | diversity_selection | 1 | paired | +0.00770 | +0.00802 |
| 7 | dynamic_selection | 1 | paired | +0.00056 | +0.00054 |
| 7 | equal_weights | 1 | paired | +0.00770 | +0.00802 |
| 7 | exhaustive_selection | 1 | paired | +0.00055 | +0.00052 |
| 7 | forward_selection | 1 | paired | +0.00055 | +0.00052 |
| 7 | learned_weights | 1 | paired | +0.00057 | +0.00055 |
| 7 | stacking | 1 | paired | +0.00361 | +0.00373 |
| 7 | threshold | 1 | paired | +0.00055 | +0.00052 |
| 7 | top_k | 1 | paired | +0.00055 | +0.00052 |
| 8 | – | 1 | paired | -0.45986 | -0.19443 |
| 9 | backward_elimination | 5 | paired | -0.00042 | -0.00041 |
| 9 | best_party | 5 | paired | -0.00042 | -0.00041 |
| 9 | cost_aware | 5 | paired | -0.00042 | -0.00041 |
| 9 | diversity_selection | 5 | paired | +0.00719 | +0.00750 |
| 9 | dynamic_selection | 5 | paired | +0.00018 | +0.00019 |
| 9 | equal_weights | 5 | paired | +0.00719 | +0.00750 |
| 9 | exhaustive_selection | 5 | paired | -0.00042 | -0.00041 |
| 9 | forward_selection | 5 | paired | -0.00042 | -0.00041 |
| 9 | learned_weights | 5 | paired | -0.00040 | -0.00039 |
| 9 | stacking | 5 | paired | +0.00210 | +0.00221 |
| 9 | threshold | 5 | paired | -0.00042 | -0.00041 |
| 9 | top_k | 5 | paired | -0.00042 | -0.00041 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00741 | +0.00773 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00259 | +0.00268 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00009 | +0.00009 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15340 | -0.06493 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00035 | +0.00034 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00007 | +0.00006 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00741 | +0.00773 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.0112 | 0.3760 | – | – | – |
| 2 | – | – | 0.0090 | 0.3305 | – | – | – |
| 3 | – | – | 4.1743 | 0.3251 | – | – | – |
| 4 | – | – | 0.0114 | 0.3484 | – | – | – |
| 5 | – | – | 8.6423 | 0.3882 | – | – | – |
| 6 | – | – | 5.8762 | – | backward_elimination 0.4014, best_party 0.3122, cost_aware 0.2885, diversity_selection 0.5182, dynamic_selection 0.5613, equal_weights 0.5487, exhaustive_selection 0.3043, forward_selection 0.3350, learned_weights 0.5656, stacking 0.5595, threshold 0.2919, top_k 0.3078 | – | – |
| 7 | – | – | 7.0330 | – | backward_elimination 0.4054, best_party 0.2708, cost_aware 0.2737, diversity_selection 0.5271, dynamic_selection 0.5866, equal_weights 0.4884, exhaustive_selection 0.2751, forward_selection 0.2826, learned_weights 0.4913, stacking 0.5468, threshold 0.3067, top_k 0.3913 | – | – |
| 8 | – | – | 0.0096 | 0.3700 | – | – | – |
| 9 | – | – | 10.7763 | – | backward_elimination 0.2894, best_party 0.2653, cost_aware 0.3378, diversity_selection 0.6923, dynamic_selection 0.5335, equal_weights 0.5380, exhaustive_selection 0.2965, forward_selection 0.2766, learned_weights 0.5770, stacking 0.6395, threshold 0.3077, top_k 0.2934 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
