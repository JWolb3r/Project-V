# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00125 | +0.00000 |
| 1 | best_party | 5 | paired | +0.00125 | +0.00000 |
| 1 | cost_aware | 5 | paired | +0.00125 | +0.00000 |
| 1 | diversity_selection | 5 | paired | -0.00909 | -0.00877 |
| 1 | dynamic_selection | 5 | paired | +0.00065 | +0.00000 |
| 1 | equal_weights | 5 | paired | +0.00065 | +0.00000 |
| 1 | exhaustive_selection | 5 | paired | +0.00125 | +0.00000 |
| 1 | forward_selection | 5 | paired | +0.00125 | +0.00000 |
| 1 | learned_weights | 5 | paired | +0.00125 | +0.00000 |
| 1 | stacking | 5 | paired | +0.00065 | +0.00000 |
| 1 | threshold | 5 | paired | +0.00065 | +0.00000 |
| 1 | top_k | 5 | paired | +0.00125 | +0.00000 |
| 2 | backward_elimination | 8 | paired | -0.03752 | -0.03509 |
| 2 | best_party | 8 | paired | -0.03692 | -0.03509 |
| 2 | cost_aware | 8 | paired | -0.03692 | -0.03509 |
| 2 | diversity_selection | 8 | paired | -0.00995 | -0.00877 |
| 2 | dynamic_selection | 8 | paired | -0.01876 | -0.01754 |
| 2 | equal_weights | 8 | paired | -0.00956 | -0.00877 |
| 2 | exhaustive_selection | 8 | paired | -0.01876 | -0.01754 |
| 2 | forward_selection | 8 | paired | -0.02841 | -0.02632 |
| 2 | learned_weights | 8 | paired | -0.04726 | -0.04386 |
| 2 | stacking | 8 | paired | -0.01833 | -0.01754 |
| 2 | threshold | 8 | paired | -0.00956 | -0.00877 |
| 2 | top_k | 8 | paired | -0.00956 | -0.00877 |
| 3 | – | 9 | paired | -0.02783 | -0.02632 |
| 4 | – | 8 | paired | -0.04804 | -0.04386 |
| 6 | backward_elimination | 9 | paired | -0.01864 | -0.01754 |
| 6 | best_party | 9 | paired | -0.01864 | -0.01754 |
| 6 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 6 | diversity_selection | 9 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 6 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 6 | exhaustive_selection | 9 | paired | -0.01864 | -0.01754 |
| 6 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 6 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 6 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 6 | threshold | 9 | paired | -0.01915 | -0.01754 |
| 6 | top_k | 9 | paired | -0.01864 | -0.01754 |
| 7 | – | 5 | paired | +0.00125 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00877 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01810 | -0.01754 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01846 | -0.01754 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01527 | -0.01462 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02487 | -0.02339 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00935 | -0.00877 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00635 | -0.00585 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00898 | -0.00877 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01205 | -0.01170 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00930 | -0.00877 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01810 | -0.01754 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.01754 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2793 | – | backward_elimination 0.0058, best_party 0.0046, cost_aware 0.0147, diversity_selection 0.0081, dynamic_selection 0.0540, equal_weights 0.0316, exhaustive_selection 0.0055, forward_selection 0.0061, learned_weights 0.0263, stacking 0.0456, threshold 0.0263, top_k 0.0075 | 24576 | – |
| 2 | – | – | 0.2853 | – | backward_elimination 0.0254, best_party 0.0060, cost_aware 0.0068, diversity_selection 0.0114, dynamic_selection 0.0263, equal_weights 0.0276, exhaustive_selection 0.0333, forward_selection 0.0146, learned_weights 0.0274, stacking 0.0342, threshold 0.0358, top_k 0.0310 | 20480 | – |
| 3 | – | – | 0.0148 | 0.0052 | – | 24576 | – |
| 4 | – | – | 0.0106 | 0.0048 | – | 16384 | – |
| 5 | – | – | 0.0809 | 0.0043 | – | – | – |
| 6 | – | – | 0.2417 | – | backward_elimination 0.0069, best_party 0.0104, cost_aware 0.0061, diversity_selection 0.0400, dynamic_selection 0.0347, equal_weights 0.0298, exhaustive_selection 0.0083, forward_selection 0.0099, learned_weights 0.0300, stacking 0.0273, threshold 0.0203, top_k 0.0125 | 581632 | – |
| 7 | – | – | 0.0170 | 0.0064 | – | 16384 | – |
| 8 | – | – | 0.0792 | 0.0037 | – | – | – |
| 9 | – | – | 0.2024 | 0.0037 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
