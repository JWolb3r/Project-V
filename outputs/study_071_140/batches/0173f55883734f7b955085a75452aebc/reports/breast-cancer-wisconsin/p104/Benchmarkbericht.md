# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91176 | 0.92105 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91176 | 0.92105 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00968 | -0.00877 |
| 2 | best_party | 1 | paired | -0.04726 | -0.04386 |
| 2 | cost_aware | 1 | paired | -0.04726 | -0.04386 |
| 2 | diversity_selection | 1 | paired | -0.00968 | -0.00877 |
| 2 | dynamic_selection | 1 | paired | -0.02883 | -0.02632 |
| 2 | equal_weights | 1 | paired | -0.02883 | -0.02632 |
| 2 | exhaustive_selection | 1 | paired | -0.00968 | -0.00877 |
| 2 | forward_selection | 1 | paired | -0.00968 | -0.00877 |
| 2 | learned_weights | 1 | paired | -0.04726 | -0.04386 |
| 2 | stacking | 1 | paired | -0.01865 | -0.01754 |
| 2 | threshold | 1 | paired | -0.00968 | -0.00877 |
| 2 | top_k | 1 | paired | -0.00968 | -0.00877 |
| 3 | backward_elimination | 8 | paired | +0.00979 | +0.00877 |
| 3 | best_party | 8 | paired | -0.01995 | -0.01754 |
| 3 | cost_aware | 8 | paired | -0.01995 | -0.01754 |
| 3 | diversity_selection | 8 | paired | +0.00979 | +0.00877 |
| 3 | dynamic_selection | 8 | paired | +0.00979 | +0.00877 |
| 3 | equal_weights | 8 | paired | +0.00979 | +0.00877 |
| 3 | exhaustive_selection | 8 | paired | +0.00979 | +0.00877 |
| 3 | forward_selection | 8 | paired | -0.01995 | -0.01754 |
| 3 | learned_weights | 8 | paired | -0.01995 | -0.01754 |
| 3 | stacking | 8 | paired | +0.00979 | +0.00877 |
| 3 | threshold | 8 | paired | +0.00979 | +0.00877 |
| 3 | top_k | 8 | paired | +0.00979 | +0.00877 |
| 4 | – | 5 | paired | -0.03982 | -0.03509 |
| 6 | – | 1 | paired | -0.03750 | -0.03509 |
| 7 | backward_elimination | 5 | paired | +0.00991 | +0.00877 |
| 7 | best_party | 5 | paired | -0.03982 | -0.03509 |
| 7 | cost_aware | 5 | paired | +0.00991 | +0.00877 |
| 7 | diversity_selection | 5 | paired | +0.00991 | +0.00877 |
| 7 | dynamic_selection | 5 | paired | +0.01034 | +0.00877 |
| 7 | equal_weights | 5 | paired | +0.01970 | +0.01754 |
| 7 | exhaustive_selection | 5 | paired | +0.00991 | +0.00877 |
| 7 | forward_selection | 5 | paired | +0.00991 | +0.00877 |
| 7 | learned_weights | 5 | paired | -0.02775 | -0.02632 |
| 7 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 5 | paired | +0.01970 | +0.01754 |
| 7 | top_k | 5 | paired | +0.00991 | +0.00877 |
| 9 | – | 8 | paired | -0.01995 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | +0.00000 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00657 | -0.00585 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01910 | -0.01754 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00292 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03568 | -0.03216 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00660 | +0.00585 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00290 | -0.00292 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00292 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03242 | -0.02924 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00295 | -0.00292 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00292 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03165 | -0.02924 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0060 | 0.0011 | – | – | – |
| 2 | – | – | 0.0219 | – | backward_elimination 0.0040, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0033, dynamic_selection 0.0047, equal_weights 0.0048, exhaustive_selection 0.0033, forward_selection 0.0033, learned_weights 0.0045, stacking 0.0044, threshold 0.0031, top_k 0.0031 | – | – |
| 3 | – | – | 0.0222 | – | backward_elimination 0.0053, best_party 0.0020, cost_aware 0.0017, diversity_selection 0.0045, dynamic_selection 0.0045, equal_weights 0.0045, exhaustive_selection 0.0045, forward_selection 0.0016, learned_weights 0.0048, stacking 0.0047, threshold 0.0046, top_k 0.0048 | – | – |
| 4 | – | – | 0.0015 | 0.0023 | – | – | – |
| 5 | – | – | 0.0061 | 0.0011 | – | – | – |
| 6 | – | – | 0.0019 | 0.0019 | – | – | – |
| 7 | – | – | 0.0220 | – | backward_elimination 0.0033, best_party 0.0018, cost_aware 0.0031, diversity_selection 0.0032, dynamic_selection 0.0046, equal_weights 0.0047, exhaustive_selection 0.0032, forward_selection 0.0059, learned_weights 0.0056, stacking 0.0050, threshold 0.0047, top_k 0.0031 | – | – |
| 8 | – | – | 0.0065 | 0.0011 | – | – | – |
| 9 | – | – | 0.0015 | 0.0018 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
