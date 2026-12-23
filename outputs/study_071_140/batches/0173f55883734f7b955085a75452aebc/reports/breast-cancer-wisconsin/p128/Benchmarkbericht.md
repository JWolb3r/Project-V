# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95353 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.00000 | +0.00000 |
| 2 | backward_elimination | 6 | paired | -0.01833 | -0.01754 |
| 2 | best_party | 6 | paired | -0.01833 | -0.01754 |
| 2 | cost_aware | 6 | paired | -0.01833 | -0.01754 |
| 2 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 2 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 6 | paired | -0.01833 | -0.01754 |
| 2 | forward_selection | 6 | paired | -0.01833 | -0.01754 |
| 2 | learned_weights | 6 | paired | -0.01833 | -0.01754 |
| 2 | stacking | 6 | paired | -0.01833 | -0.01754 |
| 2 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 2 | top_k | 6 | paired | -0.01833 | -0.01754 |
| 3 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 4 | paired | +0.01894 | +0.01754 |
| 3 | dynamic_selection | 4 | paired | +0.01894 | +0.01754 |
| 3 | equal_weights | 4 | paired | +0.01894 | +0.01754 |
| 3 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 4 | paired | +0.00976 | +0.00877 |
| 3 | stacking | 4 | paired | +0.01894 | +0.01754 |
| 3 | threshold | 4 | paired | +0.01894 | +0.01754 |
| 3 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 9 | paired | -0.00937 | -0.00877 |
| 5 | best_party | 9 | paired | -0.00937 | -0.00877 |
| 5 | cost_aware | 9 | paired | -0.00937 | -0.00877 |
| 5 | diversity_selection | 9 | paired | -0.00979 | -0.00877 |
| 5 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 5 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 5 | exhaustive_selection | 9 | paired | -0.00937 | -0.00877 |
| 5 | forward_selection | 9 | paired | -0.00937 | -0.00877 |
| 5 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 5 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 5 | top_k | 9 | paired | -0.00937 | -0.00877 |
| 7 | – | 9 | paired | +0.00000 | +0.00000 |
| 8 | – | 4 | paired | +0.01894 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00286 | -0.00292 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00923 | -0.00877 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00923 | -0.00877 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00923 | -0.00877 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00306 | -0.00292 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00923 | -0.00877 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00923 | -0.00877 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00923 | -0.00877 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00631 | +0.00585 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0018 | 0.0016 | – | – | – |
| 2 | – | – | 0.0461 | – | backward_elimination 0.0023, best_party 0.0017, cost_aware 0.0016, diversity_selection 0.0028, dynamic_selection 0.0028, equal_weights 0.0026, exhaustive_selection 0.0014, forward_selection 0.0015, learned_weights 0.0026, stacking 0.0031, threshold 0.0037, top_k 0.0016 | – | – |
| 3 | – | – | 0.0507 | – | backward_elimination 0.0016, best_party 0.0017, cost_aware 0.0016, diversity_selection 0.0027, dynamic_selection 0.0034, equal_weights 0.0045, exhaustive_selection 0.0018, forward_selection 0.0017, learned_weights 0.0032, stacking 0.0034, threshold 0.0030, top_k 0.0018 | – | – |
| 4 | – | – | 0.0403 | 0.0014 | – | – | – |
| 5 | – | – | 0.0495 | – | backward_elimination 0.0017, best_party 0.0019, cost_aware 0.0022, diversity_selection 0.0030, dynamic_selection 0.0043, equal_weights 0.0027, exhaustive_selection 0.0016, forward_selection 0.0017, learned_weights 0.0030, stacking 0.0043, threshold 0.0031, top_k 0.0019 | – | – |
| 6 | – | – | 0.0343 | 0.0012 | – | – | – |
| 7 | – | – | 0.0018 | 0.0016 | – | – | – |
| 8 | – | – | 0.0018 | 0.0015 | – | – | – |
| 9 | – | – | 0.0501 | 0.0015 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
