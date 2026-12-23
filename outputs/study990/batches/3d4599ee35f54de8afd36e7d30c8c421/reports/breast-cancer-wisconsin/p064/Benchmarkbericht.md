# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86060 | 0.86842 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.10088 | -0.09649 |
| 2 | backward_elimination | 3 | paired | -0.00912 | -0.00877 |
| 2 | best_party | 3 | paired | -0.00912 | -0.00877 |
| 2 | cost_aware | 3 | paired | -0.00912 | -0.00877 |
| 2 | diversity_selection | 3 | paired | -0.00912 | -0.00877 |
| 2 | dynamic_selection | 3 | paired | -0.03836 | -0.03509 |
| 2 | equal_weights | 3 | paired | -0.02850 | -0.02632 |
| 2 | exhaustive_selection | 3 | paired | -0.00912 | -0.00877 |
| 2 | forward_selection | 3 | paired | -0.00912 | -0.00877 |
| 2 | learned_weights | 3 | paired | -0.00912 | -0.00877 |
| 2 | stacking | 3 | paired | -0.01816 | -0.01754 |
| 2 | threshold | 3 | paired | -0.00912 | -0.00877 |
| 2 | top_k | 3 | paired | -0.00912 | -0.00877 |
| 5 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 5 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 5 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 5 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | dynamic_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 4 | paired | +0.00042 | +0.00000 |
| 5 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 5 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 4 | paired | +0.00000 | +0.00000 |
| 5 | threshold | 4 | paired | +0.00042 | +0.00000 |
| 5 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | -0.02957 | -0.02632 |
| 7 | equal_weights | 6 | paired | -0.02957 | -0.02632 |
| 7 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 6 | paired | -0.00974 | -0.00877 |
| 7 | threshold | 6 | paired | -0.02957 | -0.02632 |
| 7 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 8 | – | 3 | paired | -0.04833 | -0.04386 |
| 9 | – | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01275 | -0.01170 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02264 | -0.02047 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00304 | -0.00292 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04974 | -0.04678 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01922 | -0.01754 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00930 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0459 | 0.0163 | – | 20480 | – |
| 2 | – | – | 0.4429 | – | backward_elimination 0.0170, best_party 0.0125, cost_aware 0.0159, diversity_selection 0.0117, dynamic_selection 0.0259, equal_weights 0.0284, exhaustive_selection 0.0130, forward_selection 0.0096, learned_weights 0.0188, stacking 0.0253, threshold 0.0090, top_k 0.0146 | 24576 | – |
| 3 | – | – | 0.1744 | 0.0097 | – | – | – |
| 4 | – | – | 0.1895 | 0.0117 | – | – | – |
| 5 | – | – | 0.5446 | – | backward_elimination 0.0130, best_party 0.0137, cost_aware 0.0109, diversity_selection 0.0089, dynamic_selection 0.0184, equal_weights 0.0217, exhaustive_selection 0.0143, forward_selection 0.0126, learned_weights 0.0209, stacking 0.0193, threshold 0.0213, top_k 0.0119 | 266240 | – |
| 6 | – | – | 0.2542 | 0.0105 | – | – | – |
| 7 | – | – | 0.5429 | – | backward_elimination 0.0126, best_party 0.0091, cost_aware 0.0102, diversity_selection 0.0129, dynamic_selection 0.0218, equal_weights 0.0178, exhaustive_selection 0.0111, forward_selection 0.0123, learned_weights 0.0213, stacking 0.0169, threshold 0.0166, top_k 0.0089 | 106496 | – |
| 8 | – | – | 0.0540 | 0.0122 | – | 16384 | – |
| 9 | – | – | 0.0400 | 0.0114 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
