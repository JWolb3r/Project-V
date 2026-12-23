# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 3 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49177 | 0.88378 |
| 5 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52788 | 0.88610 |
| 5 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58417 | 0.88864 |
| 5 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58192 | 0.88875 |
| 5 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 5 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63219 | 0.88953 |
| 6 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 7 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 7 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 7 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 7 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 7 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50006 | 0.88499 |
| 7 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53338 | 0.88743 |
| 7 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 7 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 7 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.56069 | 0.88820 |
| 7 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53443 | 0.88687 |
| 7 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53338 | 0.88743 |
| 7 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58864 | 0.88334 |
| 8 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50703 | 0.88555 |
| 8 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55974 | 0.88931 |
| 8 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60881 | 0.89030 |
| 8 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58852 | 0.88942 |
| 8 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 8 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |
| 9 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64969 | 0.88643 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.02527 | -0.00321 |
| 3 | – | 1 | paired | +0.01736 | +0.00464 |
| 5 | backward_elimination | 1 | paired | +0.01736 | +0.00464 |
| 5 | best_party | 1 | paired | +0.01736 | +0.00464 |
| 5 | cost_aware | 1 | paired | +0.01736 | +0.00464 |
| 5 | diversity_selection | 1 | paired | +0.01736 | +0.00464 |
| 5 | dynamic_selection | 1 | paired | -0.12306 | -0.00111 |
| 5 | equal_weights | 1 | paired | -0.08695 | +0.00122 |
| 5 | exhaustive_selection | 1 | paired | +0.01736 | +0.00464 |
| 5 | forward_selection | 1 | paired | +0.01736 | +0.00464 |
| 5 | learned_weights | 1 | paired | -0.03066 | +0.00376 |
| 5 | stacking | 1 | paired | -0.03291 | +0.00387 |
| 5 | threshold | 1 | paired | +0.01736 | +0.00464 |
| 5 | top_k | 1 | paired | +0.01736 | +0.00464 |
| 7 | backward_elimination | 6 | paired | -0.02527 | -0.00321 |
| 7 | best_party | 6 | paired | -0.02527 | -0.00321 |
| 7 | cost_aware | 6 | paired | -0.02527 | -0.00321 |
| 7 | diversity_selection | 6 | paired | -0.02527 | -0.00321 |
| 7 | dynamic_selection | 6 | paired | -0.11385 | -0.00155 |
| 7 | equal_weights | 6 | paired | -0.08053 | +0.00088 |
| 7 | exhaustive_selection | 6 | paired | -0.02527 | -0.00321 |
| 7 | forward_selection | 6 | paired | -0.02527 | -0.00321 |
| 7 | learned_weights | 6 | paired | -0.05322 | +0.00166 |
| 7 | stacking | 6 | paired | -0.07948 | +0.00033 |
| 7 | threshold | 6 | paired | -0.08053 | +0.00088 |
| 7 | top_k | 6 | paired | -0.02527 | -0.00321 |
| 8 | backward_elimination | 4 | paired | +0.02330 | -0.00066 |
| 8 | best_party | 4 | paired | +0.02330 | -0.00066 |
| 8 | cost_aware | 4 | paired | +0.02330 | -0.00066 |
| 8 | diversity_selection | 4 | paired | +0.02330 | -0.00066 |
| 8 | dynamic_selection | 4 | paired | -0.11936 | -0.00155 |
| 8 | equal_weights | 4 | paired | -0.06665 | +0.00221 |
| 8 | exhaustive_selection | 4 | paired | +0.02330 | -0.00066 |
| 8 | forward_selection | 4 | paired | +0.02330 | -0.00066 |
| 8 | learned_weights | 4 | paired | -0.01759 | +0.00321 |
| 8 | stacking | 4 | paired | -0.03788 | +0.00232 |
| 8 | threshold | 4 | paired | +0.02330 | -0.00066 |
| 8 | top_k | 4 | paired | +0.02330 | -0.00066 |
| 9 | – | 4 | paired | +0.02330 | -0.00066 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07804 | +0.00144 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05009 | +0.00217 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11876 | -0.00140 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03382 | +0.00288 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00513 | +0.00026 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01329 | +0.00162 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1642 | 1.2509 | – | – | – |
| 2 | – | – | 0.0325 | 0.1955 | – | 28672 | – |
| 3 | – | – | 0.0336 | 1.1904 | – | 995328 | – |
| 4 | – | – | 0.1545 | 1.2874 | – | – | – |
| 5 | – | – | 0.2166 | – | backward_elimination 1.2024, best_party 0.8069, cost_aware 0.8227, diversity_selection 0.8472, dynamic_selection 0.9045, equal_weights 0.8941, exhaustive_selection 0.7733, forward_selection 0.7939, learned_weights 0.9024, stacking 0.8832, threshold 1.0270, top_k 0.9614 | 6422528 | – |
| 6 | – | – | 0.1436 | 1.2905 | – | – | – |
| 7 | – | – | 0.2186 | – | backward_elimination 0.1400, best_party 0.1332, cost_aware 0.1299, diversity_selection 0.1426, dynamic_selection 1.0291, equal_weights 0.9149, exhaustive_selection 0.1413, forward_selection 0.1774, learned_weights 1.3191, stacking 1.3203, threshold 1.3434, top_k 0.1826 | 5652480 | – |
| 8 | – | – | 0.1554 | – | backward_elimination 0.9855, best_party 0.9876, cost_aware 0.9934, diversity_selection 0.9889, dynamic_selection 2.0057, equal_weights 2.0258, exhaustive_selection 0.9992, forward_selection 1.0059, learned_weights 1.6221, stacking 1.2932, threshold 0.6459, top_k 0.8243 | 6029312 | – |
| 9 | – | – | 0.0268 | 1.0074 | – | 12288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
