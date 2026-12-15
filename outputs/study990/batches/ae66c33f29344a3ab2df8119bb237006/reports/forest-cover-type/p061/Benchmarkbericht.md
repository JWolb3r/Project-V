# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55317 | 0.68294 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 4 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55317 | 0.68294 |
| 4 | forest-cover-type | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55317 | 0.68294 |
| 4 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63547 | 0.76732 |
| 4 | forest-cover-type | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50987 | 0.73124 |
| 4 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73555 | 0.77834 |
| 4 | forest-cover-type | random_forest | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 4 | forest-cover-type | random_forest | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55486 | 0.75995 |
| 5 | forest-cover-type | random_forest | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 6 | forest-cover-type | random_forest | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.53319 | 0.71673 |
| 7 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59202 | 0.75981 |
| 7 | forest-cover-type | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54147 | 0.75766 |
| 7 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71593 | 0.77666 |
| 7 | forest-cover-type | random_forest | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 7 | forest-cover-type | random_forest | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57768 | 0.74567 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |
| 9 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.53319 | 0.71673 |
| 9 | forest-cover-type | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63434 | 0.76170 |
| 9 | forest-cover-type | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.53875 | 0.71997 |
| 9 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74152 | 0.78563 |
| 9 | forest-cover-type | random_forest | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |
| 9 | forest-cover-type | random_forest | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57163 | 0.76435 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09625 | -0.09939 |
| 4 | backward_elimination | 1 | paired | -0.09457 | -0.02238 |
| 4 | best_party | 1 | paired | -0.09625 | -0.09939 |
| 4 | cost_aware | 1 | paired | -0.09625 | -0.09939 |
| 4 | diversity_selection | 1 | paired | -0.09457 | -0.02238 |
| 4 | dynamic_selection | 1 | paired | -0.01396 | -0.01501 |
| 4 | equal_weights | 1 | paired | -0.09457 | -0.02238 |
| 4 | exhaustive_selection | 1 | paired | -0.09457 | -0.02238 |
| 4 | forward_selection | 1 | paired | -0.09457 | -0.02238 |
| 4 | learned_weights | 1 | paired | -0.13956 | -0.05109 |
| 4 | stacking | 1 | paired | +0.08612 | -0.00398 |
| 4 | threshold | 1 | paired | -0.09457 | -0.02238 |
| 4 | top_k | 1 | paired | -0.09457 | -0.02238 |
| 5 | – | 3 | paired | -0.07188 | -0.03918 |
| 6 | – | 8 | paired | -0.12001 | -0.06190 |
| 7 | backward_elimination | 3 | paired | -0.07188 | -0.03918 |
| 7 | best_party | 3 | paired | -0.07188 | -0.03918 |
| 7 | cost_aware | 3 | paired | -0.07188 | -0.03918 |
| 7 | diversity_selection | 3 | paired | -0.07188 | -0.03918 |
| 7 | dynamic_selection | 3 | paired | -0.05754 | -0.02504 |
| 7 | equal_weights | 3 | paired | -0.10809 | -0.02719 |
| 7 | exhaustive_selection | 3 | paired | -0.07188 | -0.03918 |
| 7 | forward_selection | 3 | paired | -0.07188 | -0.03918 |
| 7 | learned_weights | 3 | paired | -0.07188 | -0.03918 |
| 7 | stacking | 3 | paired | +0.06637 | -0.00819 |
| 7 | threshold | 3 | paired | -0.07188 | -0.03918 |
| 7 | top_k | 3 | paired | -0.07188 | -0.03918 |
| 9 | backward_elimination | 8 | paired | -0.08158 | -0.01428 |
| 9 | best_party | 8 | paired | -0.12001 | -0.06190 |
| 9 | cost_aware | 8 | paired | -0.08158 | -0.01428 |
| 9 | diversity_selection | 8 | paired | -0.08158 | -0.01428 |
| 9 | dynamic_selection | 8 | paired | -0.01886 | -0.01693 |
| 9 | equal_weights | 8 | paired | -0.08158 | -0.01428 |
| 9 | exhaustive_selection | 8 | paired | -0.08158 | -0.01428 |
| 9 | forward_selection | 8 | paired | -0.08158 | -0.01428 |
| 9 | learned_weights | 8 | paired | -0.11445 | -0.05866 |
| 9 | stacking | 8 | paired | +0.08832 | +0.00700 |
| 9 | threshold | 8 | paired | -0.08158 | -0.01428 |
| 9 | top_k | 8 | paired | -0.08158 | -0.01428 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03012 | -0.01899 |
| random_forest | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08027 | -0.00173 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08324 | -0.05095 |
| random_forest | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09605 | -0.06682 |
| random_forest | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10863 | -0.04964 |
| random_forest | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09605 | -0.06682 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09475 | -0.02128 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 57.7185 | 2.5626 | – | – | – |
| 2 | – | – | 0.4369 | 2.1047 | – | 11968512 | – |
| 3 | – | – | 58.3323 | 2.3483 | – | – | – |
| 4 | – | – | 88.1323 | – | backward_elimination 3.8859, best_party 2.0139, cost_aware 1.8801, diversity_selection 4.0837, dynamic_selection 3.8294, equal_weights 3.7881, exhaustive_selection 3.9176, forward_selection 3.8586, learned_weights 3.0730, stacking 3.5496, threshold 3.4275, top_k 3.5919 | 20713472 | – |
| 5 | – | – | 0.3975 | 2.1162 | – | 13545472 | – |
| 6 | – | – | 0.6275 | 2.5402 | – | 18923520 | – |
| 7 | – | – | 83.6303 | – | backward_elimination 1.9979, best_party 1.9454, cost_aware 1.7509, diversity_selection 1.7788, dynamic_selection 3.8267, equal_weights 4.2411, exhaustive_selection 1.7733, forward_selection 1.8149, learned_weights 3.6061, stacking 4.3633, threshold 1.8318, top_k 1.6743 | 19357696 | – |
| 8 | – | – | 66.3947 | 2.8922 | – | – | – |
| 9 | – | – | 100.4953 | – | backward_elimination 4.1787, best_party 2.0638, cost_aware 4.0128, diversity_selection 3.4579, dynamic_selection 3.3755, equal_weights 3.3725, exhaustive_selection 3.2625, forward_selection 3.0905, learned_weights 3.1926, stacking 3.0425, threshold 3.1720, top_k 3.3508 | 26230784 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
