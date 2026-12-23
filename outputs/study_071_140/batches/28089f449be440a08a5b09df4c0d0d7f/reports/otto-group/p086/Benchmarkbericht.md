# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31604 | 0.56545 |
| 2 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 3 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41568 | 0.59026 |
| 4 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 4 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44205 | 0.61070 |
| 4 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 4 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 4 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54904 | 0.71364 |
| 4 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51215 | 0.69772 |
| 4 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 4 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 4 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51075 | 0.68996 |
| 4 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69731 | 0.76883 |
| 4 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 4 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52804 | 0.67364 |
| 5 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51521 | 0.69570 |
| 5 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46300 | 0.61239 |
| 5 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52042 | 0.66645 |
| 5 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51521 | 0.69570 |
| 5 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53703 | 0.71041 |
| 5 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50227 | 0.69368 |
| 5 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51521 | 0.69570 |
| 5 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51521 | 0.69570 |
| 5 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51085 | 0.68956 |
| 5 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69804 | 0.76527 |
| 5 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52042 | 0.66645 |
| 5 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51521 | 0.69570 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 7 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 8 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50523 | 0.68722 |
| 8 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41568 | 0.59026 |
| 8 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51498 | 0.69804 |
| 8 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51498 | 0.69804 |
| 8 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53145 | 0.70742 |
| 8 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51099 | 0.69893 |
| 8 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51498 | 0.69804 |
| 8 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51498 | 0.69804 |
| 8 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49683 | 0.68916 |
| 8 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70297 | 0.76721 |
| 8 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51099 | 0.69893 |
| 8 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50523 | 0.68722 |
| 9 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35967 | 0.59535 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.26671 | -0.16823 |
| 3 | – | 7 | paired | -0.16410 | -0.14043 |
| 4 | backward_elimination | 2 | paired | -0.04604 | -0.05680 |
| 4 | best_party | 2 | paired | -0.13203 | -0.11975 |
| 4 | cost_aware | 2 | paired | -0.04604 | -0.05680 |
| 4 | diversity_selection | 2 | paired | -0.04604 | -0.05680 |
| 4 | dynamic_selection | 2 | paired | -0.02503 | -0.01681 |
| 4 | equal_weights | 2 | paired | -0.06192 | -0.03272 |
| 4 | exhaustive_selection | 2 | paired | -0.04604 | -0.05680 |
| 4 | forward_selection | 2 | paired | -0.04604 | -0.05680 |
| 4 | learned_weights | 2 | paired | -0.06333 | -0.04048 |
| 4 | stacking | 2 | paired | +0.12323 | +0.03838 |
| 4 | threshold | 2 | paired | -0.04604 | -0.05680 |
| 4 | top_k | 2 | paired | -0.04604 | -0.05680 |
| 5 | backward_elimination | 6 | paired | -0.06754 | -0.03798 |
| 5 | best_party | 6 | paired | -0.11975 | -0.12128 |
| 5 | cost_aware | 6 | paired | -0.06233 | -0.06723 |
| 5 | diversity_selection | 6 | paired | -0.06754 | -0.03798 |
| 5 | dynamic_selection | 6 | paired | -0.04572 | -0.02327 |
| 5 | equal_weights | 6 | paired | -0.08048 | -0.04000 |
| 5 | exhaustive_selection | 6 | paired | -0.06754 | -0.03798 |
| 5 | forward_selection | 6 | paired | -0.06754 | -0.03798 |
| 5 | learned_weights | 6 | paired | -0.07190 | -0.04412 |
| 5 | stacking | 6 | paired | +0.11529 | +0.03159 |
| 5 | threshold | 6 | paired | -0.06233 | -0.06723 |
| 5 | top_k | 6 | paired | -0.06754 | -0.03798 |
| 8 | backward_elimination | 7 | paired | -0.07455 | -0.04347 |
| 8 | best_party | 7 | paired | -0.16410 | -0.14043 |
| 8 | cost_aware | 7 | paired | -0.06481 | -0.03264 |
| 8 | diversity_selection | 7 | paired | -0.06481 | -0.03264 |
| 8 | dynamic_selection | 7 | paired | -0.04834 | -0.02327 |
| 8 | equal_weights | 7 | paired | -0.06879 | -0.03176 |
| 8 | exhaustive_selection | 7 | paired | -0.06481 | -0.03264 |
| 8 | forward_selection | 7 | paired | -0.06481 | -0.03264 |
| 8 | learned_weights | 7 | paired | -0.08296 | -0.04153 |
| 8 | stacking | 7 | paired | +0.12319 | +0.03652 |
| 8 | threshold | 7 | paired | -0.06879 | -0.03176 |
| 8 | top_k | 7 | paired | -0.07455 | -0.04347 |
| 9 | – | 2 | paired | -0.21441 | -0.13510 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06271 | -0.04608 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05905 | -0.05193 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05946 | -0.04247 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03970 | -0.02112 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13863 | -0.12715 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05946 | -0.04247 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07040 | -0.03483 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12057 | +0.03550 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05946 | -0.04247 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07273 | -0.04204 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06271 | -0.04608 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05773 | -0.05222 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21508 | -0.14792 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0687 | 0.0872 | – | – | – |
| 2 | – | – | 2.4207 | 0.0907 | – | – | – |
| 3 | – | – | 0.0355 | 0.0666 | – | – | – |
| 4 | – | – | 6.6687 | – | backward_elimination 0.1938, best_party 0.0786, cost_aware 0.2047, diversity_selection 0.1746, dynamic_selection 0.3607, equal_weights 0.4495, exhaustive_selection 0.1494, forward_selection 0.1783, learned_weights 0.4228, stacking 0.4376, threshold 0.1800, top_k 0.1496 | – | – |
| 5 | – | – | 7.8815 | – | backward_elimination 0.3442, best_party 0.0882, cost_aware 0.1782, diversity_selection 0.4595, dynamic_selection 0.4022, equal_weights 0.7621, exhaustive_selection 0.4308, forward_selection 0.3154, learned_weights 0.4167, stacking 0.3932, threshold 0.1625, top_k 0.4884 | – | – |
| 6 | – | – | 2.3343 | 0.0917 | – | – | – |
| 7 | – | – | 2.3552 | 0.0911 | – | – | – |
| 8 | – | – | 6.5242 | – | backward_elimination 0.3052, best_party 0.0636, cost_aware 0.1998, diversity_selection 0.2025, dynamic_selection 0.3987, equal_weights 0.3892, exhaustive_selection 0.1933, forward_selection 0.1878, learned_weights 0.3164, stacking 0.3175, threshold 0.3360, top_k 0.2535 | – | – |
| 9 | – | – | 0.0395 | 0.0792 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
