# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76615 | 0.85360 |
| 3 | forest-cover-type | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78720 | 0.86124 |
| 3 | forest-cover-type | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76615 | 0.85360 |
| 3 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78811 | 0.84971 |
| 3 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.80490 | 0.86563 |
| 3 | forest-cover-type | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 3 | forest-cover-type | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78248 | 0.84803 |
| 5 | forest-cover-type | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77661 | 0.86153 |
| 5 | forest-cover-type | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.80790 | 0.88468 |
| 5 | forest-cover-type | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.80732 | 0.87909 |
| 5 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83687 | 0.88849 |
| 5 | forest-cover-type | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 5 | forest-cover-type | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81920 | 0.88429 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71147 | 0.78580 |
| 7 | forest-cover-type | knn | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84433 | 0.89394 |
| 7 | forest-cover-type | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84428 | 0.88440 |
| 7 | forest-cover-type | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84428 | 0.88440 |
| 7 | forest-cover-type | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84433 | 0.89394 |
| 7 | forest-cover-type | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85472 | 0.89981 |
| 7 | forest-cover-type | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84433 | 0.89394 |
| 7 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84433 | 0.89394 |
| 7 | forest-cover-type | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84433 | 0.89394 |
| 7 | forest-cover-type | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84593 | 0.88500 |
| 7 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86075 | 0.89999 |
| 7 | forest-cover-type | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84428 | 0.88440 |
| 7 | forest-cover-type | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84433 | 0.89394 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67115 | 0.76894 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.08214 | -0.07404 |
| 3 | best_party | 1 | paired | -0.08214 | -0.07404 |
| 3 | cost_aware | 1 | paired | -0.08214 | -0.07404 |
| 3 | diversity_selection | 1 | paired | -0.09848 | -0.06847 |
| 3 | dynamic_selection | 1 | paired | -0.07743 | -0.06083 |
| 3 | equal_weights | 1 | paired | -0.09848 | -0.06847 |
| 3 | exhaustive_selection | 1 | paired | -0.08214 | -0.07404 |
| 3 | forward_selection | 1 | paired | -0.08214 | -0.07404 |
| 3 | learned_weights | 1 | paired | -0.07652 | -0.07236 |
| 3 | stacking | 1 | paired | -0.05973 | -0.05644 |
| 3 | threshold | 1 | paired | -0.08214 | -0.07404 |
| 3 | top_k | 1 | paired | -0.08214 | -0.07404 |
| 4 | – | 1 | paired | -0.08214 | -0.07404 |
| 5 | backward_elimination | 2 | paired | -0.04537 | -0.03593 |
| 5 | best_party | 2 | paired | -0.08796 | -0.05869 |
| 5 | cost_aware | 2 | paired | -0.04537 | -0.03593 |
| 5 | diversity_selection | 2 | paired | -0.04537 | -0.03593 |
| 5 | dynamic_selection | 2 | paired | -0.05667 | -0.03553 |
| 5 | equal_weights | 2 | paired | -0.04537 | -0.03593 |
| 5 | exhaustive_selection | 2 | paired | -0.04537 | -0.03593 |
| 5 | forward_selection | 2 | paired | -0.04537 | -0.03593 |
| 5 | learned_weights | 2 | paired | -0.05725 | -0.04113 |
| 5 | stacking | 2 | paired | -0.02770 | -0.03173 |
| 5 | threshold | 2 | paired | -0.04537 | -0.03593 |
| 5 | top_k | 2 | paired | -0.04537 | -0.03593 |
| 6 | – | 2 | paired | -0.15310 | -0.13442 |
| 7 | backward_elimination | 8 | paired | -0.02200 | -0.02678 |
| 7 | best_party | 8 | paired | -0.02204 | -0.03632 |
| 7 | cost_aware | 8 | paired | -0.02204 | -0.03632 |
| 7 | diversity_selection | 8 | paired | -0.02200 | -0.02678 |
| 7 | dynamic_selection | 8 | paired | -0.01160 | -0.02090 |
| 7 | equal_weights | 8 | paired | -0.02200 | -0.02678 |
| 7 | exhaustive_selection | 8 | paired | -0.02200 | -0.02678 |
| 7 | forward_selection | 8 | paired | -0.02200 | -0.02678 |
| 7 | learned_weights | 8 | paired | -0.02039 | -0.03571 |
| 7 | stacking | 8 | paired | -0.00557 | -0.02072 |
| 7 | threshold | 8 | paired | -0.02204 | -0.03632 |
| 7 | top_k | 8 | paired | -0.02200 | -0.02678 |
| 9 | – | 8 | paired | -0.19518 | -0.15178 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03100 | -0.03630 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04856 | -0.03909 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04985 | -0.04876 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05528 | -0.04373 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06405 | -0.05635 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.14347 | -0.12008 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04985 | -0.04876 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05139 | -0.04973 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05528 | -0.04373 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04984 | -0.04558 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2631 | 344.8822 | – | – | – |
| 2 | – | – | 3.1344 | 326.0038 | – | – | – |
| 3 | – | – | 3.0821 | – | backward_elimination 208.1697, best_party 215.1259, cost_aware 205.9308, diversity_selection 426.5635, dynamic_selection 415.0384, equal_weights 418.1008, exhaustive_selection 216.2937, forward_selection 204.9901, learned_weights 419.4615, stacking 432.3437, threshold 208.8932, top_k 214.5009 | 18407424 | – |
| 4 | – | – | 0.3520 | 201.6455 | – | 12128256 | – |
| 5 | – | – | 2.3166 | – | backward_elimination 440.3224, best_party 220.4594, cost_aware 446.4941, diversity_selection 425.4140, dynamic_selection 419.8227, equal_weights 430.3371, exhaustive_selection 424.0180, forward_selection 429.7661, learned_weights 439.7546, stacking 414.5175, threshold 434.2091, top_k 426.3728 | 20553728 | – |
| 6 | – | – | 0.3138 | 173.9838 | – | 16347136 | – |
| 7 | – | – | 2.2555 | – | backward_elimination 443.9175, best_party 217.5862, cost_aware 220.2440, diversity_selection 437.1931, dynamic_selection 422.4538, equal_weights 439.0123, exhaustive_selection 451.2257, forward_selection 433.9311, learned_weights 430.9314, stacking 380.9863, threshold 174.1521, top_k 425.5846 | 19034112 | – |
| 8 | – | – | 3.0644 | 341.7749 | – | – | – |
| 9 | – | – | 0.3144 | 155.8562 | – | 15843328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
