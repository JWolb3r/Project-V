# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88690 | 0.89474 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09405 | -0.08772 |
| 3 | – | 4 | paired | +0.00991 | +0.00877 |
| 5 | backward_elimination | 1 | paired | -0.02883 | -0.02632 |
| 5 | best_party | 1 | paired | -0.02883 | -0.02632 |
| 5 | cost_aware | 1 | paired | -0.02883 | -0.02632 |
| 5 | diversity_selection | 1 | paired | -0.02883 | -0.02632 |
| 5 | dynamic_selection | 1 | paired | -0.02832 | -0.02632 |
| 5 | equal_weights | 1 | paired | -0.03809 | -0.03509 |
| 5 | exhaustive_selection | 1 | paired | -0.02883 | -0.02632 |
| 5 | forward_selection | 1 | paired | -0.02883 | -0.02632 |
| 5 | learned_weights | 1 | paired | -0.02883 | -0.02632 |
| 5 | stacking | 1 | paired | -0.03750 | -0.03509 |
| 5 | threshold | 1 | paired | -0.03809 | -0.03509 |
| 5 | top_k | 1 | paired | -0.02883 | -0.02632 |
| 7 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | +0.02904 | +0.02632 |
| 7 | equal_weights | 6 | paired | +0.02904 | +0.02632 |
| 7 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 6 | paired | +0.01947 | +0.01754 |
| 7 | threshold | 6 | paired | +0.02904 | +0.02632 |
| 7 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 8 | backward_elimination | 4 | paired | +0.01034 | +0.00877 |
| 8 | best_party | 4 | paired | +0.00991 | +0.00877 |
| 8 | cost_aware | 4 | paired | +0.00991 | +0.00877 |
| 8 | diversity_selection | 4 | paired | +0.01034 | +0.00877 |
| 8 | dynamic_selection | 4 | paired | +0.00055 | +0.00000 |
| 8 | equal_weights | 4 | paired | +0.01034 | +0.00877 |
| 8 | exhaustive_selection | 4 | paired | +0.01034 | +0.00877 |
| 8 | forward_selection | 4 | paired | +0.01034 | +0.00877 |
| 8 | learned_weights | 4 | paired | +0.00991 | +0.00877 |
| 8 | stacking | 4 | paired | +0.00055 | +0.00000 |
| 8 | threshold | 4 | paired | +0.01034 | +0.00877 |
| 8 | top_k | 4 | paired | +0.01034 | +0.00877 |
| 9 | – | 6 | paired | -0.03851 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00043 | +0.00000 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04088 | -0.03801 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00583 | -0.00585 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00043 | +0.00000 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00616 | -0.00585 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00043 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0010 | – | – | – |
| 2 | – | – | 0.0015 | 0.0019 | – | – | – |
| 3 | – | – | 0.0015 | 0.0019 | – | – | – |
| 4 | – | – | 0.0060 | 0.0011 | – | – | – |
| 5 | – | – | 0.0151 | – | backward_elimination 0.0026, best_party 0.0020, cost_aware 0.0018, diversity_selection 0.0017, dynamic_selection 0.0032, equal_weights 0.0034, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0034, stacking 0.0034, threshold 0.0034, top_k 0.0018 | – | – |
| 6 | – | – | 0.0069 | 0.0012 | – | – | – |
| 7 | – | – | 0.0162 | – | backward_elimination 0.0019, best_party 0.0026, cost_aware 0.0020, diversity_selection 0.0018, dynamic_selection 0.0033, equal_weights 0.0031, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0034, stacking 0.0034, threshold 0.0031, top_k 0.0017 | – | – |
| 8 | – | – | 0.0153 | – | backward_elimination 0.0033, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0033, dynamic_selection 0.0032, equal_weights 0.0031, exhaustive_selection 0.0034, forward_selection 0.0037, learned_weights 0.0034, stacking 0.0034, threshold 0.0034, top_k 0.0034 | – | – |
| 9 | – | – | 0.0016 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
