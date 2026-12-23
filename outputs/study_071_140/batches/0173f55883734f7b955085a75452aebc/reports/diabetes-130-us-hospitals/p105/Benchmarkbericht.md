# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28313 | 0.55835 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29632 | 0.56279 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31503 | 0.56840 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38924 | 0.58136 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29632 | 0.56279 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33103 | 0.56806 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28162 | 0.55622 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29129 | 0.55882 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31751 | 0.56582 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38630 | 0.58035 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31134 | 0.56415 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33464 | 0.56596 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28224 | 0.55792 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29373 | 0.56083 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32807 | 0.57011 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38552 | 0.58117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32240 | 0.56685 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34477 | 0.56957 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.03188 | -0.01424 |
| 3 | – | 2 | paired | -0.02229 | -0.00800 |
| 4 | backward_elimination | 9 | paired | -0.03187 | -0.01335 |
| 4 | best_party | 9 | paired | -0.03187 | -0.01335 |
| 4 | cost_aware | 9 | paired | -0.03187 | -0.01335 |
| 4 | diversity_selection | 9 | paired | -0.03187 | -0.01335 |
| 4 | dynamic_selection | 9 | paired | -0.07978 | -0.02306 |
| 4 | equal_weights | 9 | paired | -0.06659 | -0.01862 |
| 4 | exhaustive_selection | 9 | paired | -0.03187 | -0.01335 |
| 4 | forward_selection | 9 | paired | -0.03187 | -0.01335 |
| 4 | learned_weights | 9 | paired | -0.04788 | -0.01301 |
| 4 | stacking | 9 | paired | +0.02634 | -0.00005 |
| 4 | threshold | 9 | paired | -0.06659 | -0.01862 |
| 4 | top_k | 9 | paired | -0.03187 | -0.01335 |
| 5 | – | 9 | paired | -0.03187 | -0.01335 |
| 7 | backward_elimination | 6 | paired | -0.03188 | -0.01424 |
| 7 | best_party | 6 | paired | -0.03188 | -0.01424 |
| 7 | cost_aware | 6 | paired | -0.03188 | -0.01424 |
| 7 | diversity_selection | 6 | paired | -0.03188 | -0.01424 |
| 7 | dynamic_selection | 6 | paired | -0.08490 | -0.02398 |
| 7 | equal_weights | 6 | paired | -0.07523 | -0.02138 |
| 7 | exhaustive_selection | 6 | paired | -0.03188 | -0.01424 |
| 7 | forward_selection | 6 | paired | -0.03188 | -0.01424 |
| 7 | learned_weights | 6 | paired | -0.04901 | -0.01439 |
| 7 | stacking | 6 | paired | +0.01978 | +0.00015 |
| 7 | threshold | 6 | paired | -0.05518 | -0.01605 |
| 7 | top_k | 6 | paired | -0.03188 | -0.01424 |
| 8 | backward_elimination | 2 | paired | -0.02229 | -0.00800 |
| 8 | best_party | 2 | paired | -0.02229 | -0.00800 |
| 8 | cost_aware | 2 | paired | -0.02229 | -0.00800 |
| 8 | diversity_selection | 2 | paired | -0.02229 | -0.00800 |
| 8 | dynamic_selection | 2 | paired | -0.08482 | -0.01964 |
| 8 | equal_weights | 2 | paired | -0.07333 | -0.01673 |
| 8 | exhaustive_selection | 2 | paired | -0.02229 | -0.00800 |
| 8 | forward_selection | 2 | paired | -0.02229 | -0.00800 |
| 8 | learned_weights | 2 | paired | -0.03899 | -0.00745 |
| 8 | stacking | 2 | paired | +0.01846 | +0.00360 |
| 8 | threshold | 2 | paired | -0.04467 | -0.01071 |
| 8 | top_k | 2 | paired | -0.02229 | -0.00800 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08317 | -0.02223 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04529 | -0.01161 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02153 | +0.00123 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07172 | -0.01891 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05548 | -0.01513 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02868 | -0.01186 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0172 | 0.2401 | – | – | – |
| 2 | – | – | 15.3783 | 0.2307 | – | – | – |
| 3 | – | – | 0.0166 | 0.2157 | – | – | – |
| 4 | – | – | 12.3398 | – | backward_elimination 0.1645, best_party 0.1435, cost_aware 0.1452, diversity_selection 0.1451, dynamic_selection 0.4353, equal_weights 0.4337, exhaustive_selection 0.1425, forward_selection 0.1525, learned_weights 0.5124, stacking 0.4736, threshold 0.5081, top_k 0.1679 | – | – |
| 5 | – | – | 0.0138 | 0.1710 | – | – | – |
| 6 | – | – | 15.3027 | 0.2245 | – | – | – |
| 7 | – | – | 11.5804 | – | backward_elimination 0.1654, best_party 0.1650, cost_aware 0.1602, diversity_selection 0.1602, dynamic_selection 0.4947, equal_weights 0.4913, exhaustive_selection 0.1606, forward_selection 0.1619, learned_weights 0.4856, stacking 0.5028, threshold 0.3124, top_k 0.1477 | – | – |
| 8 | – | – | 12.1341 | – | backward_elimination 0.1561, best_party 0.1517, cost_aware 0.1599, diversity_selection 0.1548, dynamic_selection 0.4269, equal_weights 0.4242, exhaustive_selection 0.1562, forward_selection 0.1547, learned_weights 0.4028, stacking 0.4069, threshold 0.2813, top_k 0.1836 | – | – |
| 9 | – | – | 16.5085 | 0.2213 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
