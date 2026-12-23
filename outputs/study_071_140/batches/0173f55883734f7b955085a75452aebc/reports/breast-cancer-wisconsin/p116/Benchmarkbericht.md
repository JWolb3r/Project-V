# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | +0.00055 | +0.00000 |
| 3 | best_party | 2 | paired | -0.00935 | -0.00877 |
| 3 | cost_aware | 2 | paired | -0.00935 | -0.00877 |
| 3 | diversity_selection | 2 | paired | -0.00935 | -0.00877 |
| 3 | dynamic_selection | 2 | paired | -0.02860 | -0.02632 |
| 3 | equal_weights | 2 | paired | -0.01937 | -0.01754 |
| 3 | exhaustive_selection | 2 | paired | +0.00055 | +0.00000 |
| 3 | forward_selection | 2 | paired | -0.00935 | -0.00877 |
| 3 | learned_weights | 2 | paired | -0.01723 | -0.01754 |
| 3 | stacking | 2 | paired | -0.01937 | -0.01754 |
| 3 | threshold | 2 | paired | -0.01937 | -0.01754 |
| 3 | top_k | 2 | paired | -0.01937 | -0.01754 |
| 4 | – | 6 | paired | +0.02904 | +0.02632 |
| 5 | backward_elimination | 6 | paired | -0.00936 | -0.00877 |
| 5 | best_party | 6 | paired | -0.00936 | -0.00877 |
| 5 | cost_aware | 6 | paired | -0.00936 | -0.00877 |
| 5 | diversity_selection | 6 | paired | -0.00936 | -0.00877 |
| 5 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 6 | paired | -0.00936 | -0.00877 |
| 5 | forward_selection | 6 | paired | -0.00936 | -0.00877 |
| 5 | learned_weights | 6 | paired | +0.01947 | +0.01754 |
| 5 | stacking | 6 | paired | +0.01947 | +0.01754 |
| 5 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 6 | paired | -0.00936 | -0.00877 |
| 7 | backward_elimination | 1 | paired | -0.01904 | -0.01754 |
| 7 | best_party | 1 | paired | -0.03873 | -0.03509 |
| 7 | cost_aware | 1 | paired | -0.03873 | -0.03509 |
| 7 | diversity_selection | 1 | paired | -0.03873 | -0.03509 |
| 7 | dynamic_selection | 1 | paired | -0.01947 | -0.01754 |
| 7 | equal_weights | 1 | paired | -0.02883 | -0.02632 |
| 7 | exhaustive_selection | 1 | paired | -0.01904 | -0.01754 |
| 7 | forward_selection | 1 | paired | -0.01904 | -0.01754 |
| 7 | learned_weights | 1 | paired | -0.02938 | -0.02632 |
| 7 | stacking | 1 | paired | -0.01830 | -0.01754 |
| 7 | threshold | 1 | paired | -0.02883 | -0.02632 |
| 7 | top_k | 1 | paired | -0.01904 | -0.01754 |
| 8 | – | 2 | paired | -0.00935 | -0.00877 |
| 9 | – | 1 | paired | -0.03873 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01607 | -0.01462 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01602 | -0.01462 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00634 | -0.00585 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01592 | -0.01462 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00607 | -0.00585 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01914 | -0.01754 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00877 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00905 | -0.00877 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01607 | -0.01462 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00877 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01914 | -0.01754 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01914 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0055 | 0.0010 | – | – | – |
| 2 | – | – | 0.0055 | 0.0010 | – | – | – |
| 3 | – | – | 0.0343 | – | backward_elimination 0.0040, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0032, dynamic_selection 0.0075, equal_weights 0.0074, exhaustive_selection 0.0032, forward_selection 0.0017, learned_weights 0.0080, stacking 0.0072, threshold 0.0070, top_k 0.0043 | – | – |
| 4 | – | – | 0.0016 | 0.0019 | – | – | – |
| 5 | – | – | 0.0357 | – | backward_elimination 0.0016, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0016, dynamic_selection 0.0071, equal_weights 0.0075, exhaustive_selection 0.0017, forward_selection 0.0016, learned_weights 0.0072, stacking 0.0075, threshold 0.0071, top_k 0.0016 | – | – |
| 6 | – | – | 0.0067 | 0.0011 | – | – | – |
| 7 | – | – | 0.0341 | – | backward_elimination 0.0039, best_party 0.0017, cost_aware 0.0017, diversity_selection 0.0061, dynamic_selection 0.0076, equal_weights 0.0075, exhaustive_selection 0.0032, forward_selection 0.0031, learned_weights 0.0072, stacking 0.0089, threshold 0.0082, top_k 0.0031 | – | – |
| 8 | – | – | 0.0016 | 0.0019 | – | – | – |
| 9 | – | – | 0.0015 | 0.0017 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
