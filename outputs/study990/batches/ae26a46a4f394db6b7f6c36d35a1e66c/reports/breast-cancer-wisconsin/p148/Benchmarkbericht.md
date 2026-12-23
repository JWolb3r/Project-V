# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89683 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93137 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88020 | 0.88596 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91706 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.03686 | -0.03509 |
| 3 | backward_elimination | 9 | paired | -0.01970 | -0.01754 |
| 3 | best_party | 9 | paired | -0.03758 | -0.03509 |
| 3 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 3 | diversity_selection | 9 | paired | -0.02974 | -0.02632 |
| 3 | dynamic_selection | 9 | paired | -0.01970 | -0.01754 |
| 3 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 3 | exhaustive_selection | 9 | paired | -0.01970 | -0.01754 |
| 3 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 3 | learned_weights | 9 | paired | -0.02905 | -0.02632 |
| 3 | stacking | 9 | paired | -0.01970 | -0.01754 |
| 3 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 3 | top_k | 9 | paired | -0.01970 | -0.01754 |
| 4 | – | 9 | paired | -0.03991 | -0.03509 |
| 5 | – | 6 | paired | -0.03752 | -0.03509 |
| 7 | backward_elimination | 2 | paired | -0.00837 | -0.00877 |
| 7 | best_party | 2 | paired | -0.00837 | -0.00877 |
| 7 | cost_aware | 2 | paired | -0.00837 | -0.00877 |
| 7 | diversity_selection | 2 | paired | +0.00976 | +0.00877 |
| 7 | dynamic_selection | 2 | paired | +0.00976 | +0.00877 |
| 7 | equal_weights | 2 | paired | +0.00065 | +0.00000 |
| 7 | exhaustive_selection | 2 | paired | -0.00837 | -0.00877 |
| 7 | forward_selection | 2 | paired | -0.00837 | -0.00877 |
| 7 | learned_weights | 2 | paired | -0.00837 | -0.00877 |
| 7 | stacking | 2 | paired | +0.00065 | +0.00000 |
| 7 | threshold | 2 | paired | +0.00065 | +0.00000 |
| 7 | top_k | 2 | paired | -0.00837 | -0.00877 |
| 8 | backward_elimination | 6 | paired | -0.05627 | -0.05263 |
| 8 | best_party | 6 | paired | -0.09166 | -0.08772 |
| 8 | cost_aware | 6 | paired | -0.03752 | -0.03509 |
| 8 | diversity_selection | 6 | paired | -0.03752 | -0.03509 |
| 8 | dynamic_selection | 6 | paired | -0.04654 | -0.04386 |
| 8 | equal_weights | 6 | paired | -0.03752 | -0.03509 |
| 8 | exhaustive_selection | 6 | paired | -0.05627 | -0.05263 |
| 8 | forward_selection | 6 | paired | -0.03752 | -0.03509 |
| 8 | learned_weights | 6 | paired | -0.03752 | -0.03509 |
| 8 | stacking | 6 | paired | -0.05480 | -0.05263 |
| 8 | threshold | 6 | paired | -0.03752 | -0.03509 |
| 8 | top_k | 6 | paired | -0.02900 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01883 | -0.01754 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04587 | -0.04386 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01902 | -0.01754 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01917 | -0.01754 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02151 | -0.02047 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03810 | -0.03509 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02151 | -0.02047 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02812 | -0.02632 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02812 | -0.02632 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02462 | -0.02339 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01555 | -0.01462 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01555 | -0.01462 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02498 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0152 | 0.0062 | – | 16384 | – |
| 2 | – | – | 0.0702 | 0.0053 | – | – | – |
| 3 | – | – | 0.2693 | – | backward_elimination 0.0155, best_party 0.0044, cost_aware 0.0078, diversity_selection 0.0079, dynamic_selection 0.0165, equal_weights 0.0256, exhaustive_selection 0.0260, forward_selection 0.0115, learned_weights 0.0292, stacking 0.0162, threshold 0.0231, top_k 0.0253 | 356352 | – |
| 4 | – | – | 0.0128 | 0.0047 | – | 28672 | – |
| 5 | – | – | 0.0149 | 0.0057 | – | 16384 | – |
| 6 | – | – | 0.0761 | 0.0032 | – | – | – |
| 7 | – | – | 0.2998 | – | backward_elimination 0.0183, best_party 0.0043, cost_aware 0.0046, diversity_selection 0.0186, dynamic_selection 0.0189, equal_weights 0.0325, exhaustive_selection 0.0155, forward_selection 0.0046, learned_weights 0.0208, stacking 0.0212, threshold 0.0217, top_k 0.0111 | 20480 | – |
| 8 | – | – | 0.3033 | – | backward_elimination 0.0389, best_party 0.0053, cost_aware 0.0090, diversity_selection 0.0109, dynamic_selection 0.0267, equal_weights 0.0302, exhaustive_selection 0.0300, forward_selection 0.0090, learned_weights 0.0299, stacking 0.0246, threshold 0.0187, top_k 0.0216 | 20480 | – |
| 9 | – | – | 0.1870 | 0.0042 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
