# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79710 | 0.99921 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 5 | credit-card-fraud | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88697 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10437 | -0.00035 |
| 3 | backward_elimination | 8 | paired | -0.00989 | -0.00004 |
| 3 | best_party | 8 | paired | -0.00989 | -0.00004 |
| 3 | cost_aware | 8 | paired | -0.00989 | -0.00004 |
| 3 | diversity_selection | 8 | paired | -0.00989 | -0.00004 |
| 3 | dynamic_selection | 8 | paired | -0.09300 | -0.00028 |
| 3 | equal_weights | 8 | paired | -0.06773 | -0.00021 |
| 3 | exhaustive_selection | 8 | paired | -0.00989 | -0.00004 |
| 3 | forward_selection | 8 | paired | -0.00989 | -0.00004 |
| 3 | learned_weights | 8 | paired | -0.00676 | -0.00002 |
| 3 | stacking | 8 | paired | -0.03068 | -0.00011 |
| 3 | threshold | 8 | paired | -0.02012 | -0.00007 |
| 3 | top_k | 8 | paired | -0.00989 | -0.00004 |
| 4 | – | 8 | paired | -0.00989 | -0.00004 |
| 5 | – | 9 | paired | -0.01979 | -0.00007 |
| 6 | backward_elimination | 1 | paired | -0.00475 | -0.00002 |
| 6 | best_party | 1 | paired | -0.00475 | -0.00002 |
| 6 | cost_aware | 1 | paired | -0.00475 | -0.00002 |
| 6 | diversity_selection | 1 | paired | -0.00475 | -0.00002 |
| 6 | dynamic_selection | 1 | paired | -0.03185 | -0.00011 |
| 6 | equal_weights | 1 | paired | -0.04027 | -0.00014 |
| 6 | exhaustive_selection | 1 | paired | -0.00475 | -0.00002 |
| 6 | forward_selection | 1 | paired | -0.00475 | -0.00002 |
| 6 | learned_weights | 1 | paired | -0.01449 | -0.00005 |
| 6 | stacking | 1 | paired | -0.02455 | -0.00009 |
| 6 | threshold | 1 | paired | -0.04027 | -0.00014 |
| 6 | top_k | 1 | paired | -0.00475 | -0.00002 |
| 7 | backward_elimination | 9 | paired | -0.01979 | -0.00007 |
| 7 | best_party | 9 | paired | -0.01979 | -0.00007 |
| 7 | cost_aware | 9 | paired | -0.01979 | -0.00007 |
| 7 | diversity_selection | 9 | paired | -0.01979 | -0.00007 |
| 7 | dynamic_selection | 9 | paired | -0.05204 | -0.00018 |
| 7 | equal_weights | 9 | paired | -0.04644 | -0.00016 |
| 7 | exhaustive_selection | 9 | paired | -0.01979 | -0.00007 |
| 7 | forward_selection | 9 | paired | -0.01979 | -0.00007 |
| 7 | learned_weights | 9 | paired | -0.03019 | -0.00011 |
| 7 | stacking | 9 | paired | -0.03551 | -0.00012 |
| 7 | threshold | 9 | paired | -0.04644 | -0.00016 |
| 7 | top_k | 9 | paired | -0.01979 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03025 | -0.00011 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05148 | -0.00017 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05897 | -0.00019 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01714 | -0.00006 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04468 | -0.00015 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03561 | -0.00012 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01148 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 60.5458 | 0.1981 | – | – | – |
| 2 | – | – | 0.0179 | 0.1886 | – | – | – |
| 3 | – | – | 105.5470 | – | backward_elimination 0.1625, best_party 0.1550, cost_aware 0.1557, diversity_selection 0.1541, dynamic_selection 0.4421, equal_weights 0.4429, exhaustive_selection 0.1580, forward_selection 0.1548, learned_weights 0.4531, stacking 0.4652, threshold 0.3132, top_k 0.1537 | – | – |
| 4 | – | – | 0.0215 | 0.2308 | – | – | – |
| 5 | – | – | 0.0171 | 0.1928 | – | – | – |
| 6 | – | – | 110.5151 | – | backward_elimination 0.1453, best_party 0.1490, cost_aware 0.1389, diversity_selection 0.1460, dynamic_selection 0.4420, equal_weights 0.4352, exhaustive_selection 0.1409, forward_selection 0.1489, learned_weights 0.4462, stacking 0.4380, threshold 0.4528, top_k 0.1668 | – | – |
| 7 | – | – | 98.1240 | – | backward_elimination 0.3018, best_party 0.1613, cost_aware 0.1565, diversity_selection 0.2960, dynamic_selection 0.4444, equal_weights 0.4469, exhaustive_selection 0.3094, forward_selection 0.3197, learned_weights 0.4487, stacking 0.4468, threshold 0.4537, top_k 0.2947 | – | – |
| 8 | – | – | 56.6553 | 0.1689 | – | – | – |
| 9 | – | – | 58.3392 | 0.1625 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
