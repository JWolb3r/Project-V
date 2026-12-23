# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.00976 | +0.00877 |
| 3 | backward_elimination | 7 | paired | -0.02841 | -0.02632 |
| 3 | best_party | 7 | paired | -0.02841 | -0.02632 |
| 3 | cost_aware | 7 | paired | -0.02841 | -0.02632 |
| 3 | diversity_selection | 7 | paired | -0.02841 | -0.02632 |
| 3 | dynamic_selection | 7 | paired | -0.00937 | -0.00877 |
| 3 | equal_weights | 7 | paired | -0.00937 | -0.00877 |
| 3 | exhaustive_selection | 7 | paired | -0.02841 | -0.02632 |
| 3 | forward_selection | 7 | paired | -0.02841 | -0.02632 |
| 3 | learned_weights | 7 | paired | -0.01915 | -0.01754 |
| 3 | stacking | 7 | paired | -0.01915 | -0.01754 |
| 3 | threshold | 7 | paired | -0.00937 | -0.00877 |
| 3 | top_k | 7 | paired | -0.02841 | -0.02632 |
| 5 | – | 4 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 2 | paired | +0.00976 | +0.00877 |
| 6 | best_party | 2 | paired | +0.00976 | +0.00877 |
| 6 | cost_aware | 2 | paired | +0.00976 | +0.00877 |
| 6 | diversity_selection | 2 | paired | -0.00987 | -0.00877 |
| 6 | dynamic_selection | 2 | paired | -0.00987 | -0.00877 |
| 6 | equal_weights | 2 | paired | -0.00987 | -0.00877 |
| 6 | exhaustive_selection | 2 | paired | +0.00976 | +0.00877 |
| 6 | forward_selection | 2 | paired | +0.00976 | +0.00877 |
| 6 | learned_weights | 2 | paired | -0.00987 | -0.00877 |
| 6 | stacking | 2 | paired | -0.00987 | -0.00877 |
| 6 | threshold | 2 | paired | -0.00987 | -0.00877 |
| 6 | top_k | 2 | paired | +0.00976 | +0.00877 |
| 8 | backward_elimination | 4 | paired | -0.00995 | -0.00877 |
| 8 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 4 | paired | -0.00995 | -0.00877 |
| 8 | dynamic_selection | 4 | paired | -0.00995 | -0.00877 |
| 8 | equal_weights | 4 | paired | -0.00995 | -0.00877 |
| 8 | exhaustive_selection | 4 | paired | -0.00995 | -0.00877 |
| 8 | forward_selection | 4 | paired | -0.00995 | -0.00877 |
| 8 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 4 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 4 | paired | -0.00995 | -0.00877 |
| 8 | top_k | 4 | paired | -0.00995 | -0.00877 |
| 9 | – | 7 | paired | -0.02841 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00967 | -0.00877 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00622 | -0.00585 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00973 | -0.00877 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00973 | -0.00877 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00967 | -0.00877 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00973 | -0.00877 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00622 | -0.00585 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00622 | -0.00585 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01608 | -0.01462 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0019 | 0.0016 | – | – | – |
| 2 | – | – | 0.0368 | 0.0013 | – | – | – |
| 3 | – | – | 0.0516 | – | backward_elimination 0.0021, best_party 0.0016, cost_aware 0.0015, diversity_selection 0.0014, dynamic_selection 0.0028, equal_weights 0.0028, exhaustive_selection 0.0014, forward_selection 0.0014, learned_weights 0.0026, stacking 0.0026, threshold 0.0027, top_k 0.0023 | – | – |
| 4 | – | – | 0.0333 | 0.0012 | – | – | – |
| 5 | – | – | 0.0017 | 0.0017 | – | – | – |
| 6 | – | – | 0.0539 | – | backward_elimination 0.0016, best_party 0.0015, cost_aware 0.0015, diversity_selection 0.0028, dynamic_selection 0.0027, equal_weights 0.0026, exhaustive_selection 0.0014, forward_selection 0.0015, learned_weights 0.0028, stacking 0.0026, threshold 0.0025, top_k 0.0014 | – | – |
| 7 | – | – | 0.0634 | 0.0015 | – | – | – |
| 8 | – | – | 0.0509 | – | backward_elimination 0.0027, best_party 0.0015, cost_aware 0.0015, diversity_selection 0.0029, dynamic_selection 0.0028, equal_weights 0.0025, exhaustive_selection 0.0026, forward_selection 0.0026, learned_weights 0.0026, stacking 0.0025, threshold 0.0026, top_k 0.0031 | – | – |
| 9 | – | – | 0.0020 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
