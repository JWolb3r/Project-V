# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87432 | 0.88296 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86801 | 0.87651 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87206 | 0.88063 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87145 | 0.88002 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87249 | 0.88108 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87149 | 0.88005 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89005 | 0.90053 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88793 | 0.89841 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88793 | 0.89841 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89005 | 0.90053 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88901 | 0.89949 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89260 | 0.90305 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89005 | 0.90053 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89005 | 0.90053 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88793 | 0.89841 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88605 | 0.89653 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88793 | 0.89841 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89005 | 0.90053 |
| 4 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 5 | unsw-nb15-binary | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88507 | 0.89357 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88417 | 0.89264 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88779 | 0.89634 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88428 | 0.89276 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88260 | 0.89105 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88793 | 0.89841 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00545 | -0.00544 |
| 2 | backward_elimination | 7 | paired | -0.00545 | -0.00544 |
| 2 | best_party | 7 | paired | -0.00545 | -0.00544 |
| 2 | cost_aware | 7 | paired | -0.00545 | -0.00544 |
| 2 | diversity_selection | 7 | paired | -0.00262 | -0.00253 |
| 2 | dynamic_selection | 7 | paired | -0.00893 | -0.00898 |
| 2 | equal_weights | 7 | paired | -0.00488 | -0.00486 |
| 2 | exhaustive_selection | 7 | paired | -0.00545 | -0.00544 |
| 2 | forward_selection | 7 | paired | -0.00545 | -0.00544 |
| 2 | learned_weights | 7 | paired | -0.00549 | -0.00548 |
| 2 | stacking | 7 | paired | -0.00445 | -0.00441 |
| 2 | threshold | 7 | paired | -0.00545 | -0.00544 |
| 2 | top_k | 7 | paired | -0.00545 | -0.00544 |
| 3 | backward_elimination | 4 | paired | +0.01063 | +0.01252 |
| 3 | best_party | 4 | paired | +0.00852 | +0.01041 |
| 3 | cost_aware | 4 | paired | +0.00852 | +0.01041 |
| 3 | diversity_selection | 4 | paired | +0.01063 | +0.01252 |
| 3 | dynamic_selection | 4 | paired | +0.00959 | +0.01149 |
| 3 | equal_weights | 4 | paired | +0.01318 | +0.01505 |
| 3 | exhaustive_selection | 4 | paired | +0.01063 | +0.01252 |
| 3 | forward_selection | 4 | paired | +0.01063 | +0.01252 |
| 3 | learned_weights | 4 | paired | +0.00852 | +0.01041 |
| 3 | stacking | 4 | paired | +0.00663 | +0.00853 |
| 3 | threshold | 4 | paired | +0.00852 | +0.01041 |
| 3 | top_k | 4 | paired | +0.01063 | +0.01252 |
| 5 | – | 8 | paired | -0.46805 | -0.20083 |
| 6 | backward_elimination | 8 | paired | +0.00957 | +0.00960 |
| 6 | best_party | 8 | paired | +0.00957 | +0.00960 |
| 6 | cost_aware | 8 | paired | +0.00957 | +0.00960 |
| 6 | diversity_selection | 8 | paired | +0.01204 | +0.01212 |
| 6 | dynamic_selection | 8 | paired | +0.01113 | +0.01119 |
| 6 | equal_weights | 8 | paired | +0.01476 | +0.01489 |
| 6 | exhaustive_selection | 8 | paired | +0.00957 | +0.00960 |
| 6 | forward_selection | 8 | paired | +0.00957 | +0.00960 |
| 6 | learned_weights | 8 | paired | +0.00957 | +0.00960 |
| 6 | stacking | 8 | paired | +0.01125 | +0.01132 |
| 6 | threshold | 8 | paired | +0.00957 | +0.00960 |
| 6 | top_k | 8 | paired | +0.00957 | +0.00960 |
| 9 | – | 4 | paired | +0.00852 | +0.01041 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00492 | +0.00556 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00393 | +0.00457 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00420 | +0.00485 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00492 | +0.00556 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15499 | -0.06529 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00492 | +0.00556 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00669 | +0.00737 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00448 | +0.00514 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00421 | +0.00486 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00492 | +0.00556 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00421 | +0.00486 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00769 | +0.00836 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00421 | +0.00486 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0431 | 2.1431 | – | 3559424 | – |
| 2 | – | – | 271.8938 | – | backward_elimination 1.5830, best_party 1.8699, cost_aware 1.5212, diversity_selection 3.0869, dynamic_selection 6.0007, equal_weights 5.4431, exhaustive_selection 1.4003, forward_selection 1.5856, learned_weights 4.2202, stacking 4.7479, threshold 1.7572, top_k 1.6712 | 23793664 | – |
| 3 | – | – | 124.0396 | – | backward_elimination 3.1769, best_party 1.9791, cost_aware 1.1252, diversity_selection 3.5724, dynamic_selection 4.6100, equal_weights 5.2031, exhaustive_selection 3.5965, forward_selection 4.6911, learned_weights 4.0329, stacking 4.3554, threshold 1.5082, top_k 2.7079 | 24391680 | – |
| 4 | – | – | 155.3489 | 2.4916 | – | – | – |
| 5 | – | – | 0.0411 | 1.5310 | – | 3448832 | – |
| 6 | – | – | 118.4531 | – | backward_elimination 1.8349, best_party 1.3888, cost_aware 1.6002, diversity_selection 3.4014, dynamic_selection 4.5492, equal_weights 3.9749, exhaustive_selection 1.6230, forward_selection 2.3283, learned_weights 4.3423, stacking 5.2941, threshold 1.2298, top_k 2.4508 | 24555520 | – |
| 7 | – | – | 161.2924 | 2.3852 | – | – | – |
| 8 | – | – | 146.1085 | 2.1427 | – | – | – |
| 9 | – | – | 0.0698 | 1.2723 | – | 3670016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
