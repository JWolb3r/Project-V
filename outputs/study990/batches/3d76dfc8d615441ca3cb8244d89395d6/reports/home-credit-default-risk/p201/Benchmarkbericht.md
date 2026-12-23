# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48984 | 0.91308 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 3 | home-credit-default-risk | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 3 | home-credit-default-risk | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 3 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 3 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 3 | home-credit-default-risk | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 3 | home-credit-default-risk | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50801 | 0.91293 |
| 4 | home-credit-default-risk | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48980 | 0.91342 |
| 5 | home-credit-default-risk | knn | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48883 | 0.91368 |
| 5 | home-credit-default-risk | knn | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.91267 |
| 5 | home-credit-default-risk | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.91267 |
| 5 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.91267 |
| 5 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.91267 |
| 5 | home-credit-default-risk | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.91267 |
| 5 | home-credit-default-risk | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49936 | 0.91267 |
| 6 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 7 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 7 | home-credit-default-risk | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 7 | home-credit-default-risk | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 7 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 7 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 7 | home-credit-default-risk | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 7 | home-credit-default-risk | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91930 |
| 7 | home-credit-default-risk | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51067 | 0.91249 |
| 8 | home-credit-default-risk | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49320 | 0.91311 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.01106 | -0.00026 |
| 3 | backward_elimination | 6 | paired | +0.00711 | -0.00041 |
| 3 | best_party | 6 | paired | +0.00711 | -0.00041 |
| 3 | cost_aware | 6 | paired | +0.00711 | -0.00041 |
| 3 | diversity_selection | 6 | paired | +0.00711 | -0.00041 |
| 3 | dynamic_selection | 6 | paired | -0.02193 | +0.00593 |
| 3 | equal_weights | 6 | paired | -0.02193 | +0.00593 |
| 3 | exhaustive_selection | 6 | paired | +0.00711 | -0.00041 |
| 3 | forward_selection | 6 | paired | +0.00711 | -0.00041 |
| 3 | learned_weights | 6 | paired | -0.02193 | +0.00593 |
| 3 | stacking | 6 | paired | -0.02193 | +0.00593 |
| 3 | threshold | 6 | paired | -0.02193 | +0.00593 |
| 3 | top_k | 6 | paired | +0.00711 | -0.00041 |
| 4 | – | 2 | paired | -0.00847 | +0.00021 |
| 5 | backward_elimination | 2 | paired | -0.00944 | +0.00047 |
| 5 | best_party | 2 | paired | +0.00109 | -0.00054 |
| 5 | cost_aware | 2 | paired | +0.00109 | -0.00054 |
| 5 | diversity_selection | 2 | paired | +0.00109 | -0.00054 |
| 5 | dynamic_selection | 2 | paired | -0.01930 | +0.00606 |
| 5 | equal_weights | 2 | paired | -0.01930 | +0.00606 |
| 5 | exhaustive_selection | 2 | paired | +0.00109 | -0.00054 |
| 5 | forward_selection | 2 | paired | +0.00109 | -0.00054 |
| 5 | learned_weights | 2 | paired | -0.01930 | +0.00606 |
| 5 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 5 | threshold | 2 | paired | -0.01930 | +0.00606 |
| 5 | top_k | 2 | paired | +0.00109 | -0.00054 |
| 7 | backward_elimination | 9 | paired | +0.01125 | -0.00096 |
| 7 | best_party | 9 | paired | +0.01125 | -0.00096 |
| 7 | cost_aware | 9 | paired | +0.01125 | -0.00096 |
| 7 | diversity_selection | 9 | paired | +0.01125 | -0.00096 |
| 7 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 7 | equal_weights | 9 | paired | -0.02045 | +0.00582 |
| 7 | exhaustive_selection | 9 | paired | +0.01125 | -0.00096 |
| 7 | forward_selection | 9 | paired | +0.01125 | -0.00096 |
| 7 | learned_weights | 9 | paired | -0.02045 | +0.00582 |
| 7 | stacking | 9 | paired | -0.01984 | +0.00585 |
| 7 | threshold | 9 | paired | -0.02045 | +0.00582 |
| 7 | top_k | 9 | paired | +0.01125 | -0.00096 |
| 8 | – | 9 | paired | -0.00622 | -0.00034 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00648 | -0.00063 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00648 | -0.00063 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00648 | -0.00063 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00648 | -0.00063 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00648 | -0.00063 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00648 | -0.00063 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00297 | -0.00030 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00859 | -0.00013 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02036 | +0.00595 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5361 | 102.5633 | – | 7053312 | – |
| 2 | – | – | 5.2403 | 327.2562 | – | – | – |
| 3 | – | – | 5.8198 | – | backward_elimination 94.2252, best_party 105.1233, cost_aware 105.4732, diversity_selection 96.9606, dynamic_selection 485.3504, equal_weights 517.4325, exhaustive_selection 115.2176, forward_selection 100.4324, learned_weights 528.9677, stacking 511.8039, threshold 469.1782, top_k 98.3444 | 35004416 | – |
| 4 | – | – | 0.2764 | 110.0734 | – | 7372800 | – |
| 5 | – | – | 6.9560 | – | backward_elimination 91.9985, best_party 108.4935, cost_aware 117.8221, diversity_selection 104.0023, dynamic_selection 539.4833, equal_weights 529.0293, exhaustive_selection 101.4574, forward_selection 109.8259, learned_weights 533.3459, stacking 509.1282, threshold 484.7508, top_k 64.2043 | 35909632 | – |
| 6 | – | – | 8.2761 | 327.6199 | – | – | – |
| 7 | – | – | 5.9573 | – | backward_elimination 65.7421, best_party 54.5762, cost_aware 60.3267, diversity_selection 79.3724, dynamic_selection 551.9466, equal_weights 517.1461, exhaustive_selection 87.6094, forward_selection 93.6858, learned_weights 522.2089, stacking 467.1466, threshold 474.2446, top_k 108.7295 | 23285760 | – |
| 8 | – | – | 0.3930 | 97.2638 | – | 7618560 | – |
| 9 | – | – | 6.8046 | 333.1278 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
