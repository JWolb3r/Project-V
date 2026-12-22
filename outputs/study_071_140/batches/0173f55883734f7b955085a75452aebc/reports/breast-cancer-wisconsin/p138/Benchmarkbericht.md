# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90665 | 0.91228 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01915 | -0.01754 |
| 2 | – | 7 | paired | -0.06521 | -0.06140 |
| 4 | backward_elimination | 9 | paired | -0.01915 | -0.01754 |
| 4 | best_party | 9 | paired | -0.01915 | -0.01754 |
| 4 | cost_aware | 9 | paired | -0.01915 | -0.01754 |
| 4 | diversity_selection | 9 | paired | -0.00979 | -0.00877 |
| 4 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 4 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 4 | exhaustive_selection | 9 | paired | -0.01915 | -0.01754 |
| 4 | forward_selection | 9 | paired | -0.01915 | -0.01754 |
| 4 | learned_weights | 9 | paired | -0.00979 | -0.00877 |
| 4 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 4 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 4 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 5 | backward_elimination | 3 | paired | +0.01894 | +0.01754 |
| 5 | best_party | 3 | paired | -0.00837 | -0.00877 |
| 5 | cost_aware | 3 | paired | -0.00837 | -0.00877 |
| 5 | diversity_selection | 3 | paired | +0.01894 | +0.01754 |
| 5 | dynamic_selection | 3 | paired | +0.01894 | +0.01754 |
| 5 | equal_weights | 3 | paired | +0.01894 | +0.01754 |
| 5 | exhaustive_selection | 3 | paired | +0.01894 | +0.01754 |
| 5 | forward_selection | 3 | paired | +0.01894 | +0.01754 |
| 5 | learned_weights | 3 | paired | +0.01894 | +0.01754 |
| 5 | stacking | 3 | paired | +0.01844 | +0.01754 |
| 5 | threshold | 3 | paired | +0.01894 | +0.01754 |
| 5 | top_k | 3 | paired | +0.01894 | +0.01754 |
| 6 | – | 3 | paired | -0.00837 | -0.00877 |
| 8 | backward_elimination | 7 | paired | -0.00920 | -0.00877 |
| 8 | best_party | 7 | paired | -0.04654 | -0.04386 |
| 8 | cost_aware | 7 | paired | -0.04654 | -0.04386 |
| 8 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 7 | paired | -0.02787 | -0.02632 |
| 8 | exhaustive_selection | 7 | paired | -0.00920 | -0.00877 |
| 8 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 7 | paired | -0.02787 | -0.02632 |
| 8 | stacking | 7 | paired | -0.02787 | -0.02632 |
| 8 | threshold | 7 | paired | -0.02787 | -0.02632 |
| 8 | top_k | 7 | paired | -0.04654 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02469 | -0.02339 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00007 | -0.00000 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02469 | -0.02339 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00624 | -0.00585 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00641 | -0.00585 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00624 | -0.00585 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01558 | -0.01462 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00624 | -0.00585 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03091 | -0.02924 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0018 | 0.0021 | – | – | – |
| 2 | – | – | 0.0024 | 0.0034 | – | – | – |
| 3 | – | – | 0.0367 | 0.0012 | – | – | – |
| 4 | – | – | 0.0610 | – | backward_elimination 0.0027, best_party 0.0017, cost_aware 0.0017, diversity_selection 0.0045, dynamic_selection 0.0046, equal_weights 0.0042, exhaustive_selection 0.0019, forward_selection 0.0019, learned_weights 0.0053, stacking 0.0042, threshold 0.0038, top_k 0.0014 | – | – |
| 5 | – | – | 0.0656 | – | backward_elimination 0.0034, best_party 0.0019, cost_aware 0.0016, diversity_selection 0.0031, dynamic_selection 0.0053, equal_weights 0.0040, exhaustive_selection 0.0035, forward_selection 0.0032, learned_weights 0.0042, stacking 0.0039, threshold 0.0046, top_k 0.0034 | – | – |
| 6 | – | – | 0.0020 | 0.0016 | – | – | – |
| 7 | – | – | 0.0336 | 0.0012 | – | – | – |
| 8 | – | – | 0.0575 | – | backward_elimination 0.0035, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0036, dynamic_selection 0.0040, equal_weights 0.0039, exhaustive_selection 0.0033, forward_selection 0.0030, learned_weights 0.0037, stacking 0.0040, threshold 0.0048, top_k 0.0018 | – | – |
| 9 | – | – | 0.0490 | 0.0014 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
