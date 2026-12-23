# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53075 | 0.87371 |
| 3 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49586 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51555 | 0.88499 |
| 3 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58026 | 0.88831 |
| 3 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60306 | 0.88765 |
| 3 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63148 | 0.88510 |
| 4 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 4 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 4 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 4 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 4 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47161 | 0.88256 |
| 4 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50285 | 0.88400 |
| 4 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 4 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 4 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50285 | 0.88400 |
| 4 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49927 | 0.88510 |
| 4 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50285 | 0.88400 |
| 4 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52267 | 0.87073 |
| 7 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55794 | 0.78005 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50313 | 0.88599 |
| 9 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52013 | 0.88599 |
| 9 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56911 | 0.88886 |
| 9 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59176 | 0.88975 |
| 9 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |
| 9 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63154 | 0.89152 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.09565 | -0.01338 |
| 3 | backward_elimination | 5 | paired | +0.00509 | -0.00199 |
| 3 | best_party | 5 | paired | +0.00509 | -0.00199 |
| 3 | cost_aware | 5 | paired | +0.00509 | -0.00199 |
| 3 | diversity_selection | 5 | paired | +0.00509 | -0.00199 |
| 3 | dynamic_selection | 5 | paired | -0.13054 | -0.00199 |
| 3 | equal_weights | 5 | paired | -0.11084 | -0.00210 |
| 3 | exhaustive_selection | 5 | paired | +0.00509 | -0.00199 |
| 3 | forward_selection | 5 | paired | +0.00509 | -0.00199 |
| 3 | learned_weights | 5 | paired | -0.04613 | +0.00122 |
| 3 | stacking | 5 | paired | -0.02334 | +0.00055 |
| 3 | threshold | 5 | paired | +0.00509 | -0.00199 |
| 3 | top_k | 5 | paired | +0.00509 | -0.00199 |
| 4 | backward_elimination | 8 | paired | -0.05597 | -0.10649 |
| 4 | best_party | 8 | paired | -0.05597 | -0.10649 |
| 4 | cost_aware | 8 | paired | -0.05597 | -0.10649 |
| 4 | diversity_selection | 8 | paired | -0.05597 | -0.10649 |
| 4 | dynamic_selection | 8 | paired | -0.14230 | -0.00398 |
| 4 | equal_weights | 8 | paired | -0.11106 | -0.00254 |
| 4 | exhaustive_selection | 8 | paired | -0.05597 | -0.10649 |
| 4 | forward_selection | 8 | paired | -0.05597 | -0.10649 |
| 4 | learned_weights | 8 | paired | -0.11106 | -0.00254 |
| 4 | stacking | 8 | paired | -0.11464 | -0.00144 |
| 4 | threshold | 8 | paired | -0.11106 | -0.00254 |
| 4 | top_k | 8 | paired | -0.05597 | -0.10649 |
| 6 | – | 1 | paired | -0.09216 | -0.01415 |
| 7 | – | 8 | paired | -0.05597 | -0.10649 |
| 9 | backward_elimination | 1 | paired | +0.01671 | +0.00663 |
| 9 | best_party | 1 | paired | +0.01671 | +0.00663 |
| 9 | cost_aware | 1 | paired | +0.01671 | +0.00663 |
| 9 | diversity_selection | 1 | paired | +0.01671 | +0.00663 |
| 9 | dynamic_selection | 1 | paired | -0.11171 | +0.00111 |
| 9 | equal_weights | 1 | paired | -0.09470 | +0.00111 |
| 9 | exhaustive_selection | 1 | paired | +0.01671 | +0.00663 |
| 9 | forward_selection | 1 | paired | +0.01671 | +0.00663 |
| 9 | learned_weights | 1 | paired | -0.04572 | +0.00398 |
| 9 | stacking | 1 | paired | -0.02307 | +0.00487 |
| 9 | threshold | 1 | paired | +0.01671 | +0.00663 |
| 9 | top_k | 1 | paired | +0.01671 | +0.00663 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06764 | +0.00088 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12818 | -0.00162 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08126 | -0.04468 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02975 | +0.00070 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10553 | -0.00118 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05368 | +0.00133 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01139 | -0.03395 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1404 | 1.3492 | – | – | – |
| 2 | – | – | 0.0260 | 0.1014 | – | 438272 | – |
| 3 | – | – | 0.2255 | – | backward_elimination 0.9954, best_party 1.0543, cost_aware 0.9948, diversity_selection 0.6938, dynamic_selection 1.3271, equal_weights 1.3161, exhaustive_selection 0.6460, forward_selection 0.6876, learned_weights 1.3022, stacking 1.8830, threshold 0.9991, top_k 0.9587 | 5505024 | – |
| 4 | – | – | 0.2405 | – | backward_elimination 0.6499, best_party 0.6391, cost_aware 0.6661, diversity_selection 0.6461, dynamic_selection 1.3094, equal_weights 1.3224, exhaustive_selection 0.6545, forward_selection 0.6499, learned_weights 1.3345, stacking 1.3751, threshold 1.3603, top_k 0.6722 | 5943296 | – |
| 5 | – | – | 0.1502 | 1.3093 | – | – | – |
| 6 | – | – | 0.0230 | 0.1057 | – | 405504 | – |
| 7 | – | – | 0.0233 | 0.9454 | – | 57344 | – |
| 8 | – | – | 0.1328 | 1.3138 | – | – | – |
| 9 | – | – | 0.2377 | – | backward_elimination 0.6955, best_party 0.6962, cost_aware 0.6833, diversity_selection 0.6709, dynamic_selection 1.4341, equal_weights 1.9930, exhaustive_selection 1.0226, forward_selection 1.2081, learned_weights 2.0875, stacking 2.7809, threshold 1.0329, top_k 0.8483 | 6152192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
