# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 3 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65304 | 0.73385 |
| 4 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67931 | 0.78141 |
| 6 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71166 | 0.78779 |
| 6 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71166 | 0.78779 |
| 6 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71166 | 0.78779 |
| 6 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64183 | 0.77218 |
| 6 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67931 | 0.78141 |
| 6 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67931 | 0.78141 |
| 6 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71166 | 0.78779 |
| 6 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68147 | 0.78211 |
| 6 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67496 | 0.78424 |
| 6 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67931 | 0.78141 |
| 6 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67931 | 0.78141 |
| 7 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61331 | 0.73456 |
| 8 | telco-customer-churn | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56247 | 0.76011 |
| 8 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64263 | 0.77857 |
| 8 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66837 | 0.78708 |
| 8 | telco-customer-churn | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67400 | 0.78495 |
| 8 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62850 | 0.77573 |
| 8 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78141 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67415 | 0.78424 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62368 | 0.77928 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67415 | 0.78424 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78637 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67415 | 0.78424 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69690 | 0.77715 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 5 | paired | -0.05540 | -0.04471 |
| 4 | – | 2 | paired | -0.00506 | +0.00142 |
| 6 | backward_elimination | 5 | paired | -0.02913 | +0.00284 |
| 6 | best_party | 5 | paired | +0.00322 | +0.00923 |
| 6 | cost_aware | 5 | paired | +0.00322 | +0.00923 |
| 6 | diversity_selection | 5 | paired | +0.00322 | +0.00923 |
| 6 | dynamic_selection | 5 | paired | -0.06661 | -0.00639 |
| 6 | equal_weights | 5 | paired | -0.02913 | +0.00284 |
| 6 | exhaustive_selection | 5 | paired | -0.02913 | +0.00284 |
| 6 | forward_selection | 5 | paired | +0.00322 | +0.00923 |
| 6 | learned_weights | 5 | paired | -0.02697 | +0.00355 |
| 6 | stacking | 5 | paired | -0.03348 | +0.00568 |
| 6 | threshold | 5 | paired | -0.02913 | +0.00284 |
| 6 | top_k | 5 | paired | -0.02913 | +0.00284 |
| 7 | – | 1 | paired | -0.08248 | -0.02981 |
| 8 | backward_elimination | 1 | paired | -0.00243 | +0.01703 |
| 8 | best_party | 1 | paired | -0.00243 | +0.01703 |
| 8 | cost_aware | 1 | paired | -0.00243 | +0.01703 |
| 8 | diversity_selection | 1 | paired | -0.00243 | +0.01703 |
| 8 | dynamic_selection | 1 | paired | -0.13332 | -0.00426 |
| 8 | equal_weights | 1 | paired | -0.05316 | +0.01419 |
| 8 | exhaustive_selection | 1 | paired | -0.00243 | +0.01703 |
| 8 | forward_selection | 1 | paired | -0.00243 | +0.01703 |
| 8 | learned_weights | 1 | paired | -0.02742 | +0.02271 |
| 8 | stacking | 1 | paired | -0.02179 | +0.02058 |
| 8 | threshold | 1 | paired | -0.06729 | +0.01136 |
| 8 | top_k | 1 | paired | -0.00243 | +0.01703 |
| 9 | backward_elimination | 2 | paired | -0.02780 | +0.00852 |
| 9 | best_party | 2 | paired | -0.00506 | +0.00142 |
| 9 | cost_aware | 2 | paired | -0.00506 | +0.00142 |
| 9 | diversity_selection | 2 | paired | -0.00506 | +0.00142 |
| 9 | dynamic_selection | 2 | paired | -0.07827 | +0.00355 |
| 9 | equal_weights | 2 | paired | -0.02780 | +0.00852 |
| 9 | exhaustive_selection | 2 | paired | -0.00506 | +0.00142 |
| 9 | forward_selection | 2 | paired | -0.00506 | +0.00142 |
| 9 | learned_weights | 2 | paired | -0.00859 | +0.01065 |
| 9 | stacking | 2 | paired | -0.01881 | +0.01136 |
| 9 | threshold | 2 | paired | -0.02780 | +0.00852 |
| 9 | top_k | 2 | paired | -0.00506 | +0.00142 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00142 | +0.00923 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03670 | +0.00852 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00142 | +0.00923 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01979 | +0.00946 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00142 | +0.00923 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00142 | +0.00923 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02470 | +0.01254 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02099 | +0.01230 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01221 | +0.00710 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04141 | +0.00757 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01221 | +0.00710 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09274 | -0.00237 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04765 | -0.02437 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0955 | 0.0704 | – | – | – |
| 2 | – | – | 0.1437 | 0.1069 | – | – | – |
| 3 | – | – | 0.0173 | 0.0419 | – | 94208 | – |
| 4 | – | – | 0.0175 | 0.0432 | – | 32768 | – |
| 5 | – | – | 0.1079 | 0.0673 | – | – | – |
| 6 | – | – | 0.1794 | – | backward_elimination 0.2089, best_party 0.0188, cost_aware 0.0181, diversity_selection 0.0188, dynamic_selection 0.0766, equal_weights 0.0747, exhaustive_selection 0.0825, forward_selection 0.0185, learned_weights 0.0775, stacking 0.0796, threshold 0.1118, top_k 0.1023 | 6238208 | – |
| 7 | – | – | 0.0164 | 0.0505 | – | 180224 | – |
| 8 | – | – | 0.1648 | – | backward_elimination 0.0374, best_party 0.0307, cost_aware 0.0229, diversity_selection 0.0341, dynamic_selection 0.1096, equal_weights 0.1069, exhaustive_selection 0.0463, forward_selection 0.0419, learned_weights 0.1353, stacking 0.1633, threshold 0.1149, top_k 0.0415 | 6725632 | – |
| 9 | – | – | 0.1311 | – | backward_elimination 0.1340, best_party 0.0358, cost_aware 0.0334, diversity_selection 0.0408, dynamic_selection 0.1391, equal_weights 0.0817, exhaustive_selection 0.0316, forward_selection 0.0242, learned_weights 0.0823, stacking 0.0833, threshold 0.1163, top_k 0.0297 | 6385664 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
