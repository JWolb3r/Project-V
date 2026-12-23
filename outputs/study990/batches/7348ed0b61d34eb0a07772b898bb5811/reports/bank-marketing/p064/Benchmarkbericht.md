# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48946 | 0.88444 |
| 3 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52104 | 0.88732 |
| 3 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62687 | 0.89495 |
| 3 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64176 | 0.89473 |
| 3 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 3 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63026 | 0.89417 |
| 4 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49321 | 0.88499 |
| 4 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53499 | 0.88853 |
| 4 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53499 | 0.88853 |
| 4 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61975 | 0.89052 |
| 4 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 4 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |
| 5 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 6 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 7 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49429 | 0.88544 |
| 7 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51380 | 0.88599 |
| 7 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59484 | 0.89196 |
| 7 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61749 | 0.89030 |
| 7 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 7 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 8 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61405 | 0.89373 |
| 9 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.89229 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00909 | -0.00066 |
| 3 | backward_elimination | 1 | paired | +0.00909 | -0.00066 |
| 3 | best_party | 1 | paired | +0.00909 | -0.00066 |
| 3 | cost_aware | 1 | paired | +0.00909 | -0.00066 |
| 3 | diversity_selection | 1 | paired | +0.00909 | -0.00066 |
| 3 | dynamic_selection | 1 | paired | -0.13171 | -0.01039 |
| 3 | equal_weights | 1 | paired | -0.10013 | -0.00752 |
| 3 | exhaustive_selection | 1 | paired | +0.00909 | -0.00066 |
| 3 | forward_selection | 1 | paired | +0.00909 | -0.00066 |
| 3 | learned_weights | 1 | paired | +0.00570 | +0.00011 |
| 3 | stacking | 1 | paired | +0.02059 | -0.00011 |
| 3 | threshold | 1 | paired | +0.00909 | -0.00066 |
| 3 | top_k | 1 | paired | +0.00909 | -0.00066 |
| 4 | backward_elimination | 5 | paired | -0.00746 | +0.00022 |
| 4 | best_party | 5 | paired | -0.00746 | +0.00022 |
| 4 | cost_aware | 5 | paired | -0.00746 | +0.00022 |
| 4 | diversity_selection | 5 | paired | -0.00746 | +0.00022 |
| 4 | dynamic_selection | 5 | paired | -0.11347 | -0.00708 |
| 4 | equal_weights | 5 | paired | -0.07169 | -0.00354 |
| 4 | exhaustive_selection | 5 | paired | -0.00746 | +0.00022 |
| 4 | forward_selection | 5 | paired | -0.00746 | +0.00022 |
| 4 | learned_weights | 5 | paired | -0.07169 | -0.00354 |
| 4 | stacking | 5 | paired | +0.01307 | -0.00155 |
| 4 | threshold | 5 | paired | -0.00746 | +0.00022 |
| 4 | top_k | 5 | paired | -0.00746 | +0.00022 |
| 7 | backward_elimination | 6 | paired | +0.01101 | +0.00243 |
| 7 | best_party | 6 | paired | +0.01101 | +0.00243 |
| 7 | cost_aware | 6 | paired | +0.01101 | +0.00243 |
| 7 | diversity_selection | 6 | paired | +0.01101 | +0.00243 |
| 7 | dynamic_selection | 6 | paired | -0.10875 | -0.00586 |
| 7 | equal_weights | 6 | paired | -0.08924 | -0.00531 |
| 7 | exhaustive_selection | 6 | paired | +0.01101 | +0.00243 |
| 7 | forward_selection | 6 | paired | +0.01101 | +0.00243 |
| 7 | learned_weights | 6 | paired | -0.00820 | +0.00066 |
| 7 | stacking | 6 | paired | +0.01445 | -0.00100 |
| 7 | threshold | 6 | paired | +0.01101 | +0.00243 |
| 7 | top_k | 6 | paired | +0.01101 | +0.00243 |
| 8 | – | 6 | paired | +0.01101 | +0.00243 |
| 9 | – | 5 | paired | -0.00746 | +0.00022 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01603 | -0.00088 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11798 | -0.00778 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08702 | -0.00546 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02473 | -0.00092 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00066 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3743 | 0.1818 | – | – | – |
| 2 | – | – | 0.0992 | 0.1412 | – | 499712 | – |
| 3 | – | – | 3.4548 | – | backward_elimination 0.1425, best_party 0.1384, cost_aware 0.1226, diversity_selection 0.1287, dynamic_selection 0.2619, equal_weights 0.2592, exhaustive_selection 0.1266, forward_selection 0.1190, learned_weights 0.2525, stacking 0.2508, threshold 0.1231, top_k 0.1314 | 6135808 | – |
| 4 | – | – | 3.9978 | – | backward_elimination 0.1219, best_party 0.1102, cost_aware 0.1191, diversity_selection 0.1096, dynamic_selection 0.2654, equal_weights 0.2497, exhaustive_selection 0.1148, forward_selection 0.1143, learned_weights 0.2729, stacking 0.2992, threshold 0.1505, top_k 0.1154 | 5619712 | – |
| 5 | – | – | 2.5406 | 0.2035 | – | – | – |
| 6 | – | – | 2.2691 | 0.1642 | – | – | – |
| 7 | – | – | 3.6253 | – | backward_elimination 0.1212, best_party 0.1232, cost_aware 0.1256, diversity_selection 0.1356, dynamic_selection 0.2747, equal_weights 0.2791, exhaustive_selection 0.1177, forward_selection 0.1671, learned_weights 0.2466, stacking 0.2422, threshold 0.1182, top_k 0.1359 | 6815744 | – |
| 8 | – | – | 0.0898 | 0.1357 | – | 1662976 | – |
| 9 | – | – | 0.1146 | 0.1271 | – | 151552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
