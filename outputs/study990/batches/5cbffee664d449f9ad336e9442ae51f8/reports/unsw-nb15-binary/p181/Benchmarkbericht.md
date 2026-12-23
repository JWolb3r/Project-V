# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85557 | 0.86449 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85557 | 0.86449 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88311 | 0.89232 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86195 | 0.87074 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87209 | 0.88118 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85739 | 0.86587 |
| 2 | unsw-nb15-binary | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85557 | 0.86449 |
| 3 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86976 | 0.87906 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86976 | 0.87906 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88630 | 0.89576 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87930 | 0.88827 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88242 | 0.89160 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87214 | 0.88070 |
| 5 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 6 | unsw-nb15-binary | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86976 | 0.87906 |
| 7 | unsw-nb15-binary | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86167 | 0.87189 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86562 | 0.87414 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87345 | 0.88239 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86562 | 0.87414 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88010 | 0.88939 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86562 | 0.87414 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86979 | 0.87892 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00850 | -0.00912 |
| 1 | best_party | 8 | paired | -0.01032 | -0.01050 |
| 1 | cost_aware | 8 | paired | -0.01032 | -0.01050 |
| 1 | diversity_selection | 8 | paired | -0.00850 | -0.00912 |
| 1 | dynamic_selection | 8 | paired | +0.01721 | +0.01733 |
| 1 | equal_weights | 8 | paired | -0.00850 | -0.00912 |
| 1 | exhaustive_selection | 8 | paired | -0.00850 | -0.00912 |
| 1 | forward_selection | 8 | paired | -0.00850 | -0.00912 |
| 1 | learned_weights | 8 | paired | -0.00394 | -0.00424 |
| 1 | stacking | 8 | paired | +0.00620 | +0.00619 |
| 1 | threshold | 8 | paired | -0.00850 | -0.00912 |
| 1 | top_k | 8 | paired | -0.00850 | -0.00912 |
| 2 | – | 8 | paired | -0.01032 | -0.01050 |
| 4 | backward_elimination | 5 | paired | +0.00648 | +0.00593 |
| 4 | best_party | 5 | paired | +0.00410 | +0.00428 |
| 4 | cost_aware | 5 | paired | +0.00410 | +0.00428 |
| 4 | diversity_selection | 5 | paired | +0.00648 | +0.00593 |
| 4 | dynamic_selection | 5 | paired | +0.02064 | +0.02099 |
| 4 | equal_weights | 5 | paired | +0.00648 | +0.00593 |
| 4 | exhaustive_selection | 5 | paired | +0.00648 | +0.00593 |
| 4 | forward_selection | 5 | paired | +0.00648 | +0.00593 |
| 4 | learned_weights | 5 | paired | +0.01364 | +0.01350 |
| 4 | stacking | 5 | paired | +0.01676 | +0.01682 |
| 4 | threshold | 5 | paired | +0.00648 | +0.00593 |
| 4 | top_k | 5 | paired | +0.00648 | +0.00593 |
| 6 | – | 5 | paired | +0.00410 | +0.00428 |
| 7 | – | 3 | paired | -0.00343 | -0.00232 |
| 9 | backward_elimination | 3 | paired | +0.00469 | +0.00471 |
| 9 | best_party | 3 | paired | +0.00469 | +0.00471 |
| 9 | cost_aware | 3 | paired | +0.00469 | +0.00471 |
| 9 | diversity_selection | 3 | paired | +0.00052 | -0.00007 |
| 9 | dynamic_selection | 3 | paired | +0.00835 | +0.00818 |
| 9 | equal_weights | 3 | paired | +0.00052 | -0.00007 |
| 9 | exhaustive_selection | 3 | paired | +0.00469 | +0.00471 |
| 9 | forward_selection | 3 | paired | +0.00469 | +0.00471 |
| 9 | learned_weights | 3 | paired | +0.00469 | +0.00471 |
| 9 | stacking | 3 | paired | +0.01500 | +0.01518 |
| 9 | threshold | 3 | paired | +0.00052 | -0.00007 |
| 9 | top_k | 3 | paired | +0.00469 | +0.00471 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00051 | -0.00050 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00051 | -0.00050 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00089 | +0.00050 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01266 | +0.01273 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00050 | -0.00109 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00089 | +0.00050 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00089 | +0.00050 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00285 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01540 | +0.01550 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00050 | -0.00109 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00089 | +0.00050 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00050 | -0.00109 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00479 | +0.00465 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0569 | – | backward_elimination 252.4811, best_party 122.1844, cost_aware 115.1745, diversity_selection 237.7928, dynamic_selection 232.6211, equal_weights 248.0964, exhaustive_selection 243.4569, forward_selection 234.1395, learned_weights 233.4499, stacking 239.7183, threshold 248.9562, top_k 250.0019 | 24592384 | – |
| 2 | – | – | 0.2264 | 120.2672 | – | 3489792 | – |
| 3 | – | – | 0.7192 | 204.5086 | – | – | – |
| 4 | – | – | 0.9596 | – | backward_elimination 238.9916, best_party 128.3989, cost_aware 131.3728, diversity_selection 245.0459, dynamic_selection 254.0443, equal_weights 254.3857, exhaustive_selection 238.9121, forward_selection 242.2239, learned_weights 244.8449, stacking 238.5545, threshold 243.4382, top_k 241.8214 | 27164672 | – |
| 5 | – | – | 0.4882 | 197.8331 | – | – | – |
| 6 | – | – | 0.2265 | 120.1235 | – | 2940928 | – |
| 7 | – | – | 0.2069 | 119.8325 | – | 3239936 | – |
| 8 | – | – | 0.6211 | 193.8416 | – | – | – |
| 9 | – | – | 1.2489 | – | backward_elimination 105.1311, best_party 117.1976, cost_aware 117.1304, diversity_selection 246.1967, dynamic_selection 232.6482, equal_weights 257.8521, exhaustive_selection 122.0134, forward_selection 119.4651, learned_weights 237.3593, stacking 234.7148, threshold 241.2388, top_k 114.4975 | 23629824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
