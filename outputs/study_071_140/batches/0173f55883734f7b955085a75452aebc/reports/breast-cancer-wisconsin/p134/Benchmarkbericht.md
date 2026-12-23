# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.01915 | -0.01754 |
| 1 | best_party | 8 | paired | -0.03693 | -0.03509 |
| 1 | cost_aware | 8 | paired | -0.03693 | -0.03509 |
| 1 | diversity_selection | 8 | paired | -0.02841 | -0.02632 |
| 1 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 8 | paired | -0.02841 | -0.02632 |
| 1 | exhaustive_selection | 8 | paired | -0.01915 | -0.01754 |
| 1 | forward_selection | 8 | paired | -0.02841 | -0.02632 |
| 1 | learned_weights | 8 | paired | -0.01915 | -0.01754 |
| 1 | stacking | 8 | paired | -0.02841 | -0.02632 |
| 1 | threshold | 8 | paired | -0.02841 | -0.02632 |
| 1 | top_k | 8 | paired | -0.02841 | -0.02632 |
| 3 | – | 6 | paired | -0.01923 | -0.01754 |
| 4 | backward_elimination | 6 | paired | -0.00995 | -0.00877 |
| 4 | best_party | 6 | paired | -0.01923 | -0.01754 |
| 4 | cost_aware | 6 | paired | -0.00995 | -0.00877 |
| 4 | diversity_selection | 6 | paired | -0.00995 | -0.00877 |
| 4 | dynamic_selection | 6 | paired | -0.00059 | +0.00000 |
| 4 | equal_weights | 6 | paired | -0.00995 | -0.00877 |
| 4 | exhaustive_selection | 6 | paired | -0.00995 | -0.00877 |
| 4 | forward_selection | 6 | paired | -0.00995 | -0.00877 |
| 4 | learned_weights | 6 | paired | -0.00995 | -0.00877 |
| 4 | stacking | 6 | paired | -0.00956 | -0.00877 |
| 4 | threshold | 6 | paired | -0.00995 | -0.00877 |
| 4 | top_k | 6 | paired | -0.00995 | -0.00877 |
| 5 | backward_elimination | 2 | paired | +0.02779 | +0.02632 |
| 5 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 5 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 5 | diversity_selection | 2 | paired | +0.02822 | +0.02632 |
| 5 | dynamic_selection | 2 | paired | -0.01072 | -0.00877 |
| 5 | equal_weights | 2 | paired | +0.02779 | +0.02632 |
| 5 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 5 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 5 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 2 | paired | +0.00785 | +0.00877 |
| 5 | threshold | 2 | paired | -0.00071 | +0.00000 |
| 5 | top_k | 2 | paired | +0.00000 | +0.00000 |
| 7 | – | 2 | paired | -0.02892 | -0.02632 |
| 9 | – | 8 | paired | -0.02905 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00877 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00877 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00352 | -0.00292 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01303 | -0.01170 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00338 | -0.00292 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01279 | -0.01170 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01279 | -0.01170 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00970 | -0.00877 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00044 | -0.00000 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02573 | -0.02339 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01563 | -0.01462 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01872 | -0.01754 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00377 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0758 | – | backward_elimination 0.0040, best_party 0.0020, cost_aware 0.0017, diversity_selection 0.0039, dynamic_selection 0.0040, equal_weights 0.0051, exhaustive_selection 0.0032, forward_selection 0.0048, learned_weights 0.0038, stacking 0.0043, threshold 0.0047, top_k 0.0045 | – | – |
| 2 | – | – | 0.0368 | 0.0013 | – | – | – |
| 3 | – | – | 0.0019 | 0.0016 | – | – | – |
| 4 | – | – | 0.0736 | – | backward_elimination 0.0031, best_party 0.0023, cost_aware 0.0030, diversity_selection 0.0041, dynamic_selection 0.0039, equal_weights 0.0041, exhaustive_selection 0.0025, forward_selection 0.0033, learned_weights 0.0038, stacking 0.0040, threshold 0.0041, top_k 0.0028 | – | – |
| 5 | – | – | 0.0754 | – | backward_elimination 0.0048, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0031, dynamic_selection 0.0041, equal_weights 0.0041, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0043, stacking 0.0040, threshold 0.0025, top_k 0.0018 | – | – |
| 6 | – | – | 0.0338 | 0.0012 | – | – | – |
| 7 | – | – | 0.0019 | 0.0016 | – | – | – |
| 8 | – | – | 0.0493 | 0.0014 | – | – | – |
| 9 | – | – | 0.0021 | 0.0016 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
