# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00903 | -0.00877 |
| 1 | best_party | 7 | paired | -0.00903 | -0.00877 |
| 1 | cost_aware | 7 | paired | -0.00903 | -0.00877 |
| 1 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 7 | paired | -0.00903 | -0.00877 |
| 1 | forward_selection | 7 | paired | -0.00903 | -0.00877 |
| 1 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 1 | top_k | 7 | paired | -0.00903 | -0.00877 |
| 2 | backward_elimination | 4 | paired | -0.00965 | -0.00877 |
| 2 | best_party | 4 | paired | -0.00965 | -0.00877 |
| 2 | cost_aware | 4 | paired | -0.00965 | -0.00877 |
| 2 | diversity_selection | 4 | paired | -0.00965 | -0.00877 |
| 2 | dynamic_selection | 4 | paired | -0.00965 | -0.00877 |
| 2 | equal_weights | 4 | paired | -0.01941 | -0.01754 |
| 2 | exhaustive_selection | 4 | paired | -0.00965 | -0.00877 |
| 2 | forward_selection | 4 | paired | -0.00965 | -0.00877 |
| 2 | learned_weights | 4 | paired | -0.00965 | -0.00877 |
| 2 | stacking | 4 | paired | -0.00965 | -0.00877 |
| 2 | threshold | 4 | paired | -0.01941 | -0.01754 |
| 2 | top_k | 4 | paired | -0.00965 | -0.00877 |
| 3 | – | 4 | paired | -0.00965 | -0.00877 |
| 6 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 5 | paired | -0.00936 | -0.00877 |
| 6 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 8 | – | 7 | paired | -0.00903 | -0.00877 |
| 9 | – | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00634 | -0.00585 |
| random_forest | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| random_forest | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4343 | – | backward_elimination 0.0217, best_party 0.0155, cost_aware 0.0126, diversity_selection 0.0229, dynamic_selection 0.0223, equal_weights 0.0281, exhaustive_selection 0.0153, forward_selection 0.0201, learned_weights 0.0306, stacking 0.0238, threshold 0.0332, top_k 0.0112 | 20480 | – |
| 2 | – | – | 0.4616 | – | backward_elimination 0.0118, best_party 0.0137, cost_aware 0.0106, diversity_selection 0.0218, dynamic_selection 0.0282, equal_weights 0.0272, exhaustive_selection 0.0119, forward_selection 0.0169, learned_weights 0.0424, stacking 0.0276, threshold 0.0208, top_k 0.0093 | 24576 | – |
| 3 | – | – | 0.0403 | 0.0080 | – | 16384 | – |
| 4 | – | – | 0.1516 | 0.0099 | – | – | – |
| 5 | – | – | 0.1964 | 0.0429 | – | – | – |
| 6 | – | – | 0.4405 | – | backward_elimination 0.0264, best_party 0.0170, cost_aware 0.0193, diversity_selection 0.0244, dynamic_selection 0.0162, equal_weights 0.0269, exhaustive_selection 0.0241, forward_selection 0.0199, learned_weights 0.0259, stacking 0.0268, threshold 0.0301, top_k 0.0186 | 397312 | – |
| 7 | – | – | 0.1715 | 0.0178 | – | – | – |
| 8 | – | – | 0.0274 | 0.0086 | – | 16384 | – |
| 9 | – | – | 0.0289 | 0.0085 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
