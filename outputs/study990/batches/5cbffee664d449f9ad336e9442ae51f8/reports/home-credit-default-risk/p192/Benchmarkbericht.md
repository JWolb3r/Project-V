# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 1 | home-credit-default-risk | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 1 | home-credit-default-risk | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 1 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 1 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47994 | 0.91914 |
| 1 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 1 | home-credit-default-risk | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 1 | home-credit-default-risk | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48013 | 0.91913 |
| 1 | home-credit-default-risk | knn | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47994 | 0.91914 |
| 1 | home-credit-default-risk | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50120 | 0.91233 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49575 | 0.91335 |
| 4 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 4 | home-credit-default-risk | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 4 | home-credit-default-risk | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 4 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 4 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 4 | home-credit-default-risk | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47954 | 0.91917 |
| 4 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 4 | home-credit-default-risk | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 4 | home-credit-default-risk | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47975 | 0.91919 |
| 4 | home-credit-default-risk | knn | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47954 | 0.91917 |
| 4 | home-credit-default-risk | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 5 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 5 | home-credit-default-risk | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 5 | home-credit-default-risk | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 5 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 5 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47915 | 0.91921 |
| 5 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 5 | home-credit-default-risk | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 5 | home-credit-default-risk | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47915 | 0.91921 |
| 5 | home-credit-default-risk | knn | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47915 | 0.91921 |
| 5 | home-credit-default-risk | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.91327 |
| 6 | home-credit-default-risk | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49768 | 0.91340 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50109 | 0.91339 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00030 | -0.00101 |
| 1 | best_party | 7 | paired | +0.00030 | -0.00101 |
| 1 | cost_aware | 7 | paired | +0.00030 | -0.00101 |
| 1 | diversity_selection | 7 | paired | +0.00030 | -0.00101 |
| 1 | dynamic_selection | 7 | paired | -0.02172 | +0.00595 |
| 1 | equal_weights | 7 | paired | -0.02096 | +0.00580 |
| 1 | exhaustive_selection | 7 | paired | +0.00030 | -0.00101 |
| 1 | forward_selection | 7 | paired | +0.00030 | -0.00101 |
| 1 | learned_weights | 7 | paired | -0.02077 | +0.00579 |
| 1 | stacking | 7 | paired | -0.02172 | +0.00595 |
| 1 | threshold | 7 | paired | -0.02096 | +0.00580 |
| 1 | top_k | 7 | paired | +0.00030 | -0.00101 |
| 3 | – | 9 | paired | -0.00367 | -0.00010 |
| 4 | backward_elimination | 2 | paired | +0.00282 | +0.00018 |
| 4 | best_party | 2 | paired | +0.00282 | +0.00018 |
| 4 | cost_aware | 2 | paired | +0.00282 | +0.00018 |
| 4 | diversity_selection | 2 | paired | +0.00282 | +0.00018 |
| 4 | dynamic_selection | 2 | paired | -0.01931 | +0.00605 |
| 4 | equal_weights | 2 | paired | -0.01873 | +0.00597 |
| 4 | exhaustive_selection | 2 | paired | +0.00282 | +0.00018 |
| 4 | forward_selection | 2 | paired | +0.00282 | +0.00018 |
| 4 | learned_weights | 2 | paired | -0.01852 | +0.00598 |
| 4 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 4 | threshold | 2 | paired | -0.01873 | +0.00597 |
| 4 | top_k | 2 | paired | +0.00282 | +0.00018 |
| 5 | backward_elimination | 9 | paired | -0.00043 | -0.00018 |
| 5 | best_party | 9 | paired | -0.00043 | -0.00018 |
| 5 | cost_aware | 9 | paired | -0.00043 | -0.00018 |
| 5 | diversity_selection | 9 | paired | -0.00043 | -0.00018 |
| 5 | dynamic_selection | 9 | paired | -0.02046 | +0.00580 |
| 5 | equal_weights | 9 | paired | -0.02027 | +0.00576 |
| 5 | exhaustive_selection | 9 | paired | -0.00043 | -0.00018 |
| 5 | forward_selection | 9 | paired | -0.00043 | -0.00018 |
| 5 | learned_weights | 9 | paired | -0.02027 | +0.00576 |
| 5 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 5 | threshold | 9 | paired | -0.02027 | +0.00576 |
| 5 | top_k | 9 | paired | -0.00043 | -0.00018 |
| 6 | – | 7 | paired | -0.00322 | +0.00007 |
| 8 | – | 2 | paired | +0.00282 | +0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00135 | +0.00005 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02049 | +0.00595 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01985 | +0.00584 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01999 | +0.00584 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02050 | +0.00593 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00090 | -0.00034 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01999 | +0.00584 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.5919 | – | backward_elimination 96.6510, best_party 96.4071, cost_aware 97.9334, diversity_selection 89.2111, dynamic_selection 313.8588, equal_weights 329.5518, exhaustive_selection 88.1373, forward_selection 95.4055, learned_weights 329.6673, stacking 322.6999, threshold 317.5630, top_k 103.9866 | 34181120 | – |
| 2 | – | – | 5.4091 | 278.7253 | – | – | – |
| 3 | – | – | 0.7339 | 137.2807 | – | 8548352 | – |
| 4 | – | – | 4.5321 | – | backward_elimination 108.1178, best_party 88.3516, cost_aware 103.9928, diversity_selection 96.8735, dynamic_selection 323.9270, equal_weights 286.8762, exhaustive_selection 99.2788, forward_selection 97.0457, learned_weights 311.0814, stacking 325.4008, threshold 324.4490, top_k 108.2459 | 36093952 | – |
| 5 | – | – | 4.9248 | – | backward_elimination 84.2266, best_party 90.2640, cost_aware 97.2582, diversity_selection 87.7640, dynamic_selection 341.0754, equal_weights 321.8856, exhaustive_selection 96.6930, forward_selection 93.2349, learned_weights 318.3562, stacking 334.4614, threshold 332.3631, top_k 92.8651 | 22523904 | – |
| 6 | – | – | 0.5856 | 98.8949 | – | 7376896 | – |
| 7 | – | – | 6.2758 | 262.6804 | – | – | – |
| 8 | – | – | 0.6481 | 106.4394 | – | 6340608 | – |
| 9 | – | – | 6.0416 | 266.9907 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
