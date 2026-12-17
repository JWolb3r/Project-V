# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68276 | 0.77289 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68276 | 0.77289 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64510 | 0.78353 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68789 | 0.78353 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68247 | 0.78637 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69270 | 0.78495 |
| 2 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 3 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68666 | 0.76224 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65858 | 0.73740 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66111 | 0.76153 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66111 | 0.76153 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66111 | 0.76153 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70151 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63939 | 0.78070 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70151 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66111 | 0.76153 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66111 | 0.76153 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.79063 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68697 | 0.78637 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70151 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66111 | 0.76153 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67779 | 0.77502 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62206 | 0.77218 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67779 | 0.77502 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.79134 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68439 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70718 | 0.78992 |
| 9 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63062 | 0.71895 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01843 | -0.00781 |
| 1 | best_party | 2 | paired | -0.02837 | -0.01987 |
| 1 | cost_aware | 2 | paired | -0.02837 | -0.01987 |
| 1 | diversity_selection | 2 | paired | -0.01843 | -0.00781 |
| 1 | dynamic_selection | 2 | paired | -0.06604 | -0.00923 |
| 1 | equal_weights | 2 | paired | -0.01843 | -0.00781 |
| 1 | exhaustive_selection | 2 | paired | -0.01843 | -0.00781 |
| 1 | forward_selection | 2 | paired | -0.01843 | -0.00781 |
| 1 | learned_weights | 2 | paired | -0.02325 | -0.00923 |
| 1 | stacking | 2 | paired | -0.02866 | -0.00639 |
| 1 | threshold | 2 | paired | -0.01843 | -0.00781 |
| 1 | top_k | 2 | paired | -0.01843 | -0.00781 |
| 3 | – | 4 | paired | -0.02020 | -0.03194 |
| 5 | – | 2 | paired | -0.05255 | -0.05536 |
| 7 | backward_elimination | 4 | paired | -0.04575 | -0.03265 |
| 7 | best_party | 4 | paired | -0.04575 | -0.03265 |
| 7 | cost_aware | 4 | paired | -0.04575 | -0.03265 |
| 7 | diversity_selection | 4 | paired | -0.00535 | -0.00213 |
| 7 | dynamic_selection | 4 | paired | -0.06747 | -0.01348 |
| 7 | equal_weights | 4 | paired | -0.00535 | -0.00213 |
| 7 | exhaustive_selection | 4 | paired | -0.04575 | -0.03265 |
| 7 | forward_selection | 4 | paired | -0.04575 | -0.03265 |
| 7 | learned_weights | 4 | paired | -0.00943 | -0.00355 |
| 7 | stacking | 4 | paired | -0.01989 | -0.00781 |
| 7 | threshold | 4 | paired | -0.00535 | -0.00213 |
| 7 | top_k | 4 | paired | -0.04575 | -0.03265 |
| 8 | backward_elimination | 6 | paired | -0.01095 | -0.01065 |
| 8 | best_party | 6 | paired | -0.01095 | -0.01065 |
| 8 | cost_aware | 6 | paired | -0.01095 | -0.01065 |
| 8 | diversity_selection | 6 | paired | -0.04034 | -0.02555 |
| 8 | dynamic_selection | 6 | paired | -0.09606 | -0.02839 |
| 8 | equal_weights | 6 | paired | -0.04034 | -0.02555 |
| 8 | exhaustive_selection | 6 | paired | -0.01095 | -0.01065 |
| 8 | forward_selection | 6 | paired | -0.01095 | -0.01065 |
| 8 | learned_weights | 6 | paired | -0.02001 | -0.00923 |
| 8 | stacking | 6 | paired | -0.03373 | -0.01136 |
| 8 | threshold | 6 | paired | -0.01095 | -0.01065 |
| 8 | top_k | 6 | paired | -0.01095 | -0.01065 |
| 9 | – | 6 | paired | -0.08750 | -0.08162 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01756 | -0.00733 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02743 | -0.00852 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02836 | -0.02106 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05342 | -0.05630 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01158 | -0.00686 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02504 | -0.01703 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02504 | -0.01703 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02137 | -0.01183 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02504 | -0.01703 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02137 | -0.01183 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02504 | -0.01703 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07652 | -0.01703 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02836 | -0.02106 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2502 | – | backward_elimination 0.0807, best_party 0.0347, cost_aware 0.0418, diversity_selection 0.1184, dynamic_selection 0.1220, equal_weights 0.0740, exhaustive_selection 0.0790, forward_selection 0.1356, learned_weights 0.1012, stacking 0.0923, threshold 0.1306, top_k 0.0962 | 5218304 | – |
| 2 | – | – | 0.6705 | 0.0683 | – | – | – |
| 3 | – | – | 0.0956 | 0.0544 | – | 28672 | – |
| 4 | – | – | 0.7458 | 0.0579 | – | – | – |
| 5 | – | – | 0.1002 | 0.0427 | – | 184320 | – |
| 6 | – | – | 0.6305 | 0.0721 | – | – | – |
| 7 | – | – | 1.4393 | – | backward_elimination 0.0467, best_party 0.0379, cost_aware 0.0459, diversity_selection 0.0760, dynamic_selection 0.1078, equal_weights 0.0880, exhaustive_selection 0.0513, forward_selection 0.0435, learned_weights 0.0991, stacking 0.0974, threshold 0.0981, top_k 0.0559 | 6647808 | – |
| 8 | – | – | 1.3662 | – | backward_elimination 0.0454, best_party 0.0453, cost_aware 0.0383, diversity_selection 0.0759, dynamic_selection 0.1137, equal_weights 0.0971, exhaustive_selection 0.0381, forward_selection 0.0349, learned_weights 0.0770, stacking 0.0866, threshold 0.0360, top_k 0.0381 | 4612096 | – |
| 9 | – | – | 0.1172 | 0.0412 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
