# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | +0.00991 | +0.00877 |
| 3 | – | 1 | paired | -0.01865 | -0.01754 |
| 6 | backward_elimination | 1 | paired | -0.01865 | -0.01754 |
| 6 | best_party | 1 | paired | -0.01865 | -0.01754 |
| 6 | cost_aware | 1 | paired | -0.01865 | -0.01754 |
| 6 | diversity_selection | 1 | paired | -0.01865 | -0.01754 |
| 6 | dynamic_selection | 1 | paired | -0.00968 | -0.00877 |
| 6 | equal_weights | 1 | paired | -0.00968 | -0.00877 |
| 6 | exhaustive_selection | 1 | paired | -0.01865 | -0.01754 |
| 6 | forward_selection | 1 | paired | -0.01865 | -0.01754 |
| 6 | learned_weights | 1 | paired | -0.00968 | -0.00877 |
| 6 | stacking | 1 | paired | +0.00957 | +0.00877 |
| 6 | threshold | 1 | paired | -0.00968 | -0.00877 |
| 6 | top_k | 1 | paired | -0.01865 | -0.01754 |
| 7 | – | 5 | paired | -0.02851 | -0.02632 |
| 8 | backward_elimination | 4 | paired | +0.00991 | +0.00877 |
| 8 | best_party | 4 | paired | +0.00991 | +0.00877 |
| 8 | cost_aware | 4 | paired | +0.00991 | +0.00877 |
| 8 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 4 | paired | +0.00991 | +0.00877 |
| 8 | forward_selection | 4 | paired | +0.00991 | +0.00877 |
| 8 | learned_weights | 4 | paired | +0.00991 | +0.00877 |
| 8 | stacking | 4 | paired | -0.02021 | -0.01754 |
| 8 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 4 | paired | +0.00991 | +0.00877 |
| 9 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00291 | -0.00292 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00323 | -0.00292 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00291 | -0.00292 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00291 | -0.00292 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00323 | -0.00292 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00622 | -0.00585 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00291 | -0.00292 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00291 | -0.00292 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01242 | -0.01170 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00291 | -0.00292 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00323 | -0.00292 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00355 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0055 | 0.0010 | – | – | – |
| 2 | – | – | 0.0015 | 0.0018 | – | – | – |
| 3 | – | – | 0.0014 | 0.0017 | – | – | – |
| 4 | – | – | 0.0057 | 0.0010 | – | – | – |
| 5 | – | – | 0.0071 | 0.0012 | – | – | – |
| 6 | – | – | 0.0155 | – | backward_elimination 0.0023, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0017, dynamic_selection 0.0032, equal_weights 0.0032, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0032, stacking 0.0031, threshold 0.0034, top_k 0.0018 | – | – |
| 7 | – | – | 0.0017 | 0.0023 | – | – | – |
| 8 | – | – | 0.0152 | – | backward_elimination 0.0017, best_party 0.0023, cost_aware 0.0017, diversity_selection 0.0031, dynamic_selection 0.0034, equal_weights 0.0034, exhaustive_selection 0.0017, forward_selection 0.0017, learned_weights 0.0034, stacking 0.0033, threshold 0.0033, top_k 0.0017 | – | – |
| 9 | – | – | 0.0148 | – | backward_elimination 0.0019, best_party 0.0019, cost_aware 0.0019, diversity_selection 0.0034, dynamic_selection 0.0033, equal_weights 0.0031, exhaustive_selection 0.0017, forward_selection 0.0019, learned_weights 0.0043, stacking 0.0036, threshold 0.0036, top_k 0.0020 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
