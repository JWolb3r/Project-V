# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33793 | 0.50751 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35386 | 0.52200 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35386 | 0.52200 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35386 | 0.52200 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35135 | 0.53791 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33000 | 0.54919 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34710 | 0.54525 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35386 | 0.52200 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35386 | 0.52200 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35265 | 0.54421 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32291 | 0.55431 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34710 | 0.54525 |
| 3 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35386 | 0.52200 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34758 | 0.51355 |
| 5 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35106 | 0.53734 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32910 | 0.54492 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34670 | 0.54194 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35501 | 0.54247 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32197 | 0.55133 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34670 | 0.54194 |
| 7 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35698 | 0.53000 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34372 | 0.52584 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34758 | 0.51355 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34758 | 0.51355 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34372 | 0.52584 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32361 | 0.53877 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34285 | 0.53719 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34372 | 0.52584 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34372 | 0.52584 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34843 | 0.53512 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31457 | 0.54879 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34285 | 0.53719 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34372 | 0.52584 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02952 | -0.02739 |
| 3 | backward_elimination | 6 | paired | -0.01358 | -0.01291 |
| 3 | best_party | 6 | paired | -0.01358 | -0.01291 |
| 3 | cost_aware | 6 | paired | -0.01358 | -0.01291 |
| 3 | diversity_selection | 6 | paired | -0.01609 | +0.00301 |
| 3 | dynamic_selection | 6 | paired | -0.03745 | +0.01429 |
| 3 | equal_weights | 6 | paired | -0.02034 | +0.01035 |
| 3 | exhaustive_selection | 6 | paired | -0.01358 | -0.01291 |
| 3 | forward_selection | 6 | paired | -0.01358 | -0.01291 |
| 3 | learned_weights | 6 | paired | -0.01479 | +0.00931 |
| 3 | stacking | 6 | paired | -0.04454 | +0.01941 |
| 3 | threshold | 6 | paired | -0.02034 | +0.01035 |
| 3 | top_k | 6 | paired | -0.01358 | -0.01291 |
| 4 | – | 8 | paired | -0.02354 | -0.02591 |
| 5 | – | 2 | paired | -0.01086 | -0.01106 |
| 7 | backward_elimination | 2 | paired | -0.01086 | -0.01106 |
| 7 | best_party | 2 | paired | -0.01086 | -0.01106 |
| 7 | cost_aware | 2 | paired | -0.01086 | -0.01106 |
| 7 | diversity_selection | 2 | paired | -0.01678 | -0.00372 |
| 7 | dynamic_selection | 2 | paired | -0.03874 | +0.00387 |
| 7 | equal_weights | 2 | paired | -0.02115 | +0.00088 |
| 7 | exhaustive_selection | 2 | paired | -0.01086 | -0.01106 |
| 7 | forward_selection | 2 | paired | -0.01086 | -0.01106 |
| 7 | learned_weights | 2 | paired | -0.01283 | +0.00142 |
| 7 | stacking | 2 | paired | -0.04587 | +0.01028 |
| 7 | threshold | 2 | paired | -0.02115 | +0.00088 |
| 7 | top_k | 2 | paired | -0.01086 | -0.01106 |
| 9 | backward_elimination | 8 | paired | -0.02740 | -0.01362 |
| 9 | best_party | 8 | paired | -0.02354 | -0.02591 |
| 9 | cost_aware | 8 | paired | -0.02354 | -0.02591 |
| 9 | diversity_selection | 8 | paired | -0.02740 | -0.01362 |
| 9 | dynamic_selection | 8 | paired | -0.04751 | -0.00069 |
| 9 | equal_weights | 8 | paired | -0.02827 | -0.00227 |
| 9 | exhaustive_selection | 8 | paired | -0.02740 | -0.01362 |
| 9 | forward_selection | 8 | paired | -0.02740 | -0.01362 |
| 9 | learned_weights | 8 | paired | -0.02268 | -0.00434 |
| 9 | stacking | 8 | paired | -0.05655 | +0.00933 |
| 9 | threshold | 8 | paired | -0.02827 | -0.00227 |
| 9 | top_k | 8 | paired | -0.02740 | -0.01362 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01677 | +0.00213 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01728 | -0.01253 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02325 | +0.00299 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02131 | -0.02145 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04123 | +0.00582 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02009 | -0.00478 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02325 | +0.00299 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01599 | -0.01663 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04899 | +0.01300 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01599 | -0.01663 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01728 | -0.01253 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01728 | -0.01253 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01728 | -0.01253 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2056 | 20.8825 | – | 26472448 | – |
| 2 | – | – | 3.2614 | 57.8536 | – | – | – |
| 3 | – | – | 1.9299 | – | backward_elimination 30.5031, best_party 30.8106, cost_aware 29.3486, diversity_selection 57.7949, dynamic_selection 81.7288, equal_weights 74.6138, exhaustive_selection 28.3185, forward_selection 26.9750, learned_weights 75.4301, stacking 77.9422, threshold 83.5771, top_k 23.0834 | 94232576 | – |
| 4 | – | – | 0.2850 | 21.4719 | – | 26185728 | – |
| 5 | – | – | 0.2813 | 22.2825 | – | 24961024 | – |
| 6 | – | – | 3.4235 | 60.5821 | – | – | – |
| 7 | – | – | 2.1134 | – | backward_elimination 24.8934, best_party 25.2756, cost_aware 24.7396, diversity_selection 46.7918, dynamic_selection 73.4547, equal_weights 79.1485, exhaustive_selection 25.9387, forward_selection 29.5820, learned_weights 75.0823, stacking 74.9536, threshold 79.5047, top_k 28.2326 | 99721216 | – |
| 8 | – | – | 3.3503 | 57.9243 | – | – | – |
| 9 | – | – | 1.9206 | – | backward_elimination 53.6913, best_party 29.3453, cost_aware 29.4479, diversity_selection 47.7307, dynamic_selection 73.7727, equal_weights 72.0528, exhaustive_selection 50.9310, forward_selection 52.3390, learned_weights 79.8764, stacking 80.6870, threshold 73.2471, top_k 54.9919 | 91983872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
