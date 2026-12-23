# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89683 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87842 | 0.99940 |
| 3 | credit-card-fraud | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.75940 | 0.99912 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81337 | 0.99923 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81337 | 0.99923 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 5 | credit-card-fraud | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 6 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 7 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84438 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87842 | 0.99940 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87842 | 0.99940 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84438 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84438 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84438 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88957 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87842 | 0.99940 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87842 | 0.99940 |
| 9 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01247 | -0.00007 |
| 1 | best_party | 7 | paired | -0.01247 | -0.00007 |
| 1 | cost_aware | 7 | paired | -0.01247 | -0.00007 |
| 1 | diversity_selection | 7 | paired | -0.01247 | -0.00007 |
| 1 | dynamic_selection | 7 | paired | -0.14016 | -0.00042 |
| 1 | equal_weights | 7 | paired | -0.02078 | -0.00009 |
| 1 | exhaustive_selection | 7 | paired | -0.01247 | -0.00007 |
| 1 | forward_selection | 7 | paired | -0.01247 | -0.00007 |
| 1 | learned_weights | 7 | paired | -0.00783 | -0.00005 |
| 1 | stacking | 7 | paired | -0.02384 | -0.00011 |
| 1 | threshold | 7 | paired | -0.01247 | -0.00007 |
| 1 | top_k | 7 | paired | -0.01247 | -0.00007 |
| 2 | – | 9 | paired | -0.02861 | -0.00014 |
| 3 | – | 7 | paired | -0.14526 | -0.00046 |
| 4 | backward_elimination | 6 | paired | -0.00391 | +0.00011 |
| 4 | best_party | 6 | paired | -0.07059 | -0.00016 |
| 4 | cost_aware | 6 | paired | -0.07059 | -0.00016 |
| 4 | diversity_selection | 6 | paired | -0.00391 | +0.00011 |
| 4 | dynamic_selection | 6 | paired | -0.05980 | -0.00007 |
| 4 | equal_weights | 6 | paired | -0.00391 | +0.00011 |
| 4 | exhaustive_selection | 6 | paired | -0.00391 | +0.00011 |
| 4 | forward_selection | 6 | paired | -0.00391 | +0.00011 |
| 4 | learned_weights | 6 | paired | -0.05376 | -0.00005 |
| 4 | stacking | 6 | paired | -0.05980 | -0.00007 |
| 4 | threshold | 6 | paired | -0.00391 | +0.00011 |
| 4 | top_k | 6 | paired | -0.00391 | +0.00011 |
| 5 | – | 6 | paired | -0.00008 | +0.00011 |
| 8 | backward_elimination | 9 | paired | -0.06265 | -0.00019 |
| 8 | best_party | 9 | paired | -0.02861 | -0.00014 |
| 8 | cost_aware | 9 | paired | -0.02861 | -0.00014 |
| 8 | diversity_selection | 9 | paired | -0.06265 | -0.00019 |
| 8 | dynamic_selection | 9 | paired | -0.40736 | -0.00086 |
| 8 | equal_weights | 9 | paired | -0.06508 | -0.00018 |
| 8 | exhaustive_selection | 9 | paired | -0.06265 | -0.00019 |
| 8 | forward_selection | 9 | paired | -0.06265 | -0.00019 |
| 8 | learned_weights | 9 | paired | -0.02588 | -0.00012 |
| 8 | stacking | 9 | paired | -0.01745 | -0.00007 |
| 8 | threshold | 9 | paired | -0.02861 | -0.00014 |
| 8 | top_k | 9 | paired | -0.02861 | -0.00014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02993 | -0.00005 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01500 | -0.00004 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02916 | -0.00008 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20244 | -0.00045 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03722 | -0.00012 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03370 | -0.00008 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03722 | -0.00012 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01500 | -0.00004 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05798 | -0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 405.3876 | – | backward_elimination 0.0868, best_party 0.1089, cost_aware 0.0733, diversity_selection 0.1043, dynamic_selection 0.3322, equal_weights 0.3054, exhaustive_selection 0.0985, forward_selection 0.0877, learned_weights 0.2710, stacking 0.2886, threshold 0.1944, top_k 0.0989 | 9793536 | – |
| 2 | – | – | 0.0415 | 0.2396 | – | 8003584 | – |
| 3 | – | – | 0.0274 | 0.1686 | – | 9359360 | – |
| 4 | – | – | 318.9880 | – | backward_elimination 0.2585, best_party 0.0803, cost_aware 0.0998, diversity_selection 0.2572, dynamic_selection 0.2978, equal_weights 0.2844, exhaustive_selection 0.3181, forward_selection 0.3056, learned_weights 0.2926, stacking 0.2903, threshold 0.2933, top_k 0.2937 | 9146368 | – |
| 5 | – | – | 0.0388 | 0.2331 | – | 9428992 | – |
| 6 | – | – | 10.5372 | 0.1716 | – | – | – |
| 7 | – | – | 15.7709 | 0.2106 | – | – | – |
| 8 | – | – | 444.0207 | – | backward_elimination 0.1982, best_party 0.0810, cost_aware 0.0778, diversity_selection 0.1985, dynamic_selection 0.2542, equal_weights 0.2935, exhaustive_selection 0.1668, forward_selection 0.1621, learned_weights 0.3086, stacking 0.2879, threshold 0.0812, top_k 0.0800 | 10170368 | – |
| 9 | – | – | 41.6571 | 0.2181 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
