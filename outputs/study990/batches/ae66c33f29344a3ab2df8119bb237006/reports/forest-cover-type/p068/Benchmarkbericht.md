# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47678 | 0.71404 |
| 3 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57214 | 0.75650 |
| 3 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55233 | 0.67244 |
| 3 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55233 | 0.67244 |
| 3 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57214 | 0.75650 |
| 3 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63475 | 0.76204 |
| 3 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57214 | 0.75650 |
| 3 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57214 | 0.75650 |
| 3 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57214 | 0.75650 |
| 3 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52253 | 0.73453 |
| 3 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72175 | 0.78030 |
| 3 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55233 | 0.67244 |
| 3 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57214 | 0.75650 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 5 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54830 | 0.66472 |
| 5 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54830 | 0.66472 |
| 5 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66127 | 0.76384 |
| 5 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49331 | 0.73435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74326 | 0.78305 |
| 5 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54830 | 0.66472 |
| 5 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56497 | 0.75950 |
| 6 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52082 | 0.74173 |
| 6 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61052 | 0.76362 |
| 6 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51486 | 0.74320 |
| 6 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71017 | 0.77880 |
| 6 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 6 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54633 | 0.76030 |
| 7 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.44538 | 0.71798 |
| 8 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52082 | 0.74173 |
| 9 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.17264 | -0.06829 |
| 3 | backward_elimination | 1 | paired | -0.07728 | -0.02583 |
| 3 | best_party | 1 | paired | -0.09710 | -0.10989 |
| 3 | cost_aware | 1 | paired | -0.09710 | -0.10989 |
| 3 | diversity_selection | 1 | paired | -0.07728 | -0.02583 |
| 3 | dynamic_selection | 1 | paired | -0.01468 | -0.02029 |
| 3 | equal_weights | 1 | paired | -0.07728 | -0.02583 |
| 3 | exhaustive_selection | 1 | paired | -0.07728 | -0.02583 |
| 3 | forward_selection | 1 | paired | -0.07728 | -0.02583 |
| 3 | learned_weights | 1 | paired | -0.12690 | -0.04780 |
| 3 | stacking | 1 | paired | +0.07232 | -0.00203 |
| 3 | threshold | 1 | paired | -0.09710 | -0.10989 |
| 3 | top_k | 1 | paired | -0.07728 | -0.02583 |
| 5 | backward_elimination | 9 | paired | -0.08823 | -0.01913 |
| 5 | best_party | 9 | paired | -0.10490 | -0.11390 |
| 5 | cost_aware | 9 | paired | -0.10490 | -0.11390 |
| 5 | diversity_selection | 9 | paired | -0.08823 | -0.01913 |
| 5 | dynamic_selection | 9 | paired | +0.00807 | -0.01478 |
| 5 | equal_weights | 9 | paired | -0.08823 | -0.01913 |
| 5 | exhaustive_selection | 9 | paired | -0.08823 | -0.01913 |
| 5 | forward_selection | 9 | paired | -0.08823 | -0.01913 |
| 5 | learned_weights | 9 | paired | -0.15989 | -0.04428 |
| 5 | stacking | 9 | paired | +0.09006 | +0.00442 |
| 5 | threshold | 9 | paired | -0.10490 | -0.11390 |
| 5 | top_k | 9 | paired | -0.08823 | -0.01913 |
| 6 | backward_elimination | 4 | paired | -0.10323 | -0.02455 |
| 6 | best_party | 4 | paired | -0.12874 | -0.04312 |
| 6 | cost_aware | 4 | paired | -0.10323 | -0.02455 |
| 6 | diversity_selection | 4 | paired | -0.10323 | -0.02455 |
| 6 | dynamic_selection | 4 | paired | -0.03904 | -0.02123 |
| 6 | equal_weights | 4 | paired | -0.10323 | -0.02455 |
| 6 | exhaustive_selection | 4 | paired | -0.10323 | -0.02455 |
| 6 | forward_selection | 4 | paired | -0.10323 | -0.02455 |
| 6 | learned_weights | 4 | paired | -0.13470 | -0.04165 |
| 6 | stacking | 4 | paired | +0.06061 | -0.00605 |
| 6 | threshold | 4 | paired | -0.10323 | -0.02455 |
| 6 | top_k | 4 | paired | -0.10323 | -0.02455 |
| 7 | – | 9 | paired | -0.20782 | -0.06064 |
| 8 | – | 4 | paired | -0.12874 | -0.04312 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.14050 | -0.04457 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01522 | -0.01877 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.07433 | -0.00122 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.16973 | -0.05735 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.10174 | -0.08278 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.10174 | -0.08278 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.11025 | -0.08897 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 57.8117 | 2.2031 | – | – | – |
| 2 | – | – | 0.5377 | 2.1301 | – | 11206656 | – |
| 3 | – | – | 80.9155 | – | backward_elimination 3.1248, best_party 1.5912, cost_aware 1.6592, diversity_selection 3.0050, dynamic_selection 3.0834, equal_weights 3.0446, exhaustive_selection 2.9407, forward_selection 2.6905, learned_weights 2.5690, stacking 2.6438, threshold 1.2370, top_k 2.5147 | 19361792 | – |
| 4 | – | – | 56.5941 | 2.4680 | – | – | – |
| 5 | – | – | 85.0504 | – | backward_elimination 2.5233, best_party 1.1597, cost_aware 1.1348, diversity_selection 2.3847, dynamic_selection 2.4316, equal_weights 2.4115, exhaustive_selection 2.3829, forward_selection 2.3745, learned_weights 2.4293, stacking 2.4534, threshold 1.2413, top_k 2.4176 | 24973312 | – |
| 6 | – | – | 84.2163 | – | backward_elimination 2.4758, best_party 1.2023, cost_aware 2.2978, diversity_selection 2.2435, dynamic_selection 2.4160, equal_weights 2.3234, exhaustive_selection 2.2870, forward_selection 2.2718, learned_weights 2.3011, stacking 2.2970, threshold 2.2894, top_k 2.2671 | 13533184 | – |
| 7 | – | – | 0.5561 | 2.0733 | – | 19013632 | – |
| 8 | – | – | 0.4312 | 2.4513 | – | 20467712 | – |
| 9 | – | – | 66.9230 | 2.3100 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
