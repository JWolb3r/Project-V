# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.01876 | -0.01754 |
| 4 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 4 | best_party | 6 | paired | -0.01024 | -0.00877 |
| 4 | cost_aware | 6 | paired | -0.01024 | -0.00877 |
| 4 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | dynamic_selection | 6 | paired | -0.00965 | -0.00877 |
| 4 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | learned_weights | 6 | paired | -0.01941 | -0.01754 |
| 4 | stacking | 6 | paired | +0.00955 | +0.00877 |
| 4 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 5 | – | 3 | paired | +0.00964 | +0.00877 |
| 7 | – | 1 | paired | -0.00885 | -0.00877 |
| 8 | backward_elimination | 1 | paired | -0.00936 | -0.00877 |
| 8 | best_party | 1 | paired | -0.01926 | -0.01754 |
| 8 | cost_aware | 1 | paired | -0.00936 | -0.00877 |
| 8 | diversity_selection | 1 | paired | -0.00936 | -0.00877 |
| 8 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 1 | paired | -0.00936 | -0.00877 |
| 8 | forward_selection | 1 | paired | -0.00936 | -0.00877 |
| 8 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 1 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 1 | paired | -0.00936 | -0.00877 |
| 9 | backward_elimination | 3 | paired | -0.00903 | -0.00877 |
| 9 | best_party | 3 | paired | +0.00964 | +0.00877 |
| 9 | cost_aware | 3 | paired | -0.00903 | -0.00877 |
| 9 | diversity_selection | 3 | paired | -0.00903 | -0.00877 |
| 9 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | -0.00903 | -0.00877 |
| 9 | forward_selection | 3 | paired | -0.00903 | -0.00877 |
| 9 | learned_weights | 3 | paired | -0.00903 | -0.00877 |
| 9 | stacking | 3 | paired | -0.00974 | -0.00877 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | -0.00903 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00613 | -0.00585 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00613 | -0.00585 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00613 | -0.00585 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00662 | -0.00585 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00006 | +0.00000 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00599 | -0.00585 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00954 | -0.00877 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00322 | -0.00292 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00613 | -0.00585 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00948 | -0.00877 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00613 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0563 | 0.0032 | – | – | – |
| 2 | – | – | 0.0073 | 0.0035 | – | – | – |
| 3 | – | – | 0.0549 | 0.0031 | – | – | – |
| 4 | – | – | 0.2717 | – | backward_elimination 0.0165, best_party 0.0035, cost_aware 0.0034, diversity_selection 0.0098, dynamic_selection 0.0162, equal_weights 0.0158, exhaustive_selection 0.0097, forward_selection 0.0097, learned_weights 0.0160, stacking 0.0160, threshold 0.0164, top_k 0.0170 | – | – |
| 5 | – | – | 0.0070 | 0.0033 | – | – | – |
| 6 | – | – | 0.0525 | 0.0032 | – | – | – |
| 7 | – | – | 0.0076 | 0.0034 | – | – | – |
| 8 | – | – | 0.2769 | – | backward_elimination 0.0067, best_party 0.0036, cost_aware 0.0065, diversity_selection 0.0073, dynamic_selection 0.0157, equal_weights 0.0163, exhaustive_selection 0.0066, forward_selection 0.0067, learned_weights 0.0156, stacking 0.0156, threshold 0.0154, top_k 0.0062 | – | – |
| 9 | – | – | 0.2754 | – | backward_elimination 0.0066, best_party 0.0035, cost_aware 0.0063, diversity_selection 0.0097, dynamic_selection 0.0161, equal_weights 0.0162, exhaustive_selection 0.0066, forward_selection 0.0066, learned_weights 0.0162, stacking 0.0159, threshold 0.0159, top_k 0.0068 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
