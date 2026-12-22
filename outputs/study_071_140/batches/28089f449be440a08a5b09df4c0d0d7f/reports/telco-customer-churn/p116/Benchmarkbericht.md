# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69812 | 0.78992 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59808 | 0.77431 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62736 | 0.78211 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68972 | 0.78850 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71223 | 0.79773 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65871 | 0.79063 |
| 2 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69472 | 0.78779 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56154 | 0.76508 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59808 | 0.77431 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70638 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71690 | 0.80057 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68113 | 0.78992 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70208 | 0.78921 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70208 | 0.78921 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70208 | 0.78921 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56559 | 0.76224 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60857 | 0.76863 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70208 | 0.78921 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70208 | 0.78921 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69741 | 0.79205 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72407 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68796 | 0.79134 |
| 5 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.78850 |
| 6 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54015 | 0.74876 |
| 7 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 8 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64650 | 0.75373 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.05108 | -0.02839 |
| 2 | best_party | 7 | paired | -0.05108 | -0.02839 |
| 2 | cost_aware | 7 | paired | -0.05108 | -0.02839 |
| 2 | diversity_selection | 7 | paired | -0.04360 | -0.02342 |
| 2 | dynamic_selection | 7 | paired | -0.14364 | -0.03903 |
| 2 | equal_weights | 7 | paired | -0.11435 | -0.03123 |
| 2 | exhaustive_selection | 7 | paired | -0.05108 | -0.02839 |
| 2 | forward_selection | 7 | paired | -0.05108 | -0.02839 |
| 2 | learned_weights | 7 | paired | -0.05199 | -0.02484 |
| 2 | stacking | 7 | paired | -0.02948 | -0.01561 |
| 2 | threshold | 7 | paired | -0.08300 | -0.02271 |
| 2 | top_k | 7 | paired | -0.05108 | -0.02839 |
| 3 | – | 7 | paired | -0.04700 | -0.02555 |
| 4 | backward_elimination | 1 | paired | -0.02861 | -0.00426 |
| 4 | best_party | 1 | paired | -0.02340 | -0.01065 |
| 4 | cost_aware | 1 | paired | -0.02861 | -0.00426 |
| 4 | diversity_selection | 1 | paired | -0.02861 | -0.00426 |
| 4 | dynamic_selection | 1 | paired | -0.16065 | -0.03478 |
| 4 | equal_weights | 1 | paired | -0.12412 | -0.02555 |
| 4 | exhaustive_selection | 1 | paired | -0.02861 | -0.00426 |
| 4 | forward_selection | 1 | paired | -0.02861 | -0.00426 |
| 4 | learned_weights | 1 | paired | -0.01581 | +0.00000 |
| 4 | stacking | 1 | paired | -0.00530 | +0.00071 |
| 4 | threshold | 1 | paired | -0.04106 | -0.00994 |
| 4 | top_k | 1 | paired | -0.02861 | -0.00426 |
| 5 | backward_elimination | 8 | paired | -0.03710 | -0.01845 |
| 5 | best_party | 8 | paired | -0.04107 | -0.01916 |
| 5 | cost_aware | 8 | paired | -0.03710 | -0.01845 |
| 5 | diversity_selection | 8 | paired | -0.03710 | -0.01845 |
| 5 | dynamic_selection | 8 | paired | -0.17359 | -0.04542 |
| 5 | equal_weights | 8 | paired | -0.13061 | -0.03903 |
| 5 | exhaustive_selection | 8 | paired | -0.03710 | -0.01845 |
| 5 | forward_selection | 8 | paired | -0.03710 | -0.01845 |
| 5 | learned_weights | 8 | paired | -0.04177 | -0.01561 |
| 5 | stacking | 8 | paired | -0.01511 | -0.00994 |
| 5 | threshold | 8 | paired | -0.05122 | -0.01632 |
| 5 | top_k | 8 | paired | -0.04107 | -0.01916 |
| 6 | – | 8 | paired | -0.19903 | -0.05891 |
| 9 | – | 1 | paired | -0.07569 | -0.04613 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03893 | -0.01703 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03852 | -0.01940 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04025 | -0.01727 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03893 | -0.01703 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03893 | -0.01703 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03644 | -0.01538 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12303 | -0.03194 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03652 | -0.01348 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10724 | -0.04353 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03893 | -0.01703 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05843 | -0.01632 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15929 | -0.03974 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01663 | -0.00828 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0581 | 0.0109 | – | – | – |
| 2 | – | – | 0.1018 | – | backward_elimination 0.0097, best_party 0.0044, cost_aware 0.0040, diversity_selection 0.0076, dynamic_selection 0.0180, equal_weights 0.0183, exhaustive_selection 0.0041, forward_selection 0.0038, learned_weights 0.0173, stacking 0.0177, threshold 0.0100, top_k 0.0040 | – | – |
| 3 | – | – | 0.0022 | 0.0053 | – | – | – |
| 4 | – | – | 0.0964 | – | backward_elimination 0.0073, best_party 0.0034, cost_aware 0.0070, diversity_selection 0.0067, dynamic_selection 0.0175, equal_weights 0.0178, exhaustive_selection 0.0068, forward_selection 0.0067, learned_weights 0.0173, stacking 0.0171, threshold 0.0107, top_k 0.0067 | – | – |
| 5 | – | – | 0.1001 | – | backward_elimination 0.0075, best_party 0.0035, cost_aware 0.0072, diversity_selection 0.0070, dynamic_selection 0.0170, equal_weights 0.0164, exhaustive_selection 0.0067, forward_selection 0.0070, learned_weights 0.0168, stacking 0.0163, threshold 0.0091, top_k 0.0037 | – | – |
| 6 | – | – | 0.0021 | 0.0053 | – | – | – |
| 7 | – | – | 0.0588 | 0.0115 | – | – | – |
| 8 | – | – | 0.0558 | 0.0113 | – | – | – |
| 9 | – | – | 0.0023 | 0.0055 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
