# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82462 | 0.84211 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.15634 | -0.14035 |
| 3 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 6 | paired | +0.00979 | +0.00877 |
| 3 | cost_aware | 6 | paired | +0.00979 | +0.00877 |
| 3 | diversity_selection | 6 | paired | +0.00979 | +0.00877 |
| 3 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 6 | paired | +0.00979 | +0.00877 |
| 3 | forward_selection | 6 | paired | +0.00979 | +0.00877 |
| 3 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 6 | paired | +0.00979 | +0.00877 |
| 5 | – | 6 | paired | -0.00991 | -0.00877 |
| 7 | backward_elimination | 4 | paired | +0.00055 | +0.00000 |
| 7 | best_party | 4 | paired | -0.03599 | -0.03509 |
| 7 | cost_aware | 4 | paired | -0.03599 | -0.03509 |
| 7 | diversity_selection | 4 | paired | +0.00991 | +0.00877 |
| 7 | dynamic_selection | 4 | paired | +0.00991 | +0.00877 |
| 7 | equal_weights | 4 | paired | +0.00055 | +0.00000 |
| 7 | exhaustive_selection | 4 | paired | +0.00991 | +0.00877 |
| 7 | forward_selection | 4 | paired | +0.00991 | +0.00877 |
| 7 | learned_weights | 4 | paired | -0.00871 | -0.00877 |
| 7 | stacking | 4 | paired | -0.02021 | -0.01754 |
| 7 | threshold | 4 | paired | +0.00055 | +0.00000 |
| 7 | top_k | 4 | paired | +0.00991 | +0.00877 |
| 8 | – | 4 | paired | -0.03599 | -0.03509 |
| 9 | backward_elimination | 1 | paired | -0.01947 | -0.01754 |
| 9 | best_party | 1 | paired | -0.03750 | -0.03509 |
| 9 | cost_aware | 1 | paired | -0.02832 | -0.02632 |
| 9 | diversity_selection | 1 | paired | -0.05798 | -0.05263 |
| 9 | dynamic_selection | 1 | paired | -0.02883 | -0.02632 |
| 9 | equal_weights | 1 | paired | -0.01947 | -0.01754 |
| 9 | exhaustive_selection | 1 | paired | -0.01904 | -0.01754 |
| 9 | forward_selection | 1 | paired | -0.01904 | -0.01754 |
| 9 | learned_weights | 1 | paired | -0.03809 | -0.03509 |
| 9 | stacking | 1 | paired | -0.03750 | -0.03509 |
| 9 | threshold | 1 | paired | -0.02883 | -0.02632 |
| 9 | top_k | 1 | paired | -0.01947 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00022 | +0.00000 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01560 | -0.01462 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.01170 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00942 | -0.00877 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06741 | -0.06140 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01817 | -0.01754 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01924 | -0.01754 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02123 | -0.02047 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00022 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0011 | – | – | – |
| 2 | – | – | 0.0015 | 0.0018 | – | – | – |
| 3 | – | – | 0.0389 | – | backward_elimination 0.0041, best_party 0.0020, cost_aware 0.0018, diversity_selection 0.0034, dynamic_selection 0.0078, equal_weights 0.0077, exhaustive_selection 0.0032, forward_selection 0.0032, learned_weights 0.0077, stacking 0.0077, threshold 0.0071, top_k 0.0018 | – | – |
| 4 | – | – | 0.0057 | 0.0010 | – | – | – |
| 5 | – | – | 0.0016 | 0.0019 | – | – | – |
| 6 | – | – | 0.0072 | 0.0013 | – | – | – |
| 7 | – | – | 0.0393 | – | backward_elimination 0.0035, best_party 0.0018, cost_aware 0.0018, diversity_selection 0.0032, dynamic_selection 0.0075, equal_weights 0.0075, exhaustive_selection 0.0031, forward_selection 0.0031, learned_weights 0.0073, stacking 0.0070, threshold 0.0070, top_k 0.0030 | – | – |
| 8 | – | – | 0.0014 | 0.0017 | – | – | – |
| 9 | – | – | 0.0360 | – | backward_elimination 0.0072, best_party 0.0018, cost_aware 0.0038, diversity_selection 0.0031, dynamic_selection 0.0072, equal_weights 0.0070, exhaustive_selection 0.0043, forward_selection 0.0044, learned_weights 0.0075, stacking 0.0070, threshold 0.0060, top_k 0.0071 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
