# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96266 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.99053 | 0.99123 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01904 | -0.01754 |
| 2 | best_party | 1 | paired | -0.03873 | -0.03509 |
| 2 | cost_aware | 1 | paired | -0.03873 | -0.03509 |
| 2 | diversity_selection | 1 | paired | -0.03873 | -0.03509 |
| 2 | dynamic_selection | 1 | paired | -0.01947 | -0.01754 |
| 2 | equal_weights | 1 | paired | -0.02883 | -0.02632 |
| 2 | exhaustive_selection | 1 | paired | -0.01904 | -0.01754 |
| 2 | forward_selection | 1 | paired | -0.01904 | -0.01754 |
| 2 | learned_weights | 1 | paired | -0.02938 | -0.02632 |
| 2 | stacking | 1 | paired | -0.01830 | -0.01754 |
| 2 | threshold | 1 | paired | -0.02883 | -0.02632 |
| 2 | top_k | 1 | paired | -0.01904 | -0.01754 |
| 4 | backward_elimination | 5 | paired | -0.00936 | -0.00877 |
| 4 | best_party | 5 | paired | -0.00936 | -0.00877 |
| 4 | cost_aware | 5 | paired | -0.00936 | -0.00877 |
| 4 | diversity_selection | 5 | paired | -0.00936 | -0.00877 |
| 4 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 5 | paired | -0.00936 | -0.00877 |
| 4 | forward_selection | 5 | paired | -0.00936 | -0.00877 |
| 4 | learned_weights | 5 | paired | +0.01947 | +0.01754 |
| 4 | stacking | 5 | paired | +0.01947 | +0.01754 |
| 4 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 5 | paired | -0.00936 | -0.00877 |
| 6 | – | 1 | paired | -0.03873 | -0.03509 |
| 7 | – | 3 | paired | -0.00935 | -0.00877 |
| 8 | – | 5 | paired | +0.02904 | +0.02632 |
| 9 | backward_elimination | 3 | paired | +0.00055 | +0.00000 |
| 9 | best_party | 3 | paired | -0.00935 | -0.00877 |
| 9 | cost_aware | 3 | paired | -0.00935 | -0.00877 |
| 9 | diversity_selection | 3 | paired | -0.00935 | -0.00877 |
| 9 | dynamic_selection | 3 | paired | -0.02860 | -0.02632 |
| 9 | equal_weights | 3 | paired | -0.01937 | -0.01754 |
| 9 | exhaustive_selection | 3 | paired | +0.00055 | +0.00000 |
| 9 | forward_selection | 3 | paired | -0.00935 | -0.00877 |
| 9 | learned_weights | 3 | paired | -0.01723 | -0.01754 |
| 9 | stacking | 3 | paired | -0.01937 | -0.01754 |
| 9 | threshold | 3 | paired | -0.01937 | -0.01754 |
| 9 | top_k | 3 | paired | -0.01937 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01914 | -0.01754 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01914 | -0.01754 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01607 | -0.01462 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00928 | -0.00877 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00928 | -0.00877 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00634 | -0.00585 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00905 | -0.00877 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00607 | -0.00585 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01914 | -0.01754 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01592 | -0.01462 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01607 | -0.01462 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01602 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0060 | 0.0013 | – | – | – |
| 2 | – | – | 0.0336 | – | backward_elimination 0.0039, best_party 0.0019, cost_aware 0.0019, diversity_selection 0.0064, dynamic_selection 0.0084, equal_weights 0.0081, exhaustive_selection 0.0033, forward_selection 0.0032, learned_weights 0.0076, stacking 0.0076, threshold 0.0074, top_k 0.0030 | – | – |
| 3 | – | – | 0.0065 | 0.0013 | – | – | – |
| 4 | – | – | 0.0392 | – | backward_elimination 0.0021, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0017, dynamic_selection 0.0077, equal_weights 0.0075, exhaustive_selection 0.0017, forward_selection 0.0017, learned_weights 0.0078, stacking 0.0074, threshold 0.0072, top_k 0.0016 | – | – |
| 5 | – | – | 0.0072 | 0.0013 | – | – | – |
| 6 | – | – | 0.0016 | 0.0018 | – | – | – |
| 7 | – | – | 0.0016 | 0.0019 | – | – | – |
| 8 | – | – | 0.0016 | 0.0018 | – | – | – |
| 9 | – | – | 0.0358 | – | backward_elimination 0.0031, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0030, dynamic_selection 0.0080, equal_weights 0.0073, exhaustive_selection 0.0030, forward_selection 0.0016, learned_weights 0.0071, stacking 0.0075, threshold 0.0070, top_k 0.0046 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
