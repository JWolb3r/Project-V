# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31126 | 0.50568 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33444 | 0.49066 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32946 | 0.47920 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30467 | 0.53719 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32086 | 0.53430 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33964 | 0.54130 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32038 | 0.55045 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36513 | 0.54081 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36837 | 0.52209 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36837 | 0.52209 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36837 | 0.52209 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35440 | 0.54175 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32940 | 0.54958 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35124 | 0.54653 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36837 | 0.52209 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36837 | 0.52209 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35849 | 0.54466 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32498 | 0.55412 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35124 | 0.54653 |
| 8 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36837 | 0.52209 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37076 | 0.53423 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37076 | 0.53423 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37076 | 0.53423 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36280 | 0.54119 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33223 | 0.54464 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35070 | 0.53867 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37076 | 0.53423 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37076 | 0.53423 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35960 | 0.53551 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32103 | 0.55550 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36280 | 0.54119 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37076 | 0.53423 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.05659 | -0.03538 |
| 3 | – | 6 | paired | -0.03301 | -0.04424 |
| 4 | – | 7 | paired | -0.04166 | -0.06026 |
| 5 | backward_elimination | 2 | paired | -0.00271 | -0.00024 |
| 5 | best_party | 2 | paired | -0.00271 | -0.00024 |
| 5 | cost_aware | 2 | paired | -0.00271 | -0.00024 |
| 5 | diversity_selection | 2 | paired | -0.00271 | -0.00024 |
| 5 | dynamic_selection | 2 | paired | -0.06317 | -0.00387 |
| 5 | equal_weights | 2 | paired | -0.04698 | -0.00675 |
| 5 | exhaustive_selection | 2 | paired | -0.00271 | -0.00024 |
| 5 | forward_selection | 2 | paired | -0.00271 | -0.00024 |
| 5 | learned_weights | 2 | paired | -0.02821 | +0.00024 |
| 5 | stacking | 2 | paired | -0.04746 | +0.00940 |
| 5 | threshold | 2 | paired | -0.00271 | -0.00024 |
| 5 | top_k | 2 | paired | -0.00271 | -0.00024 |
| 8 | backward_elimination | 6 | paired | +0.00092 | -0.01281 |
| 8 | best_party | 6 | paired | +0.00092 | -0.01281 |
| 8 | cost_aware | 6 | paired | +0.00092 | -0.01281 |
| 8 | diversity_selection | 6 | paired | -0.01305 | +0.00685 |
| 8 | dynamic_selection | 6 | paired | -0.03805 | +0.01468 |
| 8 | equal_weights | 6 | paired | -0.01621 | +0.01163 |
| 8 | exhaustive_selection | 6 | paired | +0.00092 | -0.01281 |
| 8 | forward_selection | 6 | paired | +0.00092 | -0.01281 |
| 8 | learned_weights | 6 | paired | -0.00895 | +0.00975 |
| 8 | stacking | 6 | paired | -0.04247 | +0.01921 |
| 8 | threshold | 6 | paired | -0.01621 | +0.01163 |
| 8 | top_k | 6 | paired | +0.00092 | -0.01281 |
| 9 | backward_elimination | 7 | paired | -0.00036 | -0.00523 |
| 9 | best_party | 7 | paired | -0.00036 | -0.00523 |
| 9 | cost_aware | 7 | paired | -0.00036 | -0.00523 |
| 9 | diversity_selection | 7 | paired | -0.00832 | +0.00173 |
| 9 | dynamic_selection | 7 | paired | -0.03889 | +0.00518 |
| 9 | equal_weights | 7 | paired | -0.02042 | -0.00079 |
| 9 | exhaustive_selection | 7 | paired | -0.00036 | -0.00523 |
| 9 | forward_selection | 7 | paired | -0.00036 | -0.00523 |
| 9 | learned_weights | 7 | paired | -0.01152 | -0.00395 |
| 9 | stacking | 7 | paired | -0.05008 | +0.01604 |
| 9 | threshold | 7 | paired | -0.00832 | +0.00173 |
| 9 | top_k | 7 | paired | -0.00036 | -0.00523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00072 | -0.00609 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01623 | +0.00202 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02787 | +0.00136 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00072 | -0.00609 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00908 | +0.00437 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00072 | -0.00609 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04375 | -0.04663 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04667 | +0.01488 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00803 | +0.00278 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04670 | +0.00533 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00072 | -0.00609 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00072 | -0.00609 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00072 | -0.00609 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2116 | 18.3808 | – | 29380608 | – |
| 2 | – | – | 3.4480 | 56.9654 | – | – | – |
| 3 | – | – | 0.3004 | 22.6516 | – | 30711808 | – |
| 4 | – | – | 0.3038 | 20.7158 | – | 29675520 | – |
| 5 | – | – | 1.8465 | – | backward_elimination 34.5970, best_party 30.9872, cost_aware 29.5991, diversity_selection 30.4117, dynamic_selection 82.2819, equal_weights 83.0627, exhaustive_selection 26.9740, forward_selection 29.3704, learned_weights 91.4846, stacking 82.1326, threshold 23.7361, top_k 25.5107 | 102481920 | – |
| 6 | – | – | 3.3569 | 64.6264 | – | – | – |
| 7 | – | – | 3.5408 | 58.9725 | – | – | – |
| 8 | – | – | 1.8874 | – | backward_elimination 26.9400, best_party 29.9157, cost_aware 26.8953, diversity_selection 54.4937, dynamic_selection 90.7394, equal_weights 93.9291, exhaustive_selection 30.2563, forward_selection 29.2081, learned_weights 84.9814, stacking 96.7161, threshold 87.2127, top_k 27.8205 | 97419264 | – |
| 9 | – | – | 1.9102 | – | backward_elimination 24.8946, best_party 27.0979, cost_aware 23.6877, diversity_selection 45.9143, dynamic_selection 73.0531, equal_weights 74.0106, exhaustive_selection 24.7926, forward_selection 27.0944, learned_weights 78.0155, stacking 77.3519, threshold 60.4236, top_k 26.7011 | 95768576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
