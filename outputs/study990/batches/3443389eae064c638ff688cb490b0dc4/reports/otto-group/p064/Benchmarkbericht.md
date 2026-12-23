# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57517 | 0.73053 |
| 2 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43816 | 0.63308 |
| 3 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46295 | 0.63882 |
| 3 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58795 | 0.72463 |
| 3 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55131 | 0.71800 |
| 3 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70325 | 0.77190 |
| 3 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 3 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55354 | 0.72043 |
| 4 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35337 | 0.59300 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58255 | 0.73344 |
| 6 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 6 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49745 | 0.67687 |
| 6 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 6 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 6 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60216 | 0.73287 |
| 6 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 6 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 6 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 6 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49946 | 0.68059 |
| 6 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70226 | 0.76802 |
| 6 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49745 | 0.67687 |
| 6 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55579 | 0.72309 |
| 7 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49745 | 0.67687 |
| 8 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54987 | 0.71501 |
| 8 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53703 | 0.67881 |
| 8 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53703 | 0.67881 |
| 8 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54987 | 0.71501 |
| 8 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57025 | 0.72180 |
| 8 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54987 | 0.71501 |
| 8 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54987 | 0.71501 |
| 8 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54987 | 0.71501 |
| 8 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54766 | 0.69901 |
| 8 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70494 | 0.77796 |
| 8 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53703 | 0.67881 |
| 8 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54987 | 0.71501 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.58074 | 0.73093 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.14259 | -0.09785 |
| 3 | backward_elimination | 9 | paired | -0.02721 | -0.01050 |
| 3 | best_party | 9 | paired | -0.11779 | -0.09211 |
| 3 | cost_aware | 9 | paired | -0.02721 | -0.01050 |
| 3 | diversity_selection | 9 | paired | -0.02721 | -0.01050 |
| 3 | dynamic_selection | 9 | paired | +0.00721 | -0.00630 |
| 3 | equal_weights | 9 | paired | -0.02721 | -0.01050 |
| 3 | exhaustive_selection | 9 | paired | -0.02721 | -0.01050 |
| 3 | forward_selection | 9 | paired | -0.02721 | -0.01050 |
| 3 | learned_weights | 9 | paired | -0.02943 | -0.01293 |
| 3 | stacking | 9 | paired | +0.12251 | +0.04097 |
| 3 | threshold | 9 | paired | -0.02721 | -0.01050 |
| 3 | top_k | 9 | paired | -0.02721 | -0.01050 |
| 4 | – | 1 | paired | -0.22180 | -0.13752 |
| 6 | backward_elimination | 5 | paired | -0.02677 | -0.01034 |
| 6 | best_party | 5 | paired | -0.08511 | -0.05656 |
| 6 | cost_aware | 5 | paired | -0.02677 | -0.01034 |
| 6 | diversity_selection | 5 | paired | -0.02677 | -0.01034 |
| 6 | dynamic_selection | 5 | paired | +0.01960 | -0.00057 |
| 6 | equal_weights | 5 | paired | -0.02677 | -0.01034 |
| 6 | exhaustive_selection | 5 | paired | -0.02677 | -0.01034 |
| 6 | forward_selection | 5 | paired | -0.02677 | -0.01034 |
| 6 | learned_weights | 5 | paired | -0.08309 | -0.05284 |
| 6 | stacking | 5 | paired | +0.11971 | +0.03458 |
| 6 | threshold | 5 | paired | -0.08511 | -0.05656 |
| 6 | top_k | 5 | paired | -0.02677 | -0.01034 |
| 7 | – | 5 | paired | -0.08511 | -0.05656 |
| 8 | backward_elimination | 1 | paired | -0.02529 | -0.01551 |
| 8 | best_party | 1 | paired | -0.03814 | -0.05171 |
| 8 | cost_aware | 1 | paired | -0.03814 | -0.05171 |
| 8 | diversity_selection | 1 | paired | -0.02529 | -0.01551 |
| 8 | dynamic_selection | 1 | paired | -0.00492 | -0.00873 |
| 8 | equal_weights | 1 | paired | -0.02529 | -0.01551 |
| 8 | exhaustive_selection | 1 | paired | -0.02529 | -0.01551 |
| 8 | forward_selection | 1 | paired | -0.02529 | -0.01551 |
| 8 | learned_weights | 1 | paired | -0.02751 | -0.03151 |
| 8 | stacking | 1 | paired | +0.12977 | +0.04743 |
| 8 | threshold | 1 | paired | -0.03814 | -0.05171 |
| 8 | top_k | 1 | paired | -0.02529 | -0.01551 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08035 | -0.06680 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05015 | -0.03959 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04668 | -0.03243 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12399 | +0.04099 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00730 | -0.00520 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14983 | -0.09731 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03071 | -0.02419 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1257 | 0.2880 | – | – | – |
| 2 | – | – | 0.3265 | 0.2860 | – | 4149248 | – |
| 3 | – | – | 8.1125 | – | backward_elimination 0.3805, best_party 0.1824, cost_aware 0.4292, diversity_selection 0.4152, dynamic_selection 0.4083, equal_weights 0.3992, exhaustive_selection 0.3958, forward_selection 0.4789, learned_weights 0.3737, stacking 0.3201, threshold 0.4109, top_k 0.5049 | 14344192 | – |
| 4 | – | – | 0.1689 | 0.1921 | – | 2424832 | – |
| 5 | – | – | 5.0900 | 0.2884 | – | – | – |
| 6 | – | – | 7.0104 | – | backward_elimination 0.3821, best_party 0.1989, cost_aware 0.3923, diversity_selection 0.4603, dynamic_selection 0.3884, equal_weights 0.3393, exhaustive_selection 0.4484, forward_selection 0.4252, learned_weights 0.3955, stacking 0.4064, threshold 0.1960, top_k 0.3522 | 10641408 | – |
| 7 | – | – | 0.2043 | 0.2148 | – | 1613824 | – |
| 8 | – | – | 7.6004 | – | backward_elimination 0.3361, best_party 0.1830, cost_aware 0.1879, diversity_selection 0.3213, dynamic_selection 0.3968, equal_weights 0.3189, exhaustive_selection 0.3198, forward_selection 0.3067, learned_weights 0.4038, stacking 0.3538, threshold 0.1799, top_k 0.3749 | 11595776 | – |
| 9 | – | – | 5.5540 | 0.4593 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
