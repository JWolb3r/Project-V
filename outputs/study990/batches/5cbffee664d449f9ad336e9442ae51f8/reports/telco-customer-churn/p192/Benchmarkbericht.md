# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69394 | 0.77928 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66861 | 0.75515 |
| 5 | telco-customer-churn | knn | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70292 | 0.79702 |
| 5 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64327 | 0.77928 |
| 5 | telco-customer-churn | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70292 | 0.79702 |
| 5 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 5 | telco-customer-churn | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70430 | 0.79702 |
| 5 | telco-customer-churn | knn | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67857 | 0.78637 |
| 5 | telco-customer-churn | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70292 | 0.79702 |
| 5 | telco-customer-churn | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 7 | telco-customer-churn | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66861 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66861 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 7 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65442 | 0.78708 |
| 7 | telco-customer-churn | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 7 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 7 | telco-customer-churn | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 7 | telco-customer-churn | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71438 | 0.80057 |
| 7 | telco-customer-churn | knn | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70429 | 0.79986 |
| 7 | telco-customer-churn | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 7 | telco-customer-churn | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70289 | 0.79915 |
| 8 | telco-customer-churn | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71061 | 0.78850 |
| 9 | telco-customer-churn | knn | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70082 | 0.79063 |
| 9 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70867 | 0.78708 |
| 9 | telco-customer-churn | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70867 | 0.78708 |
| 9 | telco-customer-churn | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70867 | 0.78708 |
| 9 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66438 | 0.78566 |
| 9 | telco-customer-churn | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70082 | 0.79063 |
| 9 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70867 | 0.78708 |
| 9 | telco-customer-churn | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70867 | 0.78708 |
| 9 | telco-customer-churn | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71293 | 0.79844 |
| 9 | telco-customer-churn | knn | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70016 | 0.79418 |
| 9 | telco-customer-churn | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70082 | 0.79063 |
| 9 | telco-customer-churn | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70867 | 0.78708 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.01450 | +0.00071 |
| 4 | – | 3 | paired | -0.03334 | -0.02058 |
| 5 | backward_elimination | 1 | paired | +0.00713 | +0.03265 |
| 5 | best_party | 1 | paired | +0.01482 | +0.02413 |
| 5 | cost_aware | 1 | paired | +0.01482 | +0.02413 |
| 5 | diversity_selection | 1 | paired | +0.01482 | +0.02413 |
| 5 | dynamic_selection | 1 | paired | -0.05252 | +0.01490 |
| 5 | equal_weights | 1 | paired | +0.00713 | +0.03265 |
| 5 | exhaustive_selection | 1 | paired | +0.01482 | +0.02413 |
| 5 | forward_selection | 1 | paired | +0.01482 | +0.02413 |
| 5 | learned_weights | 1 | paired | +0.00850 | +0.03265 |
| 5 | stacking | 1 | paired | -0.01723 | +0.02200 |
| 5 | threshold | 1 | paired | +0.00713 | +0.03265 |
| 5 | top_k | 1 | paired | +0.01482 | +0.02413 |
| 7 | backward_elimination | 3 | paired | +0.00093 | +0.02342 |
| 7 | best_party | 3 | paired | -0.03334 | -0.02058 |
| 7 | cost_aware | 3 | paired | -0.03334 | -0.02058 |
| 7 | diversity_selection | 3 | paired | +0.00093 | +0.02342 |
| 7 | dynamic_selection | 3 | paired | -0.04754 | +0.01136 |
| 7 | equal_weights | 3 | paired | +0.00093 | +0.02342 |
| 7 | exhaustive_selection | 3 | paired | +0.00093 | +0.02342 |
| 7 | forward_selection | 3 | paired | +0.00093 | +0.02342 |
| 7 | learned_weights | 3 | paired | +0.01242 | +0.02484 |
| 7 | stacking | 3 | paired | +0.00234 | +0.02413 |
| 7 | threshold | 3 | paired | +0.00093 | +0.02342 |
| 7 | top_k | 3 | paired | +0.00093 | +0.02342 |
| 8 | – | 1 | paired | +0.01482 | +0.02413 |
| 9 | backward_elimination | 6 | paired | -0.00763 | +0.01207 |
| 9 | best_party | 6 | paired | +0.00022 | +0.00852 |
| 9 | cost_aware | 6 | paired | +0.00022 | +0.00852 |
| 9 | diversity_selection | 6 | paired | +0.00022 | +0.00852 |
| 9 | dynamic_selection | 6 | paired | -0.04406 | +0.00710 |
| 9 | equal_weights | 6 | paired | -0.00763 | +0.01207 |
| 9 | exhaustive_selection | 6 | paired | +0.00022 | +0.00852 |
| 9 | forward_selection | 6 | paired | +0.00022 | +0.00852 |
| 9 | learned_weights | 6 | paired | +0.00448 | +0.01987 |
| 9 | stacking | 6 | paired | -0.00828 | +0.01561 |
| 9 | threshold | 6 | paired | -0.00763 | +0.01207 |
| 9 | top_k | 6 | paired | +0.00022 | +0.00852 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00533 | +0.01869 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00610 | +0.00402 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00014 | +0.02271 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00014 | +0.02271 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00610 | +0.00402 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04804 | +0.01112 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00847 | +0.02579 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00772 | +0.02058 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01101 | +0.00142 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00533 | +0.01869 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00533 | +0.01869 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00014 | +0.02271 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00533 | +0.01869 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1402 | 0.1172 | – | – | – |
| 2 | – | – | 0.0170 | 0.0529 | – | 24576 | – |
| 3 | – | – | 0.0962 | 0.0590 | – | – | – |
| 4 | – | – | 0.0176 | 0.0545 | – | 106496 | – |
| 5 | – | – | 0.1628 | – | backward_elimination 0.3149, best_party 0.0424, cost_aware 0.0520, diversity_selection 0.0386, dynamic_selection 0.0918, equal_weights 0.0857, exhaustive_selection 0.0292, forward_selection 0.0326, learned_weights 0.1120, stacking 0.1093, threshold 0.1013, top_k 0.0355 | 6909952 | – |
| 6 | – | – | 0.1183 | 0.0889 | – | – | – |
| 7 | – | – | 0.1391 | – | backward_elimination 0.1317, best_party 0.0585, cost_aware 0.0407, diversity_selection 0.1268, dynamic_selection 0.1230, equal_weights 0.1084, exhaustive_selection 0.1012, forward_selection 0.1453, learned_weights 0.1060, stacking 0.1584, threshold 0.1462, top_k 0.1533 | 4751360 | – |
| 8 | – | – | 0.0261 | 0.0395 | – | 200704 | – |
| 9 | – | – | 0.1737 | – | backward_elimination 0.1072, best_party 0.0284, cost_aware 0.0261, diversity_selection 0.0347, dynamic_selection 0.0918, equal_weights 0.1448, exhaustive_selection 0.0420, forward_selection 0.0361, learned_weights 0.1348, stacking 0.0974, threshold 0.0930, top_k 0.0374 | 6377472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
