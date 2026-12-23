# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20746 | 0.54042 |
| 3 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19450 | 0.53499 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24225 | 0.61038 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28260 | 0.64118 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27710 | 0.64194 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24225 | 0.61038 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28260 | 0.64118 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28260 | 0.64118 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49593 | 0.70173 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28260 | 0.64118 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27308 | 0.65138 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27308 | 0.65138 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27308 | 0.65138 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27011 | 0.61951 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26767 | 0.63162 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24331 | 0.61634 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27308 | 0.65138 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27308 | 0.65138 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27315 | 0.65142 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49922 | 0.70231 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26235 | 0.62330 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27308 | 0.65138 |
| 6 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18790 | 0.52430 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29559 | 0.65990 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28646 | 0.65531 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28646 | 0.65531 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29559 | 0.65990 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27883 | 0.64408 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24511 | 0.61477 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29559 | 0.65990 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29559 | 0.65990 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28646 | 0.65531 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50713 | 0.71101 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28646 | 0.65531 |
| 9 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29559 | 0.65990 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.28966 | -0.17379 |
| 3 | – | 7 | paired | -0.30652 | -0.17716 |
| 4 | backward_elimination | 1 | paired | -0.25487 | -0.10384 |
| 4 | best_party | 1 | paired | -0.22247 | -0.06967 |
| 4 | cost_aware | 1 | paired | -0.22247 | -0.06967 |
| 4 | diversity_selection | 1 | paired | -0.21452 | -0.07304 |
| 4 | dynamic_selection | 1 | paired | -0.22002 | -0.07228 |
| 4 | equal_weights | 1 | paired | -0.25487 | -0.10384 |
| 4 | exhaustive_selection | 1 | paired | -0.21452 | -0.07304 |
| 4 | forward_selection | 1 | paired | -0.21452 | -0.07304 |
| 4 | learned_weights | 1 | paired | -0.22247 | -0.06967 |
| 4 | stacking | 1 | paired | -0.00119 | -0.01249 |
| 4 | threshold | 1 | paired | -0.22247 | -0.06967 |
| 4 | top_k | 1 | paired | -0.21452 | -0.07304 |
| 5 | backward_elimination | 8 | paired | -0.22166 | -0.06354 |
| 5 | best_party | 8 | paired | -0.22166 | -0.06354 |
| 5 | cost_aware | 8 | paired | -0.22166 | -0.06354 |
| 5 | diversity_selection | 8 | paired | -0.22463 | -0.09540 |
| 5 | dynamic_selection | 8 | paired | -0.22707 | -0.08329 |
| 5 | equal_weights | 8 | paired | -0.25143 | -0.09857 |
| 5 | exhaustive_selection | 8 | paired | -0.22166 | -0.06354 |
| 5 | forward_selection | 8 | paired | -0.22166 | -0.06354 |
| 5 | learned_weights | 8 | paired | -0.22159 | -0.06349 |
| 5 | stacking | 8 | paired | +0.00448 | -0.01261 |
| 5 | threshold | 8 | paired | -0.23239 | -0.09162 |
| 5 | top_k | 8 | paired | -0.22166 | -0.06354 |
| 6 | – | 8 | paired | -0.30685 | -0.19061 |
| 9 | backward_elimination | 7 | paired | -0.20543 | -0.05226 |
| 9 | best_party | 7 | paired | -0.21456 | -0.05685 |
| 9 | cost_aware | 7 | paired | -0.21456 | -0.05685 |
| 9 | diversity_selection | 7 | paired | -0.20543 | -0.05226 |
| 9 | dynamic_selection | 7 | paired | -0.22219 | -0.06808 |
| 9 | equal_weights | 7 | paired | -0.25591 | -0.09739 |
| 9 | exhaustive_selection | 7 | paired | -0.20543 | -0.05226 |
| 9 | forward_selection | 7 | paired | -0.20543 | -0.05226 |
| 9 | learned_weights | 7 | paired | -0.21456 | -0.05685 |
| 9 | stacking | 7 | paired | +0.00611 | -0.00115 |
| 9 | threshold | 7 | paired | -0.21456 | -0.05685 |
| 9 | top_k | 7 | paired | -0.20543 | -0.05226 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30101 | -0.18052 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21954 | -0.06334 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21387 | -0.06294 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22309 | -0.07455 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00313 | -0.00875 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21387 | -0.06294 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25407 | -0.09993 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21387 | -0.06294 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21956 | -0.06335 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21486 | -0.07357 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21956 | -0.06335 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22314 | -0.07271 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22732 | -0.07321 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 116.0552 | 0.2224 | – | – | – |
| 2 | – | – | 0.0401 | 0.1746 | – | – | – |
| 3 | – | – | 0.0337 | 0.1897 | – | – | – |
| 4 | – | – | 31.9138 | – | backward_elimination 0.4474, best_party 0.0873, cost_aware 0.0941, diversity_selection 0.1629, dynamic_selection 0.4119, equal_weights 0.4117, exhaustive_selection 0.1748, forward_selection 0.1816, learned_weights 0.4449, stacking 0.4267, threshold 0.0935, top_k 0.1708 | – | – |
| 5 | – | – | 29.0011 | – | backward_elimination 0.0956, best_party 0.1113, cost_aware 0.0924, diversity_selection 0.1703, dynamic_selection 0.4148, equal_weights 0.3897, exhaustive_selection 0.0845, forward_selection 0.0839, learned_weights 0.4397, stacking 0.4344, threshold 0.2373, top_k 0.0839 | – | – |
| 6 | – | – | 0.0280 | 0.1695 | – | – | – |
| 7 | – | – | 129.8303 | 0.1947 | – | – | – |
| 8 | – | – | 125.7046 | 0.2369 | – | – | – |
| 9 | – | – | 29.1847 | – | backward_elimination 0.1696, best_party 0.0837, cost_aware 0.0938, diversity_selection 0.1752, dynamic_selection 0.4336, equal_weights 0.4117, exhaustive_selection 0.1771, forward_selection 0.1834, learned_weights 0.3949, stacking 0.4061, threshold 0.0850, top_k 0.1586 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
