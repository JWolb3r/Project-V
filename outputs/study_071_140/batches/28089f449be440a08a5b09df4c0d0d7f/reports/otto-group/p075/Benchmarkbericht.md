# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 2 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 2 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 2 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55415 | 0.71332 |
| 2 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56369 | 0.72325 |
| 2 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53333 | 0.71275 |
| 2 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 2 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 2 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56150 | 0.70685 |
| 2 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69539 | 0.76422 |
| 2 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 2 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55901 | 0.68762 |
| 3 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51090 | 0.67162 |
| 4 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49651 | 0.67340 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38281 | 0.62274 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53430 | 0.71582 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51090 | 0.67162 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51090 | 0.67162 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53430 | 0.71582 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55636 | 0.72277 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53430 | 0.71582 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53430 | 0.71582 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53430 | 0.71582 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52744 | 0.70184 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.77141 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51090 | 0.67162 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53430 | 0.71582 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |
| 9 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49651 | 0.67340 |
| 9 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52630 | 0.70273 |
| 9 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |
| 9 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55760 | 0.71938 |
| 9 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |
| 9 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |
| 9 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |
| 9 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51655 | 0.69990 |
| 9 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69557 | 0.76568 |
| 9 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |
| 9 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53975 | 0.71558 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.02374 | -0.04606 |
| 2 | best_party | 5 | paired | -0.02374 | -0.04606 |
| 2 | cost_aware | 5 | paired | -0.02374 | -0.04606 |
| 2 | diversity_selection | 5 | paired | -0.02860 | -0.02036 |
| 2 | dynamic_selection | 5 | paired | -0.01906 | -0.01042 |
| 2 | equal_weights | 5 | paired | -0.04942 | -0.02093 |
| 2 | exhaustive_selection | 5 | paired | -0.02374 | -0.04606 |
| 2 | forward_selection | 5 | paired | -0.02374 | -0.04606 |
| 2 | learned_weights | 5 | paired | -0.02125 | -0.02683 |
| 2 | stacking | 5 | paired | +0.11265 | +0.03054 |
| 2 | threshold | 5 | paired | -0.02374 | -0.04606 |
| 2 | top_k | 5 | paired | -0.02374 | -0.04606 |
| 3 | – | 1 | paired | -0.06318 | -0.05882 |
| 4 | – | 8 | paired | -0.08327 | -0.05729 |
| 6 | – | 5 | paired | -0.19994 | -0.11094 |
| 7 | backward_elimination | 1 | paired | -0.03978 | -0.01463 |
| 7 | best_party | 1 | paired | -0.06318 | -0.05882 |
| 7 | cost_aware | 1 | paired | -0.06318 | -0.05882 |
| 7 | diversity_selection | 1 | paired | -0.03978 | -0.01463 |
| 7 | dynamic_selection | 1 | paired | -0.01772 | -0.00768 |
| 7 | equal_weights | 1 | paired | -0.03978 | -0.01463 |
| 7 | exhaustive_selection | 1 | paired | -0.03978 | -0.01463 |
| 7 | forward_selection | 1 | paired | -0.03978 | -0.01463 |
| 7 | learned_weights | 1 | paired | -0.04664 | -0.02860 |
| 7 | stacking | 1 | paired | +0.13299 | +0.04097 |
| 7 | threshold | 1 | paired | -0.06318 | -0.05882 |
| 7 | top_k | 1 | paired | -0.03978 | -0.01463 |
| 9 | backward_elimination | 8 | paired | -0.04004 | -0.01511 |
| 9 | best_party | 8 | paired | -0.08327 | -0.05729 |
| 9 | cost_aware | 8 | paired | -0.05348 | -0.02796 |
| 9 | diversity_selection | 8 | paired | -0.04004 | -0.01511 |
| 9 | dynamic_selection | 8 | paired | -0.02219 | -0.01131 |
| 9 | equal_weights | 8 | paired | -0.04004 | -0.01511 |
| 9 | exhaustive_selection | 8 | paired | -0.04004 | -0.01511 |
| 9 | forward_selection | 8 | paired | -0.04004 | -0.01511 |
| 9 | learned_weights | 8 | paired | -0.06324 | -0.03079 |
| 9 | stacking | 8 | paired | +0.11578 | +0.03499 |
| 9 | threshold | 8 | paired | -0.04004 | -0.01511 |
| 9 | top_k | 8 | paired | -0.04004 | -0.01511 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03452 | -0.02526 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01966 | -0.00980 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04232 | -0.04000 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04680 | -0.04428 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04371 | -0.02874 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03614 | -0.01670 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03452 | -0.02526 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12047 | +0.03550 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03452 | -0.02526 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03452 | -0.02526 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05673 | -0.05406 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11546 | -0.07568 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04308 | -0.01689 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3843 | 0.0980 | – | – | – |
| 2 | – | – | 4.8695 | – | backward_elimination 0.0744, best_party 0.0724, cost_aware 0.0773, diversity_selection 0.1368, dynamic_selection 0.2052, equal_weights 0.2001, exhaustive_selection 0.0718, forward_selection 0.0721, learned_weights 0.2002, stacking 0.2012, threshold 0.0730, top_k 0.0718 | – | – |
| 3 | – | – | 0.0381 | 0.0790 | – | – | – |
| 4 | – | – | 0.0383 | 0.0828 | – | – | – |
| 5 | – | – | 2.4061 | 0.0967 | – | – | – |
| 6 | – | – | 0.0327 | 0.0673 | – | – | – |
| 7 | – | – | 4.7546 | – | backward_elimination 0.2006, best_party 0.0680, cost_aware 0.0675, diversity_selection 0.2003, dynamic_selection 0.2050, equal_weights 0.2000, exhaustive_selection 0.1949, forward_selection 0.1954, learned_weights 0.1947, stacking 0.1966, threshold 0.0663, top_k 0.2005 | – | – |
| 8 | – | – | 2.5521 | 0.0976 | – | – | – |
| 9 | – | – | 4.8371 | – | backward_elimination 0.1975, best_party 0.0815, cost_aware 0.1354, diversity_selection 0.2028, dynamic_selection 0.2154, equal_weights 0.2033, exhaustive_selection 0.1980, forward_selection 0.1963, learned_weights 0.1968, stacking 0.1969, threshold 0.1979, top_k 0.2021 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
