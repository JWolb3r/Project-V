# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86941 | 0.99937 |
| 4 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 7 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 7 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 7 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 7 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90430 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 9 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86941 | 0.99937 |
| 9 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86941 | 0.99937 |
| 9 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 9 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 9 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.00597 | +0.00000 |
| 3 | – | 8 | paired | -0.02892 | -0.00018 |
| 4 | – | 5 | paired | +0.01243 | +0.00005 |
| 6 | backward_elimination | 5 | paired | -0.02871 | -0.00009 |
| 6 | best_party | 5 | paired | +0.01243 | +0.00005 |
| 6 | cost_aware | 5 | paired | +0.01243 | +0.00005 |
| 6 | diversity_selection | 5 | paired | +0.01243 | +0.00005 |
| 6 | dynamic_selection | 5 | paired | -0.03949 | -0.00012 |
| 6 | equal_weights | 5 | paired | -0.02871 | -0.00009 |
| 6 | exhaustive_selection | 5 | paired | +0.01243 | +0.00005 |
| 6 | forward_selection | 5 | paired | +0.01243 | +0.00005 |
| 6 | learned_weights | 5 | paired | +0.01243 | +0.00005 |
| 6 | stacking | 5 | paired | -0.00328 | +0.00000 |
| 6 | threshold | 5 | paired | +0.01243 | +0.00005 |
| 6 | top_k | 5 | paired | +0.01243 | +0.00005 |
| 7 | backward_elimination | 2 | paired | +0.00597 | +0.00000 |
| 7 | best_party | 2 | paired | +0.00597 | +0.00000 |
| 7 | cost_aware | 2 | paired | +0.00597 | +0.00000 |
| 7 | diversity_selection | 2 | paired | +0.00597 | +0.00000 |
| 7 | dynamic_selection | 2 | paired | -0.07417 | -0.00023 |
| 7 | equal_weights | 2 | paired | -0.06813 | -0.00021 |
| 7 | exhaustive_selection | 2 | paired | +0.00597 | +0.00000 |
| 7 | forward_selection | 2 | paired | +0.00597 | +0.00000 |
| 7 | learned_weights | 2 | paired | +0.00597 | +0.00000 |
| 7 | stacking | 2 | paired | +0.00314 | +0.00002 |
| 7 | threshold | 2 | paired | +0.00597 | +0.00000 |
| 7 | top_k | 2 | paired | +0.00597 | +0.00000 |
| 9 | backward_elimination | 8 | paired | -0.00820 | -0.00002 |
| 9 | best_party | 8 | paired | -0.02892 | -0.00018 |
| 9 | cost_aware | 8 | paired | -0.02892 | -0.00018 |
| 9 | diversity_selection | 8 | paired | -0.00820 | -0.00002 |
| 9 | dynamic_selection | 8 | paired | -0.03406 | -0.00011 |
| 9 | equal_weights | 8 | paired | -0.03406 | -0.00011 |
| 9 | exhaustive_selection | 8 | paired | -0.00820 | -0.00002 |
| 9 | forward_selection | 8 | paired | -0.00820 | -0.00002 |
| 9 | learned_weights | 8 | paired | -0.01829 | -0.00005 |
| 9 | stacking | 8 | paired | -0.03949 | -0.00012 |
| 9 | threshold | 8 | paired | -0.00820 | -0.00002 |
| 9 | top_k | 8 | paired | -0.00820 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01321 | -0.00004 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04363 | -0.00013 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00350 | -0.00004 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01031 | -0.00004 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00350 | -0.00004 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04924 | -0.00015 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00004 | +0.00000 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00340 | +0.00001 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00350 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3459 | 26.9958 | – | 7884800 | – |
| 2 | – | – | 0.6788 | 45.9644 | – | – | – |
| 3 | – | – | 0.3588 | 59.5869 | – | 5865472 | – |
| 4 | – | – | 0.2959 | 37.6484 | – | 7929856 | – |
| 5 | – | – | 0.7717 | 46.8300 | – | – | – |
| 6 | – | – | 5.3869 | – | backward_elimination 97.9008, best_party 35.0350, cost_aware 41.4425, diversity_selection 34.7152, dynamic_selection 146.9239, equal_weights 139.0815, exhaustive_selection 46.2855, forward_selection 46.8974, learned_weights 134.3368, stacking 140.0961, threshold 46.4290, top_k 42.4878 | 9744384 | – |
| 7 | – | – | 5.7176 | – | backward_elimination 32.2021, best_party 30.3479, cost_aware 33.9829, diversity_selection 33.2749, dynamic_selection 149.1883, equal_weights 154.6834, exhaustive_selection 34.9233, forward_selection 29.6347, learned_weights 151.5189, stacking 142.9242, threshold 34.9744, top_k 33.3702 | 9728000 | – |
| 8 | – | – | 0.5379 | 42.0560 | – | – | – |
| 9 | – | – | 6.0904 | – | backward_elimination 113.2497, best_party 67.5700, cost_aware 74.8919, diversity_selection 103.3010, dynamic_selection 130.6028, equal_weights 133.7444, exhaustive_selection 97.3952, forward_selection 104.9371, learned_weights 130.2417, stacking 126.0436, threshold 107.6876, top_k 105.3969 | 9302016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
