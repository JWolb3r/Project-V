# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33938 | 0.51243 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36836 | 0.53831 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36836 | 0.53831 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36836 | 0.53831 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35690 | 0.54482 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33497 | 0.54835 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35690 | 0.54482 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36836 | 0.53831 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36836 | 0.53831 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36756 | 0.53973 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31830 | 0.54849 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35690 | 0.54482 |
| 3 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36836 | 0.53831 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35049 | 0.51251 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36903 | 0.53744 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36903 | 0.53744 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36903 | 0.53744 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35645 | 0.54543 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33166 | 0.55037 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35645 | 0.54543 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36903 | 0.53744 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36903 | 0.53744 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36572 | 0.54109 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31755 | 0.55461 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35645 | 0.54543 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36903 | 0.53744 |
| 8 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34648 | 0.51712 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35763 | 0.53219 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35763 | 0.53219 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35763 | 0.53219 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34787 | 0.54091 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32696 | 0.54549 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34787 | 0.54091 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35763 | 0.53219 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35763 | 0.53219 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35918 | 0.53850 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31756 | 0.55022 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34787 | 0.54091 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35763 | 0.53219 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02847 | -0.02863 |
| 3 | backward_elimination | 2 | paired | +0.00052 | -0.00274 |
| 3 | best_party | 2 | paired | +0.00052 | -0.00274 |
| 3 | cost_aware | 2 | paired | +0.00052 | -0.00274 |
| 3 | diversity_selection | 2 | paired | -0.01094 | +0.00377 |
| 3 | dynamic_selection | 2 | paired | -0.03288 | +0.00729 |
| 3 | equal_weights | 2 | paired | -0.01094 | +0.00377 |
| 3 | exhaustive_selection | 2 | paired | +0.00052 | -0.00274 |
| 3 | forward_selection | 2 | paired | +0.00052 | -0.00274 |
| 3 | learned_weights | 2 | paired | -0.00028 | -0.00132 |
| 3 | stacking | 2 | paired | -0.04955 | +0.00744 |
| 3 | threshold | 2 | paired | -0.01094 | +0.00377 |
| 3 | top_k | 2 | paired | +0.00052 | -0.00274 |
| 4 | – | 6 | paired | -0.02063 | -0.02695 |
| 7 | backward_elimination | 6 | paired | -0.00208 | -0.00202 |
| 7 | best_party | 6 | paired | -0.00208 | -0.00202 |
| 7 | cost_aware | 6 | paired | -0.00208 | -0.00202 |
| 7 | diversity_selection | 6 | paired | -0.01467 | +0.00597 |
| 7 | dynamic_selection | 6 | paired | -0.03946 | +0.01091 |
| 7 | equal_weights | 6 | paired | -0.01467 | +0.00597 |
| 7 | exhaustive_selection | 6 | paired | -0.00208 | -0.00202 |
| 7 | forward_selection | 6 | paired | -0.00208 | -0.00202 |
| 7 | learned_weights | 6 | paired | -0.00540 | +0.00163 |
| 7 | stacking | 6 | paired | -0.05357 | +0.01515 |
| 7 | threshold | 6 | paired | -0.01467 | +0.00597 |
| 7 | top_k | 6 | paired | -0.00208 | -0.00202 |
| 8 | – | 5 | paired | -0.02097 | -0.01778 |
| 9 | backward_elimination | 5 | paired | -0.00982 | -0.00271 |
| 9 | best_party | 5 | paired | -0.00982 | -0.00271 |
| 9 | cost_aware | 5 | paired | -0.00982 | -0.00271 |
| 9 | diversity_selection | 5 | paired | -0.01958 | +0.00601 |
| 9 | dynamic_selection | 5 | paired | -0.04048 | +0.01059 |
| 9 | equal_weights | 5 | paired | -0.01958 | +0.00601 |
| 9 | exhaustive_selection | 5 | paired | -0.00982 | -0.00271 |
| 9 | forward_selection | 5 | paired | -0.00982 | -0.00271 |
| 9 | learned_weights | 5 | paired | -0.00827 | +0.00360 |
| 9 | stacking | 5 | paired | -0.04988 | +0.01532 |
| 9 | threshold | 5 | paired | -0.01958 | +0.00601 |
| 9 | top_k | 5 | paired | -0.00982 | -0.00271 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00379 | -0.00249 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01506 | +0.00525 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | +0.00130 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03761 | +0.00960 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02335 | -0.02445 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00379 | -0.00249 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00379 | -0.00249 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00379 | -0.00249 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01506 | +0.00525 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00379 | -0.00249 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00379 | -0.00249 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05100 | +0.01264 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01506 | +0.00525 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3133 | 32.2011 | – | 11456512 | – |
| 2 | – | – | 3.6293 | 63.0075 | – | – | – |
| 3 | – | – | 1.7670 | – | backward_elimination 35.0283, best_party 38.5546, cost_aware 33.1557, diversity_selection 71.3620, dynamic_selection 72.9189, equal_weights 56.8635, exhaustive_selection 38.4226, forward_selection 41.0460, learned_weights 84.7773, stacking 85.0271, threshold 89.0129, top_k 40.4437 | 103223296 | – |
| 4 | – | – | 0.3872 | 32.4484 | – | 12136448 | – |
| 5 | – | – | 3.4087 | 59.9449 | – | – | – |
| 6 | – | – | 3.4633 | 56.7055 | – | – | – |
| 7 | – | – | 1.8832 | – | backward_elimination 45.3770, best_party 40.2866, cost_aware 44.2314, diversity_selection 78.2720, dynamic_selection 78.9472, equal_weights 77.6045, exhaustive_selection 43.1768, forward_selection 41.9490, learned_weights 85.4210, stacking 85.5960, threshold 94.0386, top_k 39.2292 | 97112064 | – |
| 8 | – | – | 0.4255 | 33.3060 | – | 14839808 | – |
| 9 | – | – | 1.7605 | – | backward_elimination 45.8134, best_party 45.3892, cost_aware 43.2589, diversity_selection 81.3977, dynamic_selection 85.5215, equal_weights 82.4507, exhaustive_selection 39.5811, forward_selection 41.1755, learned_weights 89.7740, stacking 98.0247, threshold 90.1889, top_k 41.2813 | 95121408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
