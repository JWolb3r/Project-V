# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36515 | 0.71235 |
| 1 | forest-cover-type | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20327 | 0.63121 |
| 1 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43008 | 0.71768 |
| 1 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45563 | 0.73906 |
| 1 | forest-cover-type | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 1 | forest-cover-type | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42996 | 0.71755 |
| 2 | forest-cover-type | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.10975 | 0.48971 |
| 3 | forest-cover-type | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16880 | 0.50337 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36325 | 0.70314 |
| 6 | forest-cover-type | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25038 | 0.64297 |
| 6 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40941 | 0.70278 |
| 6 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48225 | 0.73077 |
| 6 | forest-cover-type | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 6 | forest-cover-type | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40937 | 0.70255 |
| 7 | forest-cover-type | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19753 | 0.53777 |
| 8 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 9 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |
| 9 | forest-cover-type | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |
| 9 | forest-cover-type | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |
| 9 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33471 | 0.67861 |
| 9 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31454 | 0.67561 |
| 9 | forest-cover-type | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25465 | 0.63806 |
| 9 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |
| 9 | forest-cover-type | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |
| 9 | forest-cover-type | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34473 | 0.68357 |
| 9 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40724 | 0.70348 |
| 9 | forest-cover-type | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |
| 9 | forest-cover-type | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34544 | 0.68266 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.08461 | -0.02812 |
| 1 | best_party | 4 | paired | +0.08461 | -0.02812 |
| 1 | cost_aware | 4 | paired | +0.08461 | -0.02812 |
| 1 | diversity_selection | 4 | paired | +0.08461 | -0.02812 |
| 1 | dynamic_selection | 4 | paired | +0.01980 | -0.03332 |
| 1 | equal_weights | 4 | paired | -0.14209 | -0.11446 |
| 1 | exhaustive_selection | 4 | paired | +0.08461 | -0.02812 |
| 1 | forward_selection | 4 | paired | +0.08461 | -0.02812 |
| 1 | learned_weights | 4 | paired | +0.08473 | -0.02799 |
| 1 | stacking | 4 | paired | +0.11028 | -0.00661 |
| 1 | threshold | 4 | paired | +0.08461 | -0.02812 |
| 1 | top_k | 4 | paired | +0.08461 | -0.02812 |
| 2 | – | 8 | paired | +0.01610 | +0.00211 |
| 3 | – | 5 | paired | -0.29638 | -0.30286 |
| 6 | backward_elimination | 8 | paired | +0.31572 | +0.21494 |
| 6 | best_party | 8 | paired | +0.31572 | +0.21494 |
| 6 | cost_aware | 8 | paired | +0.31572 | +0.21494 |
| 6 | diversity_selection | 8 | paired | +0.31572 | +0.21494 |
| 6 | dynamic_selection | 8 | paired | +0.26960 | +0.21554 |
| 6 | equal_weights | 8 | paired | +0.15672 | +0.15537 |
| 6 | exhaustive_selection | 8 | paired | +0.31572 | +0.21494 |
| 6 | forward_selection | 8 | paired | +0.31572 | +0.21494 |
| 6 | learned_weights | 8 | paired | +0.31576 | +0.21518 |
| 6 | stacking | 8 | paired | +0.38860 | +0.24317 |
| 6 | threshold | 8 | paired | +0.31572 | +0.21494 |
| 6 | top_k | 8 | paired | +0.31572 | +0.21494 |
| 7 | – | 4 | paired | -0.14782 | -0.20790 |
| 9 | backward_elimination | 5 | paired | -0.11973 | -0.12357 |
| 9 | best_party | 5 | paired | -0.11973 | -0.12357 |
| 9 | cost_aware | 5 | paired | -0.11973 | -0.12357 |
| 9 | diversity_selection | 5 | paired | -0.13047 | -0.12761 |
| 9 | dynamic_selection | 5 | paired | -0.15064 | -0.13062 |
| 9 | equal_weights | 5 | paired | -0.21053 | -0.16817 |
| 9 | exhaustive_selection | 5 | paired | -0.11973 | -0.12357 |
| 9 | forward_selection | 5 | paired | -0.11973 | -0.12357 |
| 9 | learned_weights | 5 | paired | -0.12044 | -0.12266 |
| 9 | stacking | 5 | paired | -0.05794 | -0.10275 |
| 9 | threshold | 5 | paired | -0.11973 | -0.12357 |
| 9 | top_k | 5 | paired | -0.11973 | -0.12357 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.14698 | +0.04460 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14270 | -0.16955 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09335 | +0.02151 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06530 | -0.04242 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08995 | +0.01974 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09353 | +0.02108 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04625 | +0.01720 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1772.6321 | – | backward_elimination 0.4557, best_party 0.3614, cost_aware 0.2903, diversity_selection 0.3182, dynamic_selection 1.4052, equal_weights 1.3322, exhaustive_selection 0.2943, forward_selection 0.3329, learned_weights 1.3631, stacking 1.4860, threshold 0.2817, top_k 0.2955 | 20754432 | – |
| 2 | – | – | 0.1452 | 0.7601 | – | 13463552 | – |
| 3 | – | – | 0.1540 | 0.6102 | – | 16494592 | – |
| 4 | – | – | 488.3226 | 0.7724 | – | – | – |
| 5 | – | – | 564.6396 | 0.7002 | – | – | – |
| 6 | – | – | 2462.8159 | – | backward_elimination 0.2797, best_party 0.3035, cost_aware 0.3163, diversity_selection 0.2753, dynamic_selection 1.3794, equal_weights 1.4734, exhaustive_selection 0.3573, forward_selection 0.3225, learned_weights 1.4608, stacking 1.7055, threshold 0.3194, top_k 0.3924 | 18755584 | – |
| 7 | – | – | 0.1621 | 0.7031 | – | 16756736 | – |
| 8 | – | – | 19.4109 | 0.8249 | – | – | – |
| 9 | – | – | 3700.7762 | – | backward_elimination 0.3242, best_party 0.3542, cost_aware 0.3087, diversity_selection 0.5521, dynamic_selection 1.4589, equal_weights 1.4097, exhaustive_selection 0.2653, forward_selection 0.3405, learned_weights 1.4624, stacking 1.9235, threshold 0.3948, top_k 0.3811 | 20430848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
