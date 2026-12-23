# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33786 | 0.67288 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36762 | 0.70727 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36134 | 0.71583 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45513 | 0.74787 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40994 | 0.75623 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45749 | 0.74517 |
| 4 | unsw-nb15-multiclass | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29259 | 0.63209 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 7 | unsw-nb15-multiclass | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33332 | 0.67687 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40712 | 0.72465 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34339 | 0.69168 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38374 | 0.71441 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38982 | 0.71208 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39560 | 0.73635 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36808 | 0.69832 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37970 | 0.71444 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37727 | 0.72579 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46452 | 0.75288 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.41598 | 0.75419 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48766 | 0.75719 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.04881 | -0.04595 |
| 3 | backward_elimination | 2 | paired | +0.06620 | +0.02637 |
| 3 | best_party | 2 | paired | +0.06620 | +0.02637 |
| 3 | cost_aware | 2 | paired | +0.06620 | +0.02637 |
| 3 | diversity_selection | 2 | paired | +0.06620 | +0.02637 |
| 3 | dynamic_selection | 2 | paired | -0.02367 | -0.01153 |
| 3 | equal_weights | 2 | paired | -0.02995 | -0.00297 |
| 3 | exhaustive_selection | 2 | paired | +0.06620 | +0.02637 |
| 3 | forward_selection | 2 | paired | +0.06620 | +0.02637 |
| 3 | learned_weights | 2 | paired | +0.06384 | +0.02907 |
| 3 | stacking | 2 | paired | +0.01865 | +0.03744 |
| 3 | threshold | 2 | paired | +0.06620 | +0.02637 |
| 3 | top_k | 2 | paired | +0.06620 | +0.02637 |
| 4 | – | 6 | paired | -0.09196 | -0.08617 |
| 7 | – | 2 | paired | -0.05797 | -0.04193 |
| 8 | backward_elimination | 5 | paired | -0.01859 | -0.02051 |
| 8 | best_party | 5 | paired | +0.02045 | +0.00581 |
| 8 | cost_aware | 5 | paired | -0.01859 | -0.02051 |
| 8 | diversity_selection | 5 | paired | -0.01859 | -0.02051 |
| 8 | dynamic_selection | 5 | paired | -0.04328 | -0.02716 |
| 8 | equal_weights | 5 | paired | -0.00293 | -0.00442 |
| 8 | exhaustive_selection | 5 | paired | -0.01859 | -0.02051 |
| 8 | forward_selection | 5 | paired | -0.01859 | -0.02051 |
| 8 | learned_weights | 5 | paired | +0.00315 | -0.00675 |
| 8 | stacking | 5 | paired | +0.00893 | +0.01752 |
| 8 | threshold | 5 | paired | -0.01859 | -0.02051 |
| 8 | top_k | 5 | paired | -0.01859 | -0.02051 |
| 9 | backward_elimination | 6 | paired | +0.10311 | +0.03893 |
| 9 | best_party | 6 | paired | +0.10311 | +0.03893 |
| 9 | cost_aware | 6 | paired | +0.10311 | +0.03893 |
| 9 | diversity_selection | 6 | paired | +0.10311 | +0.03893 |
| 9 | dynamic_selection | 6 | paired | -0.00485 | -0.00382 |
| 9 | equal_weights | 6 | paired | -0.00728 | +0.00752 |
| 9 | exhaustive_selection | 6 | paired | +0.10311 | +0.03893 |
| 9 | forward_selection | 6 | paired | +0.10311 | +0.03893 |
| 9 | learned_weights | 6 | paired | +0.07997 | +0.03462 |
| 9 | stacking | 6 | paired | +0.03143 | +0.03593 |
| 9 | threshold | 6 | paired | +0.10311 | +0.03893 |
| 9 | top_k | 6 | paired | +0.10311 | +0.03893 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06325 | +0.02370 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04899 | +0.01898 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02393 | -0.01417 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01339 | +0.00005 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01967 | +0.03030 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06625 | -0.05802 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05024 | +0.01493 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2020 | 89.1845 | – | 3371008 | – |
| 2 | – | – | 0.8024 | 213.5306 | – | – | – |
| 3 | – | – | 1.8625 | – | backward_elimination 88.6351, best_party 93.3993, cost_aware 93.6805, diversity_selection 88.4732, dynamic_selection 271.0782, equal_weights 268.0328, exhaustive_selection 85.5697, forward_selection 90.2465, learned_weights 283.2060, stacking 263.8544, threshold 86.4032, top_k 84.9056 | 24002560 | – |
| 4 | – | – | 0.2659 | 98.6475 | – | 3436544 | – |
| 5 | – | – | 0.7496 | 217.6538 | – | – | – |
| 6 | – | – | 0.6365 | 216.4083 | – | – | – |
| 7 | – | – | 0.1621 | 90.7390 | – | 4612096 | – |
| 8 | – | – | 1.4279 | – | backward_elimination 176.0893, best_party 81.4333, cost_aware 128.1976, diversity_selection 131.7966, dynamic_selection 258.1186, equal_weights 260.8030, exhaustive_selection 179.1350, forward_selection 175.0869, learned_weights 257.5456, stacking 255.5246, threshold 170.3210, top_k 170.7011 | 25894912 | – |
| 9 | – | – | 1.8824 | – | backward_elimination 84.9952, best_party 86.9184, cost_aware 86.4906, diversity_selection 87.1672, dynamic_selection 253.0965, equal_weights 251.7330, exhaustive_selection 75.6369, forward_selection 60.5718, learned_weights 178.4051, stacking 240.0530, threshold 82.9488, top_k 80.1549 | 23564288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
