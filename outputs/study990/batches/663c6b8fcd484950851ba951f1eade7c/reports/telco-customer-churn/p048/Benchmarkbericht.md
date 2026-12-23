# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71542 | 0.74095 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71500 | 0.75018 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71500 | 0.75018 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71542 | 0.74095 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73605 | 0.76863 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70315 | 0.72463 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71542 | 0.74095 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71542 | 0.74095 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71557 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73501 | 0.79986 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70315 | 0.72463 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71542 | 0.74095 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71500 | 0.75018 |
| 4 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 5 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68802 | 0.72747 |
| 6 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61029 | 0.62952 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68877 | 0.72108 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66102 | 0.70405 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66102 | 0.70405 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68877 | 0.72108 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70683 | 0.75515 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68955 | 0.71469 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68877 | 0.72108 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68877 | 0.72108 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68822 | 0.71540 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68083 | 0.76721 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68955 | 0.71469 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68877 | 0.72108 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69855 | 0.72534 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68802 | 0.72747 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68802 | 0.72747 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69471 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73189 | 0.77289 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69471 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69855 | 0.72534 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69855 | 0.72534 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70131 | 0.73031 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72302 | 0.79276 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69471 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69855 | 0.72534 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.02671 | +0.03336 |
| 1 | best_party | 8 | paired | +0.02629 | +0.04258 |
| 1 | cost_aware | 8 | paired | +0.02629 | +0.04258 |
| 1 | diversity_selection | 8 | paired | +0.02671 | +0.03336 |
| 1 | dynamic_selection | 8 | paired | +0.04734 | +0.06104 |
| 1 | equal_weights | 8 | paired | +0.01444 | +0.01703 |
| 1 | exhaustive_selection | 8 | paired | +0.02671 | +0.03336 |
| 1 | forward_selection | 8 | paired | +0.02671 | +0.03336 |
| 1 | learned_weights | 8 | paired | +0.02685 | +0.03265 |
| 1 | stacking | 8 | paired | +0.04630 | +0.09226 |
| 1 | threshold | 8 | paired | +0.01444 | +0.01703 |
| 1 | top_k | 8 | paired | +0.02671 | +0.03336 |
| 3 | – | 8 | paired | +0.02629 | +0.04258 |
| 5 | – | 2 | paired | -0.00094 | +0.01774 |
| 6 | – | 4 | paired | -0.07958 | -0.08375 |
| 7 | backward_elimination | 4 | paired | -0.00111 | +0.00781 |
| 7 | best_party | 4 | paired | -0.02886 | -0.00923 |
| 7 | cost_aware | 4 | paired | -0.02886 | -0.00923 |
| 7 | diversity_selection | 4 | paired | -0.00111 | +0.00781 |
| 7 | dynamic_selection | 4 | paired | +0.01695 | +0.04187 |
| 7 | equal_weights | 4 | paired | -0.00033 | +0.00142 |
| 7 | exhaustive_selection | 4 | paired | -0.00111 | +0.00781 |
| 7 | forward_selection | 4 | paired | -0.00111 | +0.00781 |
| 7 | learned_weights | 4 | paired | -0.00165 | +0.00213 |
| 7 | stacking | 4 | paired | -0.00904 | +0.05394 |
| 7 | threshold | 4 | paired | -0.00033 | +0.00142 |
| 7 | top_k | 4 | paired | -0.00111 | +0.00781 |
| 9 | backward_elimination | 2 | paired | +0.00959 | +0.01561 |
| 9 | best_party | 2 | paired | -0.00094 | +0.01774 |
| 9 | cost_aware | 2 | paired | -0.00094 | +0.01774 |
| 9 | diversity_selection | 2 | paired | +0.00575 | +0.00923 |
| 9 | dynamic_selection | 2 | paired | +0.04292 | +0.06317 |
| 9 | equal_weights | 2 | paired | +0.00575 | +0.00923 |
| 9 | exhaustive_selection | 2 | paired | +0.00959 | +0.01561 |
| 9 | forward_selection | 2 | paired | +0.00959 | +0.01561 |
| 9 | learned_weights | 2 | paired | +0.01234 | +0.02058 |
| 9 | stacking | 2 | paired | +0.03406 | +0.08304 |
| 9 | threshold | 2 | paired | +0.00575 | +0.00923 |
| 9 | top_k | 2 | paired | +0.00959 | +0.01561 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02377 | +0.07641 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01173 | +0.01893 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01173 | +0.01893 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01173 | +0.01893 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00117 | +0.01703 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01808 | -0.00781 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01173 | +0.01893 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01045 | +0.01680 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00662 | +0.00923 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01251 | +0.01845 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00662 | +0.00923 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03574 | +0.05536 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00117 | +0.01703 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2368 | – | backward_elimination 0.0661, best_party 0.0136, cost_aware 0.0136, diversity_selection 0.0454, dynamic_selection 0.0758, equal_weights 0.0545, exhaustive_selection 0.0401, forward_selection 0.0389, learned_weights 0.0523, stacking 0.0542, threshold 0.0590, top_k 0.0242 | 4685824 | – |
| 2 | – | – | 0.0964 | 0.0896 | – | – | – |
| 3 | – | – | 0.0241 | 0.0150 | – | 155648 | – |
| 4 | – | – | 0.1135 | 0.0266 | – | – | – |
| 5 | – | – | 0.0137 | 0.0142 | – | 36864 | – |
| 6 | – | – | 0.0144 | 0.0188 | – | 20480 | – |
| 7 | – | – | 0.1148 | – | backward_elimination 0.0462, best_party 0.0425, cost_aware 0.0114, diversity_selection 0.0282, dynamic_selection 0.0902, equal_weights 0.1128, exhaustive_selection 0.0233, forward_selection 0.0341, learned_weights 0.0509, stacking 0.0380, threshold 0.0351, top_k 0.0377 | 6729728 | – |
| 8 | – | – | 0.1236 | 0.0399 | – | – | – |
| 9 | – | – | 0.1186 | – | backward_elimination 0.1254, best_party 0.0281, cost_aware 0.0262, diversity_selection 0.0526, dynamic_selection 0.0506, equal_weights 0.0533, exhaustive_selection 0.0400, forward_selection 0.0546, learned_weights 0.0741, stacking 0.0507, threshold 0.0547, top_k 0.0342 | 6451200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
