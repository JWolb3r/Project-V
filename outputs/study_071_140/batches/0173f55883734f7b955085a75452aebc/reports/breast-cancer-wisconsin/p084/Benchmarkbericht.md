# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77449 | 0.79825 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90665 | 0.91228 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81124 | 0.83333 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90665 | 0.91228 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90665 | 0.91228 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86060 | 0.86842 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.15986 | -0.14035 |
| 2 | backward_elimination | 6 | paired | -0.02850 | -0.02632 |
| 2 | best_party | 6 | paired | -0.04646 | -0.04386 |
| 2 | cost_aware | 6 | paired | -0.02850 | -0.02632 |
| 2 | diversity_selection | 6 | paired | -0.00047 | +0.00000 |
| 2 | dynamic_selection | 6 | paired | -0.00098 | +0.00000 |
| 2 | equal_weights | 6 | paired | -0.00098 | +0.00000 |
| 2 | exhaustive_selection | 6 | paired | -0.00047 | +0.00000 |
| 2 | forward_selection | 6 | paired | -0.00047 | +0.00000 |
| 2 | learned_weights | 6 | paired | -0.02850 | -0.02632 |
| 2 | stacking | 6 | paired | +0.00920 | +0.00877 |
| 2 | threshold | 6 | paired | -0.00047 | +0.00000 |
| 2 | top_k | 6 | paired | -0.02850 | -0.02632 |
| 4 | – | 6 | paired | -0.14186 | -0.12281 |
| 7 | backward_elimination | 5 | paired | +0.00788 | +0.00877 |
| 7 | best_party | 5 | paired | -0.02770 | -0.02632 |
| 7 | cost_aware | 5 | paired | -0.02770 | -0.02632 |
| 7 | diversity_selection | 5 | paired | +0.01778 | +0.01754 |
| 7 | dynamic_selection | 5 | paired | -0.00214 | +0.00000 |
| 7 | equal_weights | 5 | paired | +0.00852 | +0.00877 |
| 7 | exhaustive_selection | 5 | paired | +0.00788 | +0.00877 |
| 7 | forward_selection | 5 | paired | +0.00788 | +0.00877 |
| 7 | learned_weights | 5 | paired | -0.00903 | -0.00877 |
| 7 | stacking | 5 | paired | +0.00788 | +0.00877 |
| 7 | threshold | 5 | paired | -0.01960 | -0.01754 |
| 7 | top_k | 5 | paired | -0.00903 | -0.00877 |
| 8 | – | 3 | paired | -0.10088 | -0.09649 |
| 9 | backward_elimination | 3 | paired | -0.00885 | -0.00877 |
| 9 | best_party | 3 | paired | -0.00885 | -0.00877 |
| 9 | cost_aware | 3 | paired | -0.03688 | -0.03509 |
| 9 | diversity_selection | 3 | paired | -0.02654 | -0.02632 |
| 9 | dynamic_selection | 3 | paired | +0.01010 | +0.00877 |
| 9 | equal_weights | 3 | paired | -0.00885 | -0.00877 |
| 9 | exhaustive_selection | 3 | paired | -0.03688 | -0.03509 |
| 9 | forward_selection | 3 | paired | -0.03688 | -0.03509 |
| 9 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 3 | paired | +0.00042 | +0.00000 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | -0.03688 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03103 | -0.02924 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02767 | -0.02632 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00044 | -0.00000 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00982 | -0.00877 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00669 | -0.00585 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13420 | -0.11988 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00982 | -0.00877 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00583 | +0.00585 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00308 | -0.00292 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00982 | -0.00877 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01251 | -0.01170 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00233 | +0.00292 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02480 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0090 | 0.0037 | – | – | – |
| 2 | – | – | 0.2891 | – | backward_elimination 0.0070, best_party 0.0035, cost_aware 0.0063, diversity_selection 0.0097, dynamic_selection 0.0167, equal_weights 0.0163, exhaustive_selection 0.0104, forward_selection 0.0096, learned_weights 0.0168, stacking 0.0162, threshold 0.0099, top_k 0.0066 | – | – |
| 3 | – | – | 0.0602 | 0.0036 | – | – | – |
| 4 | – | – | 0.0084 | 0.0040 | – | – | – |
| 5 | – | – | 0.0558 | 0.0031 | – | – | – |
| 6 | – | – | 0.0543 | 0.0031 | – | – | – |
| 7 | – | – | 0.2889 | – | backward_elimination 0.0104, best_party 0.0034, cost_aware 0.0032, diversity_selection 0.0136, dynamic_selection 0.0166, equal_weights 0.0166, exhaustive_selection 0.0102, forward_selection 0.0096, learned_weights 0.0160, stacking 0.0175, threshold 0.0099, top_k 0.0066 | – | – |
| 8 | – | – | 0.0084 | 0.0037 | – | – | – |
| 9 | – | – | 0.2976 | – | backward_elimination 0.0165, best_party 0.0034, cost_aware 0.0066, diversity_selection 0.0101, dynamic_selection 0.0164, equal_weights 0.0164, exhaustive_selection 0.0066, forward_selection 0.0066, learned_weights 0.0165, stacking 0.0168, threshold 0.0101, top_k 0.0085 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
