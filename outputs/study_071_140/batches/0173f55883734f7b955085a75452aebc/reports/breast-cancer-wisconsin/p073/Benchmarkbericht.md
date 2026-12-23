# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 1 | paired | -0.00838 | -0.00877 |
| 2 | cost_aware | 1 | paired | -0.02714 | -0.02632 |
| 2 | diversity_selection | 1 | paired | +0.00979 | +0.00877 |
| 2 | dynamic_selection | 1 | paired | -0.00936 | -0.00877 |
| 2 | equal_weights | 1 | paired | +0.00979 | +0.00877 |
| 2 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 1 | paired | +0.00979 | +0.00877 |
| 2 | learned_weights | 1 | paired | -0.00991 | -0.00877 |
| 2 | stacking | 1 | paired | +0.00979 | +0.00877 |
| 2 | threshold | 1 | paired | +0.00979 | +0.00877 |
| 2 | top_k | 1 | paired | +0.00979 | +0.00877 |
| 3 | – | 4 | paired | -0.01053 | -0.00877 |
| 5 | – | 1 | paired | -0.00991 | -0.00877 |
| 7 | backward_elimination | 6 | paired | +0.00881 | +0.00877 |
| 7 | best_party | 6 | paired | -0.03752 | -0.03509 |
| 7 | cost_aware | 6 | paired | -0.03752 | -0.03509 |
| 7 | diversity_selection | 6 | paired | +0.00881 | +0.00877 |
| 7 | dynamic_selection | 6 | paired | +0.01817 | +0.01754 |
| 7 | equal_weights | 6 | paired | +0.01817 | +0.01754 |
| 7 | exhaustive_selection | 6 | paired | +0.00881 | +0.00877 |
| 7 | forward_selection | 6 | paired | +0.00881 | +0.00877 |
| 7 | learned_weights | 6 | paired | -0.00965 | -0.00877 |
| 7 | stacking | 6 | paired | +0.00881 | +0.00877 |
| 7 | threshold | 6 | paired | +0.00881 | +0.00877 |
| 7 | top_k | 6 | paired | -0.03752 | -0.03509 |
| 8 | – | 6 | paired | -0.00098 | +0.00000 |
| 9 | backward_elimination | 4 | paired | +0.02756 | +0.02632 |
| 9 | best_party | 4 | paired | -0.01876 | -0.01754 |
| 9 | cost_aware | 4 | paired | -0.01876 | -0.01754 |
| 9 | diversity_selection | 4 | paired | +0.00910 | +0.00877 |
| 9 | dynamic_selection | 4 | paired | +0.00910 | +0.00877 |
| 9 | equal_weights | 4 | paired | +0.01829 | +0.01754 |
| 9 | exhaustive_selection | 4 | paired | +0.02756 | +0.02632 |
| 9 | forward_selection | 4 | paired | +0.01829 | +0.01754 |
| 9 | learned_weights | 4 | paired | -0.01876 | -0.01754 |
| 9 | stacking | 4 | paired | +0.02756 | +0.02632 |
| 9 | threshold | 4 | paired | -0.00065 | +0.00000 |
| 9 | top_k | 4 | paired | +0.01829 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01277 | -0.01170 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02155 | -0.02047 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00598 | +0.00585 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00923 | +0.00877 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00597 | +0.00585 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02780 | -0.02632 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01230 | +0.01170 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01542 | +0.01462 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01212 | +0.01170 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00714 | -0.00585 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01212 | +0.01170 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01539 | +0.01462 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0557 | 0.0033 | – | – | – |
| 2 | – | – | 0.1852 | – | backward_elimination 0.0074, best_party 0.0036, cost_aware 0.0070, diversity_selection 0.0105, dynamic_selection 0.0100, equal_weights 0.0094, exhaustive_selection 0.0067, forward_selection 0.0098, learned_weights 0.0098, stacking 0.0101, threshold 0.0100, top_k 0.0100 | – | – |
| 3 | – | – | 0.0075 | 0.0034 | – | – | – |
| 4 | – | – | 0.0547 | 0.0032 | – | – | – |
| 5 | – | – | 0.0075 | 0.0033 | – | – | – |
| 6 | – | – | 0.0541 | 0.0031 | – | – | – |
| 7 | – | – | 0.1837 | – | backward_elimination 0.0069, best_party 0.0035, cost_aware 0.0033, diversity_selection 0.0068, dynamic_selection 0.0100, equal_weights 0.0099, exhaustive_selection 0.0068, forward_selection 0.0068, learned_weights 0.0101, stacking 0.0100, threshold 0.0066, top_k 0.0033 | – | – |
| 8 | – | – | 0.0076 | 0.0036 | – | – | – |
| 9 | – | – | 0.1867 | – | backward_elimination 0.0066, best_party 0.0034, cost_aware 0.0034, diversity_selection 0.0068, dynamic_selection 0.0102, equal_weights 0.0100, exhaustive_selection 0.0068, forward_selection 0.0100, learned_weights 0.0100, stacking 0.0101, threshold 0.0065, top_k 0.0099 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
