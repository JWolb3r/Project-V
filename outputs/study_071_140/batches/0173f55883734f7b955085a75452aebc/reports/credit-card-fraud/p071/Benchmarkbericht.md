# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79710 | 0.99921 |
| 3 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 4 | credit-card-fraud | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88697 | 0.99951 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01979 | -0.00007 |
| 2 | – | 3 | paired | -0.10437 | -0.00035 |
| 4 | – | 7 | paired | -0.00989 | -0.00004 |
| 5 | backward_elimination | 3 | paired | -0.00475 | -0.00002 |
| 5 | best_party | 3 | paired | -0.00475 | -0.00002 |
| 5 | cost_aware | 3 | paired | -0.00475 | -0.00002 |
| 5 | diversity_selection | 3 | paired | -0.00475 | -0.00002 |
| 5 | dynamic_selection | 3 | paired | -0.03185 | -0.00011 |
| 5 | equal_weights | 3 | paired | -0.04027 | -0.00014 |
| 5 | exhaustive_selection | 3 | paired | -0.00475 | -0.00002 |
| 5 | forward_selection | 3 | paired | -0.00475 | -0.00002 |
| 5 | learned_weights | 3 | paired | -0.01449 | -0.00005 |
| 5 | stacking | 3 | paired | -0.02455 | -0.00009 |
| 5 | threshold | 3 | paired | -0.04027 | -0.00014 |
| 5 | top_k | 3 | paired | -0.00475 | -0.00002 |
| 6 | backward_elimination | 7 | paired | -0.00989 | -0.00004 |
| 6 | best_party | 7 | paired | -0.00989 | -0.00004 |
| 6 | cost_aware | 7 | paired | -0.00989 | -0.00004 |
| 6 | diversity_selection | 7 | paired | -0.00989 | -0.00004 |
| 6 | dynamic_selection | 7 | paired | -0.09300 | -0.00028 |
| 6 | equal_weights | 7 | paired | -0.06773 | -0.00021 |
| 6 | exhaustive_selection | 7 | paired | -0.00989 | -0.00004 |
| 6 | forward_selection | 7 | paired | -0.00989 | -0.00004 |
| 6 | learned_weights | 7 | paired | -0.00676 | -0.00002 |
| 6 | stacking | 7 | paired | -0.03068 | -0.00011 |
| 6 | threshold | 7 | paired | -0.02012 | -0.00007 |
| 6 | top_k | 7 | paired | -0.00989 | -0.00004 |
| 8 | backward_elimination | 9 | paired | -0.01979 | -0.00007 |
| 8 | best_party | 9 | paired | -0.01979 | -0.00007 |
| 8 | cost_aware | 9 | paired | -0.01979 | -0.00007 |
| 8 | diversity_selection | 9 | paired | -0.01979 | -0.00007 |
| 8 | dynamic_selection | 9 | paired | -0.05204 | -0.00018 |
| 8 | equal_weights | 9 | paired | -0.04644 | -0.00016 |
| 8 | exhaustive_selection | 9 | paired | -0.01979 | -0.00007 |
| 8 | forward_selection | 9 | paired | -0.01979 | -0.00007 |
| 8 | learned_weights | 9 | paired | -0.03019 | -0.00011 |
| 8 | stacking | 9 | paired | -0.03551 | -0.00012 |
| 8 | threshold | 9 | paired | -0.04644 | -0.00016 |
| 8 | top_k | 9 | paired | -0.01979 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01714 | -0.00006 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05148 | -0.00017 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03025 | -0.00011 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05897 | -0.00019 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04468 | -0.00015 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03561 | -0.00012 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0166 | 0.1934 | – | – | – |
| 2 | – | – | 0.0169 | 0.1897 | – | – | – |
| 3 | – | – | 60.5971 | 0.2001 | – | – | – |
| 4 | – | – | 0.0192 | 0.2215 | – | – | – |
| 5 | – | – | 110.5692 | – | backward_elimination 0.1462, best_party 0.1403, cost_aware 0.1414, diversity_selection 0.1414, dynamic_selection 0.4730, equal_weights 0.4466, exhaustive_selection 0.1448, forward_selection 0.1424, learned_weights 0.4488, stacking 0.4432, threshold 0.4469, top_k 0.1470 | – | – |
| 6 | – | – | 105.6963 | – | backward_elimination 0.1734, best_party 0.1549, cost_aware 0.1497, diversity_selection 0.1490, dynamic_selection 0.4428, equal_weights 0.5391, exhaustive_selection 0.1549, forward_selection 0.1534, learned_weights 0.4414, stacking 0.4528, threshold 0.3377, top_k 0.1556 | – | – |
| 7 | – | – | 56.7474 | 0.1705 | – | – | – |
| 8 | – | – | 98.3023 | – | backward_elimination 0.2979, best_party 0.1547, cost_aware 0.1584, diversity_selection 0.2996, dynamic_selection 0.4465, equal_weights 0.4839, exhaustive_selection 0.3030, forward_selection 0.3027, learned_weights 0.4542, stacking 0.4450, threshold 0.4965, top_k 0.3021 | – | – |
| 9 | – | – | 58.4396 | 0.1638 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
