# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81809 | 0.83333 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87150 | 0.87719 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87150 | 0.87719 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.00978 | -0.00877 |
| 3 | best_party | 2 | paired | -0.01904 | -0.01754 |
| 3 | cost_aware | 2 | paired | -0.01904 | -0.01754 |
| 3 | diversity_selection | 2 | paired | -0.00042 | +0.00000 |
| 3 | dynamic_selection | 2 | paired | -0.00042 | +0.00000 |
| 3 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 3 | exhaustive_selection | 2 | paired | -0.01904 | -0.01754 |
| 3 | forward_selection | 2 | paired | -0.01904 | -0.01754 |
| 3 | learned_weights | 2 | paired | -0.01904 | -0.01754 |
| 3 | stacking | 2 | paired | +0.00937 | +0.00877 |
| 3 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 3 | top_k | 2 | paired | -0.01904 | -0.01754 |
| 4 | – | 7 | paired | -0.04573 | -0.04386 |
| 5 | – | 2 | paired | -0.04808 | -0.04386 |
| 6 | – | 1 | paired | -0.13349 | -0.12281 |
| 8 | backward_elimination | 7 | paired | -0.01772 | -0.01754 |
| 8 | best_party | 7 | paired | -0.04573 | -0.04386 |
| 8 | cost_aware | 7 | paired | -0.04573 | -0.04386 |
| 8 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 7 | paired | -0.00856 | -0.00877 |
| 8 | forward_selection | 7 | paired | -0.04573 | -0.04386 |
| 8 | learned_weights | 7 | paired | -0.04573 | -0.04386 |
| 8 | stacking | 7 | paired | -0.00856 | -0.00877 |
| 8 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 7 | paired | -0.00856 | -0.00877 |
| 9 | backward_elimination | 1 | paired | -0.01004 | -0.00877 |
| 9 | best_party | 1 | paired | -0.08008 | -0.07895 |
| 9 | cost_aware | 1 | paired | -0.08008 | -0.07895 |
| 9 | diversity_selection | 1 | paired | +0.00055 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | -0.01004 | -0.00877 |
| 9 | equal_weights | 1 | paired | -0.01004 | -0.00877 |
| 9 | exhaustive_selection | 1 | paired | +0.00055 | +0.00000 |
| 9 | forward_selection | 1 | paired | +0.00055 | +0.00000 |
| 9 | learned_weights | 1 | paired | -0.00871 | -0.00877 |
| 9 | stacking | 1 | paired | -0.00812 | -0.00877 |
| 9 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 1 | paired | -0.01004 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00902 | -0.00877 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04829 | -0.04678 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00014 | +0.00000 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07577 | -0.07018 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02141 | -0.02047 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02450 | -0.02339 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00349 | -0.00292 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00349 | -0.00292 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04829 | -0.04678 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00244 | -0.00292 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01251 | -0.01170 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01255 | -0.01170 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0046 | 0.0037 | – | – | – |
| 2 | – | – | 0.0040 | 0.0060 | – | – | – |
| 3 | – | – | 0.0970 | – | backward_elimination 0.0125, best_party 0.0075, cost_aware 0.0071, diversity_selection 0.0196, dynamic_selection 0.0223, equal_weights 0.0220, exhaustive_selection 0.0035, forward_selection 0.0053, learned_weights 0.0236, stacking 0.0132, threshold 0.0106, top_k 0.0033 | 831488 | – |
| 4 | – | – | 0.0112 | 0.0045 | – | 16384 | – |
| 5 | – | – | 0.0118 | 0.0046 | – | 24576 | – |
| 6 | – | – | 0.0107 | 0.0048 | – | 16384 | – |
| 7 | – | – | 0.0035 | 0.0036 | – | – | – |
| 8 | – | – | 0.2685 | – | backward_elimination 0.0081, best_party 0.0034, cost_aware 0.0034, diversity_selection 0.0130, dynamic_selection 0.0170, equal_weights 0.0147, exhaustive_selection 0.0123, forward_selection 0.0049, learned_weights 0.0179, stacking 0.0197, threshold 0.0188, top_k 0.0156 | 323584 | – |
| 9 | – | – | 0.1338 | – | backward_elimination 0.0224, best_party 0.0074, cost_aware 0.0047, diversity_selection 0.0122, dynamic_selection 0.0128, equal_weights 0.0125, exhaustive_selection 0.0178, forward_selection 0.0124, learned_weights 0.0323, stacking 0.0187, threshold 0.0177, top_k 0.0281 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
