# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63321 | 0.77857 |
| 2 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66474 | 0.77857 |
| 2 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68185 | 0.77786 |
| 2 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66558 | 0.77857 |
| 2 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66474 | 0.77857 |
| 2 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67888 | 0.76437 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65954 | 0.75018 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 6 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 6 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 6 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 6 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61858 | 0.77076 |
| 6 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67334 | 0.78424 |
| 6 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 6 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 6 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68339 | 0.77502 |
| 6 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67334 | 0.78424 |
| 6 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67334 | 0.78424 |
| 6 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66968 | 0.76153 |
| 7 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67117 | 0.75373 |
| 8 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66601 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61675 | 0.76863 |
| 9 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65851 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |
| 9 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67750 | 0.77786 |
| 9 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65497 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65851 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65985 | 0.75444 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.02307 | -0.01136 |
| 2 | best_party | 3 | paired | -0.02307 | -0.01136 |
| 2 | cost_aware | 3 | paired | -0.02307 | -0.01136 |
| 2 | diversity_selection | 3 | paired | -0.02307 | -0.01136 |
| 2 | dynamic_selection | 3 | paired | -0.06875 | +0.00284 |
| 2 | equal_weights | 3 | paired | -0.03722 | +0.00284 |
| 2 | exhaustive_selection | 3 | paired | -0.02307 | -0.01136 |
| 2 | forward_selection | 3 | paired | -0.02307 | -0.01136 |
| 2 | learned_weights | 3 | paired | -0.02010 | +0.00213 |
| 2 | stacking | 3 | paired | -0.03638 | +0.00284 |
| 2 | threshold | 3 | paired | -0.03722 | +0.00284 |
| 2 | top_k | 3 | paired | -0.02307 | -0.01136 |
| 4 | – | 3 | paired | -0.04242 | -0.02555 |
| 6 | backward_elimination | 1 | paired | -0.02611 | -0.00284 |
| 6 | best_party | 1 | paired | -0.02611 | -0.00284 |
| 6 | cost_aware | 1 | paired | -0.02611 | -0.00284 |
| 6 | diversity_selection | 1 | paired | -0.02611 | -0.00284 |
| 6 | dynamic_selection | 1 | paired | -0.07721 | +0.00639 |
| 6 | equal_weights | 1 | paired | -0.02246 | +0.01987 |
| 6 | exhaustive_selection | 1 | paired | -0.02611 | -0.00284 |
| 6 | forward_selection | 1 | paired | -0.02611 | -0.00284 |
| 6 | learned_weights | 1 | paired | -0.01241 | +0.01065 |
| 6 | stacking | 1 | paired | -0.02246 | +0.01987 |
| 6 | threshold | 1 | paired | -0.02246 | +0.01987 |
| 6 | top_k | 1 | paired | -0.02611 | -0.00284 |
| 7 | – | 5 | paired | -0.03728 | -0.02484 |
| 8 | – | 1 | paired | -0.02978 | -0.00994 |
| 9 | backward_elimination | 5 | paired | -0.04859 | -0.02413 |
| 9 | best_party | 5 | paired | -0.04859 | -0.02413 |
| 9 | cost_aware | 5 | paired | -0.04859 | -0.02413 |
| 9 | diversity_selection | 5 | paired | -0.04859 | -0.02413 |
| 9 | dynamic_selection | 5 | paired | -0.09170 | -0.00994 |
| 9 | equal_weights | 5 | paired | -0.04994 | -0.00213 |
| 9 | exhaustive_selection | 5 | paired | -0.04859 | -0.02413 |
| 9 | forward_selection | 5 | paired | -0.04859 | -0.02413 |
| 9 | learned_weights | 5 | paired | -0.03095 | -0.00071 |
| 9 | stacking | 5 | paired | -0.05347 | -0.00213 |
| 9 | threshold | 5 | paired | -0.04994 | -0.00213 |
| 9 | top_k | 5 | paired | -0.04859 | -0.02413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03649 | -0.02011 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03743 | +0.00686 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03654 | +0.00686 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07922 | -0.00024 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02115 | +0.00402 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03259 | -0.01278 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03654 | +0.00686 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1253 | 0.0812 | – | – | – |
| 2 | – | – | 0.0841 | – | backward_elimination 0.1034, best_party 0.0598, cost_aware 0.0945, diversity_selection 0.0569, dynamic_selection 0.1102, equal_weights 0.1190, exhaustive_selection 0.0717, forward_selection 0.0618, learned_weights 0.1104, stacking 0.1082, threshold 0.1145, top_k 0.0508 | 6393856 | – |
| 3 | – | – | 0.1087 | 0.0783 | – | – | – |
| 4 | – | – | 0.0178 | 0.0482 | – | 147456 | – |
| 5 | – | – | 0.1296 | 0.0931 | – | – | – |
| 6 | – | – | 0.0791 | – | backward_elimination 0.0513, best_party 0.0609, cost_aware 0.0561, diversity_selection 0.0499, dynamic_selection 0.1271, equal_weights 0.1493, exhaustive_selection 0.0444, forward_selection 0.0361, learned_weights 0.0716, stacking 0.0701, threshold 0.0742, top_k 0.0345 | 6836224 | – |
| 7 | – | – | 0.0142 | 0.0439 | – | 20480 | – |
| 8 | – | – | 0.0216 | 0.0513 | – | 147456 | – |
| 9 | – | – | 0.0834 | – | backward_elimination 0.0340, best_party 0.0349, cost_aware 0.0378, diversity_selection 0.0372, dynamic_selection 0.0742, equal_weights 0.0737, exhaustive_selection 0.0342, forward_selection 0.0344, learned_weights 0.0706, stacking 0.0751, threshold 0.0751, top_k 0.0343 | 5337088 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
