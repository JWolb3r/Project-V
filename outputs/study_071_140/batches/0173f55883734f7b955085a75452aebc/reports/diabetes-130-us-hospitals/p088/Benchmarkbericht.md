# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24116 | 0.54563 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23909 | 0.54484 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33246 | 0.57465 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38647 | 0.58704 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35321 | 0.56932 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23577 | 0.54298 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23750 | 0.54362 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35594 | 0.58042 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39036 | 0.58840 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36720 | 0.57648 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24418 | 0.54426 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25528 | 0.54370 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24229 | 0.53978 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23681 | 0.54027 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23810 | 0.54110 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32436 | 0.57002 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38806 | 0.58461 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35376 | 0.57139 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.04077 | -0.00064 |
| 2 | best_party | 6 | paired | +0.04077 | -0.00064 |
| 2 | cost_aware | 6 | paired | +0.04077 | -0.00064 |
| 2 | diversity_selection | 6 | paired | +0.04077 | -0.00064 |
| 2 | dynamic_selection | 6 | paired | -0.07128 | -0.02433 |
| 2 | equal_weights | 6 | paired | -0.07335 | -0.02512 |
| 2 | exhaustive_selection | 6 | paired | +0.04077 | -0.00064 |
| 2 | forward_selection | 6 | paired | +0.04077 | -0.00064 |
| 2 | learned_weights | 6 | paired | +0.02002 | +0.00469 |
| 2 | stacking | 6 | paired | +0.07403 | +0.01708 |
| 2 | threshold | 6 | paired | +0.04077 | -0.00064 |
| 2 | top_k | 6 | paired | +0.04077 | -0.00064 |
| 3 | backward_elimination | 1 | paired | +0.07090 | +0.01463 |
| 3 | best_party | 1 | paired | +0.07090 | +0.01463 |
| 3 | cost_aware | 1 | paired | +0.07090 | +0.01463 |
| 3 | diversity_selection | 1 | paired | +0.07090 | +0.01463 |
| 3 | dynamic_selection | 1 | paired | -0.06053 | -0.01887 |
| 3 | equal_weights | 1 | paired | -0.05881 | -0.01823 |
| 3 | exhaustive_selection | 1 | paired | +0.07090 | +0.01463 |
| 3 | forward_selection | 1 | paired | +0.07090 | +0.01463 |
| 3 | learned_weights | 1 | paired | +0.05963 | +0.01857 |
| 3 | stacking | 1 | paired | +0.09406 | +0.02655 |
| 3 | threshold | 1 | paired | +0.07090 | +0.01463 |
| 3 | top_k | 1 | paired | +0.07090 | +0.01463 |
| 4 | – | 1 | paired | -0.05213 | -0.01759 |
| 5 | – | 6 | paired | -0.05716 | -0.02626 |
| 7 | – | 8 | paired | -0.06411 | -0.02476 |
| 9 | backward_elimination | 8 | paired | +0.04736 | +0.00685 |
| 9 | best_party | 8 | paired | +0.04736 | +0.00685 |
| 9 | cost_aware | 8 | paired | +0.04736 | +0.00685 |
| 9 | diversity_selection | 8 | paired | +0.04736 | +0.00685 |
| 9 | dynamic_selection | 8 | paired | -0.06959 | -0.02427 |
| 9 | equal_weights | 8 | paired | -0.06830 | -0.02344 |
| 9 | exhaustive_selection | 8 | paired | +0.04736 | +0.00685 |
| 9 | forward_selection | 8 | paired | +0.04736 | +0.00685 |
| 9 | learned_weights | 8 | paired | +0.01796 | +0.00548 |
| 9 | stacking | 8 | paired | +0.08166 | +0.02006 |
| 9 | threshold | 8 | paired | +0.04736 | +0.00685 |
| 9 | top_k | 8 | paired | +0.04736 | +0.00685 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06682 | -0.02226 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06713 | -0.02249 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05780 | -0.02287 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03254 | +0.00958 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.08325 | +0.02123 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05301 | +0.00695 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4557 | 0.3236 | – | – | – |
| 2 | – | – | 14.4333 | – | backward_elimination 0.1914, best_party 0.1980, cost_aware 0.1904, diversity_selection 0.1867, dynamic_selection 0.6743, equal_weights 0.6772, exhaustive_selection 0.1880, forward_selection 0.1909, learned_weights 0.6766, stacking 0.6669, threshold 0.1878, top_k 0.1866 | – | – |
| 3 | – | – | 13.3465 | – | backward_elimination 0.1413, best_party 0.1375, cost_aware 0.1372, diversity_selection 0.1367, dynamic_selection 0.6736, equal_weights 0.6803, exhaustive_selection 0.1464, forward_selection 0.1474, learned_weights 0.6757, stacking 0.6835, threshold 0.1464, top_k 0.1466 | – | – |
| 4 | – | – | 0.0392 | 0.1794 | – | – | – |
| 5 | – | – | 0.0827 | 0.1865 | – | – | – |
| 6 | – | – | 6.5163 | 0.3086 | – | – | – |
| 7 | – | – | 0.0490 | 0.1973 | – | – | – |
| 8 | – | – | 6.8349 | 0.3432 | – | – | – |
| 9 | – | – | 13.8158 | – | backward_elimination 0.1936, best_party 0.1938, cost_aware 0.1961, diversity_selection 0.1956, dynamic_selection 0.7953, equal_weights 0.7778, exhaustive_selection 0.1922, forward_selection 0.1885, learned_weights 0.7632, stacking 0.7470, threshold 0.1841, top_k 0.1857 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
