# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48595 | 0.67631 |
| 1 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33525 | 0.49580 |
| 1 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47950 | 0.65522 |
| 1 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48595 | 0.67631 |
| 1 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50779 | 0.69602 |
| 1 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46374 | 0.67195 |
| 1 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48595 | 0.67631 |
| 1 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48595 | 0.67631 |
| 1 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37197 | 0.60545 |
| 1 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62990 | 0.74499 |
| 1 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43500 | 0.62807 |
| 1 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48595 | 0.67631 |
| 2 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.21251 | 0.42995 |
| 3 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42898 | 0.64326 |
| 3 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28786 | 0.50339 |
| 3 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43144 | 0.61514 |
| 3 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42898 | 0.64326 |
| 3 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47576 | 0.67793 |
| 3 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36171 | 0.62637 |
| 3 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42898 | 0.64326 |
| 3 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42898 | 0.64326 |
| 3 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35824 | 0.58395 |
| 3 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57491 | 0.71170 |
| 3 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28786 | 0.50339 |
| 3 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43144 | 0.61514 |
| 4 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 5 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.17590 | 0.45459 |
| 6 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41113 | 0.63631 |
| 8 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32208 | 0.55187 |
| 8 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40635 | 0.61555 |
| 8 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41113 | 0.63631 |
| 8 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41777 | 0.64892 |
| 8 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34436 | 0.60682 |
| 8 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41113 | 0.63631 |
| 8 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41113 | 0.63631 |
| 8 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34795 | 0.58193 |
| 8 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49165 | 0.68463 |
| 8 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32208 | 0.55187 |
| 8 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41113 | 0.63631 |
| 9 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24498 | 0.46938 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.03268 | -0.03216 |
| 1 | best_party | 6 | paired | -0.18338 | -0.21267 |
| 1 | cost_aware | 6 | paired | -0.03914 | -0.05325 |
| 1 | diversity_selection | 6 | paired | -0.03268 | -0.03216 |
| 1 | dynamic_selection | 6 | paired | -0.01084 | -0.01244 |
| 1 | equal_weights | 6 | paired | -0.05489 | -0.03652 |
| 1 | exhaustive_selection | 6 | paired | -0.03268 | -0.03216 |
| 1 | forward_selection | 6 | paired | -0.03268 | -0.03216 |
| 1 | learned_weights | 6 | paired | -0.14666 | -0.10302 |
| 1 | stacking | 6 | paired | +0.11126 | +0.03652 |
| 1 | threshold | 6 | paired | -0.08364 | -0.08040 |
| 1 | top_k | 6 | paired | -0.03268 | -0.03216 |
| 2 | – | 7 | paired | +0.16658 | +0.16944 |
| 3 | backward_elimination | 7 | paired | +0.38305 | +0.38276 |
| 3 | best_party | 7 | paired | +0.24193 | +0.24289 |
| 3 | cost_aware | 7 | paired | +0.38552 | +0.35464 |
| 3 | diversity_selection | 7 | paired | +0.38305 | +0.38276 |
| 3 | dynamic_selection | 7 | paired | +0.42983 | +0.41742 |
| 3 | equal_weights | 7 | paired | +0.31578 | +0.36587 |
| 3 | exhaustive_selection | 7 | paired | +0.38305 | +0.38276 |
| 3 | forward_selection | 7 | paired | +0.38305 | +0.38276 |
| 3 | learned_weights | 7 | paired | +0.31231 | +0.32345 |
| 3 | stacking | 7 | paired | +0.52898 | +0.45120 |
| 3 | threshold | 7 | paired | +0.24193 | +0.24289 |
| 3 | top_k | 7 | paired | +0.38552 | +0.35464 |
| 5 | – | 6 | paired | -0.34273 | -0.25388 |
| 8 | backward_elimination | 4 | paired | -0.05441 | -0.04646 |
| 8 | best_party | 4 | paired | -0.14346 | -0.13090 |
| 8 | cost_aware | 4 | paired | -0.05919 | -0.06723 |
| 8 | diversity_selection | 4 | paired | -0.05441 | -0.04646 |
| 8 | dynamic_selection | 4 | paired | -0.04777 | -0.03386 |
| 8 | equal_weights | 4 | paired | -0.12118 | -0.07595 |
| 8 | exhaustive_selection | 4 | paired | -0.05441 | -0.04646 |
| 8 | forward_selection | 4 | paired | -0.05441 | -0.04646 |
| 8 | learned_weights | 4 | paired | -0.11760 | -0.10084 |
| 8 | stacking | 4 | paired | +0.02611 | +0.00186 |
| 8 | threshold | 4 | paired | -0.14346 | -0.13090 |
| 8 | top_k | 4 | paired | -0.05441 | -0.04646 |
| 9 | – | 4 | paired | -0.22056 | -0.21340 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12374 | +0.12371 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09865 | +0.10138 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09865 | +0.10138 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00494 | +0.01053 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13224 | -0.09928 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04657 | +0.08446 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02831 | -0.03356 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.22212 | +0.16319 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01602 | +0.03986 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09573 | +0.07805 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09948 | +0.09201 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09865 | +0.10138 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09865 | +0.10138 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 365.9581 | – | backward_elimination 0.4063, best_party 0.1023, cost_aware 0.1930, diversity_selection 0.1327, dynamic_selection 0.2420, equal_weights 0.2232, exhaustive_selection 0.2566, forward_selection 0.3250, learned_weights 0.3151, stacking 0.3029, threshold 0.0862, top_k 0.1713 | 10895360 | – |
| 2 | – | – | 0.0443 | 0.1339 | – | 1458176 | – |
| 3 | – | – | 360.9315 | – | backward_elimination 0.3066, best_party 0.0753, cost_aware 0.2732, diversity_selection 0.4054, dynamic_selection 0.5476, equal_weights 0.5188, exhaustive_selection 0.3560, forward_selection 0.3701, learned_weights 0.3760, stacking 0.3169, threshold 0.0406, top_k 0.1050 | 10964992 | – |
| 4 | – | – | 76.4054 | 0.1617 | – | – | – |
| 5 | – | – | 0.0579 | 0.1316 | – | 1314816 | – |
| 6 | – | – | 78.5869 | 0.1568 | – | – | – |
| 7 | – | – | 1.7247 | 0.1406 | – | – | – |
| 8 | – | – | 213.4063 | – | backward_elimination 0.1838, best_party 0.1046, cost_aware 0.0928, diversity_selection 0.1372, dynamic_selection 0.2847, equal_weights 0.4846, exhaustive_selection 0.4103, forward_selection 0.3178, learned_weights 0.4819, stacking 0.3824, threshold 0.0528, top_k 0.2057 | 11767808 | – |
| 9 | – | – | 0.0309 | 0.1217 | – | 1679360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
