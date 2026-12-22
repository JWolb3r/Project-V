# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92597 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92597 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92597 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00979 | -0.00877 |
| 3 | – | 2 | paired | +0.00065 | +0.00000 |
| 4 | – | 5 | paired | -0.04589 | -0.04386 |
| 6 | backward_elimination | 9 | paired | -0.01915 | -0.01754 |
| 6 | best_party | 9 | paired | +0.00031 | +0.00000 |
| 6 | cost_aware | 9 | paired | -0.01915 | -0.01754 |
| 6 | diversity_selection | 9 | paired | +0.00968 | +0.00877 |
| 6 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 6 | equal_weights | 9 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 9 | paired | -0.01915 | -0.01754 |
| 6 | forward_selection | 9 | paired | -0.01915 | -0.01754 |
| 6 | learned_weights | 9 | paired | +0.00031 | +0.00000 |
| 6 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 9 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 7 | backward_elimination | 5 | paired | -0.03637 | -0.03509 |
| 7 | best_party | 5 | paired | -0.04589 | -0.04386 |
| 7 | cost_aware | 5 | paired | -0.03637 | -0.03509 |
| 7 | diversity_selection | 5 | paired | -0.03637 | -0.03509 |
| 7 | dynamic_selection | 5 | paired | -0.00920 | -0.00877 |
| 7 | equal_weights | 5 | paired | -0.02787 | -0.02632 |
| 7 | exhaustive_selection | 5 | paired | -0.03637 | -0.03509 |
| 7 | forward_selection | 5 | paired | -0.03637 | -0.03509 |
| 7 | learned_weights | 5 | paired | -0.04589 | -0.04386 |
| 7 | stacking | 5 | paired | -0.02787 | -0.02632 |
| 7 | threshold | 5 | paired | -0.02787 | -0.02632 |
| 7 | top_k | 5 | paired | -0.03637 | -0.03509 |
| 8 | backward_elimination | 2 | paired | +0.01894 | +0.01754 |
| 8 | best_party | 2 | paired | -0.00909 | -0.00877 |
| 8 | cost_aware | 2 | paired | -0.00909 | -0.00877 |
| 8 | diversity_selection | 2 | paired | -0.00909 | -0.00877 |
| 8 | dynamic_selection | 2 | paired | +0.01844 | +0.01754 |
| 8 | equal_weights | 2 | paired | +0.01894 | +0.01754 |
| 8 | exhaustive_selection | 2 | paired | +0.01894 | +0.01754 |
| 8 | forward_selection | 2 | paired | -0.00909 | -0.00877 |
| 8 | learned_weights | 2 | paired | -0.00071 | +0.00000 |
| 8 | stacking | 2 | paired | +0.02822 | +0.02632 |
| 8 | threshold | 2 | paired | +0.01894 | +0.01754 |
| 8 | top_k | 2 | paired | +0.01894 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00298 | -0.00292 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02154 | -0.02047 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01834 | -0.01754 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01219 | -0.01170 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01822 | -0.01754 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00019 | -0.00000 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00298 | -0.00292 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01193 | -0.01170 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00011 | -0.00000 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01219 | -0.01170 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02154 | -0.02047 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01543 | -0.01462 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01219 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0025 | 0.0016 | – | – | – |
| 2 | – | – | 0.0375 | 0.0014 | – | – | – |
| 3 | – | – | 0.0020 | 0.0017 | – | – | – |
| 4 | – | – | 0.0020 | 0.0019 | – | – | – |
| 5 | – | – | 0.0341 | 0.0013 | – | – | – |
| 6 | – | – | 0.0599 | – | backward_elimination 0.0035, best_party 0.0016, cost_aware 0.0028, diversity_selection 0.0027, dynamic_selection 0.0040, equal_weights 0.0035, exhaustive_selection 0.0025, forward_selection 0.0026, learned_weights 0.0037, stacking 0.0037, threshold 0.0037, top_k 0.0025 | – | – |
| 7 | – | – | 0.0571 | – | backward_elimination 0.0026, best_party 0.0015, cost_aware 0.0026, diversity_selection 0.0026, dynamic_selection 0.0042, equal_weights 0.0039, exhaustive_selection 0.0026, forward_selection 0.0027, learned_weights 0.0039, stacking 0.0041, threshold 0.0038, top_k 0.0025 | – | – |
| 8 | – | – | 0.0624 | – | backward_elimination 0.0036, best_party 0.0017, cost_aware 0.0023, diversity_selection 0.0019, dynamic_selection 0.0048, equal_weights 0.0046, exhaustive_selection 0.0042, forward_selection 0.0019, learned_weights 0.0069, stacking 0.0041, threshold 0.0046, top_k 0.0043 | – | – |
| 9 | – | – | 0.0510 | 0.0015 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
