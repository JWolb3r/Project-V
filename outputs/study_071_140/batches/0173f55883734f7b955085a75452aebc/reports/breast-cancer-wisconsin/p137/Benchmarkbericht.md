# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90665 | 0.91228 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01915 | -0.01754 |
| 2 | backward_elimination | 4 | paired | +0.01894 | +0.01754 |
| 2 | best_party | 4 | paired | -0.00837 | -0.00877 |
| 2 | cost_aware | 4 | paired | -0.00837 | -0.00877 |
| 2 | diversity_selection | 4 | paired | +0.01894 | +0.01754 |
| 2 | dynamic_selection | 4 | paired | +0.01894 | +0.01754 |
| 2 | equal_weights | 4 | paired | +0.01894 | +0.01754 |
| 2 | exhaustive_selection | 4 | paired | +0.01894 | +0.01754 |
| 2 | forward_selection | 4 | paired | +0.01894 | +0.01754 |
| 2 | learned_weights | 4 | paired | +0.01894 | +0.01754 |
| 2 | stacking | 4 | paired | +0.01844 | +0.01754 |
| 2 | threshold | 4 | paired | +0.01894 | +0.01754 |
| 2 | top_k | 4 | paired | +0.01894 | +0.01754 |
| 3 | – | 6 | paired | -0.06521 | -0.06140 |
| 5 | backward_elimination | 9 | paired | -0.01915 | -0.01754 |
| 5 | best_party | 9 | paired | -0.01915 | -0.01754 |
| 5 | cost_aware | 9 | paired | -0.01915 | -0.01754 |
| 5 | diversity_selection | 9 | paired | -0.00979 | -0.00877 |
| 5 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 5 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 5 | exhaustive_selection | 9 | paired | -0.01915 | -0.01754 |
| 5 | forward_selection | 9 | paired | -0.01915 | -0.01754 |
| 5 | learned_weights | 9 | paired | -0.00979 | -0.00877 |
| 5 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 5 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 5 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 7 | backward_elimination | 6 | paired | -0.00920 | -0.00877 |
| 7 | best_party | 6 | paired | -0.04654 | -0.04386 |
| 7 | cost_aware | 6 | paired | -0.04654 | -0.04386 |
| 7 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 6 | paired | -0.02787 | -0.02632 |
| 7 | exhaustive_selection | 6 | paired | -0.00920 | -0.00877 |
| 7 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 6 | paired | -0.02787 | -0.02632 |
| 7 | stacking | 6 | paired | -0.02787 | -0.02632 |
| 7 | threshold | 6 | paired | -0.02787 | -0.02632 |
| 7 | top_k | 6 | paired | -0.04654 | -0.04386 |
| 8 | – | 4 | paired | -0.00837 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00007 | -0.00000 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02469 | -0.02339 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00624 | -0.00585 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00624 | -0.00585 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01558 | -0.01462 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00624 | -0.00585 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03091 | -0.02924 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00641 | -0.00585 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00305 | +0.00292 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02469 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0021 | 0.0016 | – | – | – |
| 2 | – | – | 0.0641 | – | backward_elimination 0.0043, best_party 0.0017, cost_aware 0.0021, diversity_selection 0.0030, dynamic_selection 0.0051, equal_weights 0.0043, exhaustive_selection 0.0030, forward_selection 0.0029, learned_weights 0.0042, stacking 0.0040, threshold 0.0042, top_k 0.0036 | – | – |
| 3 | – | – | 0.0019 | 0.0016 | – | – | – |
| 4 | – | – | 0.0364 | 0.0013 | – | – | – |
| 5 | – | – | 0.0589 | – | backward_elimination 0.0016, best_party 0.0019, cost_aware 0.0020, diversity_selection 0.0051, dynamic_selection 0.0039, equal_weights 0.0039, exhaustive_selection 0.0016, forward_selection 0.0025, learned_weights 0.0041, stacking 0.0047, threshold 0.0039, top_k 0.0015 | – | – |
| 6 | – | – | 0.0334 | 0.0012 | – | – | – |
| 7 | – | – | 0.0577 | – | backward_elimination 0.0027, best_party 0.0018, cost_aware 0.0019, diversity_selection 0.0036, dynamic_selection 0.0046, equal_weights 0.0038, exhaustive_selection 0.0028, forward_selection 0.0032, learned_weights 0.0042, stacking 0.0045, threshold 0.0051, top_k 0.0016 | – | – |
| 8 | – | – | 0.0019 | 0.0016 | – | – | – |
| 9 | – | – | 0.0491 | 0.0015 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
