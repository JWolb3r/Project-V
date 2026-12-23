# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01864 | -0.01754 |
| 2 | – | 6 | paired | -0.02787 | -0.02632 |
| 3 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 6 | paired | -0.02787 | -0.02632 |
| 3 | cost_aware | 6 | paired | -0.02787 | -0.02632 |
| 3 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 6 | paired | -0.00920 | -0.00877 |
| 3 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 6 | paired | -0.02841 | -0.02632 |
| 3 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 4 | paired | +0.01030 | +0.00877 |
| 5 | best_party | 4 | paired | -0.03592 | -0.03509 |
| 5 | cost_aware | 4 | paired | +0.01894 | +0.01754 |
| 5 | diversity_selection | 4 | paired | +0.01894 | +0.01754 |
| 5 | dynamic_selection | 4 | paired | +0.01030 | +0.00877 |
| 5 | equal_weights | 4 | paired | +0.00065 | +0.00000 |
| 5 | exhaustive_selection | 4 | paired | +0.01030 | +0.00877 |
| 5 | forward_selection | 4 | paired | +0.01894 | +0.01754 |
| 5 | learned_weights | 4 | paired | +0.00976 | +0.00877 |
| 5 | stacking | 4 | paired | +0.00065 | +0.00000 |
| 5 | threshold | 4 | paired | +0.00065 | +0.00000 |
| 5 | top_k | 4 | paired | +0.00065 | +0.00000 |
| 7 | – | 4 | paired | -0.00909 | -0.00877 |
| 8 | backward_elimination | 9 | paired | -0.01864 | -0.01754 |
| 8 | best_party | 9 | paired | -0.01864 | -0.01754 |
| 8 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 8 | diversity_selection | 9 | paired | -0.00979 | -0.00877 |
| 8 | dynamic_selection | 9 | paired | -0.01970 | -0.01754 |
| 8 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 8 | exhaustive_selection | 9 | paired | -0.01864 | -0.01754 |
| 8 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 8 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 8 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 8 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 8 | top_k | 9 | paired | -0.01864 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00934 | -0.00877 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00305 | -0.00292 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00278 | -0.00292 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01853 | -0.01754 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00919 | -0.00877 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00305 | -0.00292 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02748 | -0.02632 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00620 | -0.00585 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00010 | -0.00000 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00278 | -0.00292 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00599 | -0.00585 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00305 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0019 | 0.0016 | – | – | – |
| 2 | – | – | 0.0020 | 0.0016 | – | – | – |
| 3 | – | – | 0.0589 | – | backward_elimination 0.0048, best_party 0.0016, cost_aware 0.0015, diversity_selection 0.0039, dynamic_selection 0.0038, equal_weights 0.0038, exhaustive_selection 0.0039, forward_selection 0.0037, learned_weights 0.0037, stacking 0.0039, threshold 0.0037, top_k 0.0035 | – | – |
| 4 | – | – | 0.0366 | 0.0014 | – | – | – |
| 5 | – | – | 0.0609 | – | backward_elimination 0.0026, best_party 0.0014, cost_aware 0.0026, diversity_selection 0.0028, dynamic_selection 0.0043, equal_weights 0.0041, exhaustive_selection 0.0027, forward_selection 0.0028, learned_weights 0.0042, stacking 0.0040, threshold 0.0043, top_k 0.0041 | – | – |
| 6 | – | – | 0.0342 | 0.0012 | – | – | – |
| 7 | – | – | 0.0018 | 0.0014 | – | – | – |
| 8 | – | – | 0.0569 | – | backward_elimination 0.0018, best_party 0.0023, cost_aware 0.0018, diversity_selection 0.0030, dynamic_selection 0.0045, equal_weights 0.0040, exhaustive_selection 0.0015, forward_selection 0.0016, learned_weights 0.0046, stacking 0.0038, threshold 0.0035, top_k 0.0015 | – | – |
| 9 | – | – | 0.0483 | 0.0015 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
