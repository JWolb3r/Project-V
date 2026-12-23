# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86535 | 0.99932 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86535 | 0.99932 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83311 | 0.99912 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82872 | 0.99909 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.03123 | -0.00012 |
| 4 | backward_elimination | 8 | paired | -0.02921 | -0.00009 |
| 4 | best_party | 8 | paired | -0.04168 | -0.00023 |
| 4 | cost_aware | 8 | paired | -0.04168 | -0.00023 |
| 4 | diversity_selection | 8 | paired | -0.02921 | -0.00009 |
| 4 | dynamic_selection | 8 | paired | -0.02921 | -0.00009 |
| 4 | equal_weights | 8 | paired | -0.02921 | -0.00009 |
| 4 | exhaustive_selection | 8 | paired | -0.02921 | -0.00009 |
| 4 | forward_selection | 8 | paired | -0.02921 | -0.00009 |
| 4 | learned_weights | 8 | paired | -0.02921 | -0.00009 |
| 4 | stacking | 8 | paired | -0.02921 | -0.00009 |
| 4 | threshold | 8 | paired | -0.02921 | -0.00009 |
| 4 | top_k | 8 | paired | -0.02921 | -0.00009 |
| 5 | backward_elimination | 2 | paired | -0.01969 | +0.00005 |
| 5 | best_party | 2 | paired | -0.05084 | -0.00026 |
| 5 | cost_aware | 2 | paired | -0.01969 | +0.00005 |
| 5 | diversity_selection | 2 | paired | -0.01969 | +0.00005 |
| 5 | dynamic_selection | 2 | paired | -0.01969 | +0.00005 |
| 5 | equal_weights | 2 | paired | -0.01969 | +0.00005 |
| 5 | exhaustive_selection | 2 | paired | -0.01969 | +0.00005 |
| 5 | forward_selection | 2 | paired | -0.01969 | +0.00005 |
| 5 | learned_weights | 2 | paired | -0.01969 | +0.00005 |
| 5 | stacking | 2 | paired | -0.01969 | +0.00005 |
| 5 | threshold | 2 | paired | -0.01969 | +0.00005 |
| 5 | top_k | 2 | paired | -0.01969 | +0.00005 |
| 6 | – | 2 | paired | -0.05523 | -0.00030 |
| 7 | backward_elimination | 3 | paired | -0.00319 | -0.00002 |
| 7 | best_party | 3 | paired | -0.01589 | -0.00007 |
| 7 | cost_aware | 3 | paired | -0.01589 | -0.00007 |
| 7 | diversity_selection | 3 | paired | -0.00319 | -0.00002 |
| 7 | dynamic_selection | 3 | paired | -0.00961 | -0.00004 |
| 7 | equal_weights | 3 | paired | -0.00319 | -0.00002 |
| 7 | exhaustive_selection | 3 | paired | -0.00319 | -0.00002 |
| 7 | forward_selection | 3 | paired | -0.00319 | -0.00002 |
| 7 | learned_weights | 3 | paired | -0.01107 | -0.00005 |
| 7 | stacking | 3 | paired | -0.00961 | -0.00004 |
| 7 | threshold | 3 | paired | -0.00319 | -0.00002 |
| 7 | top_k | 3 | paired | -0.00319 | -0.00002 |
| 9 | – | 3 | paired | -0.01589 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03412 | -0.00016 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01999 | -0.00003 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02575 | -0.00008 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01950 | -0.00002 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01950 | -0.00002 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03614 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0291 | 0.2122 | – | 9326592 | – |
| 2 | – | – | 11.5567 | 0.2671 | – | – | – |
| 3 | – | – | 15.9382 | 0.2245 | – | – | – |
| 4 | – | – | 238.2437 | – | backward_elimination 0.2752, best_party 0.1013, cost_aware 0.0995, diversity_selection 0.2628, dynamic_selection 0.1939, equal_weights 0.2743, exhaustive_selection 0.2754, forward_selection 0.2724, learned_weights 0.2673, stacking 0.2991, threshold 0.2375, top_k 0.2603 | 9760768 | – |
| 5 | – | – | 229.4251 | – | backward_elimination 0.2674, best_party 0.1132, cost_aware 0.2506, diversity_selection 0.1929, dynamic_selection 0.2990, equal_weights 0.2584, exhaustive_selection 0.3057, forward_selection 0.2605, learned_weights 0.2494, stacking 0.2141, threshold 0.2818, top_k 0.2408 | 9654272 | – |
| 6 | – | – | 0.0380 | 0.2382 | – | 6619136 | – |
| 7 | – | – | 147.0529 | – | backward_elimination 0.2679, best_party 0.0924, cost_aware 0.1035, diversity_selection 0.3051, dynamic_selection 0.2319, equal_weights 0.1885, exhaustive_selection 0.1869, forward_selection 0.2081, learned_weights 0.2353, stacking 0.2521, threshold 0.2653, top_k 0.2482 | 10235904 | – |
| 8 | – | – | 40.8641 | 0.2301 | – | – | – |
| 9 | – | – | 0.0406 | 0.2741 | – | 6782976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
