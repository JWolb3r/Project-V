# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77449 | 0.79825 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81124 | 0.83333 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86060 | 0.86842 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90665 | 0.91228 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.15986 | -0.14035 |
| 3 | – | 6 | paired | -0.14186 | -0.12281 |
| 5 | backward_elimination | 1 | paired | -0.00885 | -0.00877 |
| 5 | best_party | 1 | paired | -0.00885 | -0.00877 |
| 5 | cost_aware | 1 | paired | -0.03688 | -0.03509 |
| 5 | diversity_selection | 1 | paired | -0.02654 | -0.02632 |
| 5 | dynamic_selection | 1 | paired | +0.01010 | +0.00877 |
| 5 | equal_weights | 1 | paired | -0.00885 | -0.00877 |
| 5 | exhaustive_selection | 1 | paired | -0.03688 | -0.03509 |
| 5 | forward_selection | 1 | paired | -0.03688 | -0.03509 |
| 5 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 1 | paired | +0.00042 | +0.00000 |
| 5 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 1 | paired | -0.03688 | -0.03509 |
| 7 | – | 1 | paired | -0.10088 | -0.09649 |
| 8 | backward_elimination | 4 | paired | +0.00788 | +0.00877 |
| 8 | best_party | 4 | paired | -0.02770 | -0.02632 |
| 8 | cost_aware | 4 | paired | -0.02770 | -0.02632 |
| 8 | diversity_selection | 4 | paired | +0.01778 | +0.01754 |
| 8 | dynamic_selection | 4 | paired | -0.00214 | +0.00000 |
| 8 | equal_weights | 4 | paired | +0.00852 | +0.00877 |
| 8 | exhaustive_selection | 4 | paired | +0.00788 | +0.00877 |
| 8 | forward_selection | 4 | paired | +0.00788 | +0.00877 |
| 8 | learned_weights | 4 | paired | -0.00903 | -0.00877 |
| 8 | stacking | 4 | paired | +0.00788 | +0.00877 |
| 8 | threshold | 4 | paired | -0.01960 | -0.01754 |
| 8 | top_k | 4 | paired | -0.00903 | -0.00877 |
| 9 | backward_elimination | 6 | paired | -0.02850 | -0.02632 |
| 9 | best_party | 6 | paired | -0.04646 | -0.04386 |
| 9 | cost_aware | 6 | paired | -0.02850 | -0.02632 |
| 9 | diversity_selection | 6 | paired | -0.00047 | +0.00000 |
| 9 | dynamic_selection | 6 | paired | -0.00098 | +0.00000 |
| 9 | equal_weights | 6 | paired | -0.00098 | +0.00000 |
| 9 | exhaustive_selection | 6 | paired | -0.00047 | +0.00000 |
| 9 | forward_selection | 6 | paired | -0.00047 | +0.00000 |
| 9 | learned_weights | 6 | paired | -0.02850 | -0.02632 |
| 9 | stacking | 6 | paired | +0.00920 | +0.00877 |
| 9 | threshold | 6 | paired | -0.00047 | +0.00000 |
| 9 | top_k | 6 | paired | -0.02850 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13420 | -0.11988 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02767 | -0.02632 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02480 | -0.02339 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01251 | -0.01170 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00877 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00233 | +0.00292 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00308 | -0.00292 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00669 | -0.00585 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00044 | -0.00000 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00877 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00583 | +0.00585 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03103 | -0.02924 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0564 | 0.0032 | – | – | – |
| 2 | – | – | 0.0083 | 0.0037 | – | – | – |
| 3 | – | – | 0.0080 | 0.0037 | – | – | – |
| 4 | – | – | 0.0552 | 0.0030 | – | – | – |
| 5 | – | – | 0.3006 | – | backward_elimination 0.0168, best_party 0.0036, cost_aware 0.0067, diversity_selection 0.0097, dynamic_selection 0.0168, equal_weights 0.0160, exhaustive_selection 0.0064, forward_selection 0.0064, learned_weights 0.0163, stacking 0.0165, threshold 0.0098, top_k 0.0068 | – | – |
| 6 | – | – | 0.0535 | 0.0031 | – | – | – |
| 7 | – | – | 0.0083 | 0.0037 | – | – | – |
| 8 | – | – | 0.2845 | – | backward_elimination 0.0100, best_party 0.0035, cost_aware 0.0033, diversity_selection 0.0128, dynamic_selection 0.0169, equal_weights 0.0163, exhaustive_selection 0.0099, forward_selection 0.0097, learned_weights 0.0162, stacking 0.0162, threshold 0.0097, top_k 0.0072 | – | – |
| 9 | – | – | 0.2873 | – | backward_elimination 0.0065, best_party 0.0034, cost_aware 0.0065, diversity_selection 0.0099, dynamic_selection 0.0164, equal_weights 0.0162, exhaustive_selection 0.0099, forward_selection 0.0098, learned_weights 0.0163, stacking 0.0163, threshold 0.0097, top_k 0.0065 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
