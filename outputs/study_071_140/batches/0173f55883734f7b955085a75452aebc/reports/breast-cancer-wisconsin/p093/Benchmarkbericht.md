# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09405 | -0.08772 |
| 3 | – | 5 | paired | +0.00991 | +0.00877 |
| 4 | backward_elimination | 1 | paired | -0.02883 | -0.02632 |
| 4 | best_party | 1 | paired | -0.02883 | -0.02632 |
| 4 | cost_aware | 1 | paired | -0.02883 | -0.02632 |
| 4 | diversity_selection | 1 | paired | -0.02883 | -0.02632 |
| 4 | dynamic_selection | 1 | paired | -0.02832 | -0.02632 |
| 4 | equal_weights | 1 | paired | -0.03809 | -0.03509 |
| 4 | exhaustive_selection | 1 | paired | -0.02883 | -0.02632 |
| 4 | forward_selection | 1 | paired | -0.02883 | -0.02632 |
| 4 | learned_weights | 1 | paired | -0.02883 | -0.02632 |
| 4 | stacking | 1 | paired | -0.03750 | -0.03509 |
| 4 | threshold | 1 | paired | -0.03809 | -0.03509 |
| 4 | top_k | 1 | paired | -0.02883 | -0.02632 |
| 6 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 7 | paired | +0.02904 | +0.02632 |
| 6 | equal_weights | 7 | paired | +0.02904 | +0.02632 |
| 6 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 7 | paired | +0.01947 | +0.01754 |
| 6 | threshold | 7 | paired | +0.02904 | +0.02632 |
| 6 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 8 | backward_elimination | 5 | paired | +0.01034 | +0.00877 |
| 8 | best_party | 5 | paired | +0.00991 | +0.00877 |
| 8 | cost_aware | 5 | paired | +0.00991 | +0.00877 |
| 8 | diversity_selection | 5 | paired | +0.01034 | +0.00877 |
| 8 | dynamic_selection | 5 | paired | +0.00055 | +0.00000 |
| 8 | equal_weights | 5 | paired | +0.01034 | +0.00877 |
| 8 | exhaustive_selection | 5 | paired | +0.01034 | +0.00877 |
| 8 | forward_selection | 5 | paired | +0.01034 | +0.00877 |
| 8 | learned_weights | 5 | paired | +0.00991 | +0.00877 |
| 8 | stacking | 5 | paired | +0.00055 | +0.00000 |
| 8 | threshold | 5 | paired | +0.01034 | +0.00877 |
| 8 | top_k | 5 | paired | +0.01034 | +0.00877 |
| 9 | – | 7 | paired | -0.03851 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00043 | +0.00000 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00583 | -0.00585 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04088 | -0.03801 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00043 | +0.00000 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00043 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0059 | 0.0011 | – | – | – |
| 2 | – | – | 0.0015 | 0.0021 | – | – | – |
| 3 | – | – | 0.0015 | 0.0019 | – | – | – |
| 4 | – | – | 0.0152 | – | backward_elimination 0.0024, best_party 0.0022, cost_aware 0.0020, diversity_selection 0.0018, dynamic_selection 0.0032, equal_weights 0.0035, exhaustive_selection 0.0019, forward_selection 0.0018, learned_weights 0.0035, stacking 0.0034, threshold 0.0034, top_k 0.0018 | – | – |
| 5 | – | – | 0.0060 | 0.0011 | – | – | – |
| 6 | – | – | 0.0148 | – | backward_elimination 0.0019, best_party 0.0021, cost_aware 0.0019, diversity_selection 0.0018, dynamic_selection 0.0032, equal_weights 0.0031, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0033, stacking 0.0034, threshold 0.0031, top_k 0.0017 | – | – |
| 7 | – | – | 0.0068 | 0.0012 | – | – | – |
| 8 | – | – | 0.0155 | – | backward_elimination 0.0034, best_party 0.0018, cost_aware 0.0018, diversity_selection 0.0033, dynamic_selection 0.0031, equal_weights 0.0031, exhaustive_selection 0.0034, forward_selection 0.0036, learned_weights 0.0034, stacking 0.0034, threshold 0.0034, top_k 0.0034 | – | – |
| 9 | – | – | 0.0015 | 0.0018 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
