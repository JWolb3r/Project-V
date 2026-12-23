# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02775 | -0.02632 |
| 3 | – | 7 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 7 | paired | +0.01947 | +0.01754 |
| 5 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 5 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 5 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 7 | paired | +0.00979 | +0.00877 |
| 5 | equal_weights | 7 | paired | +0.00979 | +0.00877 |
| 5 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 5 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 5 | learned_weights | 7 | paired | +0.01947 | +0.01754 |
| 5 | stacking | 7 | paired | +0.02904 | +0.02632 |
| 5 | threshold | 7 | paired | +0.00979 | +0.00877 |
| 5 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 4 | paired | -0.00935 | -0.00877 |
| 6 | best_party | 4 | paired | -0.01004 | -0.00877 |
| 6 | cost_aware | 4 | paired | -0.01004 | -0.00877 |
| 6 | diversity_selection | 4 | paired | -0.00935 | -0.00877 |
| 6 | dynamic_selection | 4 | paired | +0.00991 | +0.00877 |
| 6 | equal_weights | 4 | paired | +0.00991 | +0.00877 |
| 6 | exhaustive_selection | 4 | paired | -0.00935 | -0.00877 |
| 6 | forward_selection | 4 | paired | -0.00935 | -0.00877 |
| 6 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 4 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 4 | paired | +0.00991 | +0.00877 |
| 6 | top_k | 4 | paired | +0.00991 | +0.00877 |
| 8 | – | 1 | paired | -0.01947 | -0.01754 |
| 9 | backward_elimination | 1 | paired | -0.01904 | -0.01754 |
| 9 | best_party | 1 | paired | -0.01904 | -0.01754 |
| 9 | cost_aware | 1 | paired | -0.01904 | -0.01754 |
| 9 | diversity_selection | 1 | paired | -0.01947 | -0.01754 |
| 9 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 1 | paired | -0.00968 | -0.00877 |
| 9 | exhaustive_selection | 1 | paired | -0.01904 | -0.01754 |
| 9 | forward_selection | 1 | paired | -0.01904 | -0.01754 |
| 9 | learned_weights | 1 | paired | -0.01947 | -0.01754 |
| 9 | stacking | 1 | paired | -0.00909 | -0.00877 |
| 9 | threshold | 1 | paired | -0.00968 | -0.00877 |
| 9 | top_k | 1 | paired | -0.01904 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01574 | -0.01462 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00297 | -0.00292 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00657 | +0.00585 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00292 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00877 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00292 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00946 | -0.00877 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00961 | -0.00877 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00877 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00946 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0060 | 0.0011 | – | – | – |
| 2 | – | – | 0.0015 | 0.0019 | – | – | – |
| 3 | – | – | 0.0016 | 0.0020 | – | – | – |
| 4 | – | – | 0.0057 | 0.0011 | – | – | – |
| 5 | – | – | 0.0212 | – | backward_elimination 0.0024, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0018, dynamic_selection 0.0050, equal_weights 0.0049, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0061, stacking 0.0051, threshold 0.0046, top_k 0.0021 | – | – |
| 6 | – | – | 0.0213 | – | backward_elimination 0.0034, best_party 0.0018, cost_aware 0.0018, diversity_selection 0.0031, dynamic_selection 0.0045, equal_weights 0.0045, exhaustive_selection 0.0034, forward_selection 0.0034, learned_weights 0.0046, stacking 0.0045, threshold 0.0053, top_k 0.0049 | – | – |
| 7 | – | – | 0.0067 | 0.0011 | – | – | – |
| 8 | – | – | 0.0017 | 0.0021 | – | – | – |
| 9 | – | – | 0.0231 | – | backward_elimination 0.0018, best_party 0.0018, cost_aware 0.0018, diversity_selection 0.0033, dynamic_selection 0.0049, equal_weights 0.0045, exhaustive_selection 0.0017, forward_selection 0.0016, learned_weights 0.0047, stacking 0.0048, threshold 0.0045, top_k 0.0018 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
