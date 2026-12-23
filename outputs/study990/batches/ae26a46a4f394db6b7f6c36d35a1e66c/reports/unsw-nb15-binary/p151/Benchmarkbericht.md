# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 2 | unsw-nb15-binary | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88190 | 0.89096 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87982 | 0.88879 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88190 | 0.89096 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87156 | 0.88039 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87414 | 0.88295 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88190 | 0.89096 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87091 | 0.87974 |
| 4 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 5 | unsw-nb15-binary | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 6 | unsw-nb15-binary | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72222 | 0.72449 |
| 7 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87189 | 0.88077 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86899 | 0.87778 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86899 | 0.87778 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87189 | 0.88077 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86899 | 0.87778 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87189 | 0.88077 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87189 | 0.88077 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87189 | 0.88077 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86899 | 0.87777 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87097 | 0.87982 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86899 | 0.87778 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87189 | 0.88077 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87736 | 0.88573 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89390 | 0.90257 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89390 | 0.90257 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87736 | 0.88573 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89395 | 0.90282 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87736 | 0.88573 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87736 | 0.88573 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87736 | 0.88573 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89389 | 0.90256 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89446 | 0.90331 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89390 | 0.90257 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87736 | 0.88573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00603 | -0.00575 |
| 3 | backward_elimination | 4 | paired | -0.00603 | -0.00575 |
| 3 | best_party | 4 | paired | -0.00603 | -0.00575 |
| 3 | cost_aware | 4 | paired | -0.00603 | -0.00575 |
| 3 | diversity_selection | 4 | paired | +0.00496 | +0.00547 |
| 3 | dynamic_selection | 4 | paired | +0.00288 | +0.00330 |
| 3 | equal_weights | 4 | paired | +0.00496 | +0.00547 |
| 3 | exhaustive_selection | 4 | paired | -0.00603 | -0.00575 |
| 3 | forward_selection | 4 | paired | -0.00603 | -0.00575 |
| 3 | learned_weights | 4 | paired | -0.00538 | -0.00510 |
| 3 | stacking | 4 | paired | -0.00280 | -0.00254 |
| 3 | threshold | 4 | paired | +0.00496 | +0.00547 |
| 3 | top_k | 4 | paired | -0.00603 | -0.00575 |
| 5 | – | 1 | paired | -0.47443 | -0.20738 |
| 6 | – | 7 | paired | -0.15082 | -0.15696 |
| 8 | backward_elimination | 1 | paired | -0.00753 | -0.00723 |
| 8 | best_party | 1 | paired | -0.01042 | -0.01023 |
| 8 | cost_aware | 1 | paired | -0.01042 | -0.01023 |
| 8 | diversity_selection | 1 | paired | -0.00753 | -0.00723 |
| 8 | dynamic_selection | 1 | paired | -0.01042 | -0.01023 |
| 8 | equal_weights | 1 | paired | -0.00753 | -0.00723 |
| 8 | exhaustive_selection | 1 | paired | -0.00753 | -0.00723 |
| 8 | forward_selection | 1 | paired | -0.00753 | -0.00723 |
| 8 | learned_weights | 1 | paired | -0.01043 | -0.01023 |
| 8 | stacking | 1 | paired | -0.00845 | -0.00818 |
| 8 | threshold | 1 | paired | -0.01042 | -0.01023 |
| 8 | top_k | 1 | paired | -0.00753 | -0.00723 |
| 9 | backward_elimination | 7 | paired | +0.00433 | +0.00428 |
| 9 | best_party | 7 | paired | +0.02087 | +0.02112 |
| 9 | cost_aware | 7 | paired | +0.02087 | +0.02112 |
| 9 | diversity_selection | 7 | paired | +0.00433 | +0.00428 |
| 9 | dynamic_selection | 7 | paired | +0.02092 | +0.02137 |
| 9 | equal_weights | 7 | paired | +0.00433 | +0.00428 |
| 9 | exhaustive_selection | 7 | paired | +0.00433 | +0.00428 |
| 9 | forward_selection | 7 | paired | +0.00433 | +0.00428 |
| 9 | learned_weights | 7 | paired | +0.02086 | +0.02111 |
| 9 | stacking | 7 | paired | +0.02143 | +0.02186 |
| 9 | threshold | 7 | paired | +0.02087 | +0.02112 |
| 9 | top_k | 7 | paired | +0.00433 | +0.00428 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00059 | +0.00084 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00308 | -0.00290 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.21043 | -0.12336 |
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00339 | +0.00371 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00308 | -0.00290 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00059 | +0.00084 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00446 | +0.00482 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00147 | +0.00172 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00513 | +0.00546 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00308 | -0.00290 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00168 | +0.00193 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00308 | -0.00290 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00147 | +0.00172 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 114.4663 | 1.5249 | – | – | – |
| 2 | – | – | 0.0843 | 1.2427 | – | 4022272 | – |
| 3 | – | – | 198.7154 | – | backward_elimination 1.3696, best_party 1.8249, cost_aware 1.8512, diversity_selection 4.5307, dynamic_selection 4.5446, equal_weights 3.1286, exhaustive_selection 1.3446, forward_selection 2.0476, learned_weights 4.0133, stacking 3.1441, threshold 3.3003, top_k 1.9319 | 25300992 | – |
| 4 | – | – | 159.7012 | 1.5426 | – | – | – |
| 5 | – | – | 0.1401 | 1.9683 | – | 2830336 | – |
| 6 | – | – | 0.1283 | 2.1409 | – | 2891776 | – |
| 7 | – | – | 151.6274 | 1.9137 | – | – | – |
| 8 | – | – | 114.5278 | – | backward_elimination 3.3684, best_party 1.9411, cost_aware 2.5928, diversity_selection 3.2569, dynamic_selection 3.6292, equal_weights 3.8198, exhaustive_selection 3.1504, forward_selection 2.8162, learned_weights 4.1655, stacking 3.5402, threshold 1.2407, top_k 3.4220 | 23973888 | – |
| 9 | – | – | 266.8319 | – | backward_elimination 5.0523, best_party 1.3004, cost_aware 1.9629, diversity_selection 2.3512, dynamic_selection 2.9970, equal_weights 3.3233, exhaustive_selection 3.6226, forward_selection 3.8219, learned_weights 3.5278, stacking 3.2216, threshold 2.3586, top_k 3.0319 | 26128384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
