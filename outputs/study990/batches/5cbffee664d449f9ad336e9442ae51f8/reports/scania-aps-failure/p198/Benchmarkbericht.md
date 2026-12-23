# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81557 | 0.98625 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84458 | 0.98838 |
| 5 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84146 | 0.98787 |
| 5 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84146 | 0.98787 |
| 5 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84146 | 0.98787 |
| 5 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82150 | 0.98725 |
| 5 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84458 | 0.98838 |
| 5 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84458 | 0.98838 |
| 5 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84146 | 0.98787 |
| 5 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84508 | 0.98838 |
| 5 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85232 | 0.98869 |
| 5 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84458 | 0.98838 |
| 5 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84458 | 0.98838 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83622 | 0.98775 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81728 | 0.98713 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83622 | 0.98775 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83789 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85389 | 0.98856 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83622 | 0.98775 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83970 | 0.98762 |
| 7 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82960 | 0.98756 |
| 7 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81557 | 0.98625 |
| 7 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81557 | 0.98625 |
| 7 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81557 | 0.98625 |
| 7 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80888 | 0.98662 |
| 7 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82960 | 0.98756 |
| 7 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82960 | 0.98756 |
| 7 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81557 | 0.98625 |
| 7 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82847 | 0.98750 |
| 7 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86012 | 0.98900 |
| 7 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82960 | 0.98756 |
| 7 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82960 | 0.98756 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80573 | 0.98575 |
| 9 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82342 | 0.98675 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01725 | -0.00113 |
| 5 | backward_elimination | 3 | paired | +0.00888 | +0.00062 |
| 5 | best_party | 3 | paired | +0.00577 | +0.00012 |
| 5 | cost_aware | 3 | paired | +0.00577 | +0.00012 |
| 5 | diversity_selection | 3 | paired | +0.00577 | +0.00012 |
| 5 | dynamic_selection | 3 | paired | -0.01420 | -0.00050 |
| 5 | equal_weights | 3 | paired | +0.00888 | +0.00062 |
| 5 | exhaustive_selection | 3 | paired | +0.00888 | +0.00062 |
| 5 | forward_selection | 3 | paired | +0.00577 | +0.00012 |
| 5 | learned_weights | 3 | paired | +0.00938 | +0.00062 |
| 5 | stacking | 3 | paired | +0.01662 | +0.00094 |
| 5 | threshold | 3 | paired | +0.00888 | +0.00062 |
| 5 | top_k | 3 | paired | +0.00888 | +0.00062 |
| 6 | backward_elimination | 2 | paired | +0.00409 | +0.00075 |
| 6 | best_party | 2 | paired | +0.00757 | +0.00062 |
| 6 | cost_aware | 2 | paired | +0.00757 | +0.00062 |
| 6 | diversity_selection | 2 | paired | +0.00757 | +0.00062 |
| 6 | dynamic_selection | 2 | paired | -0.01485 | +0.00013 |
| 6 | equal_weights | 2 | paired | +0.00409 | +0.00075 |
| 6 | exhaustive_selection | 2 | paired | +0.00757 | +0.00062 |
| 6 | forward_selection | 2 | paired | +0.00757 | +0.00062 |
| 6 | learned_weights | 2 | paired | +0.00577 | +0.00087 |
| 6 | stacking | 2 | paired | +0.02176 | +0.00156 |
| 6 | threshold | 2 | paired | +0.00409 | +0.00075 |
| 6 | top_k | 2 | paired | +0.00757 | +0.00062 |
| 7 | backward_elimination | 4 | paired | -0.00322 | +0.00019 |
| 7 | best_party | 4 | paired | -0.01725 | -0.00113 |
| 7 | cost_aware | 4 | paired | -0.01725 | -0.00113 |
| 7 | diversity_selection | 4 | paired | -0.01725 | -0.00113 |
| 7 | dynamic_selection | 4 | paired | -0.02394 | -0.00075 |
| 7 | equal_weights | 4 | paired | -0.00322 | +0.00019 |
| 7 | exhaustive_selection | 4 | paired | -0.00322 | +0.00019 |
| 7 | forward_selection | 4 | paired | -0.01725 | -0.00113 |
| 7 | learned_weights | 4 | paired | -0.00436 | +0.00013 |
| 7 | stacking | 4 | paired | +0.02730 | +0.00162 |
| 7 | threshold | 4 | paired | -0.00322 | +0.00019 |
| 7 | top_k | 4 | paired | -0.00322 | +0.00019 |
| 8 | – | 2 | paired | -0.02639 | -0.00125 |
| 9 | – | 3 | paired | -0.01227 | -0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00441 | +0.00048 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00441 | +0.00048 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01766 | -0.00038 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00325 | +0.00052 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00360 | +0.00054 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02190 | +0.00138 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01864 | -0.00113 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00325 | +0.00052 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00325 | +0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2837 | 6.2784 | – | 4415488 | – |
| 2 | – | – | 1.3226 | 13.7499 | – | – | – |
| 3 | – | – | 1.9705 | 16.0333 | – | – | – |
| 4 | – | – | 1.5299 | 15.7356 | – | – | – |
| 5 | – | – | 2.9641 | – | backward_elimination 17.4325, best_party 6.4831, cost_aware 6.9017, diversity_selection 5.7639, dynamic_selection 17.8804, equal_weights 18.5171, exhaustive_selection 15.3168, forward_selection 5.9048, learned_weights 18.9160, stacking 15.3746, threshold 17.9138, top_k 14.4245 | 23457792 | – |
| 6 | – | – | 3.0053 | – | backward_elimination 15.8365, best_party 5.1243, cost_aware 5.2718, diversity_selection 5.7465, dynamic_selection 16.1145, equal_weights 14.9728, exhaustive_selection 4.9658, forward_selection 5.6938, learned_weights 17.0216, stacking 17.1092, threshold 16.6051, top_k 6.2984 | 23896064 | – |
| 7 | – | – | 2.7005 | – | backward_elimination 14.1917, best_party 6.2706, cost_aware 4.7617, diversity_selection 5.4509, dynamic_selection 14.7959, equal_weights 18.1861, exhaustive_selection 16.1018, forward_selection 6.2094, learned_weights 11.5446, stacking 16.2479, threshold 14.8441, top_k 15.9117 | 24846336 | – |
| 8 | – | – | 0.2433 | 7.1660 | – | 4251648 | – |
| 9 | – | – | 0.2604 | 4.8996 | – | 4730880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
