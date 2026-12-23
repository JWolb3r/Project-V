# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36599 | 0.53160 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36599 | 0.53160 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36599 | 0.53160 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35801 | 0.54904 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33065 | 0.55077 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35801 | 0.54904 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36599 | 0.53160 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36599 | 0.53160 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37176 | 0.54806 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32476 | 0.55633 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35801 | 0.54904 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36599 | 0.53160 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36084 | 0.54923 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33239 | 0.55143 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36084 | 0.54923 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36983 | 0.54482 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32820 | 0.55471 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36084 | 0.54923 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 4 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36401 | 0.53665 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36430 | 0.52796 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36430 | 0.52796 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36430 | 0.52796 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35868 | 0.54652 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33282 | 0.54987 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35868 | 0.54652 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36430 | 0.52796 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36430 | 0.52796 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36901 | 0.54060 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32584 | 0.55274 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35868 | 0.54652 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36430 | 0.52796 |
| 8 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34413 | 0.51424 |
| 9 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35054 | 0.52308 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00145 | -0.00330 |
| 1 | best_party | 5 | paired | -0.00145 | -0.00330 |
| 1 | cost_aware | 5 | paired | -0.00145 | -0.00330 |
| 1 | diversity_selection | 5 | paired | -0.00943 | +0.01414 |
| 1 | dynamic_selection | 5 | paired | -0.03679 | +0.01586 |
| 1 | equal_weights | 5 | paired | -0.00943 | +0.01414 |
| 1 | exhaustive_selection | 5 | paired | -0.00145 | -0.00330 |
| 1 | forward_selection | 5 | paired | -0.00145 | -0.00330 |
| 1 | learned_weights | 5 | paired | +0.00432 | +0.01315 |
| 1 | stacking | 5 | paired | -0.04269 | +0.02143 |
| 1 | threshold | 5 | paired | -0.00943 | +0.01414 |
| 1 | top_k | 5 | paired | -0.00145 | -0.00330 |
| 3 | backward_elimination | 2 | paired | -0.00383 | -0.00440 |
| 3 | best_party | 2 | paired | -0.00383 | -0.00440 |
| 3 | cost_aware | 2 | paired | -0.00383 | -0.00440 |
| 3 | diversity_selection | 2 | paired | -0.00700 | +0.00817 |
| 3 | dynamic_selection | 2 | paired | -0.03545 | +0.01037 |
| 3 | equal_weights | 2 | paired | -0.00700 | +0.00817 |
| 3 | exhaustive_selection | 2 | paired | -0.00383 | -0.00440 |
| 3 | forward_selection | 2 | paired | -0.00383 | -0.00440 |
| 3 | learned_weights | 2 | paired | +0.00199 | +0.00377 |
| 3 | stacking | 2 | paired | -0.03965 | +0.01365 |
| 3 | threshold | 2 | paired | -0.00700 | +0.00817 |
| 3 | top_k | 2 | paired | -0.00383 | -0.00440 |
| 4 | – | 2 | paired | -0.00383 | -0.00440 |
| 7 | backward_elimination | 6 | paired | -0.00682 | -0.01150 |
| 7 | best_party | 6 | paired | -0.00682 | -0.01150 |
| 7 | cost_aware | 6 | paired | -0.00682 | -0.01150 |
| 7 | diversity_selection | 6 | paired | -0.01243 | +0.00706 |
| 7 | dynamic_selection | 6 | paired | -0.03830 | +0.01041 |
| 7 | equal_weights | 6 | paired | -0.01243 | +0.00706 |
| 7 | exhaustive_selection | 6 | paired | -0.00682 | -0.01150 |
| 7 | forward_selection | 6 | paired | -0.00682 | -0.01150 |
| 7 | learned_weights | 6 | paired | -0.00211 | +0.00114 |
| 7 | stacking | 6 | paired | -0.04527 | +0.01328 |
| 7 | threshold | 6 | paired | -0.01243 | +0.00706 |
| 7 | top_k | 6 | paired | -0.00682 | -0.01150 |
| 8 | – | 6 | paired | -0.02698 | -0.02522 |
| 9 | – | 5 | paired | -0.01690 | -0.01182 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04254 | +0.01612 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00403 | -0.00640 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | +0.00979 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00403 | -0.00640 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00140 | +0.00602 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00403 | -0.00640 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00403 | -0.00640 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03685 | +0.01222 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | +0.00979 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00403 | -0.00640 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | +0.00979 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00403 | -0.00640 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01590 | -0.01382 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7030 | – | backward_elimination 45.9804, best_party 39.1935, cost_aware 34.3957, diversity_selection 84.6034, dynamic_selection 77.8898, equal_weights 94.6415, exhaustive_selection 37.5893, forward_selection 37.2429, learned_weights 81.3929, stacking 85.9557, threshold 95.4221, top_k 41.8602 | 97198080 | – |
| 2 | – | – | 2.9849 | 58.4736 | – | – | – |
| 3 | – | – | 1.8318 | – | backward_elimination 46.4401, best_party 52.9285, cost_aware 49.2669, diversity_selection 92.0956, dynamic_selection 94.5596, equal_weights 89.7530, exhaustive_selection 51.7404, forward_selection 52.8278, learned_weights 85.9879, stacking 93.1939, threshold 82.3047, top_k 48.4066 | 98430976 | – |
| 4 | – | – | 0.4681 | 34.9807 | – | 12926976 | – |
| 5 | – | – | 3.1866 | 60.5639 | – | – | – |
| 6 | – | – | 3.3928 | 58.4858 | – | – | – |
| 7 | – | – | 1.8270 | – | backward_elimination 44.9856, best_party 49.5568, cost_aware 45.8220, diversity_selection 80.8166, dynamic_selection 73.2518, equal_weights 71.7108, exhaustive_selection 49.8936, forward_selection 43.4991, learned_weights 83.0517, stacking 79.2729, threshold 82.9918, top_k 42.7990 | 96337920 | – |
| 8 | – | – | 0.3506 | 27.0177 | – | 12992512 | – |
| 9 | – | – | 0.4804 | 34.4997 | – | 13295616 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
