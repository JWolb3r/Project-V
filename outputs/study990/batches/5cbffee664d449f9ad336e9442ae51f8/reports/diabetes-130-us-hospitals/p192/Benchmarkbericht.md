# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34977 | 0.51727 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36386 | 0.52963 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36386 | 0.52963 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36386 | 0.52963 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35404 | 0.54224 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33589 | 0.55254 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35301 | 0.55037 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36386 | 0.52963 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36386 | 0.52963 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35976 | 0.54751 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55732 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35301 | 0.55037 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36386 | 0.52963 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.49971 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.49971 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.49971 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35929 | 0.52554 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34184 | 0.54629 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35739 | 0.53748 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.49971 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.49971 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35927 | 0.53626 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31734 | 0.55104 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35739 | 0.53748 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36046 | 0.49971 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34475 | 0.51254 |
| 8 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33605 | 0.50832 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37075 | 0.53107 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37075 | 0.53107 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37075 | 0.53107 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35978 | 0.54173 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33503 | 0.54889 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35331 | 0.54662 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37075 | 0.53107 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37075 | 0.53107 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36139 | 0.54395 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32677 | 0.55466 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35978 | 0.54173 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37075 | 0.53107 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01807 | -0.02378 |
| 4 | backward_elimination | 3 | paired | -0.00358 | -0.00527 |
| 4 | best_party | 3 | paired | -0.00358 | -0.00527 |
| 4 | cost_aware | 3 | paired | -0.00358 | -0.00527 |
| 4 | diversity_selection | 3 | paired | -0.01341 | +0.00734 |
| 4 | dynamic_selection | 3 | paired | -0.03155 | +0.01764 |
| 4 | equal_weights | 3 | paired | -0.01443 | +0.01547 |
| 4 | exhaustive_selection | 3 | paired | -0.00358 | -0.00527 |
| 4 | forward_selection | 3 | paired | -0.00358 | -0.00527 |
| 4 | learned_weights | 3 | paired | -0.00768 | +0.01261 |
| 4 | stacking | 3 | paired | -0.03526 | +0.02241 |
| 4 | threshold | 3 | paired | -0.01443 | +0.01547 |
| 4 | top_k | 3 | paired | -0.00358 | -0.00527 |
| 5 | backward_elimination | 2 | paired | -0.00738 | -0.04135 |
| 5 | best_party | 2 | paired | -0.00738 | -0.04135 |
| 5 | cost_aware | 2 | paired | -0.00738 | -0.04135 |
| 5 | diversity_selection | 2 | paired | -0.00855 | -0.01551 |
| 5 | dynamic_selection | 2 | paired | -0.02600 | +0.00524 |
| 5 | equal_weights | 2 | paired | -0.01046 | -0.00357 |
| 5 | exhaustive_selection | 2 | paired | -0.00738 | -0.04135 |
| 5 | forward_selection | 2 | paired | -0.00738 | -0.04135 |
| 5 | learned_weights | 2 | paired | -0.00858 | -0.00480 |
| 5 | stacking | 2 | paired | -0.05050 | +0.00998 |
| 5 | threshold | 2 | paired | -0.01046 | -0.00357 |
| 5 | top_k | 2 | paired | -0.00738 | -0.04135 |
| 7 | – | 3 | paired | -0.02269 | -0.02237 |
| 8 | – | 6 | paired | -0.03507 | -0.03114 |
| 9 | backward_elimination | 6 | paired | -0.00037 | -0.00839 |
| 9 | best_party | 6 | paired | -0.00037 | -0.00839 |
| 9 | cost_aware | 6 | paired | -0.00037 | -0.00839 |
| 9 | diversity_selection | 6 | paired | -0.01134 | +0.00227 |
| 9 | dynamic_selection | 6 | paired | -0.03609 | +0.00943 |
| 9 | equal_weights | 6 | paired | -0.01781 | +0.00716 |
| 9 | exhaustive_selection | 6 | paired | -0.00037 | -0.00839 |
| 9 | forward_selection | 6 | paired | -0.00037 | -0.00839 |
| 9 | learned_weights | 6 | paired | -0.00973 | +0.00449 |
| 9 | stacking | 6 | paired | -0.04434 | +0.01520 |
| 9 | threshold | 6 | paired | -0.01134 | +0.00227 |
| 9 | top_k | 6 | paired | -0.00037 | -0.00839 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02528 | -0.02576 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01207 | +0.00472 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00866 | +0.00410 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00378 | -0.01834 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01423 | +0.00635 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01110 | -0.00197 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03121 | +0.01077 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00378 | -0.01834 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00378 | -0.01834 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04337 | +0.01587 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00378 | -0.01834 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00378 | -0.01834 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00378 | -0.01834 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4824 | 35.6173 | – | 13549568 | – |
| 2 | – | – | 3.3047 | 56.0710 | – | – | – |
| 3 | – | – | 3.3410 | 60.5156 | – | – | – |
| 4 | – | – | 1.9356 | – | backward_elimination 39.0402, best_party 30.4150, cost_aware 35.0425, diversity_selection 61.5690, dynamic_selection 83.5678, equal_weights 79.2379, exhaustive_selection 29.5414, forward_selection 35.0310, learned_weights 83.2174, stacking 78.3582, threshold 82.3074, top_k 31.2856 | 99627008 | – |
| 5 | – | – | 1.9739 | – | backward_elimination 10.4955, best_party 12.0816, cost_aware 7.6854, diversity_selection 54.2077, dynamic_selection 79.4437, equal_weights 87.3484, exhaustive_selection 10.5056, forward_selection 8.3187, learned_weights 87.7099, stacking 86.2297, threshold 81.0037, top_k 11.1190 | 102232064 | – |
| 6 | – | – | 2.7486 | 54.2004 | – | – | – |
| 7 | – | – | 0.2549 | 21.2472 | – | 15056896 | – |
| 8 | – | – | 0.1089 | 8.0564 | – | 12382208 | – |
| 9 | – | – | 2.0108 | – | backward_elimination 42.0611, best_party 47.1113, cost_aware 36.7118, diversity_selection 53.8997, dynamic_selection 74.8345, equal_weights 81.1806, exhaustive_selection 42.1778, forward_selection 40.8380, learned_weights 72.9063, stacking 82.0861, threshold 50.7797, top_k 48.2063 | 100159488 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
