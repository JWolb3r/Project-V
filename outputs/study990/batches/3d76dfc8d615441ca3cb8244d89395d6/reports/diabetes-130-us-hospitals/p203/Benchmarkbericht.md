# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31642 | 0.52376 |
| 2 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35761 | 0.51072 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27967 | 0.54257 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31467 | 0.54267 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32967 | 0.54316 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31541 | 0.54918 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34445 | 0.53450 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34943 | 0.51977 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34388 | 0.51071 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36889 | 0.53180 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36889 | 0.53180 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36889 | 0.53180 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35706 | 0.54195 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29555 | 0.55017 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32066 | 0.55072 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36889 | 0.53180 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36889 | 0.53180 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32148 | 0.55017 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32365 | 0.55392 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35706 | 0.54195 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36889 | 0.53180 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35456 | 0.53137 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36306 | 0.52238 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36306 | 0.52238 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35456 | 0.53137 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33051 | 0.54701 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34924 | 0.53679 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36306 | 0.52238 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36306 | 0.52238 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35274 | 0.53921 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32199 | 0.55412 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35701 | 0.53867 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36306 | 0.52238 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.05469 | -0.01570 |
| 2 | – | 3 | paired | -0.01841 | -0.02129 |
| 5 | backward_elimination | 3 | paired | -0.01841 | -0.02129 |
| 5 | best_party | 3 | paired | -0.01841 | -0.02129 |
| 5 | cost_aware | 3 | paired | -0.01841 | -0.02129 |
| 5 | diversity_selection | 3 | paired | -0.01023 | -0.03034 |
| 5 | dynamic_selection | 3 | paired | -0.08817 | +0.00152 |
| 5 | equal_weights | 3 | paired | -0.05317 | +0.00161 |
| 5 | exhaustive_selection | 3 | paired | -0.01841 | -0.02129 |
| 5 | forward_selection | 3 | paired | -0.01841 | -0.02129 |
| 5 | learned_weights | 3 | paired | -0.03817 | +0.00210 |
| 5 | stacking | 3 | paired | -0.05243 | +0.00812 |
| 5 | threshold | 3 | paired | -0.02340 | -0.00656 |
| 5 | top_k | 3 | paired | -0.01841 | -0.02129 |
| 7 | – | 4 | paired | -0.02357 | -0.02419 |
| 8 | backward_elimination | 4 | paired | +0.00145 | -0.00310 |
| 8 | best_party | 4 | paired | +0.00145 | -0.00310 |
| 8 | cost_aware | 4 | paired | +0.00145 | -0.00310 |
| 8 | diversity_selection | 4 | paired | -0.01038 | +0.00704 |
| 8 | dynamic_selection | 4 | paired | -0.07189 | +0.01527 |
| 8 | equal_weights | 4 | paired | -0.04678 | +0.01581 |
| 8 | exhaustive_selection | 4 | paired | +0.00145 | -0.00310 |
| 8 | forward_selection | 4 | paired | +0.00145 | -0.00310 |
| 8 | learned_weights | 4 | paired | -0.04596 | +0.01527 |
| 8 | stacking | 4 | paired | -0.04379 | +0.01902 |
| 8 | threshold | 4 | paired | -0.01038 | +0.00704 |
| 8 | top_k | 4 | paired | +0.00145 | -0.00310 |
| 9 | backward_elimination | 6 | paired | -0.01655 | -0.00809 |
| 9 | best_party | 6 | paired | -0.00806 | -0.01708 |
| 9 | cost_aware | 6 | paired | -0.00806 | -0.01708 |
| 9 | diversity_selection | 6 | paired | -0.01655 | -0.00809 |
| 9 | dynamic_selection | 6 | paired | -0.04061 | +0.00755 |
| 9 | equal_weights | 6 | paired | -0.02188 | -0.00267 |
| 9 | exhaustive_selection | 6 | paired | -0.00806 | -0.01708 |
| 9 | forward_selection | 6 | paired | -0.00806 | -0.01708 |
| 9 | learned_weights | 6 | paired | -0.01837 | -0.00025 |
| 9 | stacking | 6 | paired | -0.04913 | +0.01466 |
| 9 | threshold | 6 | paired | -0.01410 | -0.00079 |
| 9 | top_k | 6 | paired | -0.00806 | -0.01708 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00834 | -0.01382 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03417 | +0.00571 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01117 | -0.01083 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00834 | -0.01382 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06689 | +0.00811 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01596 | -0.00010 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00834 | -0.01382 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01239 | -0.01046 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00834 | -0.01382 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04845 | +0.01393 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00834 | -0.01382 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03222 | -0.02039 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04061 | +0.00492 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2010 | 14.0703 | – | 29626368 | – |
| 2 | – | – | 0.1713 | 14.6838 | – | 29712384 | – |
| 3 | – | – | 2.5537 | 54.4069 | – | – | – |
| 4 | – | – | 2.8365 | 55.9696 | – | – | – |
| 5 | – | – | 2.1456 | – | backward_elimination 15.0473, best_party 10.9230, cost_aware 11.5293, diversity_selection 30.6984, dynamic_selection 64.2150, equal_weights 71.5331, exhaustive_selection 12.2134, forward_selection 20.9013, learned_weights 114.8096, stacking 115.9207, threshold 33.4474, top_k 21.0552 | 100507648 | – |
| 6 | – | – | 3.2867 | 56.2957 | – | – | – |
| 7 | – | – | 0.1788 | 14.8310 | – | 30314496 | – |
| 8 | – | – | 2.0931 | – | backward_elimination 24.3292, best_party 22.0583, cost_aware 18.8014, diversity_selection 41.4317, dynamic_selection 99.8394, equal_weights 100.7762, exhaustive_selection 23.0579, forward_selection 21.7079, learned_weights 113.9527, stacking 111.1727, threshold 45.1996, top_k 20.1967 | 94793728 | – |
| 9 | – | – | 2.1236 | – | backward_elimination 66.5921, best_party 25.8176, cost_aware 20.4735, diversity_selection 64.0011, dynamic_selection 110.7795, equal_weights 106.3812, exhaustive_selection 19.7197, forward_selection 17.2175, learned_weights 107.3732, stacking 108.3486, threshold 43.1415, top_k 22.1127 | 91598848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
