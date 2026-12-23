# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 2 | credit-card-fraud | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69598 | 0.99886 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84943 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85985 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85985 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85985 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79071 | 0.99919 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84943 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85985 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86786 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85230 | 0.99937 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84943 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84943 | 0.99935 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84984 | 0.99937 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87298 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87298 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85522 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79610 | 0.99923 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85522 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85522 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88332 | 0.99946 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85985 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87298 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87298 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87298 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00982 | +0.00007 |
| 2 | – | 8 | paired | -0.17311 | -0.00054 |
| 5 | backward_elimination | 8 | paired | -0.01965 | -0.00005 |
| 5 | best_party | 8 | paired | -0.00924 | -0.00002 |
| 5 | cost_aware | 8 | paired | -0.00924 | -0.00002 |
| 5 | diversity_selection | 8 | paired | -0.00924 | -0.00002 |
| 5 | dynamic_selection | 8 | paired | -0.10459 | -0.00025 |
| 5 | equal_weights | 8 | paired | -0.07837 | -0.00021 |
| 5 | exhaustive_selection | 8 | paired | -0.01965 | -0.00005 |
| 5 | forward_selection | 8 | paired | -0.00924 | -0.00002 |
| 5 | learned_weights | 8 | paired | -0.00123 | +0.00002 |
| 5 | stacking | 8 | paired | -0.01678 | -0.00004 |
| 5 | threshold | 8 | paired | -0.01965 | -0.00005 |
| 5 | top_k | 8 | paired | -0.01965 | -0.00005 |
| 6 | backward_elimination | 3 | paired | +0.01096 | +0.00009 |
| 6 | best_party | 3 | paired | +0.00982 | +0.00007 |
| 6 | cost_aware | 3 | paired | +0.00268 | +0.00005 |
| 6 | diversity_selection | 3 | paired | +0.00268 | +0.00005 |
| 6 | dynamic_selection | 3 | paired | -0.05108 | -0.00011 |
| 6 | equal_weights | 3 | paired | -0.01025 | +0.00002 |
| 6 | exhaustive_selection | 3 | paired | +0.00268 | +0.00005 |
| 6 | forward_selection | 3 | paired | +0.00268 | +0.00005 |
| 6 | learned_weights | 3 | paired | -0.01924 | -0.00004 |
| 6 | stacking | 3 | paired | +0.00579 | +0.00007 |
| 6 | threshold | 3 | paired | -0.01330 | +0.00000 |
| 6 | top_k | 3 | paired | +0.00268 | +0.00005 |
| 7 | backward_elimination | 4 | paired | -0.04783 | -0.00011 |
| 7 | best_party | 4 | paired | +0.00390 | +0.00000 |
| 7 | cost_aware | 4 | paired | +0.00390 | +0.00000 |
| 7 | diversity_selection | 4 | paired | -0.01386 | -0.00002 |
| 7 | dynamic_selection | 4 | paired | -0.09744 | -0.00023 |
| 7 | equal_weights | 4 | paired | -0.07298 | -0.00018 |
| 7 | exhaustive_selection | 4 | paired | -0.01386 | -0.00002 |
| 7 | forward_selection | 4 | paired | -0.01386 | -0.00002 |
| 7 | learned_weights | 4 | paired | +0.01424 | +0.00005 |
| 7 | stacking | 4 | paired | -0.00924 | -0.00002 |
| 7 | threshold | 4 | paired | +0.00390 | +0.00000 |
| 7 | top_k | 4 | paired | +0.00390 | +0.00000 |
| 9 | – | 4 | paired | +0.00390 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05387 | -0.00012 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01884 | -0.00002 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00150 | +0.00002 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01028 | -0.00001 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00207 | +0.00001 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00674 | +0.00001 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00088 | +0.00001 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05313 | -0.00016 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | +0.00000 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08437 | -0.00019 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00968 | -0.00002 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00681 | +0.00001 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00681 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0340 | 0.3002 | – | 8560640 | – |
| 2 | – | – | 0.0347 | 0.2647 | – | 6180864 | – |
| 3 | – | – | 3.6567 | 0.3751 | – | – | – |
| 4 | – | – | 4.5708 | 0.2535 | – | – | – |
| 5 | – | – | 6.0527 | – | backward_elimination 0.4606, best_party 0.1474, cost_aware 0.1440, diversity_selection 0.1745, dynamic_selection 0.7561, equal_weights 0.8559, exhaustive_selection 0.5256, forward_selection 0.2224, learned_weights 0.7114, stacking 0.7228, threshold 0.3736, top_k 0.3634 | 10600448 | – |
| 6 | – | – | 5.9961 | – | backward_elimination 0.6811, best_party 0.1630, cost_aware 0.2667, diversity_selection 0.2701, dynamic_selection 0.6071, equal_weights 0.7150, exhaustive_selection 0.3086, forward_selection 0.3120, learned_weights 0.6738, stacking 0.7425, threshold 0.6020, top_k 0.3094 | 10899456 | – |
| 7 | – | – | 6.8972 | – | backward_elimination 0.5898, best_party 0.1282, cost_aware 0.1120, diversity_selection 0.2879, dynamic_selection 0.8231, equal_weights 0.7745, exhaustive_selection 0.2842, forward_selection 0.2451, learned_weights 0.8220, stacking 0.9429, threshold 0.2068, top_k 0.1123 | 9703424 | – |
| 8 | – | – | 4.5033 | 0.2293 | – | – | – |
| 9 | – | – | 0.0291 | 0.3217 | – | 8769536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
