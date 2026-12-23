# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59609 | 0.99882 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89671 | 0.99954 |
| 6 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73447 | 0.99909 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 9 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67557 | 0.99896 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.03551 | -0.00012 |
| 2 | backward_elimination | 7 | paired | -0.04093 | -0.00014 |
| 2 | best_party | 7 | paired | -0.04093 | -0.00014 |
| 2 | cost_aware | 7 | paired | -0.04093 | -0.00014 |
| 2 | diversity_selection | 7 | paired | -0.04093 | -0.00014 |
| 2 | dynamic_selection | 7 | paired | -0.04904 | -0.00016 |
| 2 | equal_weights | 7 | paired | -0.04341 | -0.00014 |
| 2 | exhaustive_selection | 7 | paired | -0.04093 | -0.00014 |
| 2 | forward_selection | 7 | paired | -0.04093 | -0.00014 |
| 2 | learned_weights | 7 | paired | -0.03244 | -0.00011 |
| 2 | stacking | 7 | paired | -0.04341 | -0.00014 |
| 2 | threshold | 7 | paired | -0.04341 | -0.00014 |
| 2 | top_k | 7 | paired | -0.04093 | -0.00014 |
| 4 | – | 6 | paired | -0.30537 | -0.00074 |
| 5 | backward_elimination | 3 | paired | +0.00483 | +0.00002 |
| 5 | best_party | 3 | paired | +0.00483 | +0.00002 |
| 5 | cost_aware | 3 | paired | +0.00483 | +0.00002 |
| 5 | diversity_selection | 3 | paired | +0.00483 | +0.00002 |
| 5 | dynamic_selection | 3 | paired | -0.06169 | -0.00019 |
| 5 | equal_weights | 3 | paired | -0.04421 | -0.00014 |
| 5 | exhaustive_selection | 3 | paired | +0.00483 | +0.00002 |
| 5 | forward_selection | 3 | paired | +0.00483 | +0.00002 |
| 5 | learned_weights | 3 | paired | +0.00483 | +0.00002 |
| 5 | stacking | 3 | paired | -0.00989 | -0.00004 |
| 5 | threshold | 3 | paired | +0.00483 | +0.00002 |
| 5 | top_k | 3 | paired | +0.00483 | +0.00002 |
| 8 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 6 | paired | -0.16700 | -0.00047 |
| 8 | equal_weights | 6 | paired | -0.12983 | -0.00039 |
| 8 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 6 | paired | -0.05952 | -0.00019 |
| 8 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 9 | – | 3 | paired | -0.21632 | -0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07248 | -0.00022 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01286 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00921 | -0.00003 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03761 | -0.00012 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09258 | -0.00028 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18573 | -0.00047 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1060 | 0.5223 | – | 7966720 | – |
| 2 | – | – | 167.8855 | – | backward_elimination 0.3638, best_party 0.3646, cost_aware 0.3578, diversity_selection 0.3485, dynamic_selection 0.7624, equal_weights 0.6551, exhaustive_selection 0.3320, forward_selection 0.3933, learned_weights 0.7328, stacking 0.6253, threshold 0.6692, top_k 0.3320 | 11509760 | – |
| 3 | – | – | 122.3205 | 0.4467 | – | – | – |
| 4 | – | – | 0.1091 | 0.5530 | – | 6385664 | – |
| 5 | – | – | 152.9907 | – | backward_elimination 0.3367, best_party 0.3030, cost_aware 0.2921, diversity_selection 0.3061, dynamic_selection 0.6426, equal_weights 0.6694, exhaustive_selection 0.3427, forward_selection 0.3699, learned_weights 0.7261, stacking 0.6767, threshold 0.3417, top_k 0.2978 | 12361728 | – |
| 6 | – | – | 121.3504 | 0.5094 | – | – | – |
| 7 | – | – | 151.3922 | 0.6776 | – | – | – |
| 8 | – | – | 148.5034 | – | backward_elimination 0.3469, best_party 0.3309, cost_aware 0.3614, diversity_selection 0.3327, dynamic_selection 0.6424, equal_weights 0.7580, exhaustive_selection 0.4796, forward_selection 0.3345, learned_weights 0.6434, stacking 0.6161, threshold 0.3248, top_k 0.3597 | 15011840 | – |
| 9 | – | – | 0.1092 | 0.7293 | – | 11292672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
