# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 5 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81937 | 0.98675 |
| 6 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74788 | 0.98281 |
| 7 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 7 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 7 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78582 | 0.98581 |
| 7 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 7 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 7 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 7 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84634 | 0.98856 |
| 7 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86237 | 0.98938 |
| 7 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 7 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82616 | 0.98756 |
| 8 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81910 | 0.98719 |
| 8 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84837 | 0.98831 |
| 8 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84837 | 0.98831 |
| 8 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84837 | 0.98831 |
| 8 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76646 | 0.98481 |
| 8 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81910 | 0.98719 |
| 8 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84837 | 0.98831 |
| 8 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84837 | 0.98831 |
| 8 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85268 | 0.98887 |
| 8 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86330 | 0.98925 |
| 8 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82732 | 0.98744 |
| 8 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84837 | 0.98831 |
| 9 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82083 | 0.98738 |
| 9 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83218 | 0.98713 |
| 9 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83218 | 0.98713 |
| 9 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82083 | 0.98738 |
| 9 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76805 | 0.98500 |
| 9 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82083 | 0.98738 |
| 9 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82083 | 0.98738 |
| 9 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83218 | 0.98713 |
| 9 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84072 | 0.98813 |
| 9 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87212 | 0.98944 |
| 9 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82444 | 0.98731 |
| 9 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82083 | 0.98738 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 2 | paired | -0.01286 | -0.00094 |
| 5 | – | 1 | paired | -0.01276 | -0.00025 |
| 6 | – | 3 | paired | -0.08494 | -0.00456 |
| 7 | backward_elimination | 2 | paired | -0.00953 | -0.00019 |
| 7 | best_party | 2 | paired | -0.01286 | -0.00094 |
| 7 | cost_aware | 2 | paired | -0.01286 | -0.00094 |
| 7 | diversity_selection | 2 | paired | -0.00953 | -0.00019 |
| 7 | dynamic_selection | 2 | paired | -0.04988 | -0.00194 |
| 7 | equal_weights | 2 | paired | -0.00953 | -0.00019 |
| 7 | exhaustive_selection | 2 | paired | -0.00953 | -0.00019 |
| 7 | forward_selection | 2 | paired | -0.00953 | -0.00019 |
| 7 | learned_weights | 2 | paired | +0.01065 | +0.00081 |
| 7 | stacking | 2 | paired | +0.02668 | +0.00162 |
| 7 | threshold | 2 | paired | -0.00953 | -0.00019 |
| 7 | top_k | 2 | paired | -0.00953 | -0.00019 |
| 8 | backward_elimination | 1 | paired | -0.01303 | +0.00019 |
| 8 | best_party | 1 | paired | +0.01624 | +0.00131 |
| 8 | cost_aware | 1 | paired | +0.01624 | +0.00131 |
| 8 | diversity_selection | 1 | paired | +0.01624 | +0.00131 |
| 8 | dynamic_selection | 1 | paired | -0.06567 | -0.00219 |
| 8 | equal_weights | 1 | paired | -0.01303 | +0.00019 |
| 8 | exhaustive_selection | 1 | paired | +0.01624 | +0.00131 |
| 8 | forward_selection | 1 | paired | +0.01624 | +0.00131 |
| 8 | learned_weights | 1 | paired | +0.02056 | +0.00187 |
| 8 | stacking | 1 | paired | +0.03117 | +0.00225 |
| 8 | threshold | 1 | paired | -0.00480 | +0.00044 |
| 8 | top_k | 1 | paired | +0.01624 | +0.00131 |
| 9 | backward_elimination | 3 | paired | -0.01199 | +0.00000 |
| 9 | best_party | 3 | paired | -0.00064 | -0.00025 |
| 9 | cost_aware | 3 | paired | -0.00064 | -0.00025 |
| 9 | diversity_selection | 3 | paired | -0.01199 | +0.00000 |
| 9 | dynamic_selection | 3 | paired | -0.06477 | -0.00238 |
| 9 | equal_weights | 3 | paired | -0.01199 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | -0.01199 | +0.00000 |
| 9 | forward_selection | 3 | paired | -0.00064 | -0.00025 |
| 9 | learned_weights | 3 | paired | +0.00790 | +0.00075 |
| 9 | stacking | 3 | paired | +0.03930 | +0.00206 |
| 9 | threshold | 3 | paired | -0.00838 | -0.00006 |
| 9 | top_k | 3 | paired | -0.01199 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00091 | +0.00004 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06010 | -0.00217 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03238 | +0.00198 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00202 | +0.00029 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00176 | +0.00038 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03685 | -0.00192 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00000 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00176 | +0.00038 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00757 | +0.00006 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00091 | +0.00004 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01304 | +0.00115 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00176 | +0.00038 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2392 | 13.1866 | – | – | – |
| 2 | – | – | 1.5076 | 15.2723 | – | – | – |
| 3 | – | – | 1.4473 | 11.1997 | – | – | – |
| 4 | – | – | 0.2502 | 6.2211 | – | 4853760 | – |
| 5 | – | – | 0.2729 | 6.6179 | – | 4612096 | – |
| 6 | – | – | 0.2952 | 6.9021 | – | 4173824 | – |
| 7 | – | – | 2.9010 | – | backward_elimination 13.2292, best_party 7.0281, cost_aware 6.0272, diversity_selection 19.3719, dynamic_selection 18.2789, equal_weights 17.4832, exhaustive_selection 18.3548, forward_selection 13.3650, learned_weights 12.3820, stacking 16.0386, threshold 18.5785, top_k 17.8186 | 22228992 | – |
| 8 | – | – | 2.9307 | – | backward_elimination 15.9733, best_party 6.6325, cost_aware 5.9644, diversity_selection 6.0165, dynamic_selection 17.4369, equal_weights 19.1484, exhaustive_selection 5.8223, forward_selection 5.5949, learned_weights 16.7672, stacking 19.7419, threshold 10.8517, top_k 6.2713 | 24231936 | – |
| 9 | – | – | 2.9841 | – | backward_elimination 19.1644, best_party 6.5671, cost_aware 6.0155, diversity_selection 15.1138, dynamic_selection 18.2024, equal_weights 17.7071, exhaustive_selection 20.7128, forward_selection 4.9765, learned_weights 19.5624, stacking 19.2284, threshold 11.3902, top_k 15.9366 | 23404544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
