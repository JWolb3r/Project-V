# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46890 | 0.88289 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48019 | 0.88356 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51678 | 0.88687 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58478 | 0.89030 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56580 | 0.88942 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59921 | 0.88942 |
| 3 | bank-marketing | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56156 | 0.87394 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53156 | 0.87128 |
| 6 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 6 | bank-marketing | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 6 | bank-marketing | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 6 | bank-marketing | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 6 | bank-marketing | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47456 | 0.88311 |
| 6 | bank-marketing | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48391 | 0.88389 |
| 6 | bank-marketing | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 6 | bank-marketing | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 6 | bank-marketing | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52137 | 0.88665 |
| 6 | bank-marketing | knn | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57544 | 0.88953 |
| 6 | bank-marketing | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54089 | 0.88765 |
| 6 | bank-marketing | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59359 | 0.88986 |
| 7 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 8 | bank-marketing | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46952 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47658 | 0.88367 |
| 9 | bank-marketing | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49521 | 0.88555 |
| 9 | bank-marketing | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51377 | 0.88721 |
| 9 | bank-marketing | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60107 | 0.89196 |
| 9 | bank-marketing | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62500 | 0.88820 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01562 | +0.00453 |
| 2 | best_party | 1 | paired | -0.01562 | +0.00453 |
| 2 | cost_aware | 1 | paired | -0.01562 | +0.00453 |
| 2 | diversity_selection | 1 | paired | -0.01562 | +0.00453 |
| 2 | dynamic_selection | 1 | paired | -0.14593 | -0.00199 |
| 2 | equal_weights | 1 | paired | -0.13464 | -0.00133 |
| 2 | exhaustive_selection | 1 | paired | -0.01562 | +0.00453 |
| 2 | forward_selection | 1 | paired | -0.01562 | +0.00453 |
| 2 | learned_weights | 1 | paired | -0.09805 | +0.00199 |
| 2 | stacking | 1 | paired | -0.03005 | +0.00542 |
| 2 | threshold | 1 | paired | -0.04904 | +0.00453 |
| 2 | top_k | 1 | paired | -0.01562 | +0.00453 |
| 3 | – | 7 | paired | -0.05235 | -0.01261 |
| 5 | – | 4 | paired | -0.09483 | -0.01581 |
| 6 | backward_elimination | 7 | paired | -0.02032 | +0.00332 |
| 6 | best_party | 7 | paired | -0.02032 | +0.00332 |
| 6 | cost_aware | 7 | paired | -0.02032 | +0.00332 |
| 6 | diversity_selection | 7 | paired | -0.02032 | +0.00332 |
| 6 | dynamic_selection | 7 | paired | -0.13936 | -0.00343 |
| 6 | equal_weights | 7 | paired | -0.13000 | -0.00265 |
| 6 | exhaustive_selection | 7 | paired | -0.02032 | +0.00332 |
| 6 | forward_selection | 7 | paired | -0.02032 | +0.00332 |
| 6 | learned_weights | 7 | paired | -0.09254 | +0.00011 |
| 6 | stacking | 7 | paired | -0.03847 | +0.00299 |
| 6 | threshold | 7 | paired | -0.07302 | +0.00111 |
| 6 | top_k | 7 | paired | -0.02032 | +0.00332 |
| 8 | – | 1 | paired | -0.14531 | -0.00310 |
| 9 | backward_elimination | 4 | paired | -0.00139 | +0.00111 |
| 9 | best_party | 4 | paired | -0.00139 | +0.00111 |
| 9 | cost_aware | 4 | paired | -0.00139 | +0.00111 |
| 9 | diversity_selection | 4 | paired | -0.00139 | +0.00111 |
| 9 | dynamic_selection | 4 | paired | -0.14981 | -0.00343 |
| 9 | equal_weights | 4 | paired | -0.13118 | -0.00155 |
| 9 | exhaustive_selection | 4 | paired | -0.00139 | +0.00111 |
| 9 | forward_selection | 4 | paired | -0.00139 | +0.00111 |
| 9 | learned_weights | 4 | paired | -0.11262 | +0.00011 |
| 9 | stacking | 4 | paired | -0.02533 | +0.00487 |
| 9 | threshold | 4 | paired | -0.00139 | +0.00111 |
| 9 | top_k | 4 | paired | -0.00139 | +0.00111 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10107 | +0.00074 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09750 | -0.01051 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04115 | +0.00225 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13194 | -0.00184 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14503 | -0.00295 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | +0.00442 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01245 | +0.00299 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2046 | 1.6582 | – | – | – |
| 2 | – | – | 0.6423 | – | backward_elimination 0.9973, best_party 0.9759, cost_aware 1.0127, diversity_selection 1.0632, dynamic_selection 2.6188, equal_weights 2.7346, exhaustive_selection 0.9361, forward_selection 0.8639, learned_weights 2.6401, stacking 2.4923, threshold 1.1028, top_k 1.0459 | 6623232 | – |
| 3 | – | – | 0.0376 | 0.5470 | – | 24576 | – |
| 4 | – | – | 0.1584 | 1.6401 | – | – | – |
| 5 | – | – | 0.0339 | 0.1128 | – | 786432 | – |
| 6 | – | – | 0.5174 | – | backward_elimination 0.7986, best_party 1.0025, cost_aware 0.8849, diversity_selection 0.6978, dynamic_selection 1.8920, equal_weights 2.0390, exhaustive_selection 0.9696, forward_selection 1.0130, learned_weights 1.9748, stacking 1.9831, threshold 2.4042, top_k 1.3385 | 5701632 | – |
| 7 | – | – | 0.1458 | 1.4951 | – | – | – |
| 8 | – | – | 0.0276 | 0.2777 | – | 491520 | – |
| 9 | – | – | 0.3704 | – | backward_elimination 1.1150, best_party 1.1205, cost_aware 1.1220, diversity_selection 0.7892, dynamic_selection 2.3495, equal_weights 2.7499, exhaustive_selection 0.8203, forward_selection 0.8834, learned_weights 2.6906, stacking 2.8012, threshold 1.0575, top_k 0.9329 | 6811648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
