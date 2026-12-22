# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24901 | 0.54468 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25428 | 0.54702 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30479 | 0.56317 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38519 | 0.58368 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28207 | 0.55686 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25895 | 0.55101 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26045 | 0.55170 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31272 | 0.56628 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38857 | 0.58338 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30679 | 0.56387 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31969 | 0.56303 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24788 | 0.54755 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25609 | 0.55061 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29975 | 0.56310 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37965 | 0.58205 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32007 | 0.56360 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33398 | 0.56683 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28532 | 0.55057 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.04683 | -0.01718 |
| 1 | best_party | 7 | paired | -0.04683 | -0.01718 |
| 1 | cost_aware | 7 | paired | -0.04683 | -0.01718 |
| 1 | diversity_selection | 7 | paired | -0.04683 | -0.01718 |
| 1 | dynamic_selection | 7 | paired | -0.11751 | -0.03553 |
| 1 | equal_weights | 7 | paired | -0.11224 | -0.03318 |
| 1 | exhaustive_selection | 7 | paired | -0.04683 | -0.01718 |
| 1 | forward_selection | 7 | paired | -0.04683 | -0.01718 |
| 1 | learned_weights | 7 | paired | -0.06173 | -0.01703 |
| 1 | stacking | 7 | paired | +0.01867 | +0.00347 |
| 1 | threshold | 7 | paired | -0.08445 | -0.02334 |
| 1 | top_k | 7 | paired | -0.04683 | -0.01718 |
| 2 | backward_elimination | 8 | paired | -0.02892 | -0.01458 |
| 2 | best_party | 8 | paired | -0.02892 | -0.01458 |
| 2 | cost_aware | 8 | paired | -0.02892 | -0.01458 |
| 2 | diversity_selection | 8 | paired | -0.02892 | -0.01458 |
| 2 | dynamic_selection | 8 | paired | -0.10395 | -0.03040 |
| 2 | equal_weights | 8 | paired | -0.10246 | -0.02971 |
| 2 | exhaustive_selection | 8 | paired | -0.02892 | -0.01458 |
| 2 | forward_selection | 8 | paired | -0.02892 | -0.01458 |
| 2 | learned_weights | 8 | paired | -0.05018 | -0.01512 |
| 2 | stacking | 8 | paired | +0.02566 | +0.00197 |
| 2 | threshold | 8 | paired | -0.05612 | -0.01754 |
| 2 | top_k | 8 | paired | -0.02892 | -0.01458 |
| 3 | – | 7 | paired | -0.04683 | -0.01718 |
| 5 | backward_elimination | 4 | paired | -0.04699 | -0.01397 |
| 5 | best_party | 4 | paired | -0.04699 | -0.01397 |
| 5 | cost_aware | 4 | paired | -0.04699 | -0.01397 |
| 5 | diversity_selection | 4 | paired | -0.04699 | -0.01397 |
| 5 | dynamic_selection | 4 | paired | -0.11918 | -0.03001 |
| 5 | equal_weights | 4 | paired | -0.11097 | -0.02695 |
| 5 | exhaustive_selection | 4 | paired | -0.04699 | -0.01397 |
| 5 | forward_selection | 4 | paired | -0.04699 | -0.01397 |
| 5 | learned_weights | 4 | paired | -0.06731 | -0.01446 |
| 5 | stacking | 4 | paired | +0.01259 | +0.00449 |
| 5 | threshold | 4 | paired | -0.04699 | -0.01397 |
| 5 | top_k | 4 | paired | -0.04699 | -0.01397 |
| 6 | – | 8 | paired | -0.02892 | -0.01458 |
| 9 | – | 4 | paired | -0.08174 | -0.02700 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05974 | -0.01554 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05250 | -0.01959 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10856 | -0.02994 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11355 | -0.03198 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01898 | +0.00331 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06252 | -0.01828 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.01524 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.7633 | – | backward_elimination 0.1750, best_party 0.1630, cost_aware 0.1656, diversity_selection 0.1748, dynamic_selection 0.7242, equal_weights 0.7017, exhaustive_selection 0.1637, forward_selection 0.2180, learned_weights 0.7937, stacking 0.7600, threshold 0.4817, top_k 0.1694 | – | – |
| 2 | – | – | 13.5933 | – | backward_elimination 0.1449, best_party 0.1478, cost_aware 0.1500, diversity_selection 0.1452, dynamic_selection 0.7782, equal_weights 0.7855, exhaustive_selection 0.1478, forward_selection 0.1495, learned_weights 0.7603, stacking 0.7834, threshold 0.2996, top_k 0.1469 | – | – |
| 3 | – | – | 0.0163 | 0.2083 | – | – | – |
| 4 | – | – | 27.2198 | 0.4006 | – | – | – |
| 5 | – | – | 13.4596 | – | backward_elimination 0.1473, best_party 0.1415, cost_aware 0.1415, diversity_selection 0.1482, dynamic_selection 0.7871, equal_weights 0.7880, exhaustive_selection 0.1445, forward_selection 0.1473, learned_weights 0.7874, stacking 0.7569, threshold 0.1527, top_k 0.1502 | – | – |
| 6 | – | – | 0.0147 | 0.1785 | – | – | – |
| 7 | – | – | 24.6464 | 0.3667 | – | – | – |
| 8 | – | – | 26.2817 | 0.3969 | – | – | – |
| 9 | – | – | 0.0168 | 0.2023 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
