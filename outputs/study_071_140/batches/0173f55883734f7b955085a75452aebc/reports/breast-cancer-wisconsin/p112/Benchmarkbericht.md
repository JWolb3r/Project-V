# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82462 | 0.84211 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 1 | paired | -0.15634 | -0.14035 |
| 5 | – | 3 | paired | -0.00991 | -0.00877 |
| 6 | backward_elimination | 1 | paired | -0.01947 | -0.01754 |
| 6 | best_party | 1 | paired | -0.03750 | -0.03509 |
| 6 | cost_aware | 1 | paired | -0.02832 | -0.02632 |
| 6 | diversity_selection | 1 | paired | -0.05798 | -0.05263 |
| 6 | dynamic_selection | 1 | paired | -0.02883 | -0.02632 |
| 6 | equal_weights | 1 | paired | -0.01947 | -0.01754 |
| 6 | exhaustive_selection | 1 | paired | -0.01904 | -0.01754 |
| 6 | forward_selection | 1 | paired | -0.01904 | -0.01754 |
| 6 | learned_weights | 1 | paired | -0.03809 | -0.03509 |
| 6 | stacking | 1 | paired | -0.03750 | -0.03509 |
| 6 | threshold | 1 | paired | -0.02883 | -0.02632 |
| 6 | top_k | 1 | paired | -0.01947 | -0.01754 |
| 7 | – | 2 | paired | -0.03599 | -0.03509 |
| 8 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 3 | paired | +0.00979 | +0.00877 |
| 8 | cost_aware | 3 | paired | +0.00979 | +0.00877 |
| 8 | diversity_selection | 3 | paired | +0.00979 | +0.00877 |
| 8 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 3 | paired | +0.00979 | +0.00877 |
| 8 | forward_selection | 3 | paired | +0.00979 | +0.00877 |
| 8 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 3 | paired | +0.00979 | +0.00877 |
| 9 | backward_elimination | 2 | paired | +0.00055 | +0.00000 |
| 9 | best_party | 2 | paired | -0.03599 | -0.03509 |
| 9 | cost_aware | 2 | paired | -0.03599 | -0.03509 |
| 9 | diversity_selection | 2 | paired | +0.00991 | +0.00877 |
| 9 | dynamic_selection | 2 | paired | +0.00991 | +0.00877 |
| 9 | equal_weights | 2 | paired | +0.00055 | +0.00000 |
| 9 | exhaustive_selection | 2 | paired | +0.00991 | +0.00877 |
| 9 | forward_selection | 2 | paired | +0.00991 | +0.00877 |
| 9 | learned_weights | 2 | paired | -0.00871 | -0.00877 |
| 9 | stacking | 2 | paired | -0.02021 | -0.01754 |
| 9 | threshold | 2 | paired | +0.00055 | +0.00000 |
| 9 | top_k | 2 | paired | +0.00991 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00942 | -0.00877 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06741 | -0.06140 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | +0.00000 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01560 | -0.01462 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01817 | -0.01754 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02123 | -0.02047 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01276 | -0.01170 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01924 | -0.01754 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00022 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0011 | – | – | – |
| 2 | – | – | 0.0060 | 0.0011 | – | – | – |
| 3 | – | – | 0.0065 | 0.0011 | – | – | – |
| 4 | – | – | 0.0014 | 0.0017 | – | – | – |
| 5 | – | – | 0.0015 | 0.0018 | – | – | – |
| 6 | – | – | 0.0360 | – | backward_elimination 0.0081, best_party 0.0018, cost_aware 0.0032, diversity_selection 0.0032, dynamic_selection 0.0079, equal_weights 0.0071, exhaustive_selection 0.0043, forward_selection 0.0043, learned_weights 0.0070, stacking 0.0070, threshold 0.0063, top_k 0.0072 | – | – |
| 7 | – | – | 0.0015 | 0.0019 | – | – | – |
| 8 | – | – | 0.0357 | – | backward_elimination 0.0031, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0030, dynamic_selection 0.0075, equal_weights 0.0069, exhaustive_selection 0.0031, forward_selection 0.0031, learned_weights 0.0070, stacking 0.0071, threshold 0.0078, top_k 0.0017 | – | – |
| 9 | – | – | 0.0346 | – | backward_elimination 0.0032, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0030, dynamic_selection 0.0072, equal_weights 0.0070, exhaustive_selection 0.0035, forward_selection 0.0050, learned_weights 0.0078, stacking 0.0073, threshold 0.0075, top_k 0.0033 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
