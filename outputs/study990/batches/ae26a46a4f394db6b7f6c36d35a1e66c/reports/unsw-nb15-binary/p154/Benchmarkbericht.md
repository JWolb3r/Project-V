# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40498 | 0.68062 |
| 2 | unsw-nb15-binary | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74211 | 0.74532 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88413 | 0.89533 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88413 | 0.89533 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88316 | 0.89354 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88425 | 0.89539 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87846 | 0.88878 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88626 | 0.89674 |
| 4 | unsw-nb15-binary | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88413 | 0.89533 |
| 5 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72776 | 0.73021 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72749 | 0.72993 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72749 | 0.72993 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72776 | 0.73021 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72749 | 0.72993 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72776 | 0.73021 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72776 | 0.73021 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72776 | 0.73021 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72749 | 0.72993 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72808 | 0.73055 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72749 | 0.72993 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72776 | 0.73021 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74244 | 0.74577 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74211 | 0.74532 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74211 | 0.74532 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74244 | 0.74577 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74211 | 0.74532 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74244 | 0.74577 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74244 | 0.74577 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74244 | 0.74577 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74211 | 0.74532 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74188 | 0.74529 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74211 | 0.74532 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74244 | 0.74577 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.46805 | -0.20083 |
| 2 | – | 5 | paired | -0.13731 | -0.14268 |
| 3 | backward_elimination | 6 | paired | +0.00932 | +0.01125 |
| 3 | best_party | 6 | paired | +0.00719 | +0.00984 |
| 3 | cost_aware | 6 | paired | +0.00719 | +0.00984 |
| 3 | diversity_selection | 6 | paired | +0.00932 | +0.01125 |
| 3 | dynamic_selection | 6 | paired | +0.00622 | +0.00805 |
| 3 | equal_weights | 6 | paired | +0.00932 | +0.01125 |
| 3 | exhaustive_selection | 6 | paired | +0.00932 | +0.01125 |
| 3 | forward_selection | 6 | paired | +0.00932 | +0.01125 |
| 3 | learned_weights | 6 | paired | +0.00731 | +0.00990 |
| 3 | stacking | 6 | paired | +0.00152 | +0.00329 |
| 3 | threshold | 6 | paired | +0.00932 | +0.01125 |
| 3 | top_k | 6 | paired | +0.00932 | +0.01125 |
| 4 | – | 6 | paired | +0.00719 | +0.00984 |
| 7 | backward_elimination | 9 | paired | -0.14528 | -0.15124 |
| 7 | best_party | 9 | paired | -0.14554 | -0.15152 |
| 7 | cost_aware | 9 | paired | -0.14554 | -0.15152 |
| 7 | diversity_selection | 9 | paired | -0.14528 | -0.15124 |
| 7 | dynamic_selection | 9 | paired | -0.14554 | -0.15152 |
| 7 | equal_weights | 9 | paired | -0.14528 | -0.15124 |
| 7 | exhaustive_selection | 9 | paired | -0.14528 | -0.15124 |
| 7 | forward_selection | 9 | paired | -0.14528 | -0.15124 |
| 7 | learned_weights | 9 | paired | -0.14554 | -0.15152 |
| 7 | stacking | 9 | paired | -0.14496 | -0.15089 |
| 7 | threshold | 9 | paired | -0.14554 | -0.15152 |
| 7 | top_k | 9 | paired | -0.14528 | -0.15124 |
| 8 | backward_elimination | 5 | paired | -0.13698 | -0.14223 |
| 8 | best_party | 5 | paired | -0.13731 | -0.14268 |
| 8 | cost_aware | 5 | paired | -0.13731 | -0.14268 |
| 8 | diversity_selection | 5 | paired | -0.13698 | -0.14223 |
| 8 | dynamic_selection | 5 | paired | -0.13731 | -0.14268 |
| 8 | equal_weights | 5 | paired | -0.13698 | -0.14223 |
| 8 | exhaustive_selection | 5 | paired | -0.13698 | -0.14223 |
| 8 | forward_selection | 5 | paired | -0.13698 | -0.14223 |
| 8 | learned_weights | 5 | paired | -0.13731 | -0.14268 |
| 8 | stacking | 5 | paired | -0.13754 | -0.14271 |
| 8 | threshold | 5 | paired | -0.13731 | -0.14268 |
| 8 | top_k | 5 | paired | -0.13698 | -0.14223 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09098 | -0.09407 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09189 | -0.09479 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09366 | -0.09677 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09098 | -0.09407 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09221 | -0.09538 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19939 | -0.11122 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09098 | -0.09407 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09189 | -0.09479 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09185 | -0.09477 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09098 | -0.09407 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09098 | -0.09407 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09118 | -0.09432 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09098 | -0.09407 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1237 | 0.7900 | – | 3395584 | – |
| 2 | – | – | 0.0758 | 0.8888 | – | 3997696 | – |
| 3 | – | – | 202.4307 | – | backward_elimination 2.5212, best_party 1.6715, cost_aware 1.8193, diversity_selection 2.4026, dynamic_selection 2.3081, equal_weights 2.5899, exhaustive_selection 2.0862, forward_selection 2.3007, learned_weights 2.4241, stacking 3.3458, threshold 3.3436, top_k 2.5440 | 24244224 | – |
| 4 | – | – | 0.0941 | 1.7502 | – | 4030464 | – |
| 5 | – | – | 115.6461 | 1.6528 | – | – | – |
| 6 | – | – | 179.0099 | 2.0407 | – | – | – |
| 7 | – | – | 179.3104 | – | backward_elimination 3.5676, best_party 1.5846, cost_aware 2.5930, diversity_selection 2.4258, dynamic_selection 2.5810, equal_weights 2.1038, exhaustive_selection 2.5366, forward_selection 3.1226, learned_weights 2.5226, stacking 2.2003, threshold 1.8106, top_k 2.3284 | 25509888 | – |
| 8 | – | – | 65.4260 | – | backward_elimination 3.0796, best_party 0.4681, cost_aware 0.8272, diversity_selection 2.1050, dynamic_selection 3.1568, equal_weights 2.5823, exhaustive_selection 3.1996, forward_selection 2.6643, learned_weights 2.7272, stacking 2.9928, threshold 1.0860, top_k 2.3941 | 24637440 | – |
| 9 | – | – | 163.2269 | 2.6068 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
