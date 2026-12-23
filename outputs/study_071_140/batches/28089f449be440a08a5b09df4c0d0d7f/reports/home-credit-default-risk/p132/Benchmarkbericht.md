# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51387 | 0.91919 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91926 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91926 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91926 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91926 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91926 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51385 | 0.91890 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48176 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48280 | 0.91939 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51135 | 0.91908 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 7 | home-credit-default-risk | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47957 | 0.91926 |
| 8 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 9 | home-credit-default-risk | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01254 | -0.00036 |
| 2 | best_party | 1 | paired | -0.01254 | -0.00036 |
| 2 | cost_aware | 1 | paired | -0.01254 | -0.00036 |
| 2 | diversity_selection | 1 | paired | -0.01254 | -0.00036 |
| 2 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 2 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 2 | exhaustive_selection | 1 | paired | -0.01254 | -0.00036 |
| 2 | forward_selection | 1 | paired | -0.01254 | -0.00036 |
| 2 | learned_weights | 1 | paired | -0.01637 | -0.00047 |
| 2 | stacking | 1 | paired | +0.01854 | -0.00055 |
| 2 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 2 | top_k | 1 | paired | -0.01254 | -0.00036 |
| 3 | backward_elimination | 4 | paired | -0.01644 | -0.00036 |
| 3 | best_party | 4 | paired | -0.01464 | -0.00034 |
| 3 | cost_aware | 4 | paired | -0.01464 | -0.00034 |
| 3 | diversity_selection | 4 | paired | -0.01464 | -0.00034 |
| 3 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 3 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 3 | exhaustive_selection | 4 | paired | -0.01464 | -0.00034 |
| 3 | forward_selection | 4 | paired | -0.01464 | -0.00034 |
| 3 | learned_weights | 4 | paired | -0.01743 | -0.00033 |
| 3 | stacking | 4 | paired | +0.01745 | -0.00070 |
| 3 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 3 | top_k | 4 | paired | -0.01464 | -0.00034 |
| 5 | – | 1 | paired | -0.01254 | -0.00036 |
| 6 | backward_elimination | 8 | paired | -0.01748 | -0.00013 |
| 6 | best_party | 8 | paired | -0.01748 | -0.00013 |
| 6 | cost_aware | 8 | paired | -0.01748 | -0.00013 |
| 6 | diversity_selection | 8 | paired | -0.01748 | -0.00013 |
| 6 | dynamic_selection | 8 | paired | -0.01808 | -0.00011 |
| 6 | equal_weights | 8 | paired | -0.01808 | -0.00011 |
| 6 | exhaustive_selection | 8 | paired | -0.01748 | -0.00013 |
| 6 | forward_selection | 8 | paired | -0.01748 | -0.00013 |
| 6 | learned_weights | 8 | paired | -0.01808 | -0.00011 |
| 6 | stacking | 8 | paired | +0.01431 | -0.00031 |
| 6 | threshold | 8 | paired | -0.01808 | -0.00011 |
| 6 | top_k | 8 | paired | -0.01748 | -0.00013 |
| 7 | – | 8 | paired | -0.01748 | -0.00013 |
| 9 | – | 4 | paired | -0.01644 | -0.00036 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01488 | -0.00028 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01548 | -0.00028 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01488 | -0.00028 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01677 | -0.00052 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01488 | -0.00028 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01488 | -0.00028 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01488 | -0.00028 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01488 | -0.00028 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01548 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.7028 | 0.3440 | – | – | – |
| 2 | – | – | 8.0396 | – | backward_elimination 0.1691, best_party 0.1607, cost_aware 0.1826, diversity_selection 0.1650, dynamic_selection 0.4029, equal_weights 0.4220, exhaustive_selection 0.1667, forward_selection 0.1512, learned_weights 0.3955, stacking 0.4046, threshold 0.4200, top_k 0.1542 | – | – |
| 3 | – | – | 7.2821 | – | backward_elimination 0.1454, best_party 0.1312, cost_aware 0.1305, diversity_selection 0.1322, dynamic_selection 0.4104, equal_weights 0.3901, exhaustive_selection 0.1304, forward_selection 0.1299, learned_weights 0.4146, stacking 0.4052, threshold 0.3885, top_k 0.1333 | – | – |
| 4 | – | – | 9.9022 | 0.3717 | – | – | – |
| 5 | – | – | 0.0185 | 0.2742 | – | – | – |
| 6 | – | – | 7.0990 | – | backward_elimination 0.1321, best_party 0.1270, cost_aware 0.1529, diversity_selection 0.1258, dynamic_selection 0.4031, equal_weights 0.3987, exhaustive_selection 0.1230, forward_selection 0.1241, learned_weights 0.3965, stacking 0.3911, threshold 0.3928, top_k 0.1276 | – | – |
| 7 | – | – | 0.0223 | 0.2489 | – | – | – |
| 8 | – | – | 9.1807 | 0.3478 | – | – | – |
| 9 | – | – | 0.0209 | 0.2823 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
