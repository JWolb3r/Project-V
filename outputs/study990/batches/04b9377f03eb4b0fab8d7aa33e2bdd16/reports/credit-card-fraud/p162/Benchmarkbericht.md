# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87842 | 0.99940 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84438 | 0.99935 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87842 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87842 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84438 | 0.99935 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84438 | 0.99935 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84438 | 0.99935 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88957 | 0.99947 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87842 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87842 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.75940 | 0.99912 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81337 | 0.99923 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81337 | 0.99923 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02861 | -0.00014 |
| 2 | backward_elimination | 4 | paired | -0.01247 | -0.00007 |
| 2 | best_party | 4 | paired | -0.01247 | -0.00007 |
| 2 | cost_aware | 4 | paired | -0.01247 | -0.00007 |
| 2 | diversity_selection | 4 | paired | -0.01247 | -0.00007 |
| 2 | dynamic_selection | 4 | paired | -0.14016 | -0.00042 |
| 2 | equal_weights | 4 | paired | -0.02078 | -0.00009 |
| 2 | exhaustive_selection | 4 | paired | -0.01247 | -0.00007 |
| 2 | forward_selection | 4 | paired | -0.01247 | -0.00007 |
| 2 | learned_weights | 4 | paired | -0.00783 | -0.00005 |
| 2 | stacking | 4 | paired | -0.02384 | -0.00011 |
| 2 | threshold | 4 | paired | -0.01247 | -0.00007 |
| 2 | top_k | 4 | paired | -0.01247 | -0.00007 |
| 5 | backward_elimination | 7 | paired | -0.06265 | -0.00019 |
| 5 | best_party | 7 | paired | -0.02861 | -0.00014 |
| 5 | cost_aware | 7 | paired | -0.02861 | -0.00014 |
| 5 | diversity_selection | 7 | paired | -0.06265 | -0.00019 |
| 5 | dynamic_selection | 7 | paired | -0.40736 | -0.00086 |
| 5 | equal_weights | 7 | paired | -0.06508 | -0.00018 |
| 5 | exhaustive_selection | 7 | paired | -0.06265 | -0.00019 |
| 5 | forward_selection | 7 | paired | -0.06265 | -0.00019 |
| 5 | learned_weights | 7 | paired | -0.02588 | -0.00012 |
| 5 | stacking | 7 | paired | -0.01745 | -0.00007 |
| 5 | threshold | 7 | paired | -0.02861 | -0.00014 |
| 5 | top_k | 7 | paired | -0.02861 | -0.00014 |
| 6 | – | 4 | paired | -0.14526 | -0.00046 |
| 8 | backward_elimination | 3 | paired | -0.00391 | +0.00011 |
| 8 | best_party | 3 | paired | -0.07059 | -0.00016 |
| 8 | cost_aware | 3 | paired | -0.07059 | -0.00016 |
| 8 | diversity_selection | 3 | paired | -0.00391 | +0.00011 |
| 8 | dynamic_selection | 3 | paired | -0.05980 | -0.00007 |
| 8 | equal_weights | 3 | paired | -0.00391 | +0.00011 |
| 8 | exhaustive_selection | 3 | paired | -0.00391 | +0.00011 |
| 8 | forward_selection | 3 | paired | -0.00391 | +0.00011 |
| 8 | learned_weights | 3 | paired | -0.05376 | -0.00005 |
| 8 | stacking | 3 | paired | -0.05980 | -0.00007 |
| 8 | threshold | 3 | paired | -0.00391 | +0.00011 |
| 8 | top_k | 3 | paired | -0.00391 | +0.00011 |
| 9 | – | 3 | paired | -0.00008 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02916 | -0.00008 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05798 | -0.00016 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01500 | -0.00004 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03722 | -0.00012 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02993 | -0.00005 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03370 | -0.00008 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20244 | -0.00045 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03722 | -0.00012 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01500 | -0.00004 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02635 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0320 | 0.1984 | – | 9613312 | – |
| 2 | – | – | 405.4377 | – | backward_elimination 0.1065, best_party 0.1143, cost_aware 0.1028, diversity_selection 0.0828, dynamic_selection 0.3254, equal_weights 0.2932, exhaustive_selection 0.1309, forward_selection 0.1091, learned_weights 0.2357, stacking 0.2482, threshold 0.1623, top_k 0.0943 | 9867264 | – |
| 3 | – | – | 10.5388 | 0.2159 | – | – | – |
| 4 | – | – | 15.5372 | 0.2998 | – | – | – |
| 5 | – | – | 442.5955 | – | backward_elimination 0.2217, best_party 0.1175, cost_aware 0.0901, diversity_selection 0.1682, dynamic_selection 0.3248, equal_weights 0.3057, exhaustive_selection 0.1901, forward_selection 0.2114, learned_weights 0.3051, stacking 0.2466, threshold 0.1030, top_k 0.0932 | 10039296 | – |
| 6 | – | – | 0.0323 | 0.1921 | – | 9588736 | – |
| 7 | – | – | 40.5242 | 0.2808 | – | – | – |
| 8 | – | – | 314.0563 | – | backward_elimination 0.3102, best_party 0.0977, cost_aware 0.0954, diversity_selection 0.2549, dynamic_selection 0.2897, equal_weights 0.2437, exhaustive_selection 0.2435, forward_selection 0.2905, learned_weights 0.2376, stacking 0.2439, threshold 0.2718, top_k 0.2458 | 9216000 | – |
| 9 | – | – | 0.0320 | 0.2408 | – | 6754304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
