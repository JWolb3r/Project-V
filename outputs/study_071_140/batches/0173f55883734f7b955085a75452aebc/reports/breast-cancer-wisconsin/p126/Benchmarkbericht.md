# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00979 | -0.00877 |
| 1 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 1 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 8 | paired | -0.00979 | -0.00877 |
| 1 | dynamic_selection | 8 | paired | -0.00979 | -0.00877 |
| 1 | equal_weights | 8 | paired | -0.00979 | -0.00877 |
| 1 | exhaustive_selection | 8 | paired | -0.00979 | -0.00877 |
| 1 | forward_selection | 8 | paired | -0.00979 | -0.00877 |
| 1 | learned_weights | 8 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 8 | paired | -0.00979 | -0.00877 |
| 1 | threshold | 8 | paired | -0.00979 | -0.00877 |
| 1 | top_k | 8 | paired | -0.00979 | -0.00877 |
| 2 | backward_elimination | 4 | paired | +0.00065 | +0.00000 |
| 2 | best_party | 4 | paired | +0.00976 | +0.00877 |
| 2 | cost_aware | 4 | paired | +0.00976 | +0.00877 |
| 2 | diversity_selection | 4 | paired | +0.00065 | +0.00000 |
| 2 | dynamic_selection | 4 | paired | +0.00065 | +0.00000 |
| 2 | equal_weights | 4 | paired | +0.00065 | +0.00000 |
| 2 | exhaustive_selection | 4 | paired | +0.00065 | +0.00000 |
| 2 | forward_selection | 4 | paired | +0.00065 | +0.00000 |
| 2 | learned_weights | 4 | paired | +0.00976 | +0.00877 |
| 2 | stacking | 4 | paired | +0.00976 | +0.00877 |
| 2 | threshold | 4 | paired | +0.00065 | +0.00000 |
| 2 | top_k | 4 | paired | +0.00065 | +0.00000 |
| 3 | – | 4 | paired | +0.00976 | +0.00877 |
| 5 | – | 6 | paired | -0.00995 | -0.00877 |
| 7 | backward_elimination | 6 | paired | -0.00995 | -0.00877 |
| 7 | best_party | 6 | paired | -0.00995 | -0.00877 |
| 7 | cost_aware | 6 | paired | -0.00995 | -0.00877 |
| 7 | diversity_selection | 6 | paired | -0.00028 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | -0.00028 | +0.00000 |
| 7 | equal_weights | 6 | paired | -0.00028 | +0.00000 |
| 7 | exhaustive_selection | 6 | paired | -0.00995 | -0.00877 |
| 7 | forward_selection | 6 | paired | -0.00995 | -0.00877 |
| 7 | learned_weights | 6 | paired | -0.00028 | +0.00000 |
| 7 | stacking | 6 | paired | -0.00028 | +0.00000 |
| 7 | threshold | 6 | paired | -0.00028 | +0.00000 |
| 7 | top_k | 6 | paired | -0.00995 | -0.00877 |
| 9 | – | 8 | paired | -0.02841 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00006 | -0.00000 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00316 | +0.00292 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00006 | -0.00000 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00010 | -0.00000 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0490 | – | backward_elimination 0.0036, best_party 0.0016, cost_aware 0.0017, diversity_selection 0.0037, dynamic_selection 0.0033, equal_weights 0.0040, exhaustive_selection 0.0030, forward_selection 0.0029, learned_weights 0.0027, stacking 0.0028, threshold 0.0027, top_k 0.0030 | – | – |
| 2 | – | – | 0.0553 | – | backward_elimination 0.0029, best_party 0.0016, cost_aware 0.0021, diversity_selection 0.0027, dynamic_selection 0.0028, equal_weights 0.0026, exhaustive_selection 0.0032, forward_selection 0.0031, learned_weights 0.0032, stacking 0.0031, threshold 0.0028, top_k 0.0028 | – | – |
| 3 | – | – | 0.0020 | 0.0017 | – | – | – |
| 4 | – | – | 0.0383 | 0.0019 | – | – | – |
| 5 | – | – | 0.0018 | 0.0017 | – | – | – |
| 6 | – | – | 0.0350 | 0.0014 | – | – | – |
| 7 | – | – | 0.0487 | – | backward_elimination 0.0018, best_party 0.0019, cost_aware 0.0017, diversity_selection 0.0030, dynamic_selection 0.0033, equal_weights 0.0027, exhaustive_selection 0.0016, forward_selection 0.0021, learned_weights 0.0036, stacking 0.0032, threshold 0.0033, top_k 0.0020 | – | – |
| 8 | – | – | 0.0473 | 0.0014 | – | – | – |
| 9 | – | – | 0.0018 | 0.0015 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
