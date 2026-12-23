# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86060 | 0.86842 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 1 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 7 | paired | -0.02957 | -0.02632 |
| 1 | equal_weights | 7 | paired | -0.02957 | -0.02632 |
| 1 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 7 | paired | -0.00974 | -0.00877 |
| 1 | threshold | 7 | paired | -0.02957 | -0.02632 |
| 1 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 2 | – | 3 | paired | -0.04833 | -0.04386 |
| 5 | – | 4 | paired | -0.10088 | -0.09649 |
| 6 | – | 7 | paired | +0.00000 | +0.00000 |
| 8 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 4 | paired | +0.00042 | +0.00000 |
| 8 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 4 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 4 | paired | +0.00042 | +0.00000 |
| 8 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 3 | paired | -0.00912 | -0.00877 |
| 9 | best_party | 3 | paired | -0.00912 | -0.00877 |
| 9 | cost_aware | 3 | paired | -0.00912 | -0.00877 |
| 9 | diversity_selection | 3 | paired | -0.00912 | -0.00877 |
| 9 | dynamic_selection | 3 | paired | -0.03836 | -0.03509 |
| 9 | equal_weights | 3 | paired | -0.02850 | -0.02632 |
| 9 | exhaustive_selection | 3 | paired | -0.00912 | -0.00877 |
| 9 | forward_selection | 3 | paired | -0.00912 | -0.00877 |
| 9 | learned_weights | 3 | paired | -0.00912 | -0.00877 |
| 9 | stacking | 3 | paired | -0.01816 | -0.01754 |
| 9 | threshold | 3 | paired | -0.00912 | -0.00877 |
| 9 | top_k | 3 | paired | -0.00912 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01275 | -0.01170 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00930 | -0.00877 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04974 | -0.04678 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01922 | -0.01754 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02264 | -0.02047 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5483 | – | backward_elimination 0.0141, best_party 0.0110, cost_aware 0.0139, diversity_selection 0.0181, dynamic_selection 0.0227, equal_weights 0.0235, exhaustive_selection 0.0114, forward_selection 0.0183, learned_weights 0.0178, stacking 0.0277, threshold 0.0251, top_k 0.0097 | 20480 | – |
| 2 | – | – | 0.0411 | 0.0124 | – | 16384 | – |
| 3 | – | – | 0.2040 | 0.0097 | – | – | – |
| 4 | – | – | 0.1687 | 0.0081 | – | – | – |
| 5 | – | – | 0.0386 | 0.0217 | – | 20480 | – |
| 6 | – | – | 0.0277 | 0.0121 | – | 16384 | – |
| 7 | – | – | 0.1690 | 0.0081 | – | – | – |
| 8 | – | – | 0.4787 | – | backward_elimination 0.0119, best_party 0.0136, cost_aware 0.0104, diversity_selection 0.0153, dynamic_selection 0.0279, equal_weights 0.0271, exhaustive_selection 0.0138, forward_selection 0.0099, learned_weights 0.0215, stacking 0.0218, threshold 0.0252, top_k 0.0111 | 262144 | – |
| 9 | – | – | 0.4813 | – | backward_elimination 0.0113, best_party 0.0141, cost_aware 0.0133, diversity_selection 0.0099, dynamic_selection 0.0220, equal_weights 0.0247, exhaustive_selection 0.0135, forward_selection 0.0094, learned_weights 0.0271, stacking 0.0241, threshold 0.0137, top_k 0.0119 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
