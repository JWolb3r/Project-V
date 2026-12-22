# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23446 | 0.54249 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23863 | 0.54086 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24284 | 0.54277 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30854 | 0.56263 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38482 | 0.58627 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31769 | 0.56366 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33539 | 0.56381 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24270 | 0.54520 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23774 | 0.54348 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32631 | 0.56993 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38533 | 0.58712 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36121 | 0.57018 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24379 | 0.54598 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24269 | 0.54593 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31412 | 0.56814 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38079 | 0.58679 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.56878 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.06184 | -0.01936 |
| 3 | backward_elimination | 8 | paired | +0.02899 | -0.00073 |
| 3 | best_party | 8 | paired | +0.02899 | -0.00073 |
| 3 | cost_aware | 8 | paired | +0.02899 | -0.00073 |
| 3 | diversity_selection | 8 | paired | +0.02899 | -0.00073 |
| 3 | dynamic_selection | 8 | paired | -0.06777 | -0.02368 |
| 3 | equal_weights | 8 | paired | -0.06356 | -0.02178 |
| 3 | exhaustive_selection | 8 | paired | +0.02899 | -0.00073 |
| 3 | forward_selection | 8 | paired | +0.02899 | -0.00073 |
| 3 | learned_weights | 8 | paired | +0.00214 | -0.00191 |
| 3 | stacking | 8 | paired | +0.07842 | +0.02173 |
| 3 | threshold | 8 | paired | +0.01129 | -0.00088 |
| 3 | top_k | 8 | paired | +0.02899 | -0.00073 |
| 4 | – | 8 | paired | +0.02899 | -0.00073 |
| 6 | backward_elimination | 1 | paired | +0.06491 | +0.00833 |
| 6 | best_party | 1 | paired | +0.06491 | +0.00833 |
| 6 | cost_aware | 1 | paired | +0.06491 | +0.00833 |
| 6 | diversity_selection | 1 | paired | +0.06491 | +0.00833 |
| 6 | dynamic_selection | 1 | paired | -0.05361 | -0.01665 |
| 6 | equal_weights | 1 | paired | -0.05857 | -0.01838 |
| 6 | exhaustive_selection | 1 | paired | +0.06491 | +0.00833 |
| 6 | forward_selection | 1 | paired | +0.06491 | +0.00833 |
| 6 | learned_weights | 1 | paired | +0.03001 | +0.00808 |
| 6 | stacking | 1 | paired | +0.08902 | +0.02527 |
| 6 | threshold | 1 | paired | +0.06491 | +0.00833 |
| 6 | top_k | 1 | paired | +0.06491 | +0.00833 |
| 7 | – | 5 | paired | +0.03529 | -0.00118 |
| 9 | backward_elimination | 5 | paired | +0.03529 | -0.00118 |
| 9 | best_party | 5 | paired | +0.03529 | -0.00118 |
| 9 | cost_aware | 5 | paired | +0.03529 | -0.00118 |
| 9 | diversity_selection | 5 | paired | +0.03529 | -0.00118 |
| 9 | dynamic_selection | 5 | paired | -0.06865 | -0.02399 |
| 9 | equal_weights | 5 | paired | -0.06975 | -0.02404 |
| 9 | exhaustive_selection | 5 | paired | +0.03529 | -0.00118 |
| 9 | forward_selection | 5 | paired | +0.03529 | -0.00118 |
| 9 | learned_weights | 5 | paired | +0.00168 | -0.00183 |
| 9 | stacking | 5 | paired | +0.06835 | +0.01683 |
| 9 | threshold | 5 | paired | +0.03529 | -0.00118 |
| 9 | top_k | 5 | paired | +0.03529 | -0.00118 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01127 | +0.00145 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03716 | +0.00209 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00081 | -0.00709 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06334 | -0.02144 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06396 | -0.02140 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07860 | +0.02128 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04306 | +0.00214 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8333 | 0.3838 | – | – | – |
| 2 | – | – | 0.0195 | 0.0970 | – | – | – |
| 3 | – | – | 11.6051 | – | backward_elimination 0.1134, best_party 0.1147, cost_aware 0.1124, diversity_selection 0.1129, dynamic_selection 0.8702, equal_weights 0.7050, exhaustive_selection 0.0993, forward_selection 0.0942, learned_weights 0.6742, stacking 0.6919, threshold 0.2582, top_k 0.0929 | – | – |
| 4 | – | – | 0.0239 | 0.1390 | – | – | – |
| 5 | – | – | 6.7368 | 0.3606 | – | – | – |
| 6 | – | – | 11.5195 | – | backward_elimination 0.1321, best_party 0.1273, cost_aware 0.1352, diversity_selection 0.1295, dynamic_selection 0.7398, equal_weights 0.7253, exhaustive_selection 0.1345, forward_selection 0.1299, learned_weights 0.6828, stacking 0.6961, threshold 0.1284, top_k 0.1277 | – | – |
| 7 | – | – | 0.0891 | 0.1982 | – | – | – |
| 8 | – | – | 7.5061 | 0.3629 | – | – | – |
| 9 | – | – | 11.8809 | – | backward_elimination 0.1543, best_party 0.1513, cost_aware 0.1517, diversity_selection 0.1487, dynamic_selection 0.6705, equal_weights 0.6737, exhaustive_selection 0.1547, forward_selection 0.1560, learned_weights 0.7332, stacking 0.7591, threshold 0.1787, top_k 0.1752 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
