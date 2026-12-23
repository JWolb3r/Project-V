# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91706 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89863 | 0.90351 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80956 | 0.82456 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00065 | +0.00000 |
| 1 | best_party | 3 | paired | -0.01894 | -0.01754 |
| 1 | cost_aware | 3 | paired | -0.01733 | -0.01754 |
| 1 | diversity_selection | 3 | paired | -0.01733 | -0.01754 |
| 1 | dynamic_selection | 3 | paired | +0.00065 | +0.00000 |
| 1 | equal_weights | 3 | paired | -0.00837 | -0.00877 |
| 1 | exhaustive_selection | 3 | paired | -0.01733 | -0.01754 |
| 1 | forward_selection | 3 | paired | -0.01733 | -0.01754 |
| 1 | learned_weights | 3 | paired | -0.01663 | -0.01754 |
| 1 | stacking | 3 | paired | -0.00909 | -0.00877 |
| 1 | threshold | 3 | paired | -0.00837 | -0.00877 |
| 1 | top_k | 3 | paired | -0.01733 | -0.01754 |
| 2 | – | 3 | paired | -0.03506 | -0.03509 |
| 4 | – | 6 | paired | -0.16231 | -0.14912 |
| 5 | – | 8 | paired | -0.02905 | -0.02632 |
| 7 | backward_elimination | 8 | paired | -0.01915 | -0.01754 |
| 7 | best_party | 8 | paired | -0.02841 | -0.02632 |
| 7 | cost_aware | 8 | paired | -0.02841 | -0.02632 |
| 7 | diversity_selection | 8 | paired | -0.01915 | -0.01754 |
| 7 | dynamic_selection | 8 | paired | -0.00979 | -0.00877 |
| 7 | equal_weights | 8 | paired | -0.00979 | -0.00877 |
| 7 | exhaustive_selection | 8 | paired | -0.01915 | -0.01754 |
| 7 | forward_selection | 8 | paired | -0.01915 | -0.01754 |
| 7 | learned_weights | 8 | paired | -0.00937 | -0.00877 |
| 7 | stacking | 8 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 8 | paired | -0.00979 | -0.00877 |
| 7 | top_k | 8 | paired | -0.01915 | -0.01754 |
| 9 | backward_elimination | 6 | paired | +0.00909 | +0.00877 |
| 9 | best_party | 6 | paired | -0.07409 | -0.07018 |
| 9 | cost_aware | 6 | paired | -0.07409 | -0.07018 |
| 9 | diversity_selection | 6 | paired | -0.01923 | -0.01754 |
| 9 | dynamic_selection | 6 | paired | -0.00956 | -0.00877 |
| 9 | equal_weights | 6 | paired | -0.00956 | -0.00877 |
| 9 | exhaustive_selection | 6 | paired | +0.00909 | +0.00877 |
| 9 | forward_selection | 6 | paired | -0.04654 | -0.04386 |
| 9 | learned_weights | 6 | paired | -0.05550 | -0.05263 |
| 9 | stacking | 6 | paired | -0.01876 | -0.01754 |
| 9 | threshold | 6 | paired | -0.02841 | -0.02632 |
| 9 | top_k | 6 | paired | -0.00956 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00877 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02717 | -0.02632 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02767 | -0.02632 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00924 | -0.00877 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01535 | -0.01462 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07547 | -0.07018 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04048 | -0.03801 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00313 | -0.00292 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00913 | -0.00877 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01553 | -0.01462 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01857 | -0.01754 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03994 | -0.03801 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3133 | – | backward_elimination 0.0156, best_party 0.0062, cost_aware 0.0109, diversity_selection 0.0156, dynamic_selection 0.0270, equal_weights 0.0256, exhaustive_selection 0.0098, forward_selection 0.0102, learned_weights 0.0307, stacking 0.0347, threshold 0.0471, top_k 0.0093 | 20480 | – |
| 2 | – | – | 0.0163 | 0.0043 | – | 16384 | – |
| 3 | – | – | 0.0774 | 0.0042 | – | – | – |
| 4 | – | – | 0.0207 | 0.0075 | – | 16384 | – |
| 5 | – | – | 0.0158 | 0.0045 | – | 24576 | – |
| 6 | – | – | 0.0797 | 0.0071 | – | – | – |
| 7 | – | – | 0.3097 | – | backward_elimination 0.0109, best_party 0.0064, cost_aware 0.0086, diversity_selection 0.0103, dynamic_selection 0.0299, equal_weights 0.0345, exhaustive_selection 0.0087, forward_selection 0.0080, learned_weights 0.0580, stacking 0.0531, threshold 0.0218, top_k 0.0166 | 299008 | – |
| 8 | – | – | 0.2401 | 0.0054 | – | – | – |
| 9 | – | – | 0.4313 | – | backward_elimination 0.0226, best_party 0.0070, cost_aware 0.0092, diversity_selection 0.0437, dynamic_selection 0.0309, equal_weights 0.0263, exhaustive_selection 0.0195, forward_selection 0.0102, learned_weights 0.0274, stacking 0.0344, threshold 0.0143, top_k 0.0230 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
