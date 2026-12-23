# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63898 | 0.73456 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65341 | 0.74166 |
| 5 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69321 | 0.77715 |
| 5 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69321 | 0.77715 |
| 5 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69321 | 0.77715 |
| 5 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66024 | 0.77644 |
| 5 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56736 | 0.75302 |
| 5 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64087 | 0.76579 |
| 5 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69321 | 0.77715 |
| 5 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69321 | 0.77715 |
| 5 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67769 | 0.78211 |
| 5 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65150 | 0.77360 |
| 5 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66024 | 0.77644 |
| 5 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69321 | 0.77715 |
| 6 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 6 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69281 | 0.77147 |
| 6 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69281 | 0.77147 |
| 6 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 6 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65429 | 0.78070 |
| 6 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 6 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 6 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 6 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69540 | 0.78495 |
| 6 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69035 | 0.78992 |
| 6 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 6 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70279 | 0.79063 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65679 | 0.77360 |
| 8 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66857 | 0.75656 |
| 8 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66857 | 0.75656 |
| 8 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66857 | 0.75656 |
| 8 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60066 | 0.76650 |
| 8 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65679 | 0.77360 |
| 8 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65679 | 0.77360 |
| 8 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66857 | 0.75656 |
| 8 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 8 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 8 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65679 | 0.77360 |
| 8 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65679 | 0.77360 |
| 9 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60578 | 0.72108 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.06298 | -0.04116 |
| 4 | – | 7 | paired | -0.05504 | -0.03691 |
| 5 | backward_elimination | 7 | paired | -0.01523 | -0.00142 |
| 5 | best_party | 7 | paired | -0.01523 | -0.00142 |
| 5 | cost_aware | 7 | paired | -0.01523 | -0.00142 |
| 5 | diversity_selection | 7 | paired | -0.04821 | -0.00213 |
| 5 | dynamic_selection | 7 | paired | -0.14108 | -0.02555 |
| 5 | equal_weights | 7 | paired | -0.06757 | -0.01278 |
| 5 | exhaustive_selection | 7 | paired | -0.01523 | -0.00142 |
| 5 | forward_selection | 7 | paired | -0.01523 | -0.00142 |
| 5 | learned_weights | 7 | paired | -0.03075 | +0.00355 |
| 5 | stacking | 7 | paired | -0.05695 | -0.00497 |
| 5 | threshold | 7 | paired | -0.04821 | -0.00213 |
| 5 | top_k | 7 | paired | -0.01523 | -0.00142 |
| 6 | backward_elimination | 3 | paired | +0.00084 | +0.01490 |
| 6 | best_party | 3 | paired | -0.00915 | -0.00426 |
| 6 | cost_aware | 3 | paired | -0.00915 | -0.00426 |
| 6 | diversity_selection | 3 | paired | +0.00084 | +0.01490 |
| 6 | dynamic_selection | 3 | paired | -0.04767 | +0.00497 |
| 6 | equal_weights | 3 | paired | +0.00084 | +0.01490 |
| 6 | exhaustive_selection | 3 | paired | +0.00084 | +0.01490 |
| 6 | forward_selection | 3 | paired | +0.00084 | +0.01490 |
| 6 | learned_weights | 3 | paired | -0.00656 | +0.00923 |
| 6 | stacking | 3 | paired | -0.01161 | +0.01419 |
| 6 | threshold | 3 | paired | +0.00084 | +0.01490 |
| 6 | top_k | 3 | paired | +0.00084 | +0.01490 |
| 8 | backward_elimination | 1 | paired | -0.03900 | +0.00923 |
| 8 | best_party | 1 | paired | -0.02722 | -0.00781 |
| 8 | cost_aware | 1 | paired | -0.02722 | -0.00781 |
| 8 | diversity_selection | 1 | paired | -0.02722 | -0.00781 |
| 8 | dynamic_selection | 1 | paired | -0.09513 | +0.00213 |
| 8 | equal_weights | 1 | paired | -0.03900 | +0.00923 |
| 8 | exhaustive_selection | 1 | paired | -0.03900 | +0.00923 |
| 8 | forward_selection | 1 | paired | -0.02722 | -0.00781 |
| 8 | learned_weights | 1 | paired | -0.03794 | +0.00852 |
| 8 | stacking | 1 | paired | -0.03794 | +0.00852 |
| 8 | threshold | 1 | paired | -0.03900 | +0.00923 |
| 8 | top_k | 1 | paired | -0.03900 | +0.00923 |
| 9 | – | 1 | paired | -0.09001 | -0.04329 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01780 | +0.00757 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03550 | +0.00591 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06934 | -0.04045 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09463 | -0.00615 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03525 | +0.00379 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02486 | +0.00166 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01780 | +0.00757 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01780 | +0.00757 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01720 | -0.00449 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02879 | +0.00733 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01720 | -0.00449 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02508 | +0.00710 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01387 | +0.00189 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0927 | 0.0640 | – | – | – |
| 2 | – | – | 0.0184 | 0.0571 | – | 204800 | – |
| 3 | – | – | 0.0907 | 0.0700 | – | – | – |
| 4 | – | – | 0.0149 | 0.0461 | – | 20480 | – |
| 5 | – | – | 0.1132 | – | backward_elimination 0.0466, best_party 0.0384, cost_aware 0.0407, diversity_selection 0.1746, dynamic_selection 0.1281, equal_weights 0.1391, exhaustive_selection 0.0404, forward_selection 0.0399, learned_weights 0.1557, stacking 0.1885, threshold 0.1039, top_k 0.0424 | 5726208 | – |
| 6 | – | – | 0.1878 | – | backward_elimination 0.1870, best_party 0.0864, cost_aware 0.0595, diversity_selection 0.1269, dynamic_selection 0.1230, equal_weights 0.1207, exhaustive_selection 0.1263, forward_selection 0.1584, learned_weights 0.1510, stacking 0.1514, threshold 0.1205, top_k 0.1229 | 6418432 | – |
| 7 | – | – | 0.1181 | 0.0653 | – | – | – |
| 8 | – | – | 0.1606 | – | backward_elimination 0.1179, best_party 0.0314, cost_aware 0.0322, diversity_selection 0.0320, dynamic_selection 0.0974, equal_weights 0.1027, exhaustive_selection 0.1028, forward_selection 0.0324, learned_weights 0.1388, stacking 0.1297, threshold 0.1040, top_k 0.1171 | 6733824 | – |
| 9 | – | – | 0.0151 | 0.0432 | – | 139264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
