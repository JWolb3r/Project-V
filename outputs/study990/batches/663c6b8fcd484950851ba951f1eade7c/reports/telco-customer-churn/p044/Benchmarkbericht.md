# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69309 | 0.71895 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70610 | 0.76082 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70976 | 0.73385 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69459 | 0.75373 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69941 | 0.77360 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71855 | 0.75586 |
| 2 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59494 | 0.60185 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57706 | 0.58055 |
| 5 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64831 | 0.69695 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68297 | 0.71114 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71496 | 0.76579 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67663 | 0.69624 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70951 | 0.74379 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70462 | 0.78282 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71954 | 0.75586 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70551 | 0.74734 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67202 | 0.69979 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70551 | 0.74734 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70551 | 0.74734 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69320 | 0.75869 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68534 | 0.71185 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70551 | 0.74734 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70551 | 0.74734 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67039 | 0.72605 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68894 | 0.76792 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69609 | 0.72108 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69609 | 0.72108 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02983 | +0.04826 |
| 1 | best_party | 9 | paired | +0.00437 | +0.01136 |
| 1 | cost_aware | 9 | paired | +0.02983 | +0.04826 |
| 1 | diversity_selection | 9 | paired | +0.02983 | +0.04826 |
| 1 | dynamic_selection | 9 | paired | +0.01738 | +0.05323 |
| 1 | equal_weights | 9 | paired | +0.02104 | +0.02626 |
| 1 | exhaustive_selection | 9 | paired | +0.02983 | +0.04826 |
| 1 | forward_selection | 9 | paired | +0.02983 | +0.04826 |
| 1 | learned_weights | 9 | paired | +0.00588 | +0.04613 |
| 1 | stacking | 9 | paired | +0.01069 | +0.06600 |
| 1 | threshold | 9 | paired | +0.02983 | +0.04826 |
| 1 | top_k | 9 | paired | +0.02983 | +0.04826 |
| 2 | – | 6 | paired | -0.09494 | -0.11143 |
| 4 | – | 9 | paired | -0.11165 | -0.12704 |
| 5 | – | 3 | paired | -0.04066 | -0.01278 |
| 7 | backward_elimination | 3 | paired | +0.03058 | +0.04613 |
| 7 | best_party | 3 | paired | -0.00599 | +0.00142 |
| 7 | cost_aware | 3 | paired | +0.03058 | +0.04613 |
| 7 | diversity_selection | 3 | paired | +0.03058 | +0.04613 |
| 7 | dynamic_selection | 3 | paired | +0.02600 | +0.05607 |
| 7 | equal_weights | 3 | paired | -0.01234 | -0.01348 |
| 7 | exhaustive_selection | 3 | paired | +0.03058 | +0.04613 |
| 7 | forward_selection | 3 | paired | +0.03058 | +0.04613 |
| 7 | learned_weights | 3 | paired | +0.02055 | +0.03407 |
| 7 | stacking | 3 | paired | +0.01565 | +0.07310 |
| 7 | threshold | 3 | paired | +0.03058 | +0.04613 |
| 7 | top_k | 3 | paired | +0.03058 | +0.04613 |
| 8 | backward_elimination | 6 | paired | +0.01564 | +0.03407 |
| 8 | best_party | 6 | paired | -0.01786 | -0.01348 |
| 8 | cost_aware | 6 | paired | +0.01564 | +0.03407 |
| 8 | diversity_selection | 6 | paired | +0.01564 | +0.03407 |
| 8 | dynamic_selection | 6 | paired | +0.00333 | +0.04542 |
| 8 | equal_weights | 6 | paired | -0.00454 | -0.00142 |
| 8 | exhaustive_selection | 6 | paired | +0.01564 | +0.03407 |
| 8 | forward_selection | 6 | paired | +0.01564 | +0.03407 |
| 8 | learned_weights | 6 | paired | -0.01949 | +0.01278 |
| 8 | stacking | 6 | paired | -0.00094 | +0.05465 |
| 8 | threshold | 6 | paired | +0.00622 | +0.00781 |
| 8 | top_k | 6 | paired | +0.00622 | +0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08242 | -0.08375 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02535 | +0.04282 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02535 | +0.04282 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00847 | +0.06458 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00139 | +0.00379 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02221 | +0.03407 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02221 | +0.03407 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02535 | +0.04282 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02535 | +0.04282 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00231 | +0.03099 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02535 | +0.04282 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01557 | +0.05157 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00649 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2393 | – | backward_elimination 0.0470, best_party 0.0116, cost_aware 0.0411, diversity_selection 0.0219, dynamic_selection 0.0500, equal_weights 0.0640, exhaustive_selection 0.0529, forward_selection 0.0531, learned_weights 0.0834, stacking 0.0423, threshold 0.0381, top_k 0.0224 | 6221824 | – |
| 2 | – | – | 0.0164 | 0.0161 | – | 69632 | – |
| 3 | – | – | 0.1692 | 0.0406 | – | – | – |
| 4 | – | – | 0.0151 | 0.0161 | – | 0 | – |
| 5 | – | – | 0.0215 | 0.0143 | – | 212992 | – |
| 6 | – | – | 0.1192 | 0.0713 | – | – | – |
| 7 | – | – | 0.1557 | – | backward_elimination 0.0381, best_party 0.0195, cost_aware 0.0358, diversity_selection 0.0352, dynamic_selection 0.0486, equal_weights 0.0478, exhaustive_selection 0.0381, forward_selection 0.0274, learned_weights 0.0346, stacking 0.0650, threshold 0.2025, top_k 0.0463 | 6172672 | – |
| 8 | – | – | 0.1258 | – | backward_elimination 0.0324, best_party 0.0852, cost_aware 0.0444, diversity_selection 0.0296, dynamic_selection 0.0426, equal_weights 0.0554, exhaustive_selection 0.0426, forward_selection 0.0263, learned_weights 0.1379, stacking 0.0613, threshold 0.0255, top_k 0.0766 | 6602752 | – |
| 9 | – | – | 0.1449 | 0.0348 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
