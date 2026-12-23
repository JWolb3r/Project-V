# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70007 | 0.79773 |
| 1 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68540 | 0.77573 |
| 1 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68540 | 0.77573 |
| 1 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70007 | 0.79773 |
| 1 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58830 | 0.77076 |
| 1 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66748 | 0.78992 |
| 1 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68540 | 0.77573 |
| 1 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68540 | 0.77573 |
| 1 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70901 | 0.79773 |
| 1 | telco-customer-churn | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70639 | 0.80057 |
| 1 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70426 | 0.79489 |
| 1 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68540 | 0.77573 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69162 | 0.76579 |
| 5 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65355 | 0.77786 |
| 7 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66926 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66926 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66926 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50519 | 0.74947 |
| 7 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57210 | 0.76295 |
| 7 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66926 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66926 | 0.75515 |
| 7 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61158 | 0.77218 |
| 7 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68780 | 0.78495 |
| 7 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65355 | 0.77786 |
| 7 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66926 | 0.75515 |
| 8 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66986 | 0.78141 |
| 8 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48683 | 0.74947 |
| 8 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59061 | 0.77360 |
| 8 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66220 | 0.78141 |
| 8 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68092 | 0.78637 |
| 8 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66986 | 0.78141 |
| 8 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72065 | 0.78495 |
| 9 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43240 | 0.72463 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00428 | +0.03336 |
| 1 | best_party | 2 | paired | -0.01039 | +0.01136 |
| 1 | cost_aware | 2 | paired | -0.01039 | +0.01136 |
| 1 | diversity_selection | 2 | paired | +0.00428 | +0.03336 |
| 1 | dynamic_selection | 2 | paired | -0.10749 | +0.00639 |
| 1 | equal_weights | 2 | paired | -0.02831 | +0.02555 |
| 1 | exhaustive_selection | 2 | paired | -0.01039 | +0.01136 |
| 1 | forward_selection | 2 | paired | -0.01039 | +0.01136 |
| 1 | learned_weights | 2 | paired | +0.01322 | +0.03336 |
| 1 | stacking | 2 | paired | +0.01060 | +0.03620 |
| 1 | threshold | 2 | paired | +0.00847 | +0.03052 |
| 1 | top_k | 2 | paired | -0.01039 | +0.01136 |
| 4 | – | 2 | paired | -0.00417 | +0.00142 |
| 5 | – | 6 | paired | +0.01221 | +0.00639 |
| 7 | backward_elimination | 3 | paired | -0.04841 | +0.00213 |
| 7 | best_party | 3 | paired | -0.03269 | -0.02058 |
| 7 | cost_aware | 3 | paired | -0.03269 | -0.02058 |
| 7 | diversity_selection | 3 | paired | -0.03269 | -0.02058 |
| 7 | dynamic_selection | 3 | paired | -0.19677 | -0.02626 |
| 7 | equal_weights | 3 | paired | -0.12986 | -0.01278 |
| 7 | exhaustive_selection | 3 | paired | -0.03269 | -0.02058 |
| 7 | forward_selection | 3 | paired | -0.03269 | -0.02058 |
| 7 | learned_weights | 3 | paired | -0.09037 | -0.00355 |
| 7 | stacking | 3 | paired | -0.01415 | +0.00923 |
| 7 | threshold | 3 | paired | -0.04841 | +0.00213 |
| 7 | top_k | 3 | paired | -0.03269 | -0.02058 |
| 8 | backward_elimination | 6 | paired | -0.03858 | +0.00284 |
| 8 | best_party | 6 | paired | +0.01221 | +0.00639 |
| 8 | cost_aware | 6 | paired | +0.01221 | +0.00639 |
| 8 | diversity_selection | 6 | paired | +0.01221 | +0.00639 |
| 8 | dynamic_selection | 6 | paired | -0.22162 | -0.02910 |
| 8 | equal_weights | 6 | paired | -0.11783 | -0.00497 |
| 8 | exhaustive_selection | 6 | paired | +0.01221 | +0.00639 |
| 8 | forward_selection | 6 | paired | +0.01221 | +0.00639 |
| 8 | learned_weights | 6 | paired | -0.04624 | +0.00284 |
| 8 | stacking | 6 | paired | -0.02752 | +0.00781 |
| 8 | threshold | 6 | paired | -0.03858 | +0.00284 |
| 8 | top_k | 6 | paired | +0.01221 | +0.00639 |
| 9 | – | 3 | paired | -0.26956 | -0.05110 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01029 | -0.00095 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02757 | +0.01278 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01029 | -0.00095 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01029 | -0.00095 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01036 | +0.01774 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01029 | -0.00095 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09200 | +0.00260 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08717 | -0.01443 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.17529 | -0.01632 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01029 | -0.00095 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | +0.00639 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04113 | +0.01088 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02617 | +0.01183 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4521 | – | backward_elimination 0.1489, best_party 0.0304, cost_aware 0.0219, diversity_selection 0.1410, dynamic_selection 0.2681, equal_weights 0.2342, exhaustive_selection 0.0220, forward_selection 0.0184, learned_weights 0.2042, stacking 0.2428, threshold 0.1217, top_k 0.0378 | 6606848 | – |
| 2 | – | – | 0.1380 | 0.0947 | – | – | – |
| 3 | – | – | 0.2936 | 0.1500 | – | – | – |
| 4 | – | – | 0.0343 | 0.0470 | – | 221184 | – |
| 5 | – | – | 0.0372 | 0.0350 | – | 24576 | – |
| 6 | – | – | 0.2876 | 0.1620 | – | – | – |
| 7 | – | – | 0.4807 | – | backward_elimination 0.1109, best_party 0.0517, cost_aware 0.0393, diversity_selection 0.0535, dynamic_selection 0.2692, equal_weights 0.2716, exhaustive_selection 0.0393, forward_selection 0.0321, learned_weights 0.2196, stacking 0.2777, threshold 0.1352, top_k 0.0266 | 6275072 | – |
| 8 | – | – | 0.3939 | – | backward_elimination 0.0818, best_party 0.0387, cost_aware 0.0414, diversity_selection 0.0400, dynamic_selection 0.1059, equal_weights 0.1124, exhaustive_selection 0.0263, forward_selection 0.0296, learned_weights 0.1742, stacking 0.1690, threshold 0.0870, top_k 0.0587 | 5312512 | – |
| 9 | – | – | 0.0309 | 0.0529 | – | 106496 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
