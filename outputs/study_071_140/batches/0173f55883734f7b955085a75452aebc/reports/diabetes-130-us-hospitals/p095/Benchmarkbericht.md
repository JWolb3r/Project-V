# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29782 | 0.56197 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33376 | 0.57164 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33218 | 0.57085 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38397 | 0.58122 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33376 | 0.57164 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34809 | 0.57006 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31139 | 0.55668 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29381 | 0.55828 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32792 | 0.56973 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32766 | 0.56973 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38991 | 0.58064 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32792 | 0.56973 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30485 | 0.56510 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33195 | 0.57284 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35550 | 0.57870 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39093 | 0.58387 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.57909 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34217 | 0.56205 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33642 | 0.56636 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01897 | -0.00750 |
| 1 | best_party | 3 | paired | -0.01897 | -0.00750 |
| 1 | cost_aware | 3 | paired | -0.01897 | -0.00750 |
| 1 | diversity_selection | 3 | paired | -0.01897 | -0.00750 |
| 1 | dynamic_selection | 3 | paired | -0.06924 | -0.01560 |
| 1 | equal_weights | 3 | paired | -0.03330 | -0.00592 |
| 1 | exhaustive_selection | 3 | paired | -0.01897 | -0.00750 |
| 1 | forward_selection | 3 | paired | -0.01897 | -0.00750 |
| 1 | learned_weights | 3 | paired | -0.03488 | -0.00671 |
| 1 | stacking | 3 | paired | +0.01691 | +0.00365 |
| 1 | threshold | 3 | paired | -0.03330 | -0.00592 |
| 1 | top_k | 3 | paired | -0.01897 | -0.00750 |
| 2 | – | 8 | paired | -0.05152 | -0.02473 |
| 4 | backward_elimination | 6 | paired | -0.02435 | -0.01815 |
| 4 | best_party | 6 | paired | -0.02435 | -0.01815 |
| 4 | cost_aware | 6 | paired | -0.02435 | -0.01815 |
| 4 | diversity_selection | 6 | paired | -0.02435 | -0.01815 |
| 4 | dynamic_selection | 6 | paired | -0.07271 | -0.02192 |
| 4 | equal_weights | 6 | paired | -0.03860 | -0.01047 |
| 4 | exhaustive_selection | 6 | paired | -0.02435 | -0.01815 |
| 4 | forward_selection | 6 | paired | -0.02435 | -0.01815 |
| 4 | learned_weights | 6 | paired | -0.03886 | -0.01047 |
| 4 | stacking | 6 | paired | +0.02339 | +0.00044 |
| 4 | threshold | 6 | paired | -0.03860 | -0.01047 |
| 4 | top_k | 6 | paired | -0.02435 | -0.01815 |
| 5 | backward_elimination | 8 | paired | -0.00453 | -0.00232 |
| 5 | best_party | 8 | paired | -0.00453 | -0.00232 |
| 5 | cost_aware | 8 | paired | -0.00453 | -0.00232 |
| 5 | diversity_selection | 8 | paired | -0.00453 | -0.00232 |
| 5 | dynamic_selection | 8 | paired | -0.05805 | -0.01631 |
| 5 | equal_weights | 8 | paired | -0.03096 | -0.00857 |
| 5 | exhaustive_selection | 8 | paired | -0.00453 | -0.00232 |
| 5 | forward_selection | 8 | paired | -0.00453 | -0.00232 |
| 5 | learned_weights | 8 | paired | -0.00741 | -0.00271 |
| 5 | stacking | 8 | paired | +0.02803 | +0.00246 |
| 5 | threshold | 8 | paired | -0.00453 | -0.00232 |
| 5 | top_k | 8 | paired | -0.00453 | -0.00232 |
| 7 | – | 6 | paired | -0.02435 | -0.01815 |
| 9 | – | 3 | paired | -0.03064 | -0.01120 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03429 | -0.00832 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03550 | -0.01803 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06667 | -0.01794 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02548 | -0.00624 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02705 | -0.00663 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00932 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02278 | +0.00219 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.1772 | – | backward_elimination 0.1564, best_party 0.1472, cost_aware 0.1306, diversity_selection 0.1354, dynamic_selection 0.2872, equal_weights 0.2857, exhaustive_selection 0.1391, forward_selection 0.1344, learned_weights 0.2803, stacking 0.2826, threshold 0.2818, top_k 0.1345 | – | – |
| 2 | – | – | 0.0127 | 0.1666 | – | – | – |
| 3 | – | – | 25.0778 | 0.3209 | – | – | – |
| 4 | – | – | 19.9657 | – | backward_elimination 0.1812, best_party 0.1577, cost_aware 0.1835, diversity_selection 0.1860, dynamic_selection 0.3462, equal_weights 0.3057, exhaustive_selection 0.1602, forward_selection 0.1607, learned_weights 0.2984, stacking 0.3083, threshold 0.3249, top_k 0.1701 | – | – |
| 5 | – | – | 14.3240 | – | backward_elimination 0.1684, best_party 0.1531, cost_aware 0.1543, diversity_selection 0.1577, dynamic_selection 0.3181, equal_weights 0.3009, exhaustive_selection 0.1600, forward_selection 0.1542, learned_weights 0.2927, stacking 0.2886, threshold 0.1638, top_k 0.1532 | – | – |
| 6 | – | – | 27.5097 | 0.3103 | – | – | – |
| 7 | – | – | 0.0230 | 0.3379 | – | – | – |
| 8 | – | – | 22.1401 | 0.2235 | – | – | – |
| 9 | – | – | 0.0153 | 0.1960 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
