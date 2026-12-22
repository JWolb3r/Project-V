# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 3 | paired | -0.02850 | -0.02632 |
| 5 | backward_elimination | 1 | paired | -0.00936 | -0.00877 |
| 5 | best_party | 1 | paired | -0.00936 | -0.00877 |
| 5 | cost_aware | 1 | paired | -0.00936 | -0.00877 |
| 5 | diversity_selection | 1 | paired | -0.00936 | -0.00877 |
| 5 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 1 | paired | -0.00936 | -0.00877 |
| 5 | forward_selection | 1 | paired | -0.00936 | -0.00877 |
| 5 | learned_weights | 1 | paired | -0.00936 | -0.00877 |
| 5 | stacking | 1 | paired | +0.00000 | +0.00000 |
| 5 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 1 | paired | -0.00936 | -0.00877 |
| 6 | backward_elimination | 3 | paired | -0.01024 | -0.00877 |
| 6 | best_party | 3 | paired | -0.01876 | -0.01754 |
| 6 | cost_aware | 3 | paired | -0.01024 | -0.00877 |
| 6 | diversity_selection | 3 | paired | -0.01024 | -0.00877 |
| 6 | dynamic_selection | 3 | paired | -0.00965 | -0.00877 |
| 6 | equal_weights | 3 | paired | -0.00965 | -0.00877 |
| 6 | exhaustive_selection | 3 | paired | -0.01024 | -0.00877 |
| 6 | forward_selection | 3 | paired | -0.01024 | -0.00877 |
| 6 | learned_weights | 3 | paired | -0.01876 | -0.01754 |
| 6 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 3 | paired | -0.00965 | -0.00877 |
| 6 | top_k | 3 | paired | -0.00965 | -0.00877 |
| 7 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 2 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 2 | paired | +0.00000 | +0.00000 |
| 8 | – | 2 | paired | -0.02957 | -0.02632 |
| 9 | – | 1 | paired | -0.00936 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00634 | -0.00585 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00937 | -0.00877 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02248 | -0.02047 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00937 | -0.00877 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00653 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0558 | 0.0033 | – | – | – |
| 2 | – | – | 0.0572 | 0.0032 | – | – | – |
| 3 | – | – | 0.0586 | 0.0045 | – | – | – |
| 4 | – | – | 0.0081 | 0.0037 | – | – | – |
| 5 | – | – | 0.1830 | – | backward_elimination 0.0039, best_party 0.0035, cost_aware 0.0034, diversity_selection 0.0036, dynamic_selection 0.0095, equal_weights 0.0099, exhaustive_selection 0.0034, forward_selection 0.0034, learned_weights 0.0092, stacking 0.0098, threshold 0.0097, top_k 0.0035 | – | – |
| 6 | – | – | 0.1786 | – | backward_elimination 0.0067, best_party 0.0042, cost_aware 0.0067, diversity_selection 0.0067, dynamic_selection 0.0098, equal_weights 0.0096, exhaustive_selection 0.0067, forward_selection 0.0066, learned_weights 0.0098, stacking 0.0097, threshold 0.0096, top_k 0.0101 | – | – |
| 7 | – | – | 0.1888 | – | backward_elimination 0.0074, best_party 0.0039, cost_aware 0.0039, diversity_selection 0.0071, dynamic_selection 0.0097, equal_weights 0.0092, exhaustive_selection 0.0066, forward_selection 0.0065, learned_weights 0.0103, stacking 0.0103, threshold 0.0096, top_k 0.0094 | – | – |
| 8 | – | – | 0.0079 | 0.0036 | – | – | – |
| 9 | – | – | 0.0076 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
