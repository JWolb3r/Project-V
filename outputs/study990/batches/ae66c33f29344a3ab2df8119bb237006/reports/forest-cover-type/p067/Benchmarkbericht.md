# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57214 | 0.75650 |
| 2 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55233 | 0.67244 |
| 2 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55233 | 0.67244 |
| 2 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57214 | 0.75650 |
| 2 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63475 | 0.76204 |
| 2 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57214 | 0.75650 |
| 2 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57214 | 0.75650 |
| 2 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57214 | 0.75650 |
| 2 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52253 | 0.73453 |
| 2 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72175 | 0.78030 |
| 2 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55233 | 0.67244 |
| 2 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57214 | 0.75650 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 4 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47678 | 0.71404 |
| 5 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54830 | 0.66472 |
| 5 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54830 | 0.66472 |
| 5 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66127 | 0.76384 |
| 5 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56497 | 0.75950 |
| 5 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49331 | 0.73435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74326 | 0.78305 |
| 5 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54830 | 0.66472 |
| 5 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56497 | 0.75950 |
| 6 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.44538 | 0.71798 |
| 7 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |
| 8 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52082 | 0.74173 |
| 8 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61052 | 0.76362 |
| 8 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51486 | 0.74320 |
| 8 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71017 | 0.77880 |
| 8 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 8 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54633 | 0.76030 |
| 9 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52082 | 0.74173 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.07728 | -0.02583 |
| 2 | best_party | 1 | paired | -0.09710 | -0.10989 |
| 2 | cost_aware | 1 | paired | -0.09710 | -0.10989 |
| 2 | diversity_selection | 1 | paired | -0.07728 | -0.02583 |
| 2 | dynamic_selection | 1 | paired | -0.01468 | -0.02029 |
| 2 | equal_weights | 1 | paired | -0.07728 | -0.02583 |
| 2 | exhaustive_selection | 1 | paired | -0.07728 | -0.02583 |
| 2 | forward_selection | 1 | paired | -0.07728 | -0.02583 |
| 2 | learned_weights | 1 | paired | -0.12690 | -0.04780 |
| 2 | stacking | 1 | paired | +0.07232 | -0.00203 |
| 2 | threshold | 1 | paired | -0.09710 | -0.10989 |
| 2 | top_k | 1 | paired | -0.07728 | -0.02583 |
| 4 | – | 1 | paired | -0.17264 | -0.06829 |
| 5 | backward_elimination | 7 | paired | -0.08823 | -0.01913 |
| 5 | best_party | 7 | paired | -0.10490 | -0.11390 |
| 5 | cost_aware | 7 | paired | -0.10490 | -0.11390 |
| 5 | diversity_selection | 7 | paired | -0.08823 | -0.01913 |
| 5 | dynamic_selection | 7 | paired | +0.00807 | -0.01478 |
| 5 | equal_weights | 7 | paired | -0.08823 | -0.01913 |
| 5 | exhaustive_selection | 7 | paired | -0.08823 | -0.01913 |
| 5 | forward_selection | 7 | paired | -0.08823 | -0.01913 |
| 5 | learned_weights | 7 | paired | -0.15989 | -0.04428 |
| 5 | stacking | 7 | paired | +0.09006 | +0.00442 |
| 5 | threshold | 7 | paired | -0.10490 | -0.11390 |
| 5 | top_k | 7 | paired | -0.08823 | -0.01913 |
| 6 | – | 7 | paired | -0.20782 | -0.06064 |
| 8 | backward_elimination | 3 | paired | -0.10323 | -0.02455 |
| 8 | best_party | 3 | paired | -0.12874 | -0.04312 |
| 8 | cost_aware | 3 | paired | -0.10323 | -0.02455 |
| 8 | diversity_selection | 3 | paired | -0.10323 | -0.02455 |
| 8 | dynamic_selection | 3 | paired | -0.03904 | -0.02123 |
| 8 | equal_weights | 3 | paired | -0.10323 | -0.02455 |
| 8 | exhaustive_selection | 3 | paired | -0.10323 | -0.02455 |
| 8 | forward_selection | 3 | paired | -0.10323 | -0.02455 |
| 8 | learned_weights | 3 | paired | -0.13470 | -0.04165 |
| 8 | stacking | 3 | paired | +0.06061 | -0.00605 |
| 8 | threshold | 3 | paired | -0.10323 | -0.02455 |
| 8 | top_k | 3 | paired | -0.10323 | -0.02455 |
| 9 | – | 3 | paired | -0.12874 | -0.04312 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.11025 | -0.08897 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.07433 | -0.00122 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.14050 | -0.04457 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.10174 | -0.08278 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01522 | -0.01877 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08958 | -0.02317 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.16973 | -0.05735 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.10174 | -0.08278 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 58.0322 | 2.2850 | – | – | – |
| 2 | – | – | 80.9084 | – | backward_elimination 2.9837, best_party 1.5933, cost_aware 1.5682, diversity_selection 3.1089, dynamic_selection 3.3834, equal_weights 2.9612, exhaustive_selection 2.9947, forward_selection 3.0727, learned_weights 2.7461, stacking 2.7820, threshold 1.3338, top_k 2.6178 | 21463040 | – |
| 3 | – | – | 56.8443 | 2.3689 | – | – | – |
| 4 | – | – | 0.4817 | 2.6365 | – | 11206656 | – |
| 5 | – | – | 84.6676 | – | backward_elimination 2.4547, best_party 1.1884, cost_aware 1.2536, diversity_selection 2.4289, dynamic_selection 2.4195, equal_weights 2.4262, exhaustive_selection 2.4133, forward_selection 2.3957, learned_weights 2.3717, stacking 2.4335, threshold 1.1529, top_k 2.5145 | 25292800 | – |
| 6 | – | – | 0.3877 | 2.3640 | – | 19169280 | – |
| 7 | – | – | 68.0266 | 2.8523 | – | – | – |
| 8 | – | – | 84.6090 | – | backward_elimination 2.4523, best_party 1.2214, cost_aware 2.3060, diversity_selection 2.2340, dynamic_selection 2.4001, equal_weights 2.3094, exhaustive_selection 2.2765, forward_selection 2.2728, learned_weights 2.3272, stacking 2.3502, threshold 2.3001, top_k 2.2862 | 20922368 | – |
| 9 | – | – | 0.4863 | 2.5252 | – | 13578240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
