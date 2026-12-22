# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.28044 | 0.55787 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32010 | 0.57001 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33969 | 0.57218 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38232 | 0.58107 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.28315 | 0.55929 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.30104 | 0.56495 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39088 | 0.58456 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34795 | 0.57189 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.28019 | 0.55520 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.30794 | 0.56523 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35228 | 0.57492 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39130 | 0.58514 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35413 | 0.57482 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35574 | 0.57944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01912 | -0.00568 |
| 2 | best_party | 1 | paired | -0.01912 | -0.00568 |
| 2 | cost_aware | 1 | paired | -0.01912 | -0.00568 |
| 2 | diversity_selection | 1 | paired | -0.01912 | -0.00568 |
| 2 | dynamic_selection | 1 | paired | -0.08662 | -0.01969 |
| 2 | equal_weights | 1 | paired | -0.04696 | -0.00755 |
| 2 | exhaustive_selection | 1 | paired | -0.01912 | -0.00568 |
| 2 | forward_selection | 1 | paired | -0.01912 | -0.00568 |
| 2 | learned_weights | 1 | paired | -0.02737 | -0.00538 |
| 2 | stacking | 1 | paired | +0.01526 | +0.00350 |
| 2 | threshold | 1 | paired | -0.01912 | -0.00568 |
| 2 | top_k | 1 | paired | -0.01912 | -0.00568 |
| 3 | backward_elimination | 8 | paired | -0.00716 | -0.00197 |
| 3 | best_party | 8 | paired | -0.00716 | -0.00197 |
| 3 | cost_aware | 8 | paired | -0.00716 | -0.00197 |
| 3 | diversity_selection | 8 | paired | -0.00716 | -0.00197 |
| 3 | dynamic_selection | 8 | paired | -0.07976 | -0.02212 |
| 3 | equal_weights | 8 | paired | -0.06187 | -0.01645 |
| 3 | exhaustive_selection | 8 | paired | -0.00716 | -0.00197 |
| 3 | forward_selection | 8 | paired | -0.00716 | -0.00197 |
| 3 | learned_weights | 8 | paired | -0.00716 | -0.00197 |
| 3 | stacking | 8 | paired | +0.02797 | +0.00315 |
| 3 | threshold | 8 | paired | -0.00716 | -0.00197 |
| 3 | top_k | 8 | paired | -0.00716 | -0.00197 |
| 5 | – | 1 | paired | -0.01912 | -0.00568 |
| 6 | backward_elimination | 4 | paired | -0.01239 | -0.00538 |
| 6 | best_party | 4 | paired | -0.01239 | -0.00538 |
| 6 | cost_aware | 4 | paired | -0.01239 | -0.00538 |
| 6 | diversity_selection | 4 | paired | -0.01239 | -0.00538 |
| 6 | dynamic_selection | 4 | paired | -0.08634 | -0.02500 |
| 6 | equal_weights | 4 | paired | -0.05858 | -0.01497 |
| 6 | exhaustive_selection | 4 | paired | -0.01239 | -0.00538 |
| 6 | forward_selection | 4 | paired | -0.01239 | -0.00538 |
| 6 | learned_weights | 4 | paired | -0.01424 | -0.00528 |
| 6 | stacking | 4 | paired | +0.02478 | +0.00494 |
| 6 | threshold | 4 | paired | -0.01239 | -0.00538 |
| 6 | top_k | 4 | paired | -0.01239 | -0.00538 |
| 7 | – | 4 | paired | -0.01239 | -0.00538 |
| 9 | – | 8 | paired | -0.00716 | -0.00197 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01626 | -0.00421 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08424 | -0.02227 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02267 | +0.00387 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01289 | -0.00434 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05581 | -0.01299 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 27.3141 | 0.3015 | – | – | – |
| 2 | – | – | 16.3814 | – | backward_elimination 0.2149, best_party 0.1807, cost_aware 0.1705, diversity_selection 0.1701, dynamic_selection 0.3608, equal_weights 0.3587, exhaustive_selection 0.1786, forward_selection 0.1751, learned_weights 0.3521, stacking 0.3545, threshold 0.1745, top_k 0.2119 | – | – |
| 3 | – | – | 17.8464 | – | backward_elimination 0.1723, best_party 0.1645, cost_aware 0.1516, diversity_selection 0.1613, dynamic_selection 0.3620, equal_weights 0.3522, exhaustive_selection 0.1489, forward_selection 0.1670, learned_weights 0.3674, stacking 0.3418, threshold 0.1404, top_k 0.1410 | – | – |
| 4 | – | – | 27.5051 | 0.3083 | – | – | – |
| 5 | – | – | 0.0174 | 0.1919 | – | – | – |
| 6 | – | – | 15.9440 | – | backward_elimination 0.1861, best_party 0.1654, cost_aware 0.1682, diversity_selection 0.1668, dynamic_selection 0.3458, equal_weights 0.3742, exhaustive_selection 0.1830, forward_selection 0.2004, learned_weights 0.4039, stacking 0.4071, threshold 0.2025, top_k 0.2025 | – | – |
| 7 | – | – | 0.0136 | 0.1550 | – | – | – |
| 8 | – | – | 25.1371 | 0.2391 | – | – | – |
| 9 | – | – | 0.0189 | 0.2051 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
