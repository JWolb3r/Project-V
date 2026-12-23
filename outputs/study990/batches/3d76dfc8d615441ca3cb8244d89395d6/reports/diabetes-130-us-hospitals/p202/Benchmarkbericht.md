# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37026 | 0.51446 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37081 | 0.50175 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37081 | 0.50175 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37026 | 0.51446 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31898 | 0.54244 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35095 | 0.53727 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37026 | 0.51446 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37026 | 0.51446 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35259 | 0.53278 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30728 | 0.54963 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35095 | 0.53727 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37026 | 0.51446 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35850 | 0.52253 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35973 | 0.50674 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35973 | 0.50674 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35850 | 0.52253 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32228 | 0.54672 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34802 | 0.54010 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35850 | 0.52253 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35850 | 0.52253 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35190 | 0.53768 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31950 | 0.54908 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35334 | 0.53517 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35850 | 0.52253 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35973 | 0.50674 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33785 | 0.51321 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34090 | 0.47406 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31209 | 0.54698 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33947 | 0.54399 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35616 | 0.55035 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33782 | 0.55363 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37311 | 0.52500 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00281 | -0.02044 |
| 1 | best_party | 5 | paired | +0.00336 | -0.03315 |
| 1 | cost_aware | 5 | paired | +0.00336 | -0.03315 |
| 1 | diversity_selection | 5 | paired | +0.00281 | -0.02044 |
| 1 | dynamic_selection | 5 | paired | -0.04846 | +0.00754 |
| 1 | equal_weights | 5 | paired | -0.01650 | +0.00236 |
| 1 | exhaustive_selection | 5 | paired | +0.00281 | -0.02044 |
| 1 | forward_selection | 5 | paired | +0.00281 | -0.02044 |
| 1 | learned_weights | 5 | paired | -0.01485 | -0.00212 |
| 1 | stacking | 5 | paired | -0.06016 | +0.01473 |
| 1 | threshold | 5 | paired | -0.01650 | +0.00236 |
| 1 | top_k | 5 | paired | +0.00281 | -0.02044 |
| 2 | backward_elimination | 7 | paired | -0.01262 | -0.01693 |
| 2 | best_party | 7 | paired | -0.01139 | -0.03272 |
| 2 | cost_aware | 7 | paired | -0.01139 | -0.03272 |
| 2 | diversity_selection | 7 | paired | -0.01262 | -0.01693 |
| 2 | dynamic_selection | 7 | paired | -0.04884 | +0.00726 |
| 2 | equal_weights | 7 | paired | -0.02310 | +0.00064 |
| 2 | exhaustive_selection | 7 | paired | -0.01262 | -0.01693 |
| 2 | forward_selection | 7 | paired | -0.01262 | -0.01693 |
| 2 | learned_weights | 7 | paired | -0.01921 | -0.00178 |
| 2 | stacking | 7 | paired | -0.05162 | +0.00962 |
| 2 | threshold | 7 | paired | -0.01778 | -0.00429 |
| 2 | top_k | 7 | paired | -0.01262 | -0.01693 |
| 4 | – | 7 | paired | -0.01139 | -0.03272 |
| 6 | – | 3 | paired | -0.02999 | -0.02784 |
| 8 | – | 5 | paired | -0.02655 | -0.06084 |
| 9 | backward_elimination | 3 | paired | +0.00527 | -0.01605 |
| 9 | best_party | 3 | paired | +0.00527 | -0.01605 |
| 9 | cost_aware | 3 | paired | +0.00527 | -0.01605 |
| 9 | diversity_selection | 3 | paired | +0.00527 | -0.01605 |
| 9 | dynamic_selection | 3 | paired | -0.05575 | +0.00592 |
| 9 | equal_weights | 3 | paired | -0.02837 | +0.00294 |
| 9 | exhaustive_selection | 3 | paired | +0.00527 | -0.01605 |
| 9 | forward_selection | 3 | paired | +0.00527 | -0.01605 |
| 9 | learned_weights | 3 | paired | -0.01168 | +0.00930 |
| 9 | stacking | 3 | paired | -0.03002 | +0.01258 |
| 9 | threshold | 3 | paired | +0.00527 | -0.01605 |
| 9 | top_k | 3 | paired | +0.00527 | -0.01605 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00967 | -0.00599 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04727 | +0.01231 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01525 | +0.00180 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.01781 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.01781 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02264 | -0.04047 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05102 | +0.00690 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00092 | -0.02731 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.01781 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02265 | +0.00198 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.01781 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00151 | -0.01781 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00092 | -0.02731 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8595 | – | backward_elimination 27.4734, best_party 16.1620, cost_aware 19.9053, diversity_selection 24.4589, dynamic_selection 58.3012, equal_weights 66.8047, exhaustive_selection 36.0558, forward_selection 46.6322, learned_weights 106.3593, stacking 106.5680, threshold 103.8435, top_k 38.7239 | 94744576 | – |
| 2 | – | – | 2.0371 | – | backward_elimination 47.4675, best_party 22.9312, cost_aware 23.8793, diversity_selection 56.8317, dynamic_selection 105.2535, equal_weights 113.4793, exhaustive_selection 57.0576, forward_selection 58.6290, learned_weights 114.8844, stacking 114.6353, threshold 98.3388, top_k 48.5527 | 93421568 | – |
| 3 | – | – | 3.1620 | 51.6405 | – | – | – |
| 4 | – | – | 0.2032 | 18.0707 | – | 12967936 | – |
| 5 | – | – | 3.2496 | 56.2587 | – | – | – |
| 6 | – | – | 0.2138 | 16.8904 | – | 13881344 | – |
| 7 | – | – | 3.2448 | 56.3453 | – | – | – |
| 8 | – | – | 0.0975 | 9.4800 | – | 12910592 | – |
| 9 | – | – | 2.1190 | – | backward_elimination 25.2754, best_party 30.0352, cost_aware 28.8171, diversity_selection 27.8527, dynamic_selection 102.0386, equal_weights 102.8780, exhaustive_selection 27.2534, forward_selection 25.3285, learned_weights 91.7312, stacking 95.7487, threshold 28.3853, top_k 31.8125 | 98598912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
