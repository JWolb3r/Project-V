# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24944 | 0.54761 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24033 | 0.54461 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34496 | 0.57289 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38781 | 0.58500 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34921 | 0.57358 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24159 | 0.54218 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23990 | 0.54174 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31041 | 0.56425 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38606 | 0.58152 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32542 | 0.56356 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25342 | 0.54505 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27564 | 0.54686 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25124 | 0.54884 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24156 | 0.54578 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34462 | 0.57278 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38076 | 0.58117 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34898 | 0.57199 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.01370 | -0.00783 |
| 1 | best_party | 6 | paired | -0.01370 | -0.00783 |
| 1 | cost_aware | 6 | paired | -0.01370 | -0.00783 |
| 1 | diversity_selection | 6 | paired | -0.01370 | -0.00783 |
| 1 | dynamic_selection | 6 | paired | -0.11347 | -0.03379 |
| 1 | equal_weights | 6 | paired | -0.12258 | -0.03680 |
| 1 | exhaustive_selection | 6 | paired | -0.01370 | -0.00783 |
| 1 | forward_selection | 6 | paired | -0.01370 | -0.00783 |
| 1 | learned_weights | 6 | paired | -0.01794 | -0.00852 |
| 1 | stacking | 6 | paired | +0.02490 | +0.00360 |
| 1 | threshold | 6 | paired | -0.01370 | -0.00783 |
| 1 | top_k | 6 | paired | -0.01370 | -0.00783 |
| 3 | backward_elimination | 4 | paired | -0.04110 | -0.01664 |
| 3 | best_party | 4 | paired | -0.04110 | -0.01664 |
| 3 | cost_aware | 4 | paired | -0.04110 | -0.01664 |
| 3 | diversity_selection | 4 | paired | -0.04110 | -0.01664 |
| 3 | dynamic_selection | 4 | paired | -0.12494 | -0.03802 |
| 3 | equal_weights | 4 | paired | -0.12663 | -0.03846 |
| 3 | exhaustive_selection | 4 | paired | -0.04110 | -0.01664 |
| 3 | forward_selection | 4 | paired | -0.04110 | -0.01664 |
| 3 | learned_weights | 4 | paired | -0.05611 | -0.01595 |
| 3 | stacking | 4 | paired | +0.01953 | +0.00132 |
| 3 | threshold | 4 | paired | -0.04110 | -0.01664 |
| 3 | top_k | 4 | paired | -0.04110 | -0.01664 |
| 5 | – | 4 | paired | -0.04110 | -0.01664 |
| 7 | – | 6 | paired | -0.10949 | -0.03636 |
| 8 | – | 2 | paired | -0.09142 | -0.03070 |
| 9 | backward_elimination | 2 | paired | -0.01808 | -0.00558 |
| 9 | best_party | 2 | paired | -0.01808 | -0.00558 |
| 9 | cost_aware | 2 | paired | -0.01808 | -0.00558 |
| 9 | diversity_selection | 2 | paired | -0.01808 | -0.00558 |
| 9 | dynamic_selection | 2 | paired | -0.11582 | -0.02873 |
| 9 | equal_weights | 2 | paired | -0.12550 | -0.03179 |
| 9 | exhaustive_selection | 2 | paired | -0.01808 | -0.00558 |
| 9 | forward_selection | 2 | paired | -0.01808 | -0.00558 |
| 9 | learned_weights | 2 | paired | -0.02244 | -0.00479 |
| 9 | stacking | 2 | paired | +0.01370 | +0.00360 |
| 9 | threshold | 2 | paired | -0.01808 | -0.00558 |
| 9 | top_k | 2 | paired | -0.01808 | -0.00558 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08067 | -0.02790 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01938 | +0.00284 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11807 | -0.03351 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03217 | -0.00975 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | -0.01002 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12490 | -0.03568 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.8601 | – | backward_elimination 0.1309, best_party 0.1218, cost_aware 0.1188, diversity_selection 0.1214, dynamic_selection 0.6884, equal_weights 0.6637, exhaustive_selection 0.1305, forward_selection 0.1265, learned_weights 0.7320, stacking 0.7399, threshold 0.1364, top_k 0.1328 | – | – |
| 2 | – | – | 20.1293 | 0.2915 | – | – | – |
| 3 | – | – | 9.6476 | – | backward_elimination 0.1651, best_party 0.1641, cost_aware 0.1611, diversity_selection 0.1602, dynamic_selection 0.7556, equal_weights 0.7978, exhaustive_selection 0.1686, forward_selection 0.1671, learned_weights 0.7708, stacking 0.8175, threshold 0.2031, top_k 0.2171 | – | – |
| 4 | – | – | 19.2411 | 0.2363 | – | – | – |
| 5 | – | – | 0.0141 | 0.1867 | – | – | – |
| 6 | – | – | 25.0704 | 0.3919 | – | – | – |
| 7 | – | – | 0.0130 | 0.1585 | – | – | – |
| 8 | – | – | 0.0130 | 0.1550 | – | – | – |
| 9 | – | – | 10.3465 | – | backward_elimination 0.2055, best_party 0.2006, cost_aware 0.2042, diversity_selection 0.2014, dynamic_selection 0.9628, equal_weights 0.9332, exhaustive_selection 0.2014, forward_selection 0.1810, learned_weights 0.8038, stacking 0.7658, threshold 0.1674, top_k 0.1662 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
