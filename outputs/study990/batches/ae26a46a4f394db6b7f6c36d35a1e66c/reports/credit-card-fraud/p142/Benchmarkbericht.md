# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87298 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85985 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85985 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85985 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79071 | 0.99919 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85985 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86786 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85230 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 7 | credit-card-fraud | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69598 | 0.99886 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84984 | 0.99937 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87298 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87298 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85522 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79610 | 0.99923 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85522 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85522 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88332 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85985 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87298 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87298 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00390 | +0.00000 |
| 2 | backward_elimination | 5 | paired | -0.01965 | -0.00005 |
| 2 | best_party | 5 | paired | -0.00924 | -0.00002 |
| 2 | cost_aware | 5 | paired | -0.00924 | -0.00002 |
| 2 | diversity_selection | 5 | paired | -0.00924 | -0.00002 |
| 2 | dynamic_selection | 5 | paired | -0.10459 | -0.00025 |
| 2 | equal_weights | 5 | paired | -0.07837 | -0.00021 |
| 2 | exhaustive_selection | 5 | paired | -0.01965 | -0.00005 |
| 2 | forward_selection | 5 | paired | -0.00924 | -0.00002 |
| 2 | learned_weights | 5 | paired | -0.00123 | +0.00002 |
| 2 | stacking | 5 | paired | -0.01678 | -0.00004 |
| 2 | threshold | 5 | paired | -0.01965 | -0.00005 |
| 2 | top_k | 5 | paired | -0.01965 | -0.00005 |
| 6 | – | 3 | paired | +0.00982 | +0.00007 |
| 7 | – | 5 | paired | -0.17311 | -0.00054 |
| 8 | backward_elimination | 3 | paired | +0.01096 | +0.00009 |
| 8 | best_party | 3 | paired | +0.00982 | +0.00007 |
| 8 | cost_aware | 3 | paired | +0.00268 | +0.00005 |
| 8 | diversity_selection | 3 | paired | +0.00268 | +0.00005 |
| 8 | dynamic_selection | 3 | paired | -0.05108 | -0.00011 |
| 8 | equal_weights | 3 | paired | -0.01025 | +0.00002 |
| 8 | exhaustive_selection | 3 | paired | +0.00268 | +0.00005 |
| 8 | forward_selection | 3 | paired | +0.00268 | +0.00005 |
| 8 | learned_weights | 3 | paired | -0.01924 | -0.00004 |
| 8 | stacking | 3 | paired | +0.00579 | +0.00007 |
| 8 | threshold | 3 | paired | -0.01330 | +0.00000 |
| 8 | top_k | 3 | paired | +0.00268 | +0.00005 |
| 9 | backward_elimination | 4 | paired | -0.04783 | -0.00011 |
| 9 | best_party | 4 | paired | +0.00390 | +0.00000 |
| 9 | cost_aware | 4 | paired | +0.00390 | +0.00000 |
| 9 | diversity_selection | 4 | paired | -0.01386 | -0.00002 |
| 9 | dynamic_selection | 4 | paired | -0.09744 | -0.00023 |
| 9 | equal_weights | 4 | paired | -0.07298 | -0.00018 |
| 9 | exhaustive_selection | 4 | paired | -0.01386 | -0.00002 |
| 9 | forward_selection | 4 | paired | -0.01386 | -0.00002 |
| 9 | learned_weights | 4 | paired | +0.01424 | +0.00005 |
| 9 | stacking | 4 | paired | -0.00924 | -0.00002 |
| 9 | threshold | 4 | paired | +0.00390 | +0.00000 |
| 9 | top_k | 4 | paired | +0.00390 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00681 | +0.00001 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08437 | -0.00019 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00435 | +0.00000 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00968 | -0.00002 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01028 | -0.00001 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00088 | +0.00001 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00681 | +0.00001 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00150 | +0.00002 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00207 | +0.00001 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01884 | -0.00002 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05387 | -0.00012 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05313 | -0.00016 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00674 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0278 | 0.2410 | – | 8994816 | – |
| 2 | – | – | 6.3624 | – | backward_elimination 0.4412, best_party 0.1449, cost_aware 0.1579, diversity_selection 0.1459, dynamic_selection 0.7589, equal_weights 0.7757, exhaustive_selection 0.4872, forward_selection 0.1550, learned_weights 0.7656, stacking 0.6634, threshold 0.4390, top_k 0.4284 | 11796480 | – |
| 3 | – | – | 3.7922 | 0.3594 | – | – | – |
| 4 | – | – | 3.3891 | 0.2670 | – | – | – |
| 5 | – | – | 4.2259 | 0.3558 | – | – | – |
| 6 | – | – | 0.0393 | 0.2193 | – | 6443008 | – |
| 7 | – | – | 0.0417 | 0.2707 | – | 8028160 | – |
| 8 | – | – | 6.1438 | – | backward_elimination 0.4885, best_party 0.1436, cost_aware 0.2457, diversity_selection 0.2832, dynamic_selection 0.7156, equal_weights 0.5606, exhaustive_selection 0.2846, forward_selection 0.3081, learned_weights 0.7372, stacking 0.7285, threshold 0.5402, top_k 0.2854 | 9584640 | – |
| 9 | – | – | 6.9802 | – | backward_elimination 0.5835, best_party 0.1353, cost_aware 0.1366, diversity_selection 0.2935, dynamic_selection 0.7038, equal_weights 0.6745, exhaustive_selection 0.3050, forward_selection 0.3826, learned_weights 0.7346, stacking 0.7004, threshold 0.1066, top_k 0.1175 | 9551872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
