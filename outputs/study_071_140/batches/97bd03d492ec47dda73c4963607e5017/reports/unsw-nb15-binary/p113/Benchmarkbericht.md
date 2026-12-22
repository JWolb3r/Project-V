# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88134 | 0.89159 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89037 | 0.90179 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90096 | 0.91445 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87059 | 0.88022 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87519 | 0.88514 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87036 | 0.87997 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40533 | 0.68072 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41953 | 0.67691 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88218 | 0.89232 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87872 | 0.88932 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89051 | 0.90202 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87171 | 0.88141 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87503 | 0.88486 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87167 | 0.88137 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87032 | 0.87988 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87243 | 0.88205 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87243 | 0.88205 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88290 | 0.89308 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87684 | 0.88703 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88565 | 0.89670 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87243 | 0.88205 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87243 | 0.88205 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87261 | 0.88224 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87432 | 0.88403 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87243 | 0.88205 |
| 8 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87243 | 0.88205 |
| 9 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56875 | 0.58032 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00418 | +0.00457 |
| 2 | best_party | 1 | paired | +0.00418 | +0.00457 |
| 2 | cost_aware | 1 | paired | +0.00418 | +0.00457 |
| 2 | diversity_selection | 1 | paired | +0.01516 | +0.01620 |
| 2 | dynamic_selection | 1 | paired | +0.02419 | +0.02640 |
| 2 | equal_weights | 1 | paired | +0.03478 | +0.03906 |
| 2 | exhaustive_selection | 1 | paired | +0.00418 | +0.00457 |
| 2 | forward_selection | 1 | paired | +0.00418 | +0.00457 |
| 2 | learned_weights | 1 | paired | +0.00441 | +0.00483 |
| 2 | stacking | 1 | paired | +0.00901 | +0.00975 |
| 2 | threshold | 1 | paired | +0.00418 | +0.00457 |
| 2 | top_k | 1 | paired | +0.00418 | +0.00457 |
| 4 | – | 6 | paired | -0.46051 | -0.19442 |
| 5 | – | 1 | paired | -0.44665 | -0.19848 |
| 7 | backward_elimination | 6 | paired | +0.00583 | +0.00623 |
| 7 | best_party | 6 | paired | +0.00583 | +0.00623 |
| 7 | cost_aware | 6 | paired | +0.00583 | +0.00623 |
| 7 | diversity_selection | 6 | paired | +0.01634 | +0.01718 |
| 7 | dynamic_selection | 6 | paired | +0.01288 | +0.01418 |
| 7 | equal_weights | 6 | paired | +0.02467 | +0.02688 |
| 7 | exhaustive_selection | 6 | paired | +0.00583 | +0.00623 |
| 7 | forward_selection | 6 | paired | +0.00583 | +0.00623 |
| 7 | learned_weights | 6 | paired | +0.00587 | +0.00627 |
| 7 | stacking | 6 | paired | +0.00919 | +0.00972 |
| 7 | threshold | 6 | paired | +0.00583 | +0.00623 |
| 7 | top_k | 6 | paired | +0.00583 | +0.00623 |
| 8 | backward_elimination | 3 | paired | +0.00431 | +0.00469 |
| 8 | best_party | 3 | paired | +0.00642 | +0.00686 |
| 8 | cost_aware | 3 | paired | +0.00642 | +0.00686 |
| 8 | diversity_selection | 3 | paired | +0.01689 | +0.01789 |
| 8 | dynamic_selection | 3 | paired | +0.01084 | +0.01184 |
| 8 | equal_weights | 3 | paired | +0.01964 | +0.02151 |
| 8 | exhaustive_selection | 3 | paired | +0.00642 | +0.00686 |
| 8 | forward_selection | 3 | paired | +0.00642 | +0.00686 |
| 8 | learned_weights | 3 | paired | +0.00660 | +0.00704 |
| 8 | stacking | 3 | paired | +0.00831 | +0.00883 |
| 8 | threshold | 3 | paired | +0.00642 | +0.00686 |
| 8 | top_k | 3 | paired | +0.00642 | +0.00686 |
| 9 | – | 3 | paired | -0.29726 | -0.29487 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01613 | +0.01709 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00884 | +0.00943 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00548 | +0.00589 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.40147 | -0.22926 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00477 | +0.00516 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02636 | +0.02915 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00548 | +0.00589 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01597 | +0.01747 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00548 | +0.00589 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00548 | +0.00589 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00548 | +0.00589 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00548 | +0.00589 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00563 | +0.00605 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.3278 | 0.4439 | – | – | – |
| 2 | – | – | 3.2892 | – | backward_elimination 0.4100, best_party 0.3373, cost_aware 0.2995, diversity_selection 0.6168, dynamic_selection 1.3243, equal_weights 1.3114, exhaustive_selection 0.2743, forward_selection 0.2665, learned_weights 1.3039, stacking 1.3623, threshold 0.3168, top_k 0.2541 | – | – |
| 3 | – | – | 6.1634 | 0.4540 | – | – | – |
| 4 | – | – | 0.0081 | 0.2822 | – | – | – |
| 5 | – | – | 0.0131 | 0.3437 | – | – | – |
| 6 | – | – | 10.9961 | 0.4158 | – | – | – |
| 7 | – | – | 5.1500 | – | backward_elimination 0.2880, best_party 0.2802, cost_aware 0.2947, diversity_selection 0.5005, dynamic_selection 1.1861, equal_weights 1.2253, exhaustive_selection 0.2939, forward_selection 0.2901, learned_weights 1.0786, stacking 1.0918, threshold 0.2731, top_k 0.2900 | – | – |
| 8 | – | – | 3.0499 | – | backward_elimination 0.6993, best_party 0.2511, cost_aware 0.2638, diversity_selection 0.5162, dynamic_selection 1.1942, equal_weights 1.1200, exhaustive_selection 0.2456, forward_selection 0.2593, learned_weights 1.2135, stacking 1.1800, threshold 0.2727, top_k 0.2718 | – | – |
| 9 | – | – | 0.0133 | 0.3068 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
