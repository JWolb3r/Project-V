# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78282 | 0.99919 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 5 | credit-card-fraud | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 5 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | knn | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 5 | credit-card-fraud | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 8 | credit-card-fraud | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | knn | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 8 | credit-card-fraud | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88570 | 0.99949 |
| 9 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 9 | credit-card-fraud | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.11551 | -0.00035 |
| 3 | – | 4 | paired | -0.01262 | -0.00005 |
| 5 | backward_elimination | 2 | paired | +0.00156 | +0.00000 |
| 5 | best_party | 2 | paired | +0.00156 | +0.00000 |
| 5 | cost_aware | 2 | paired | +0.00156 | +0.00000 |
| 5 | diversity_selection | 2 | paired | +0.00156 | +0.00000 |
| 5 | dynamic_selection | 2 | paired | -0.06813 | -0.00021 |
| 5 | equal_weights | 2 | paired | -0.01320 | -0.00004 |
| 5 | exhaustive_selection | 2 | paired | +0.00156 | +0.00000 |
| 5 | forward_selection | 2 | paired | +0.00156 | +0.00000 |
| 5 | learned_weights | 2 | paired | +0.01243 | +0.00005 |
| 5 | stacking | 2 | paired | -0.01320 | -0.00004 |
| 5 | threshold | 2 | paired | +0.00314 | +0.00002 |
| 5 | top_k | 2 | paired | +0.00156 | +0.00000 |
| 7 | – | 6 | paired | -0.03712 | -0.00012 |
| 8 | backward_elimination | 4 | paired | -0.01262 | -0.00005 |
| 8 | best_party | 4 | paired | -0.01262 | -0.00005 |
| 8 | cost_aware | 4 | paired | -0.01262 | -0.00005 |
| 8 | diversity_selection | 4 | paired | -0.01262 | -0.00005 |
| 8 | dynamic_selection | 4 | paired | -0.09295 | -0.00028 |
| 8 | equal_weights | 4 | paired | -0.05638 | -0.00018 |
| 8 | exhaustive_selection | 4 | paired | -0.01262 | -0.00005 |
| 8 | forward_selection | 4 | paired | -0.01262 | -0.00005 |
| 8 | learned_weights | 4 | paired | +0.00314 | +0.00002 |
| 8 | stacking | 4 | paired | -0.00820 | -0.00002 |
| 8 | threshold | 4 | paired | -0.02346 | -0.00007 |
| 8 | top_k | 4 | paired | -0.01262 | -0.00005 |
| 9 | backward_elimination | 6 | paired | -0.03712 | -0.00012 |
| 9 | best_party | 6 | paired | -0.03712 | -0.00012 |
| 9 | cost_aware | 6 | paired | -0.03712 | -0.00012 |
| 9 | diversity_selection | 6 | paired | -0.03712 | -0.00012 |
| 9 | dynamic_selection | 6 | paired | -0.05065 | -0.00016 |
| 9 | equal_weights | 6 | paired | -0.03406 | -0.00011 |
| 9 | exhaustive_selection | 6 | paired | -0.03712 | -0.00012 |
| 9 | forward_selection | 6 | paired | -0.03712 | -0.00012 |
| 9 | learned_weights | 6 | paired | -0.03406 | -0.00011 |
| 9 | stacking | 6 | paired | -0.03949 | -0.00012 |
| 9 | threshold | 6 | paired | -0.03406 | -0.00011 |
| 9 | top_k | 6 | paired | -0.03712 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01812 | -0.00005 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05508 | -0.00018 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02030 | -0.00006 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03454 | -0.00011 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00616 | -0.00001 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01606 | -0.00006 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07058 | -0.00022 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3310 | 26.9243 | – | 9412608 | – |
| 2 | – | – | 0.5580 | 45.4380 | – | – | – |
| 3 | – | – | 0.2721 | 37.0171 | – | 9498624 | – |
| 4 | – | – | 0.4962 | 45.5443 | – | – | – |
| 5 | – | – | 6.3189 | – | backward_elimination 36.3557, best_party 34.4503, cost_aware 37.4314, diversity_selection 43.2025, dynamic_selection 141.0660, equal_weights 161.3029, exhaustive_selection 55.0016, forward_selection 51.5655, learned_weights 162.7292, stacking 157.6138, threshold 119.5545, top_k 47.5084 | 9797632 | – |
| 6 | – | – | 0.6913 | 43.2330 | – | – | – |
| 7 | – | – | 0.3165 | 35.5318 | – | 9314304 | – |
| 8 | – | – | 5.3795 | – | backward_elimination 40.5865, best_party 42.8086, cost_aware 45.0303, diversity_selection 40.0629, dynamic_selection 197.6605, equal_weights 183.9122, exhaustive_selection 42.5089, forward_selection 42.2507, learned_weights 179.6700, stacking 186.3980, threshold 115.5019, top_k 45.1056 | 10153984 | – |
| 9 | – | – | 5.7732 | – | backward_elimination 59.5610, best_party 59.1089, cost_aware 61.9338, diversity_selection 57.3750, dynamic_selection 149.7592, equal_weights 163.4465, exhaustive_selection 55.9332, forward_selection 57.7595, learned_weights 175.8571, stacking 154.8445, threshold 151.7199, top_k 60.0824 | 8638464 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
