# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00935 | -0.00877 |
| 2 | best_party | 1 | paired | -0.00935 | -0.00877 |
| 2 | cost_aware | 1 | paired | -0.00935 | -0.00877 |
| 2 | diversity_selection | 1 | paired | -0.00935 | -0.00877 |
| 2 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 1 | paired | -0.01004 | -0.00877 |
| 2 | exhaustive_selection | 1 | paired | -0.00935 | -0.00877 |
| 2 | forward_selection | 1 | paired | -0.00935 | -0.00877 |
| 2 | learned_weights | 1 | paired | -0.00935 | -0.00877 |
| 2 | stacking | 1 | paired | +0.01034 | +0.00877 |
| 2 | threshold | 1 | paired | -0.01004 | -0.00877 |
| 2 | top_k | 1 | paired | -0.00935 | -0.00877 |
| 4 | – | 1 | paired | -0.00935 | -0.00877 |
| 5 | – | 3 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 3 | paired | +0.00937 | +0.00877 |
| 6 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 3 | paired | +0.00937 | +0.00877 |
| 6 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 3 | paired | -0.00927 | -0.00877 |
| 6 | threshold | 3 | paired | +0.00937 | +0.00877 |
| 6 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 7 | – | 8 | paired | -0.02870 | -0.02632 |
| 9 | backward_elimination | 8 | paired | -0.01017 | -0.00877 |
| 9 | best_party | 8 | paired | +0.01059 | +0.00877 |
| 9 | cost_aware | 8 | paired | +0.01059 | +0.00877 |
| 9 | diversity_selection | 8 | paired | -0.01017 | -0.00877 |
| 9 | dynamic_selection | 8 | paired | +0.01995 | +0.01754 |
| 9 | equal_weights | 8 | paired | -0.01017 | -0.00877 |
| 9 | exhaustive_selection | 8 | paired | -0.01017 | -0.00877 |
| 9 | forward_selection | 8 | paired | -0.01017 | -0.00877 |
| 9 | learned_weights | 8 | paired | -0.01017 | -0.00877 |
| 9 | stacking | 8 | paired | +0.01995 | +0.01754 |
| 9 | threshold | 8 | paired | -0.01017 | -0.00877 |
| 9 | top_k | 8 | paired | -0.01017 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00041 | +0.00000 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00338 | -0.00292 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00700 | +0.00585 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00041 | +0.00000 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00361 | -0.00292 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00361 | -0.00292 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01268 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0031 | 0.0030 | – | – | – |
| 2 | – | – | 0.0501 | – | backward_elimination 0.0051, best_party 0.0063, cost_aware 0.0061, diversity_selection 0.0076, dynamic_selection 0.0183, equal_weights 0.0131, exhaustive_selection 0.0059, forward_selection 0.0050, learned_weights 0.0111, stacking 0.0092, threshold 0.0109, top_k 0.0055 | 20480 | – |
| 3 | – | – | 0.0044 | 0.0060 | – | – | – |
| 4 | – | – | 0.0106 | 0.0055 | – | 32768 | – |
| 5 | – | – | 0.0123 | 0.0059 | – | 24576 | – |
| 6 | – | – | 0.0436 | – | backward_elimination 0.0060, best_party 0.0047, cost_aware 0.0056, diversity_selection 0.0104, dynamic_selection 0.0085, equal_weights 0.0081, exhaustive_selection 0.0066, forward_selection 0.0063, learned_weights 0.0130, stacking 0.0083, threshold 0.0115, top_k 0.0063 | 348160 | – |
| 7 | – | – | 0.0117 | 0.0055 | – | 16384 | – |
| 8 | – | – | 0.0043 | 0.0039 | – | – | – |
| 9 | – | – | 0.0572 | – | backward_elimination 0.0079, best_party 0.0057, cost_aware 0.0046, diversity_selection 0.0083, dynamic_selection 0.0105, equal_weights 0.0091, exhaustive_selection 0.0159, forward_selection 0.0122, learned_weights 0.0118, stacking 0.0076, threshold 0.0130, top_k 0.0075 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
