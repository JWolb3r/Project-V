# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85639 | 0.86842 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85473 | 0.86842 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 2 | paired | -0.02860 | -0.02632 |
| 3 | cost_aware | 2 | paired | -0.02860 | -0.02632 |
| 3 | diversity_selection | 2 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 2 | paired | -0.01004 | -0.00877 |
| 3 | equal_weights | 2 | paired | -0.01004 | -0.00877 |
| 3 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 2 | paired | -0.02860 | -0.02632 |
| 3 | learned_weights | 2 | paired | -0.00871 | -0.00877 |
| 3 | stacking | 2 | paired | -0.01004 | -0.00877 |
| 3 | threshold | 2 | paired | -0.01937 | -0.01754 |
| 3 | top_k | 2 | paired | -0.02860 | -0.02632 |
| 5 | – | 1 | paired | -0.12457 | -0.11404 |
| 6 | backward_elimination | 4 | paired | -0.00936 | -0.00877 |
| 6 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 4 | paired | -0.00936 | -0.00877 |
| 6 | dynamic_selection | 4 | paired | +0.00979 | +0.00877 |
| 6 | equal_weights | 4 | paired | +0.00979 | +0.00877 |
| 6 | exhaustive_selection | 4 | paired | -0.00936 | -0.00877 |
| 6 | forward_selection | 4 | paired | -0.00936 | -0.00877 |
| 6 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 4 | paired | +0.00979 | +0.00877 |
| 6 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 4 | paired | -0.00936 | -0.00877 |
| 7 | backward_elimination | 1 | paired | -0.00968 | -0.00877 |
| 7 | best_party | 1 | paired | -0.03809 | -0.03509 |
| 7 | cost_aware | 1 | paired | -0.03809 | -0.03509 |
| 7 | diversity_selection | 1 | paired | -0.07618 | -0.07018 |
| 7 | dynamic_selection | 1 | paired | -0.03873 | -0.03509 |
| 7 | equal_weights | 1 | paired | -0.04875 | -0.04386 |
| 7 | exhaustive_selection | 1 | paired | -0.00968 | -0.00877 |
| 7 | forward_selection | 1 | paired | -0.07618 | -0.07018 |
| 7 | learned_weights | 1 | paired | -0.04726 | -0.04386 |
| 7 | stacking | 1 | paired | -0.03750 | -0.03509 |
| 7 | threshold | 1 | paired | -0.03809 | -0.03509 |
| 7 | top_k | 1 | paired | -0.03809 | -0.03509 |
| 8 | – | 4 | paired | -0.08463 | -0.07895 |
| 9 | – | 2 | paired | -0.09685 | -0.08772 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01866 | -0.01754 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00635 | -0.00585 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01633 | -0.01462 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02535 | -0.02339 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02223 | -0.02047 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02223 | -0.02047 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01299 | -0.01170 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01915 | -0.01754 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03805 | -0.03509 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10201 | -0.09357 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00635 | -0.00585 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02851 | -0.02632 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0010 | – | – | – |
| 2 | – | – | 0.0057 | 0.0010 | – | – | – |
| 3 | – | – | 0.0408 | – | backward_elimination 0.0050, best_party 0.0017, cost_aware 0.0018, diversity_selection 0.0046, dynamic_selection 0.0074, equal_weights 0.0077, exhaustive_selection 0.0046, forward_selection 0.0018, learned_weights 0.0084, stacking 0.0073, threshold 0.0048, top_k 0.0017 | – | – |
| 4 | – | – | 0.0069 | 0.0012 | – | – | – |
| 5 | – | – | 0.0015 | 0.0019 | – | – | – |
| 6 | – | – | 0.0360 | – | backward_elimination 0.0033, best_party 0.0017, cost_aware 0.0017, diversity_selection 0.0030, dynamic_selection 0.0076, equal_weights 0.0071, exhaustive_selection 0.0032, forward_selection 0.0033, learned_weights 0.0073, stacking 0.0074, threshold 0.0047, top_k 0.0030 | – | – |
| 7 | – | – | 0.0390 | – | backward_elimination 0.0045, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0030, dynamic_selection 0.0077, equal_weights 0.0071, exhaustive_selection 0.0047, forward_selection 0.0032, learned_weights 0.0077, stacking 0.0074, threshold 0.0031, top_k 0.0017 | – | – |
| 8 | – | – | 0.0015 | 0.0020 | – | – | – |
| 9 | – | – | 0.0016 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
