# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82860 | 0.84211 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95353 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 2 | paired | -0.01862 | -0.01754 |
| 1 | cost_aware | 2 | paired | -0.01862 | -0.01754 |
| 1 | diversity_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 1 | top_k | 2 | paired | -0.00936 | -0.00877 |
| 4 | – | 2 | paired | +0.00000 | +0.00000 |
| 6 | – | 3 | paired | -0.01799 | -0.01754 |
| 7 | backward_elimination | 3 | paired | -0.00137 | +0.00000 |
| 7 | best_party | 3 | paired | -0.01799 | -0.01754 |
| 7 | cost_aware | 3 | paired | -0.01799 | -0.01754 |
| 7 | diversity_selection | 3 | paired | -0.01799 | -0.01754 |
| 7 | dynamic_selection | 3 | paired | -0.00974 | -0.00877 |
| 7 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 3 | paired | -0.01799 | -0.01754 |
| 7 | forward_selection | 3 | paired | -0.01799 | -0.01754 |
| 7 | learned_weights | 3 | paired | -0.01799 | -0.01754 |
| 7 | stacking | 3 | paired | -0.00974 | -0.00877 |
| 7 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 3 | paired | -0.01799 | -0.01754 |
| 8 | – | 5 | paired | -0.12451 | -0.11404 |
| 9 | backward_elimination | 5 | paired | -0.01024 | -0.00877 |
| 9 | best_party | 5 | paired | -0.02779 | -0.02632 |
| 9 | cost_aware | 5 | paired | -0.02779 | -0.02632 |
| 9 | diversity_selection | 5 | paired | -0.01024 | -0.00877 |
| 9 | dynamic_selection | 5 | paired | -0.00965 | -0.00877 |
| 9 | equal_weights | 5 | paired | -0.00965 | -0.00877 |
| 9 | exhaustive_selection | 5 | paired | -0.01024 | -0.00877 |
| 9 | forward_selection | 5 | paired | -0.02779 | -0.02632 |
| 9 | learned_weights | 5 | paired | -0.02779 | -0.02632 |
| 9 | stacking | 5 | paired | +0.00043 | +0.00000 |
| 9 | threshold | 5 | paired | -0.00965 | -0.00877 |
| 9 | top_k | 5 | paired | -0.01876 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00941 | -0.00877 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01537 | -0.01462 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02146 | -0.02047 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00311 | -0.00292 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00387 | -0.00292 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00941 | -0.00877 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04750 | -0.04386 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02146 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2745 | – | backward_elimination 0.0073, best_party 0.0036, cost_aware 0.0035, diversity_selection 0.0063, dynamic_selection 0.0161, equal_weights 0.0159, exhaustive_selection 0.0067, forward_selection 0.0068, learned_weights 0.0160, stacking 0.0161, threshold 0.0132, top_k 0.0128 | – | – |
| 2 | – | – | 0.0545 | 0.0032 | – | – | – |
| 3 | – | – | 0.0536 | 0.0030 | – | – | – |
| 4 | – | – | 0.0075 | 0.0034 | – | – | – |
| 5 | – | – | 0.0518 | 0.0034 | – | – | – |
| 6 | – | – | 0.0073 | 0.0032 | – | – | – |
| 7 | – | – | 0.2767 | – | backward_elimination 0.0066, best_party 0.0041, cost_aware 0.0035, diversity_selection 0.0045, dynamic_selection 0.0171, equal_weights 0.0155, exhaustive_selection 0.0035, forward_selection 0.0037, learned_weights 0.0162, stacking 0.0153, threshold 0.0159, top_k 0.0035 | – | – |
| 8 | – | – | 0.0085 | 0.0044 | – | – | – |
| 9 | – | – | 0.2743 | – | backward_elimination 0.0100, best_party 0.0031, cost_aware 0.0033, diversity_selection 0.0129, dynamic_selection 0.0160, equal_weights 0.0181, exhaustive_selection 0.0102, forward_selection 0.0034, learned_weights 0.0168, stacking 0.0161, threshold 0.0129, top_k 0.0094 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
