# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29610 | 0.56053 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31362 | 0.56767 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32627 | 0.57027 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39565 | 0.58676 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31362 | 0.56767 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34821 | 0.56772 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30424 | 0.56611 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32458 | 0.57431 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37107 | 0.58265 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39761 | 0.58887 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37723 | 0.58176 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33463 | 0.55564 |
| 4 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32876 | 0.55604 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29736 | 0.56293 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31465 | 0.56978 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34960 | 0.57850 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39603 | 0.58757 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37258 | 0.57830 |
| 6 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32512 | 0.56151 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.04732 | -0.02104 |
| 1 | best_party | 6 | paired | -0.04732 | -0.02104 |
| 1 | cost_aware | 6 | paired | -0.04732 | -0.02104 |
| 1 | diversity_selection | 6 | paired | -0.04732 | -0.02104 |
| 1 | dynamic_selection | 6 | paired | -0.09942 | -0.02823 |
| 1 | equal_weights | 6 | paired | -0.08191 | -0.02109 |
| 1 | exhaustive_selection | 6 | paired | -0.04732 | -0.02104 |
| 1 | forward_selection | 6 | paired | -0.04732 | -0.02104 |
| 1 | learned_weights | 6 | paired | -0.06926 | -0.01850 |
| 1 | stacking | 6 | paired | +0.00012 | -0.00201 |
| 1 | threshold | 6 | paired | -0.08191 | -0.02109 |
| 1 | top_k | 6 | paired | -0.04732 | -0.02104 |
| 2 | backward_elimination | 8 | paired | -0.01878 | -0.00844 |
| 2 | best_party | 8 | paired | -0.01878 | -0.00844 |
| 2 | cost_aware | 8 | paired | -0.01878 | -0.00844 |
| 2 | diversity_selection | 8 | paired | -0.01878 | -0.00844 |
| 2 | dynamic_selection | 8 | paired | -0.09177 | -0.02409 |
| 2 | equal_weights | 8 | paired | -0.07143 | -0.01589 |
| 2 | exhaustive_selection | 8 | paired | -0.01878 | -0.00844 |
| 2 | forward_selection | 8 | paired | -0.01878 | -0.00844 |
| 2 | learned_weights | 8 | paired | -0.02495 | -0.00755 |
| 2 | stacking | 8 | paired | +0.00160 | -0.00133 |
| 2 | threshold | 8 | paired | -0.01878 | -0.00844 |
| 2 | top_k | 8 | paired | -0.01878 | -0.00844 |
| 3 | – | 6 | paired | -0.06090 | -0.03313 |
| 4 | – | 8 | paired | -0.06725 | -0.03415 |
| 5 | backward_elimination | 7 | paired | -0.02117 | -0.01399 |
| 5 | best_party | 7 | paired | -0.02117 | -0.01399 |
| 5 | cost_aware | 7 | paired | -0.02117 | -0.01399 |
| 5 | diversity_selection | 7 | paired | -0.02117 | -0.01399 |
| 5 | dynamic_selection | 7 | paired | -0.09640 | -0.02936 |
| 5 | equal_weights | 7 | paired | -0.07911 | -0.02251 |
| 5 | exhaustive_selection | 7 | paired | -0.02117 | -0.01399 |
| 5 | forward_selection | 7 | paired | -0.02117 | -0.01399 |
| 5 | learned_weights | 7 | paired | -0.04416 | -0.01379 |
| 5 | stacking | 7 | paired | +0.00227 | -0.00473 |
| 5 | threshold | 7 | paired | -0.02117 | -0.01399 |
| 5 | top_k | 7 | paired | -0.02117 | -0.01399 |
| 9 | – | 7 | paired | -0.06864 | -0.03079 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04612 | -0.01328 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00133 | -0.00269 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09587 | -0.02723 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07748 | -0.01983 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06560 | -0.03269 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02909 | -0.01449 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04062 | -0.01451 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.3458 | – | backward_elimination 0.1045, best_party 0.1032, cost_aware 0.1019, diversity_selection 0.1021, dynamic_selection 0.3722, equal_weights 0.3676, exhaustive_selection 0.1021, forward_selection 0.0983, learned_weights 0.3623, stacking 0.3619, threshold 0.3559, top_k 0.0985 | – | – |
| 2 | – | – | 11.3667 | – | backward_elimination 0.1450, best_party 0.1414, cost_aware 0.1467, diversity_selection 0.1451, dynamic_selection 0.3580, equal_weights 0.4105, exhaustive_selection 0.1361, forward_selection 0.1448, learned_weights 0.3699, stacking 0.3890, threshold 0.1483, top_k 0.1468 | – | – |
| 3 | – | – | 0.0117 | 0.1838 | – | – | – |
| 4 | – | – | 0.0115 | 0.1284 | – | – | – |
| 5 | – | – | 12.3663 | – | backward_elimination 0.1365, best_party 0.1154, cost_aware 0.1233, diversity_selection 0.1190, dynamic_selection 0.3670, equal_weights 0.3589, exhaustive_selection 0.1262, forward_selection 0.1119, learned_weights 0.3692, stacking 0.3710, threshold 0.1324, top_k 0.1197 | – | – |
| 6 | – | – | 12.0253 | 0.2630 | – | – | – |
| 7 | – | – | 12.6052 | 0.2805 | – | – | – |
| 8 | – | – | 12.8532 | 0.2702 | – | – | – |
| 9 | – | – | 0.0223 | 0.1731 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
