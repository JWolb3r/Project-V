# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68429 | 0.78992 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69876 | 0.78779 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69876 | 0.78779 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68429 | 0.78992 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46433 | 0.74450 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48139 | 0.74734 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68429 | 0.78992 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68429 | 0.78992 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66484 | 0.78424 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70150 | 0.79773 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68429 | 0.78992 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68429 | 0.78992 |
| 3 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 5 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60457 | 0.73172 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69945 | 0.79489 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56047 | 0.76792 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59654 | 0.77573 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70152 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72839 | 0.80908 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69945 | 0.79489 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.78850 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67882 | 0.76934 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67882 | 0.76934 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54818 | 0.76011 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59838 | 0.77147 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67349 | 0.78353 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72358 | 0.80128 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 9 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55171 | 0.69695 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.02575 | -0.00426 |
| 2 | best_party | 3 | paired | -0.01128 | -0.00639 |
| 2 | cost_aware | 3 | paired | -0.01128 | -0.00639 |
| 2 | diversity_selection | 3 | paired | -0.02575 | -0.00426 |
| 2 | dynamic_selection | 3 | paired | -0.24571 | -0.04968 |
| 2 | equal_weights | 3 | paired | -0.22866 | -0.04684 |
| 2 | exhaustive_selection | 3 | paired | -0.02575 | -0.00426 |
| 2 | forward_selection | 3 | paired | -0.02575 | -0.00426 |
| 2 | learned_weights | 3 | paired | -0.04520 | -0.00994 |
| 2 | stacking | 3 | paired | -0.00854 | +0.00355 |
| 2 | threshold | 3 | paired | -0.02575 | -0.00426 |
| 2 | top_k | 3 | paired | -0.02575 | -0.00426 |
| 5 | – | 3 | paired | -0.28656 | -0.05962 |
| 6 | – | 4 | paired | -0.11417 | -0.06884 |
| 7 | backward_elimination | 4 | paired | -0.00639 | -0.01207 |
| 7 | best_party | 4 | paired | -0.00639 | -0.01207 |
| 7 | cost_aware | 4 | paired | -0.00639 | -0.01207 |
| 7 | diversity_selection | 4 | paired | -0.01929 | -0.00568 |
| 7 | dynamic_selection | 4 | paired | -0.15827 | -0.03265 |
| 7 | equal_weights | 4 | paired | -0.12220 | -0.02484 |
| 7 | exhaustive_selection | 4 | paired | -0.00639 | -0.01207 |
| 7 | forward_selection | 4 | paired | -0.00639 | -0.01207 |
| 7 | learned_weights | 4 | paired | -0.01722 | -0.00355 |
| 7 | stacking | 4 | paired | +0.00965 | +0.00852 |
| 7 | threshold | 4 | paired | -0.01929 | -0.00568 |
| 7 | top_k | 4 | paired | -0.00639 | -0.01207 |
| 8 | backward_elimination | 1 | paired | -0.02670 | -0.00497 |
| 8 | best_party | 1 | paired | -0.03101 | -0.02271 |
| 8 | cost_aware | 1 | paired | -0.03101 | -0.02271 |
| 8 | diversity_selection | 1 | paired | -0.02670 | -0.00497 |
| 8 | dynamic_selection | 1 | paired | -0.16166 | -0.03194 |
| 8 | equal_weights | 1 | paired | -0.11146 | -0.02058 |
| 8 | exhaustive_selection | 1 | paired | -0.02670 | -0.00497 |
| 8 | forward_selection | 1 | paired | -0.02670 | -0.00497 |
| 8 | learned_weights | 1 | paired | -0.03635 | -0.00852 |
| 8 | stacking | 1 | paired | +0.01375 | +0.00923 |
| 8 | threshold | 1 | paired | -0.02670 | -0.00497 |
| 8 | top_k | 1 | paired | -0.02670 | -0.00497 |
| 9 | – | 1 | paired | -0.15813 | -0.09510 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02391 | -0.00497 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01961 | -0.00710 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01623 | -0.01372 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01961 | -0.00710 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18855 | -0.03809 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01961 | -0.00710 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00495 | +0.00710 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03293 | -0.00733 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01961 | -0.00710 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01623 | -0.01372 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15411 | -0.03075 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18629 | -0.07452 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02391 | -0.00497 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3400 | 0.0282 | – | – | – |
| 2 | – | – | 0.7746 | – | backward_elimination 0.0337, best_party 0.0166, cost_aware 0.0161, diversity_selection 0.0292, dynamic_selection 0.0642, equal_weights 0.0582, exhaustive_selection 0.0295, forward_selection 0.0295, learned_weights 0.0569, stacking 0.0552, threshold 0.0295, top_k 0.0305 | – | – |
| 3 | – | – | 0.2734 | 0.0262 | – | – | – |
| 4 | – | – | 0.3201 | 0.0289 | – | – | – |
| 5 | – | – | 0.0106 | 0.0132 | – | – | – |
| 6 | – | – | 0.0473 | 0.0411 | – | – | – |
| 7 | – | – | 1.1509 | – | backward_elimination 0.0166, best_party 0.0156, cost_aware 0.0156, diversity_selection 0.0236, dynamic_selection 0.0562, equal_weights 0.0558, exhaustive_selection 0.0153, forward_selection 0.0154, learned_weights 0.0618, stacking 0.0624, threshold 0.0264, top_k 0.0170 | – | – |
| 8 | – | – | 0.9337 | – | backward_elimination 0.0302, best_party 0.0210, cost_aware 0.0173, diversity_selection 0.0337, dynamic_selection 0.1124, equal_weights 0.1620, exhaustive_selection 0.0345, forward_selection 0.0353, learned_weights 0.0764, stacking 0.0758, threshold 0.0293, top_k 0.0290 | – | – |
| 9 | – | – | 0.0199 | 0.0180 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
