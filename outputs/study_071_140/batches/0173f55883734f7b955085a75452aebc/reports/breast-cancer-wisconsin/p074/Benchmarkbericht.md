# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 6 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 2 | paired | -0.00838 | -0.00877 |
| 1 | cost_aware | 2 | paired | -0.02714 | -0.02632 |
| 1 | diversity_selection | 2 | paired | +0.00979 | +0.00877 |
| 1 | dynamic_selection | 2 | paired | -0.00936 | -0.00877 |
| 1 | equal_weights | 2 | paired | +0.00979 | +0.00877 |
| 1 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 2 | paired | +0.00979 | +0.00877 |
| 1 | learned_weights | 2 | paired | -0.00991 | -0.00877 |
| 1 | stacking | 2 | paired | +0.00979 | +0.00877 |
| 1 | threshold | 2 | paired | +0.00979 | +0.00877 |
| 1 | top_k | 2 | paired | +0.00979 | +0.00877 |
| 4 | backward_elimination | 3 | paired | +0.02756 | +0.02632 |
| 4 | best_party | 3 | paired | -0.01876 | -0.01754 |
| 4 | cost_aware | 3 | paired | -0.01876 | -0.01754 |
| 4 | diversity_selection | 3 | paired | +0.00910 | +0.00877 |
| 4 | dynamic_selection | 3 | paired | +0.00910 | +0.00877 |
| 4 | equal_weights | 3 | paired | +0.01829 | +0.01754 |
| 4 | exhaustive_selection | 3 | paired | +0.02756 | +0.02632 |
| 4 | forward_selection | 3 | paired | +0.01829 | +0.01754 |
| 4 | learned_weights | 3 | paired | -0.01876 | -0.01754 |
| 4 | stacking | 3 | paired | +0.02756 | +0.02632 |
| 4 | threshold | 3 | paired | -0.00065 | +0.00000 |
| 4 | top_k | 3 | paired | +0.01829 | +0.01754 |
| 5 | backward_elimination | 6 | paired | +0.00881 | +0.00877 |
| 5 | best_party | 6 | paired | -0.03752 | -0.03509 |
| 5 | cost_aware | 6 | paired | -0.03752 | -0.03509 |
| 5 | diversity_selection | 6 | paired | +0.00881 | +0.00877 |
| 5 | dynamic_selection | 6 | paired | +0.01817 | +0.01754 |
| 5 | equal_weights | 6 | paired | +0.01817 | +0.01754 |
| 5 | exhaustive_selection | 6 | paired | +0.00881 | +0.00877 |
| 5 | forward_selection | 6 | paired | +0.00881 | +0.00877 |
| 5 | learned_weights | 6 | paired | -0.00965 | -0.00877 |
| 5 | stacking | 6 | paired | +0.00881 | +0.00877 |
| 5 | threshold | 6 | paired | +0.00881 | +0.00877 |
| 5 | top_k | 6 | paired | -0.03752 | -0.03509 |
| 7 | – | 3 | paired | -0.01053 | -0.00877 |
| 8 | – | 2 | paired | -0.00991 | -0.00877 |
| 9 | – | 6 | paired | -0.00098 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00598 | +0.00585 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01542 | +0.01462 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01230 | +0.01170 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01212 | +0.01170 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01277 | -0.01170 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02780 | -0.02632 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00714 | -0.00585 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01212 | +0.01170 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02155 | -0.02047 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00923 | +0.00877 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01539 | +0.01462 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00597 | +0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1835 | – | backward_elimination 0.0074, best_party 0.0036, cost_aware 0.0073, diversity_selection 0.0104, dynamic_selection 0.0100, equal_weights 0.0101, exhaustive_selection 0.0067, forward_selection 0.0102, learned_weights 0.0100, stacking 0.0099, threshold 0.0098, top_k 0.0099 | – | – |
| 2 | – | – | 0.0563 | 0.0032 | – | – | – |
| 3 | – | – | 0.0553 | 0.0031 | – | – | – |
| 4 | – | – | 0.1857 | – | backward_elimination 0.0069, best_party 0.0036, cost_aware 0.0034, diversity_selection 0.0068, dynamic_selection 0.0099, equal_weights 0.0093, exhaustive_selection 0.0067, forward_selection 0.0099, learned_weights 0.0100, stacking 0.0099, threshold 0.0065, top_k 0.0097 | – | – |
| 5 | – | – | 0.1845 | – | backward_elimination 0.0067, best_party 0.0035, cost_aware 0.0034, diversity_selection 0.0067, dynamic_selection 0.0098, equal_weights 0.0104, exhaustive_selection 0.0071, forward_selection 0.0068, learned_weights 0.0099, stacking 0.0108, threshold 0.0074, top_k 0.0038 | – | – |
| 6 | – | – | 0.0565 | 0.0032 | – | – | – |
| 7 | – | – | 0.0075 | 0.0034 | – | – | – |
| 8 | – | – | 0.0075 | 0.0034 | – | – | – |
| 9 | – | – | 0.0075 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
