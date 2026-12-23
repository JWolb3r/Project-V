# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77439 | 0.98438 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 6 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 6 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 6 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 6 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 6 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.78627 | 0.98569 |
| 6 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80063 | 0.98631 |
| 6 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 6 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 6 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84365 | 0.98844 |
| 6 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84985 | 0.98862 |
| 6 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80063 | 0.98631 |
| 6 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84399 | 0.98831 |
| 7 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77314 | 0.98500 |
| 7 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79500 | 0.98600 |
| 7 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 7 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.82789 | 0.98744 |
| 7 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84858 | 0.98844 |
| 7 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79500 | 0.98600 |
| 7 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84046 | 0.98787 |
| 8 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76654 | 0.98400 |
| 9 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77253 | 0.98513 |
| 9 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.78682 | 0.98575 |
| 9 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |
| 9 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83420 | 0.98794 |
| 9 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84375 | 0.98813 |
| 9 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.78682 | 0.98575 |
| 9 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84464 | 0.98806 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.05774 | -0.00262 |
| 5 | – | 4 | paired | +0.01182 | +0.00069 |
| 6 | backward_elimination | 3 | paired | +0.00830 | +0.00056 |
| 6 | best_party | 3 | paired | +0.00830 | +0.00056 |
| 6 | cost_aware | 3 | paired | +0.00830 | +0.00056 |
| 6 | diversity_selection | 3 | paired | +0.00830 | +0.00056 |
| 6 | dynamic_selection | 3 | paired | -0.04943 | -0.00206 |
| 6 | equal_weights | 3 | paired | -0.03506 | -0.00144 |
| 6 | exhaustive_selection | 3 | paired | +0.00830 | +0.00056 |
| 6 | forward_selection | 3 | paired | +0.00830 | +0.00056 |
| 6 | learned_weights | 3 | paired | +0.00796 | +0.00069 |
| 6 | stacking | 3 | paired | +0.01416 | +0.00087 |
| 6 | threshold | 3 | paired | -0.03506 | -0.00144 |
| 6 | top_k | 3 | paired | +0.00830 | +0.00056 |
| 7 | backward_elimination | 2 | paired | +0.00833 | +0.00087 |
| 7 | best_party | 2 | paired | +0.00833 | +0.00087 |
| 7 | cost_aware | 2 | paired | +0.00833 | +0.00087 |
| 7 | diversity_selection | 2 | paired | +0.00833 | +0.00087 |
| 7 | dynamic_selection | 2 | paired | -0.05899 | -0.00200 |
| 7 | equal_weights | 2 | paired | -0.03713 | -0.00100 |
| 7 | exhaustive_selection | 2 | paired | +0.00833 | +0.00087 |
| 7 | forward_selection | 2 | paired | +0.00833 | +0.00087 |
| 7 | learned_weights | 2 | paired | -0.00424 | +0.00044 |
| 7 | stacking | 2 | paired | +0.01645 | +0.00144 |
| 7 | threshold | 2 | paired | -0.03713 | -0.00100 |
| 7 | top_k | 2 | paired | +0.00833 | +0.00087 |
| 8 | – | 3 | paired | -0.06916 | -0.00375 |
| 9 | backward_elimination | 4 | paired | +0.01182 | +0.00069 |
| 9 | best_party | 4 | paired | +0.01182 | +0.00069 |
| 9 | cost_aware | 4 | paired | +0.01182 | +0.00069 |
| 9 | diversity_selection | 4 | paired | +0.01182 | +0.00069 |
| 9 | dynamic_selection | 4 | paired | -0.06029 | -0.00225 |
| 9 | equal_weights | 4 | paired | -0.04600 | -0.00162 |
| 9 | exhaustive_selection | 4 | paired | +0.01182 | +0.00069 |
| 9 | forward_selection | 4 | paired | +0.01182 | +0.00069 |
| 9 | learned_weights | 4 | paired | +0.00137 | +0.00056 |
| 9 | stacking | 4 | paired | +0.01093 | +0.00075 |
| 9 | threshold | 4 | paired | -0.04600 | -0.00162 |
| 9 | top_k | 4 | paired | +0.01182 | +0.00069 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03836 | -0.00190 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03940 | -0.00135 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00170 | +0.00056 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05623 | -0.00210 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03940 | -0.00135 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01384 | +0.00102 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00948 | +0.00071 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2853 | 6.5162 | – | 4526080 | – |
| 2 | – | – | 0.7945 | 8.6246 | – | – | – |
| 3 | – | – | 1.0649 | 11.1900 | – | – | – |
| 4 | – | – | 1.1733 | 12.5002 | – | – | – |
| 5 | – | – | 0.4168 | 6.7085 | – | 4845568 | – |
| 6 | – | – | 2.4360 | – | backward_elimination 6.3449, best_party 8.7762, cost_aware 8.8098, diversity_selection 6.2890, dynamic_selection 16.1882, equal_weights 16.5037, exhaustive_selection 8.9675, forward_selection 8.9145, learned_weights 15.7216, stacking 12.0330, threshold 16.4208, top_k 5.5060 | 22700032 | – |
| 7 | – | – | 1.8380 | – | backward_elimination 5.3501, best_party 6.2529, cost_aware 7.1543, diversity_selection 5.9742, dynamic_selection 15.2137, equal_weights 14.6910, exhaustive_selection 8.9606, forward_selection 6.8341, learned_weights 14.9977, stacking 15.2938, threshold 14.6124, top_k 8.1107 | 22278144 | – |
| 8 | – | – | 0.4185 | 8.4555 | – | 4612096 | – |
| 9 | – | – | 2.6208 | – | backward_elimination 7.8173, best_party 8.5942, cost_aware 7.2025, diversity_selection 7.2003, dynamic_selection 13.4452, equal_weights 13.4088, exhaustive_selection 8.0381, forward_selection 8.8830, learned_weights 14.8045, stacking 12.2091, threshold 13.9850, top_k 8.7550 | 23638016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
