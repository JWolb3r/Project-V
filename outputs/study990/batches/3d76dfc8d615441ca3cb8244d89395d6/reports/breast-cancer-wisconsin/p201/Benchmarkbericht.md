# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87150 | 0.87719 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87150 | 0.87719 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81809 | 0.83333 |
| 8 | breast-cancer-wisconsin | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 9 | breast-cancer-wisconsin | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.01004 | -0.00877 |
| 3 | best_party | 1 | paired | -0.08008 | -0.07895 |
| 3 | cost_aware | 1 | paired | -0.08008 | -0.07895 |
| 3 | diversity_selection | 1 | paired | +0.00055 | +0.00000 |
| 3 | dynamic_selection | 1 | paired | -0.01004 | -0.00877 |
| 3 | equal_weights | 1 | paired | -0.01004 | -0.00877 |
| 3 | exhaustive_selection | 1 | paired | +0.00055 | +0.00000 |
| 3 | forward_selection | 1 | paired | +0.00055 | +0.00000 |
| 3 | learned_weights | 1 | paired | -0.00871 | -0.00877 |
| 3 | stacking | 1 | paired | -0.00812 | -0.00877 |
| 3 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 1 | paired | -0.01004 | -0.00877 |
| 4 | backward_elimination | 2 | paired | -0.00978 | -0.00877 |
| 4 | best_party | 2 | paired | -0.01904 | -0.01754 |
| 4 | cost_aware | 2 | paired | -0.01904 | -0.01754 |
| 4 | diversity_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | dynamic_selection | 2 | paired | -0.00042 | +0.00000 |
| 4 | equal_weights | 2 | paired | -0.00042 | +0.00000 |
| 4 | exhaustive_selection | 2 | paired | -0.01904 | -0.01754 |
| 4 | forward_selection | 2 | paired | -0.01904 | -0.01754 |
| 4 | learned_weights | 2 | paired | -0.01904 | -0.01754 |
| 4 | stacking | 2 | paired | +0.00937 | +0.00877 |
| 4 | threshold | 2 | paired | -0.00042 | +0.00000 |
| 4 | top_k | 2 | paired | -0.01904 | -0.01754 |
| 5 | backward_elimination | 6 | paired | -0.01772 | -0.01754 |
| 5 | best_party | 6 | paired | -0.04573 | -0.04386 |
| 5 | cost_aware | 6 | paired | -0.04573 | -0.04386 |
| 5 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 6 | paired | -0.00856 | -0.00877 |
| 5 | forward_selection | 6 | paired | -0.04573 | -0.04386 |
| 5 | learned_weights | 6 | paired | -0.04573 | -0.04386 |
| 5 | stacking | 6 | paired | -0.00856 | -0.00877 |
| 5 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 6 | paired | -0.00856 | -0.00877 |
| 7 | – | 1 | paired | -0.13349 | -0.12281 |
| 8 | – | 2 | paired | -0.04808 | -0.04386 |
| 9 | – | 6 | paired | -0.04573 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00902 | -0.00877 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04829 | -0.04678 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02141 | -0.02047 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00349 | -0.00292 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01251 | -0.01170 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01255 | -0.01170 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00244 | -0.00292 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00014 | +0.00000 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04829 | -0.04678 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00349 | -0.00292 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07577 | -0.07018 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02450 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0034 | 0.0025 | – | – | – |
| 2 | – | – | 0.0041 | 0.0059 | – | – | – |
| 3 | – | – | 0.1267 | – | backward_elimination 0.0253, best_party 0.0064, cost_aware 0.0067, diversity_selection 0.0219, dynamic_selection 0.0271, equal_weights 0.0208, exhaustive_selection 0.0153, forward_selection 0.0117, learned_weights 0.0139, stacking 0.0273, threshold 0.0431, top_k 0.0263 | 20480 | – |
| 4 | – | – | 0.1076 | – | backward_elimination 0.0123, best_party 0.0050, cost_aware 0.0034, diversity_selection 0.0091, dynamic_selection 0.0130, equal_weights 0.0163, exhaustive_selection 0.0036, forward_selection 0.0040, learned_weights 0.0146, stacking 0.0127, threshold 0.0163, top_k 0.0053 | 401408 | – |
| 5 | – | – | 0.1243 | – | backward_elimination 0.0131, best_party 0.0060, cost_aware 0.0051, diversity_selection 0.0246, dynamic_selection 0.0400, equal_weights 0.0198, exhaustive_selection 0.0118, forward_selection 0.0066, learned_weights 0.0147, stacking 0.0181, threshold 0.0235, top_k 0.0137 | 163840 | – |
| 6 | – | – | 0.0036 | 0.0034 | – | – | – |
| 7 | – | – | 0.0106 | 0.0052 | – | 16384 | – |
| 8 | – | – | 0.0130 | 0.0048 | – | 24576 | – |
| 9 | – | – | 0.0123 | 0.0050 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
