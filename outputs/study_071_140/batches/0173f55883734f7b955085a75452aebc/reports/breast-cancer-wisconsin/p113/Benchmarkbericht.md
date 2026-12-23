# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85473 | 0.86842 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85639 | 0.86842 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00968 | -0.00877 |
| 2 | best_party | 1 | paired | -0.03809 | -0.03509 |
| 2 | cost_aware | 1 | paired | -0.03809 | -0.03509 |
| 2 | diversity_selection | 1 | paired | -0.07618 | -0.07018 |
| 2 | dynamic_selection | 1 | paired | -0.03873 | -0.03509 |
| 2 | equal_weights | 1 | paired | -0.04875 | -0.04386 |
| 2 | exhaustive_selection | 1 | paired | -0.00968 | -0.00877 |
| 2 | forward_selection | 1 | paired | -0.07618 | -0.07018 |
| 2 | learned_weights | 1 | paired | -0.04726 | -0.04386 |
| 2 | stacking | 1 | paired | -0.03750 | -0.03509 |
| 2 | threshold | 1 | paired | -0.03809 | -0.03509 |
| 2 | top_k | 1 | paired | -0.03809 | -0.03509 |
| 4 | backward_elimination | 5 | paired | -0.00936 | -0.00877 |
| 4 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 5 | paired | -0.00936 | -0.00877 |
| 4 | dynamic_selection | 5 | paired | +0.00979 | +0.00877 |
| 4 | equal_weights | 5 | paired | +0.00979 | +0.00877 |
| 4 | exhaustive_selection | 5 | paired | -0.00936 | -0.00877 |
| 4 | forward_selection | 5 | paired | -0.00936 | -0.00877 |
| 4 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 5 | paired | +0.00979 | +0.00877 |
| 4 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 5 | paired | -0.00936 | -0.00877 |
| 6 | – | 3 | paired | -0.09685 | -0.08772 |
| 7 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 3 | paired | -0.02860 | -0.02632 |
| 7 | cost_aware | 3 | paired | -0.02860 | -0.02632 |
| 7 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 3 | paired | -0.01004 | -0.00877 |
| 7 | equal_weights | 3 | paired | -0.01004 | -0.00877 |
| 7 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 3 | paired | -0.02860 | -0.02632 |
| 7 | learned_weights | 3 | paired | -0.00871 | -0.00877 |
| 7 | stacking | 3 | paired | -0.01004 | -0.00877 |
| 7 | threshold | 3 | paired | -0.01937 | -0.01754 |
| 7 | top_k | 3 | paired | -0.02860 | -0.02632 |
| 8 | – | 1 | paired | -0.12457 | -0.11404 |
| 9 | – | 5 | paired | -0.08463 | -0.07895 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02223 | -0.02047 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01633 | -0.01462 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02223 | -0.02047 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00635 | -0.00585 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01915 | -0.01754 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01866 | -0.01754 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00635 | -0.00585 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03805 | -0.03509 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02851 | -0.02632 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01299 | -0.01170 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02535 | -0.02339 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10201 | -0.09357 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0059 | 0.0011 | – | – | – |
| 2 | – | – | 0.0356 | – | backward_elimination 0.0051, best_party 0.0017, cost_aware 0.0018, diversity_selection 0.0032, dynamic_selection 0.0071, equal_weights 0.0075, exhaustive_selection 0.0043, forward_selection 0.0032, learned_weights 0.0076, stacking 0.0075, threshold 0.0032, top_k 0.0017 | – | – |
| 3 | – | – | 0.0059 | 0.0010 | – | – | – |
| 4 | – | – | 0.0350 | – | backward_elimination 0.0034, best_party 0.0016, cost_aware 0.0017, diversity_selection 0.0032, dynamic_selection 0.0071, equal_weights 0.0075, exhaustive_selection 0.0030, forward_selection 0.0030, learned_weights 0.0076, stacking 0.0072, threshold 0.0044, top_k 0.0033 | – | – |
| 5 | – | – | 0.0067 | 0.0012 | – | – | – |
| 6 | – | – | 0.0014 | 0.0017 | – | – | – |
| 7 | – | – | 0.0379 | – | backward_elimination 0.0045, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0044, dynamic_selection 0.0074, equal_weights 0.0073, exhaustive_selection 0.0045, forward_selection 0.0017, learned_weights 0.0076, stacking 0.0074, threshold 0.0047, top_k 0.0017 | – | – |
| 8 | – | – | 0.0014 | 0.0017 | – | – | – |
| 9 | – | – | 0.0016 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
