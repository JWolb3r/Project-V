# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86418 | 0.87338 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85564 | 0.86427 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88170 | 0.89164 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85564 | 0.86427 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87365 | 0.88282 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87904 | 0.88839 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85564 | 0.86427 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 3 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86042 | 0.86971 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86042 | 0.86971 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88906 | 0.89851 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87810 | 0.88717 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88116 | 0.89035 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86746 | 0.87621 |
| 5 | unsw-nb15-binary | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86042 | 0.86971 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86418 | 0.87338 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86418 | 0.87338 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88322 | 0.89264 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86906 | 0.87805 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87861 | 0.88795 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.87627 |
| 7 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 8 | unsw-nb15-binary | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87193 | 0.88113 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00092 | -0.00083 |
| 2 | backward_elimination | 7 | paired | +0.00627 | +0.00635 |
| 2 | best_party | 7 | paired | +0.00627 | +0.00635 |
| 2 | cost_aware | 7 | paired | +0.00627 | +0.00635 |
| 2 | diversity_selection | 7 | paired | -0.01002 | -0.01051 |
| 2 | dynamic_selection | 7 | paired | +0.01604 | +0.01686 |
| 2 | equal_weights | 7 | paired | -0.01002 | -0.01051 |
| 2 | exhaustive_selection | 7 | paired | +0.00627 | +0.00635 |
| 2 | forward_selection | 7 | paired | +0.00627 | +0.00635 |
| 2 | learned_weights | 7 | paired | +0.00799 | +0.00804 |
| 2 | stacking | 7 | paired | +0.01338 | +0.01362 |
| 2 | threshold | 7 | paired | -0.01002 | -0.01051 |
| 2 | top_k | 7 | paired | +0.00627 | +0.00635 |
| 4 | backward_elimination | 9 | paired | +0.00157 | +0.00122 |
| 4 | best_party | 9 | paired | -0.00547 | -0.00528 |
| 4 | cost_aware | 9 | paired | -0.00547 | -0.00528 |
| 4 | diversity_selection | 9 | paired | +0.00157 | +0.00122 |
| 4 | dynamic_selection | 9 | paired | +0.02317 | +0.02353 |
| 4 | equal_weights | 9 | paired | +0.00157 | +0.00122 |
| 4 | exhaustive_selection | 9 | paired | +0.00157 | +0.00122 |
| 4 | forward_selection | 9 | paired | +0.00157 | +0.00122 |
| 4 | learned_weights | 9 | paired | +0.01221 | +0.01219 |
| 4 | stacking | 9 | paired | +0.01527 | +0.01536 |
| 4 | threshold | 9 | paired | +0.00157 | +0.00122 |
| 4 | top_k | 9 | paired | +0.00157 | +0.00122 |
| 5 | – | 9 | paired | -0.00547 | -0.00528 |
| 6 | backward_elimination | 3 | paired | +0.00264 | +0.00206 |
| 6 | best_party | 3 | paired | -0.00092 | -0.00083 |
| 6 | cost_aware | 3 | paired | -0.00092 | -0.00083 |
| 6 | diversity_selection | 3 | paired | +0.00264 | +0.00206 |
| 6 | dynamic_selection | 3 | paired | +0.01812 | +0.01843 |
| 6 | equal_weights | 3 | paired | +0.00264 | +0.00206 |
| 6 | exhaustive_selection | 3 | paired | +0.00264 | +0.00206 |
| 6 | forward_selection | 3 | paired | +0.00264 | +0.00206 |
| 6 | learned_weights | 3 | paired | +0.00396 | +0.00384 |
| 6 | stacking | 3 | paired | +0.01351 | +0.01374 |
| 6 | threshold | 3 | paired | +0.00264 | +0.00206 |
| 6 | top_k | 3 | paired | +0.00264 | +0.00206 |
| 8 | – | 7 | paired | +0.00627 | +0.00635 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00194 | -0.00241 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00805 | +0.00802 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00004 | +0.00008 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00194 | -0.00241 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00349 | +0.00321 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00004 | +0.00008 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00349 | +0.00321 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00349 | +0.00321 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00349 | +0.00321 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01911 | +0.01961 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00194 | -0.00241 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01405 | +0.01424 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00004 | +0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3030 | 186.6746 | – | 4612096 | – |
| 2 | – | – | 1.1817 | – | backward_elimination 189.1791, best_party 187.9474, cost_aware 184.3409, diversity_selection 242.2988, dynamic_selection 249.2142, equal_weights 243.3287, exhaustive_selection 184.3345, forward_selection 183.2316, learned_weights 247.2222, stacking 242.5762, threshold 248.9814, top_k 185.8216 | 27013120 | – |
| 3 | – | – | 0.5856 | 208.4093 | – | – | – |
| 4 | – | – | 1.1443 | – | backward_elimination 245.5640, best_party 56.1560, cost_aware 50.8614, diversity_selection 243.6192, dynamic_selection 268.7052, equal_weights 252.4016, exhaustive_selection 246.8133, forward_selection 238.1575, learned_weights 238.7374, stacking 241.5160, threshold 246.4041, top_k 250.5356 | 23547904 | – |
| 5 | – | – | 0.1136 | 59.5771 | – | 4304896 | – |
| 6 | – | – | 1.1357 | – | backward_elimination 250.4422, best_party 186.9676, cost_aware 169.8564, diversity_selection 231.7057, dynamic_selection 246.9987, equal_weights 268.7463, exhaustive_selection 245.1813, forward_selection 235.0839, learned_weights 239.9889, stacking 242.3388, threshold 240.0556, top_k 226.9791 | 24764416 | – |
| 7 | – | – | 0.7216 | 200.0636 | – | – | – |
| 8 | – | – | 0.3011 | 180.9667 | – | 3309568 | – |
| 9 | – | – | 0.7241 | 196.7173 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
