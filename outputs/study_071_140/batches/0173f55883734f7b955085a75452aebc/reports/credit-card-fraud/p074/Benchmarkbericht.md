# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87692 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85698 | 0.99937 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.01259 | +0.00004 |
| 2 | best_party | 7 | paired | +0.01259 | +0.00004 |
| 2 | cost_aware | 7 | paired | +0.01259 | +0.00004 |
| 2 | diversity_selection | 7 | paired | +0.01259 | +0.00004 |
| 2 | dynamic_selection | 7 | paired | -0.05576 | -0.00018 |
| 2 | equal_weights | 7 | paired | -0.06169 | -0.00019 |
| 2 | exhaustive_selection | 7 | paired | +0.01259 | +0.00004 |
| 2 | forward_selection | 7 | paired | +0.01259 | +0.00004 |
| 2 | learned_weights | 7 | paired | +0.01426 | +0.00005 |
| 2 | stacking | 7 | paired | -0.01496 | -0.00005 |
| 2 | threshold | 7 | paired | +0.01259 | +0.00004 |
| 2 | top_k | 7 | paired | +0.01259 | +0.00004 |
| 3 | – | 7 | paired | +0.01259 | +0.00004 |
| 4 | – | 1 | paired | -0.00158 | -0.00002 |
| 5 | backward_elimination | 1 | paired | -0.00158 | -0.00002 |
| 5 | best_party | 1 | paired | -0.00158 | -0.00002 |
| 5 | cost_aware | 1 | paired | -0.00158 | -0.00002 |
| 5 | diversity_selection | 1 | paired | -0.00158 | -0.00002 |
| 5 | dynamic_selection | 1 | paired | -0.09256 | -0.00030 |
| 5 | equal_weights | 1 | paired | -0.07420 | -0.00025 |
| 5 | exhaustive_selection | 1 | paired | -0.00158 | -0.00002 |
| 5 | forward_selection | 1 | paired | -0.00158 | -0.00002 |
| 5 | learned_weights | 1 | paired | -0.00623 | -0.00004 |
| 5 | stacking | 1 | paired | -0.02455 | -0.00009 |
| 5 | threshold | 1 | paired | -0.00158 | -0.00002 |
| 5 | top_k | 1 | paired | -0.00158 | -0.00002 |
| 6 | – | 9 | paired | -0.03973 | -0.00018 |
| 8 | backward_elimination | 9 | paired | -0.02495 | -0.00009 |
| 8 | best_party | 9 | paired | -0.02495 | -0.00009 |
| 8 | cost_aware | 9 | paired | -0.02495 | -0.00009 |
| 8 | diversity_selection | 9 | paired | -0.02495 | -0.00009 |
| 8 | dynamic_selection | 9 | paired | -0.11119 | -0.00033 |
| 8 | equal_weights | 9 | paired | -0.08496 | -0.00026 |
| 8 | exhaustive_selection | 9 | paired | -0.02495 | -0.00009 |
| 8 | forward_selection | 9 | paired | -0.02495 | -0.00009 |
| 8 | learned_weights | 9 | paired | -0.03551 | -0.00012 |
| 8 | stacking | 9 | paired | -0.04093 | -0.00014 |
| 8 | threshold | 9 | paired | -0.03551 | -0.00012 |
| 8 | top_k | 9 | paired | -0.02495 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00957 | -0.00005 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00817 | -0.00004 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08650 | -0.00027 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02681 | -0.00009 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00465 | -0.00002 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07362 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 60.5744 | 0.1943 | – | – | – |
| 2 | – | – | 105.3453 | – | backward_elimination 0.1486, best_party 0.1488, cost_aware 0.1480, diversity_selection 0.1481, dynamic_selection 0.4537, equal_weights 0.4271, exhaustive_selection 0.1467, forward_selection 0.1494, learned_weights 0.4514, stacking 0.4306, threshold 0.1459, top_k 0.1492 | – | – |
| 3 | – | – | 0.0192 | 0.2029 | – | – | – |
| 4 | – | – | 0.0229 | 0.1887 | – | – | – |
| 5 | – | – | 108.5623 | – | backward_elimination 0.1573, best_party 0.1585, cost_aware 0.1506, diversity_selection 0.1528, dynamic_selection 0.4811, equal_weights 0.4569, exhaustive_selection 0.1535, forward_selection 0.1492, learned_weights 0.4917, stacking 0.4662, threshold 0.1547, top_k 0.1508 | – | – |
| 6 | – | – | 0.0171 | 0.1926 | – | – | – |
| 7 | – | – | 56.4852 | 0.1794 | – | – | – |
| 8 | – | – | 97.9616 | – | backward_elimination 0.1614, best_party 0.1416, cost_aware 0.1403, diversity_selection 0.1407, dynamic_selection 0.4541, equal_weights 0.4487, exhaustive_selection 0.1493, forward_selection 0.1397, learned_weights 0.4763, stacking 0.4564, threshold 0.2946, top_k 0.1423 | – | – |
| 9 | – | – | 57.9624 | 0.1725 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
