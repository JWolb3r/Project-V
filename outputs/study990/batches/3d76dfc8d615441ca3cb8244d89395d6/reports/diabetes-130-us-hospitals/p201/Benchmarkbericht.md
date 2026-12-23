# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35753 | 0.51273 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35753 | 0.51273 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35753 | 0.51273 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35273 | 0.52072 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31111 | 0.54540 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33924 | 0.53948 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35753 | 0.51273 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35753 | 0.51273 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34604 | 0.54017 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30874 | 0.55086 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33924 | 0.53948 |
| 1 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35753 | 0.51273 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34213 | 0.50612 |
| 4 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34059 | 0.49318 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37164 | 0.52993 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37164 | 0.52993 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37164 | 0.52993 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36137 | 0.53393 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30967 | 0.54237 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33847 | 0.53625 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37164 | 0.52993 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37164 | 0.52993 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34769 | 0.53862 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31175 | 0.55032 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34700 | 0.53477 |
| 6 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37164 | 0.52993 |
| 7 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31642 | 0.50205 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35479 | 0.52456 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35479 | 0.52456 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35479 | 0.52456 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35225 | 0.53836 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29740 | 0.54233 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33140 | 0.54419 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35479 | 0.52456 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35479 | 0.52456 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33948 | 0.54717 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32338 | 0.55290 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34040 | 0.53895 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35479 | 0.52456 |
| 9 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00992 | -0.02217 |
| 1 | best_party | 5 | paired | -0.00992 | -0.02217 |
| 1 | cost_aware | 5 | paired | -0.00992 | -0.02217 |
| 1 | diversity_selection | 5 | paired | -0.01472 | -0.01419 |
| 1 | dynamic_selection | 5 | paired | -0.05633 | +0.01049 |
| 1 | equal_weights | 5 | paired | -0.02820 | +0.00458 |
| 1 | exhaustive_selection | 5 | paired | -0.00992 | -0.02217 |
| 1 | forward_selection | 5 | paired | -0.00992 | -0.02217 |
| 1 | learned_weights | 5 | paired | -0.02141 | +0.00527 |
| 1 | stacking | 5 | paired | -0.05870 | +0.01596 |
| 1 | threshold | 5 | paired | -0.02820 | +0.00458 |
| 1 | top_k | 5 | paired | -0.00992 | -0.02217 |
| 3 | – | 2 | paired | -0.02571 | -0.03494 |
| 4 | – | 5 | paired | -0.02686 | -0.04173 |
| 6 | backward_elimination | 9 | paired | +0.00052 | -0.00953 |
| 6 | best_party | 9 | paired | +0.00052 | -0.00953 |
| 6 | cost_aware | 9 | paired | +0.00052 | -0.00953 |
| 6 | diversity_selection | 9 | paired | -0.00975 | -0.00553 |
| 6 | dynamic_selection | 9 | paired | -0.06145 | +0.00291 |
| 6 | equal_weights | 9 | paired | -0.03264 | -0.00321 |
| 6 | exhaustive_selection | 9 | paired | +0.00052 | -0.00953 |
| 6 | forward_selection | 9 | paired | +0.00052 | -0.00953 |
| 6 | learned_weights | 9 | paired | -0.02343 | -0.00084 |
| 6 | stacking | 9 | paired | -0.05936 | +0.01086 |
| 6 | threshold | 9 | paired | -0.02412 | -0.00469 |
| 6 | top_k | 9 | paired | +0.00052 | -0.00953 |
| 7 | – | 9 | paired | -0.05470 | -0.03741 |
| 8 | backward_elimination | 2 | paired | -0.01305 | -0.01649 |
| 8 | best_party | 2 | paired | -0.01305 | -0.01649 |
| 8 | cost_aware | 2 | paired | -0.01305 | -0.01649 |
| 8 | diversity_selection | 2 | paired | -0.01560 | -0.00269 |
| 8 | dynamic_selection | 2 | paired | -0.07044 | +0.00127 |
| 8 | equal_weights | 2 | paired | -0.03644 | +0.00313 |
| 8 | exhaustive_selection | 2 | paired | -0.01305 | -0.01649 |
| 8 | forward_selection | 2 | paired | -0.01305 | -0.01649 |
| 8 | learned_weights | 2 | paired | -0.02836 | +0.00612 |
| 8 | stacking | 2 | paired | -0.04447 | +0.01184 |
| 8 | threshold | 2 | paired | -0.02744 | -0.00210 |
| 8 | top_k | 2 | paired | -0.01305 | -0.01649 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.01606 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.01606 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03576 | -0.03803 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.01606 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05418 | +0.01289 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03243 | +0.00150 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01335 | -0.00747 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02659 | -0.00074 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.01606 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06274 | +0.00489 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.01606 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.01606 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02440 | +0.00352 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1617 | – | backward_elimination 14.0891, best_party 14.4529, cost_aware 15.1795, diversity_selection 28.3657, dynamic_selection 61.0924, equal_weights 56.1363, exhaustive_selection 11.8519, forward_selection 12.1567, learned_weights 110.7146, stacking 108.7841, threshold 103.6240, top_k 23.5804 | 96423936 | – |
| 2 | – | – | 2.8884 | 54.6401 | – | – | – |
| 3 | – | – | 0.1658 | 14.1726 | – | 13103104 | – |
| 4 | – | – | 0.1867 | 14.7664 | – | 14020608 | – |
| 5 | – | – | 2.8104 | 56.2116 | – | – | – |
| 6 | – | – | 2.1683 | – | backward_elimination 25.2242, best_party 22.3392, cost_aware 16.9202, diversity_selection 38.4827, dynamic_selection 81.9577, equal_weights 93.7754, exhaustive_selection 17.1433, forward_selection 19.0606, learned_weights 106.1328, stacking 99.6553, threshold 75.3241, top_k 24.6905 | 95604736 | – |
| 7 | – | – | 0.1662 | 14.3190 | – | 13058048 | – |
| 8 | – | – | 2.2200 | – | backward_elimination 20.8834, best_party 23.0756, cost_aware 16.9267, diversity_selection 46.5186, dynamic_selection 98.6215, equal_weights 94.4227, exhaustive_selection 20.9785, forward_selection 19.6079, learned_weights 95.8283, stacking 103.0078, threshold 86.5066, top_k 17.2258 | 100896768 | – |
| 9 | – | – | 3.3097 | 58.0792 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
